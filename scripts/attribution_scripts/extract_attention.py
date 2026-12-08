"""Which prompt tokens does the model attend to while producing the canonical solution? (one model)

For every row of a token-probability inputs file (default: data/token_probs_renamed, i.e. 127 tasks x
{HumanEval original + 5 DyCodeEval rewrites} x {original names, renamed} = 1524 rows), prompt + canonical
body (`text`) is tokenized as one string, as in training, and teacher-forced once with output_attentions=True
(eager attention; a LoRA adapter is merged first). The prompt's trailing newline merges with the body's
indentation into one token ("\n   "); that token is the first one the model produces, so it counts as a
solution token, and prompt tokens are those ending at or before `boundary`. (Tokenizing prompt and body
separately instead splits it into "\n" + "   ", a pair the model never saw, costing ~-5 logprob.)

Per layer l and head h, A[l, h, p] = mean over solution tokens s of attention(s -> p), for prompt tokens p.
  attn           mean of A over layers and heads, normalized to sum to 1 over the prompt
  attn_by_depth  the same for 4 layer quartiles (early -> late)
Each prompt token gets a region: name, params, types, docstring, examples, imports, other (see `regions`).

    python scripts/attribution_scripts/extract_attention.py --alias 3b_lora --model bigcode/starcoderbase-3b \
        --adapter runs/.../epoch_200_adapter --tokenizer bigcode/starcoderbase-3b --epoch 200
writes <out-dir>/<alias>.jsonl.gz, <alias>_regions.csv, <alias>_meta.json
  (+ <raw-dir>/<alias>/<id>.npy: float16 (layers, heads, prompt tokens), stays on Newton)
"""
import argparse
import ast
import csv
import gzip
import hashlib
import json
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUTS = ROOT / "data/token_probs_renamed/inputs.jsonl"
DEFAULT_OUT = ROOT / "results/attention"
REGIONS = ["name", "params", "types", "docstring", "examples", "imports", "other"]
N_DEPTH = 4
TOP_K = 10
EXAMPLE_LINE = re.compile(r">>>|=>|➞|\bexamples?\b|^\s*(input|output)\s*:", re.I)
EXAMPLE_HEADING = re.compile(r"^\s*(for )?examples?\b", re.I)


# ---------------------------------------------------------------- inputs
def normalize_row(row):
    """token_probs rows carry prompt/solution; docstring_swap rows carry gen_prompt/canonical_body."""
    if "prompt" in row:
        prompt, solution = row["prompt"], row["solution"]
    else:
        prompt, solution = row["gen_prompt"], row["canonical_body"]
        if not prompt.endswith("\n"):
            prompt += "\n"
    return {**row, "prompt": prompt, "solution": solution,
            "benchmark": "HumanEval" if row["variant"] == "orig" else "DyCodeEval"}


# ---------------------------------------------------------------- prompt regions (char level)
def char_regions(prompt, entry):
    """Region label for every character of the prompt."""
    lab = ["other"] * len(prompt)
    tree = ast.parse(prompt + "    pass\n")
    offs = [0]
    for line in prompt.splitlines(keepends=True):
        offs.append(offs[-1] + len(line))
    pos = lambda ln, col: offs[ln - 1] + col  # noqa: E731

    def paint(s, e, name):
        for i in range(max(s, 0), min(e, len(prompt))):
            lab[i] = name

    def paint_node(node, name):
        paint(pos(node.lineno, node.col_offset), pos(node.end_lineno, node.end_col_offset), name)

    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            paint_node(node, "imports")
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == entry)
    def_start = pos(fn.lineno, fn.col_offset)
    m = re.compile(rf"def\s+({re.escape(entry)})\b").search(prompt, def_start)
    paint(m.start(1), m.end(1), "name")
    a = fn.args
    for arg in a.posonlyargs + a.args + a.kwonlyargs + [x for x in (a.vararg, a.kwarg) if x]:
        s = pos(arg.lineno, arg.col_offset)
        paint(s, s + len(arg.arg), "params")
        if arg.annotation is not None:
            paint_node(arg.annotation, "types")
    if fn.returns is not None:
        paint_node(fn.returns, "types")
    # docstring = first string statement of the body (HumanEval_115 has `import math` first)
    doc = next((n for n in fn.body if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)
                and isinstance(n.value.value, str)), None)
    if doc is not None:
        ds = pos(doc.lineno, doc.col_offset)
        paint_node(doc, "docstring")
        cursor, prev_doctest, in_block = ds, False, False
        for line in prompt[ds:pos(doc.end_lineno, doc.end_col_offset)].splitlines(keepends=True):
            stripped = line.strip()
            if EXAMPLE_HEADING.match(line):
                in_block = True            # "Example(s):" / "For example:" opens a block ...
            elif not stripped:
                in_block = False           # ... that a blank line closes
            is_example = (in_block or bool(EXAMPLE_LINE.search(line))
                          or re.search(rf"\b{re.escape(entry)}\(", line) is not None
                          or (prev_doctest and stripped != ""))   # the line after `>>>` is its output
            if is_example and not stripped.startswith(('"""', "'''")):
                paint(cursor, cursor + len(line), "examples")
            prev_doctest = ">>>" in line
            cursor += len(line)
    return lab


