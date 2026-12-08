"""Attention extraction: which prompt tokens does the model attend to while producing the memorized solution?

For every row of data/token_probs_renamed/inputs.jsonl the text (prompt + canonical body) is teacher-forced
once with output_attentions=True (eager attention; LoRA adapter merged first). For every PROMPT token we
average the attention it receives from all SOLUTION tokens over heads (and over layers), then normalise to
sum to 1 over the prompt. `attn_by_depth` is the same for 4 layer quartiles (early -> late).

Writes (README section 4), one set per model alias:
  <out-dir>/<alias>.jsonl.gz     id, task, benchmark, variant, condition, model, tokens, offsets, region,
                                 attn, attn_by_depth
  <out-dir>/<alias>_regions.csv  id, task, benchmark, variant, condition, <share per region>, top10_tokens
  <out-dir>/<alias>_meta.json    model path, epoch, layers/heads, date, git commit of this script

    python scripts/attribution_scripts/extract_attention_7b.py --alias 7b_lora --model bigcode/starcoderbase-7b \
        --adapter runs/starcoderbase_7b_dycodeeval_exact_overfit/100pct/milestones/epoch_200_adapter --epoch 200

Resumable: rows already in <alias>.jsonl.gz are skipped.
"""
import argparse
import ast
import csv
import datetime
import gzip
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUTS = ROOT / "data/token_probs_renamed/inputs.jsonl"
DEFAULT_OUT = ROOT / "results/attention"
REGIONS = ["name", "params", "types", "docstring", "examples", "imports", "other"]
EXAMPLE_LINE = re.compile(r">>>|==>|=>|➞|->|==|^\s*(input|output)\s*:", re.I)
EXAMPLE_HEADING = re.compile(r"^\s*(for )?examples?\b", re.I)
SECTION_HEADING = re.compile(r"^\s*(constraints?|notes?)\b", re.I)
N_DEPTH = 4


# ------------------------------------------------------------------ prompt regions (char level)
def char_regions(prompt, entry):
    """Region label for every character of the prompt (same rules as attribute_solution_tokens.py,
    mapped onto the section-4 names: name / params / types / docstring / examples / imports / other)."""
    n = len(prompt)
    lab = ["other"] * n
    offs = [0]
    for line in prompt.splitlines(keepends=True):
        offs.append(offs[-1] + len(line))
    pos = lambda ln, col: offs[ln - 1] + col  # noqa: E731

    # imports: whole `import ...` / `from ... import ...` statements before the function
    tree = ast.parse(prompt + "    pass\n")
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for i in range(pos(node.lineno, node.col_offset), pos(node.end_lineno, node.end_col_offset)):
                if i < n:
                    lab[i] = "imports"

    def paint(s, e, name):
        for i in range(max(s, 0), min(e, n)):
            lab[i] = name

    fn = next(x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == entry)
    def_start = pos(fn.lineno, fn.col_offset)
    m = re.compile(rf"def\s+({re.escape(entry)})\b").search(prompt, def_start)
    paint(m.start(1), m.end(1), "name")
    for a in fn.args.args:
        s = pos(a.lineno, a.col_offset)
        paint(s, s + len(a.arg), "params")
        if a.annotation is not None:
            paint(pos(a.annotation.lineno, a.annotation.col_offset),
                  pos(a.annotation.end_lineno, a.annotation.end_col_offset), "types")
    if fn.returns is not None:
        paint(pos(fn.returns.lineno, fn.returns.col_offset), pos(fn.returns.end_lineno, fn.returns.end_col_offset),
              "types")

    doc = next((x for x in fn.body if isinstance(x, ast.Expr) and isinstance(x.value, ast.Constant)
                and isinstance(x.value.value, str)), None)
    if doc is not None:
        ds, de = pos(doc.lineno, doc.col_offset), pos(doc.end_lineno, doc.end_col_offset)
        paint(ds, de, "docstring")
        cursor, prev_doctest, in_block, in_section = ds, False, False, False
        for line in prompt[ds:de].splitlines(keepends=True):
            stripped = line.strip()
            if EXAMPLE_HEADING.match(line):
                in_block, in_section = True, False
            elif SECTION_HEADING.match(line):
                in_block, in_section = False, True
            elif not stripped:
                in_section = False
            is_example = not in_section and (in_block or bool(EXAMPLE_LINE.search(line))
                          or re.search(rf"\b{re.escape(entry)}\(", line) is not None
                          or (prev_doctest and stripped != ""))
            if is_example and not stripped.startswith(('"""', "'''")):
                paint(cursor, cursor + len(line), "examples")
            prev_doctest = ">>>" in line
            cursor += len(line)
    return lab