def token_regions(offsets, char_lab, text):
    """Region of each token = region of its first non-space character; whitespace-only tokens
    take the region of the next token that has one (as in attribute_solution_tokens.py)."""
    out = []
    for s, e in offsets:
        first = next((i for i in range(s, min(e, len(char_lab))) if not text[i].isspace()), None)
        out.append(char_lab[first] if first is not None else None)
    nxt = "other"
    for i in range(len(out) - 1, -1, -1):
        if out[i] is None:
            out[i] = nxt
        else:
            nxt = out[i]
    return out


# ---------------------------------------------------------------- attention
def normalized(v):
    v = np.asarray(v, dtype=np.float64)
    return v / (v.sum() or 1.0)


def summarize_heads(per_head):
    """per_head: (layers, heads, prompt tokens) -> attn (P,), attn_by_depth (4, P), both summing to 1."""
    attn = normalized(per_head.mean(axis=(0, 1)))
    quartiles = np.array_split(np.arange(per_head.shape[0]), N_DEPTH)
    by_depth = np.stack([normalized(per_head[q].mean(axis=(0, 1))) for q in quartiles])
    return attn, by_depth


def region_shares(attn, regions):
    return {r: round(float(sum(a for a, g in zip(attn, regions) if g == r)), 5) for r in REGIONS}


def load_model(args):
    """score_token_probs.load_model, with eager attention so attention weights are returned."""
    import torch
    from transformers import AutoModelForCausalLM

    dtype = {"float32": torch.float32, "bfloat16": torch.bfloat16, "float16": torch.float16}[args.dtype]
    try:  # transformers >= 4.56 takes `dtype`; older versions only `torch_dtype`
        model = AutoModelForCausalLM.from_pretrained(args.model, dtype=dtype, attn_implementation="eager")
    except TypeError:
        model = AutoModelForCausalLM.from_pretrained(args.model, torch_dtype=dtype, attn_implementation="eager")
    if args.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, args.adapter)
        n_lora = sum(1 for name, _ in model.named_modules() if name.endswith("lora_A"))
        if n_lora == 0:
            raise SystemExit(f"FATAL: adapter {args.adapter} injected no LoRA layers")
        print(f"adapter: {n_lora} LoRA layers injected, merging")
        model = model.merge_and_unload()
    return model.to(args.device).eval()


def split_tokens(offsets, boundary):
    """(n_prompt, first_body): tokens [0, n_prompt) end at or before `boundary` and are the prompt;
    tokens [n_prompt, T) are the solution (attention queries), including a token straddling the
    boundary; tokens [first_body, T) start at or after it and are scored for log-prob, as in
    score_token_probs.py."""
    n_prompt = sum(1 for _, e in offsets if e <= boundary)
    first_body = next(i for i, (s, _) in enumerate(offsets) if s >= boundary)
    if any(e > boundary for _, e in offsets[:n_prompt]) or not 0 < n_prompt <= first_body < len(offsets):
        raise SystemExit(f"FATAL: unexpected tokenization around the prompt/solution boundary: {offsets}")
    return n_prompt, first_body


def prompt_attention(model, ids, n_prompt, first_body, device):
    """Teacher-force the whole text once. Returns per-head attention (L, H, P) from the solution
    tokens onto the prompt tokens (mean over solution tokens) and the mean body-token log-prob."""
    import torch

    ids = torch.tensor([ids], device=device)
    with torch.no_grad():
        out = model(input_ids=ids, output_attentions=True, use_cache=False)
        if not out.attentions or out.attentions[0] is None:
            raise SystemExit("FATAL: model returned no attention weights (needs attn_implementation='eager')")
        per_head = torch.stack([a[0, :, n_prompt:, :n_prompt].float().mean(1) for a in out.attentions])
        logp = torch.log_softmax(out.logits[0, first_body - 1:-1].float(), dim=-1)
        sol_lp = logp.gather(1, ids[0, first_body:, None])[:, 0].mean().item()
    return per_head.cpu().numpy(), sol_lp