def token_regions(offsets, char_lab, prompt):
    """Region of a token = region of its first non-space character; whitespace-only tokens take the region of
    the next token that has one (so indentation never counts as code)."""
    out = []
    for s, e in offsets:
        e = min(e, len(char_lab))
        first = next((i for i in range(s, e) if not prompt[i].isspace()), None)
        out.append(char_lab[first] if first is not None else None)
    nxt = "other"
    for i in range(len(out) - 1, -1, -1):
        if out[i] is None:
            out[i] = nxt
        else:
            nxt = out[i]
    return out


# ------------------------------------------------------------------ model + attention
def load_model(args):
    dtype = {"float32": torch.float32, "bfloat16": torch.bfloat16, "float16": torch.float16}[args.dtype]
    kw = dict(attn_implementation="eager")  # sdpa/flash cannot return attention weights
    try:  # transformers >= 4.56 takes `dtype`; older versions only `torch_dtype`
        model = AutoModelForCausalLM.from_pretrained(args.model, dtype=dtype, **kw)
    except TypeError:
        model = AutoModelForCausalLM.from_pretrained(args.model, torch_dtype=dtype, **kw)
    if args.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, args.adapter)
        n_lora = sum(1 for name, _ in model.named_modules() if name.endswith("lora_A"))
        if n_lora == 0:
            raise SystemExit(f"FATAL: adapter {args.adapter} injected no LoRA layers")
        print(f"adapter: {n_lora} LoRA layers injected, merging", flush=True)
        model = model.merge_and_unload()
    return model.to(args.device).eval()


@torch.no_grad()
def prompt_attention(model, ids, first_sol, device):
    """-> (n_depth, n_prompt) attention received by each prompt token from solution tokens, averaged over heads
    and over the layers of each depth bucket (raw, unnormalised; each query row sums to <= 1 over all keys)."""
    out = model(ids.unsqueeze(0).to(device), output_attentions=True)
    layers = out.attentions
    if layers is None or layers[0] is None:
        raise SystemExit("FATAL: model returned no attentions; load with attn_implementation='eager'")
    per_layer = []
    for a in layers:                       # (1, heads, L, L): rows = queries, cols = keys
        recv = a[0, :, first_sol:, :first_sol].float().mean(dim=(0, 1))  # mean over heads and solution queries
        per_layer.append(recv)
    per_layer = torch.stack(per_layer)     # (n_layers, n_prompt)
    buckets = torch.tensor_split(torch.arange(per_layer.shape[0]), N_DEPTH)
    depth = torch.stack([per_layer[b].mean(0) for b in buckets])
    return per_layer.mean(0).cpu().numpy(), depth.cpu().numpy()


def normalise(v):
    s = float(v.sum())
    return v / s if s > 0 else v