def git_commit():
    try:
        rev = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True,
                             check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--", __file__],
                               capture_output=True, text=True).stdout.strip()
        return rev + ("-dirty" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return None


def write_regions_csv(jsonl_path, csv_path):
    """One row per input row: share of attention per region + top-10 tokens (rebuilt from the jsonl)."""
    fields = ["id", "task", "benchmark", "variant", "condition"] + REGIONS + ["first_token_share",
                                                                             "solution_logprob_mean", "top10"]
    with gzip.open(jsonl_path, "rt", encoding="utf-8") as f, open(csv_path, "w", newline="", encoding="utf-8") as g:
        w = csv.DictWriter(g, fieldnames=fields)
        w.writeheader()
        for line in f:
            rec = json.loads(line)
            attn = rec["attn"]
            top = sorted(range(len(attn)), key=lambda i: -attn[i])[:TOP_K]
            w.writerow({**{k: rec[k] for k in fields[:5]}, **region_shares(attn, rec["region"]),
                        "first_token_share": attn[0], "solution_logprob_mean": rec["solution_logprob_mean"],
                        "top10": json.dumps([[rec["tokens"][i], attn[i]] for i in top], ensure_ascii=False)})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alias", required=True, help="<size>_<kind>, e.g. 3b_lora; extra epochs 3b_lora_ep050")
    ap.add_argument("--model", required=True)
    ap.add_argument("--adapter", default=None)
    ap.add_argument("--tokenizer", default="bigcode/starcoderbase-1b")
    ap.add_argument("--epoch", type=int, default=None, help="recorded in meta (0 = base model)")
    ap.add_argument("--inputs", type=Path, default=DEFAULT_INPUTS)
    ap.add_argument("--out-dir", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--raw-dir", type=Path, default=None, help="per-head tensors; default <out-dir>/raw")
    ap.add_argument("--no-raw", action="store_true", help="do not keep the per-head tensors")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--dtype", default="float32", choices=["float32", "bfloat16", "float16"])
    ap.add_argument("--ids", nargs="*", default=None)
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()

    from transformers import AutoTokenizer

    rows = [normalize_row(json.loads(line)) for line in open(args.inputs, encoding="utf-8")]
    if args.ids:
        rows = [r for r in rows if r["id"] in set(args.ids)]
    rows = rows[: args.limit]
    tok = AutoTokenizer.from_pretrained(args.tokenizer)
    model = load_model(args)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    raw_dir = None if args.no_raw else (args.raw_dir or args.out_dir / "raw") / args.alias
    if raw_dir:
        raw_dir.mkdir(parents=True, exist_ok=True)
    out = args.out_dir / f"{args.alias}.jsonl.gz"
    done = set()
    if out.exists():
        done = {json.loads(l)["id"] for l in gzip.open(out, "rt", encoding="utf-8")}
    todo = [r for r in rows if r["id"] not in done]
    print(f"{len(rows)} rows, {len(done)} done, {len(todo)} to extract", flush=True)

    started = time.time()
    with gzip.open(out, "at", encoding="utf-8") as f:
        for n, row in enumerate(todo, 1):
            prompt, text, boundary = row["prompt"], row["prompt"] + row["solution"], len(row["prompt"])
            enc = tok(text, add_special_tokens=False, return_offsets_mapping=True)
            if tok.decode(enc["input_ids"]) != text:
                raise SystemExit(f"FATAL: tokenizer round-trip failed for {row['id']}")
            n_prompt, first_body = split_tokens([tuple(o) for o in enc["offset_mapping"]], boundary)
            offsets = [tuple(o) for o in enc["offset_mapping"][:n_prompt]]
            per_head, sol_lp = prompt_attention(model, enc["input_ids"], n_prompt, first_body, args.device)
            if raw_dir:
                np.save(raw_dir / f"{row['id']}.npy", per_head.astype(np.float16))
            attn, by_depth = summarize_heads(per_head)
            rec = {"id": row["id"], "task": row["task"], "benchmark": row["benchmark"],
                   "variant": row["variant"], "condition": row["condition"], "model": args.alias,
                   "tokens": [prompt[s:e] for s, e in offsets], "offsets": [list(o) for o in offsets],
                   "region": token_regions(offsets, char_regions(prompt, row["entry_point"]), prompt),
                   "attn": [round(float(v), 5) for v in attn],
                   "attn_by_depth": [[round(float(v), 5) for v in q] for q in by_depth],
                   "n_solution_tokens": len(enc["input_ids"]) - n_prompt, "solution_logprob_mean": round(sol_lp, 4)}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            if n % 50 == 0 or n == len(todo):
                print(f"{n}/{len(todo)}  {time.time() - started:.0f}s", flush=True)

    write_regions_csv(out, args.out_dir / f"{args.alias}_regions.csv")
    import torch
    import transformers
    cfg = model.config
    meta = {"alias": args.alias, "model": args.model, "adapter": args.adapter, "tokenizer": args.tokenizer,
            "epoch": args.epoch, "layers": cfg.num_hidden_layers, "heads": cfg.num_attention_heads,
            "depth_quartiles": [q.tolist() for q in np.array_split(np.arange(cfg.num_hidden_layers), N_DEPTH)],
            "attention": "mean over solution tokens of attention onto each prompt token; attn = mean over "
                         "layers and heads, normalized over the prompt",
            "tokenization": "prompt + solution tokenized as one string (no special tokens); prompt tokens end at "
                            "or before the boundary, a token straddling it counts as solution",
            "regions": REGIONS, "dtype": args.dtype, "rows": len(rows),
            "raw_dir": str(raw_dir) if raw_dir else None,
            "inputs": str(args.inputs), "inputs_sha256": hashlib.sha256(args.inputs.read_bytes()).hexdigest(),
            "date": datetime.now(timezone.utc).isoformat(timespec="seconds"), "script_commit": git_commit(),
            "torch": torch.__version__, "transformers": transformers.__version__}
    (args.out_dir / f"{args.alias}_meta.json").write_text(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