def git_commit():
    try:
        return subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True,
                                       stderr=subprocess.DEVNULL).strip()
    except Exception:
        return "unknown"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alias", required=True, help="<size>_<kind>, e.g. 7b_base | 7b_lora | 7b_full | 7b_lora_ep050")
    ap.add_argument("--model", required=True)
    ap.add_argument("--adapter", default=None)
    ap.add_argument("--tokenizer", default=None, help="default: --model")
    ap.add_argument("--epoch", type=int, default=None, help="recorded in meta only (0 = base)")
    ap.add_argument("--inputs", type=Path, default=DEFAULT_INPUTS)
    ap.add_argument("--out-dir", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--dtype", default="bfloat16", choices=["float32", "bfloat16", "float16"])
    ap.add_argument("--ids", nargs="*", default=None)
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()

    rows = [json.loads(line) for line in open(args.inputs)]
    if args.ids:
        rows = [r for r in rows if r["id"] in set(args.ids)]
    rows = rows[: args.limit]
    tok = AutoTokenizer.from_pretrained(args.tokenizer or args.model)
    model = load_model(args)
    cfg = model.config
    n_layers = getattr(cfg, "num_hidden_layers", getattr(cfg, "n_layer", None))
    n_heads = getattr(cfg, "num_attention_heads", getattr(cfg, "n_head", None))

    args.out_dir.mkdir(parents=True, exist_ok=True)
    out = args.out_dir / f"{args.alias}.jsonl.gz"
    csv_path = args.out_dir / f"{args.alias}_regions.csv"
    done = set()
    if out.exists():
        done = {json.loads(l)["id"] for l in gzip.open(out, "rt")}
    todo = [r for r in rows if r["id"] not in done]
    print(f"{len(rows)} rows, {len(done)} done, {len(todo)} to do", flush=True)

    new_csv = not csv_path.exists() or not done
    fields = ["id", "task", "benchmark", "variant", "condition"] + [f"share_{r}" for r in REGIONS] + ["top10_tokens"]
    with gzip.open(out, "at") as f, open(csv_path, "a" if done else "w", newline="") as fc:
        w = csv.DictWriter(fc, fieldnames=fields)
        if new_csv:
            w.writeheader()
        for n, row in enumerate(todo, 1):
            enc = tok(row["text"], add_special_tokens=False, return_offsets_mapping=True)
            ids = torch.tensor(enc["input_ids"])
            offsets = [tuple(o) for o in enc["offset_mapping"]]
            # prompt tokens = everything before the first token that starts inside the solution
            first_sol = next(i for i, (s, _) in enumerate(offsets) if s >= row["boundary"] and i > 0)
            p_off = offsets[:first_sol]
            tokens = [row["prompt"][s:min(e, row["boundary"])] for s, e in p_off]
            regions = token_regions(p_off, char_regions(row["prompt"], row["entry_point"]), row["prompt"])
            attn, depth = prompt_attention(model, ids, first_sol, args.device)
            attn_n = normalise(attn)
            depth_n = [normalise(d) for d in depth]
            benchmark = "HumanEval" if row["variant"] == "orig" else "DyCodeEval"
            meta_cols = {"id": row["id"], "task": row["task"], "benchmark": benchmark,
                         "variant": row["variant"], "condition": row["condition"]}
            rec = dict(meta_cols, model=args.alias, tokens=tokens, offsets=[list(o) for o in p_off],
                       region=regions, attn=[round(float(v), 5) for v in attn_n],
                       attn_by_depth=[[round(float(v), 5) for v in d] for d in depth_n])
            f.write(json.dumps(rec) + "\n")
            shares = {f"share_{r}": round(float(sum(a for a, g in zip(attn_n, regions) if g == r)), 5)
                      for r in REGIONS}
            top = np.argsort(-attn_n)[:10]
            w.writerow(dict(meta_cols, **shares,
                            top10_tokens=json.dumps([[tokens[i], round(float(attn_n[i]), 5)] for i in top],
                                                    ensure_ascii=False)))
            if n % 25 == 0 or n == len(todo):
                f.flush(); fc.flush()
                print(f"{n}/{len(todo)}", flush=True)

    meta = {"alias": args.alias, "model": args.model, "adapter": args.adapter, "epoch": args.epoch,
            "layers": n_layers, "heads": n_heads, "depth_buckets": N_DEPTH, "dtype": args.dtype,
            "n_rows": len(rows), "date": datetime.datetime.now().isoformat(timespec="seconds"),
            "script_git_commit": git_commit(), "script": "scripts/attribution_scripts/extract_attention_7b.py",
            "regions": REGIONS}
    (args.out_dir / f"{args.alias}_meta.json").write_text(json.dumps(meta, indent=2))
    size_mb = out.stat().st_size / 1e6
    print(f"wrote {out} ({size_mb:.1f} MB)", flush=True)
    if size_mb > 50:
        print("WARNING: file > 50 MB; do not push as is (README limit)", file=sys.stderr)


if __name__ == "__main__":
    main()
