"""Which input tokens does each canonical-solution token come from? (one model)

For every row of a token-probability inputs file (default: data/token_probs_renamed,
i.e. original + renamed prompts, HumanEval + DyCodeEval, exactly as fed to the model),
the text prompt + canonical body is run teacher-forced and the solution is attributed back
to the input tokens:

  ig_total       Integrated Gradients of the summed log-probability of all solution
                 tokens w.r.t. the input token embeddings. One attribution per input
                 token: "which tokens make this solution likely". Completeness check:
                 sum(attributions) should equal f(input) - f(baseline); the relative
                 error is stored as `ig_delta_rel`.
  gxi_per_token  Gradient x (input - baseline) of log P(solution token t) for every
                 solution token t: a matrix (solution tokens x input positions < t).
                 Cheaper and noisier than IG; enables per-output-token views.

Baseline = the EOS token embedding at every position (position embeddings are added
inside the model, so only token identity is removed). Attribution per token = the sum over
embedding dimensions (signed). Each token gets a prompt-region label (see `regions`), so the
results aggregate into "function name vs parameters vs docstring examples vs prose ...".

    python scripts/attribution_scripts/attribute_solution_tokens.py --alias lora --model bigcode/starcoderbase-1b \
        --adapter .../epoch_200_adapter --device cuda
writes <out-dir>/<alias>.jsonl.gz (+ <alias>_gxi.npz with the per-token matrices) + meta
"""
import argparse
import ast
import gzip
import hashlib
import json
import re
import time
from pathlib import Path

import numpy as np
import torch
from transformers import AutoTokenizer

import sys
sys.path[:0] = [str(p) for p in Path(__file__).resolve().parents[1].iterdir() if p.is_dir()]  # sibling script folders
from score_token_probs import load_model

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUTS = ROOT / "data/token_probs_renamed/inputs.jsonl"
DEFAULT_OUT = ROOT / "results/attribution"
REGIONS = ["context_code", "signature_name", "signature_params", "signature_other", "docstring_name_mention",
           "docstring_examples", "docstring_prose", "solution_prefix"]
EXAMPLE_LINE = re.compile(r">>>|==>|=>|➞|->|==|^\s*(input|output)\s*:", re.I)
EXAMPLE_HEADING = re.compile(r"^\s*(for )?examples?\b", re.I)
SECTION_HEADING = re.compile(r"^\s*(constraints?|notes?)\b", re.I)


# ---------------------------------------------------------------- prompt regions (char level)
def char_regions(prompt, entry, boundary, total_len):
    """Region label for every character of prompt + solution."""
    lab = ["context_code"] * total_len
    for i in range(boundary, total_len):
        lab[i] = "solution_prefix"
    tree = ast.parse(prompt + "    pass\n")
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == entry)
    offs = [0]
    for line in prompt.splitlines(keepends=True):
        offs.append(offs[-1] + len(line))
    pos = lambda ln, col: offs[ln - 1] + col  # noqa: E731

    def paint(s, e, name):
        for i in range(max(s, 0), min(e, boundary)):
            lab[i] = name

    # signature: from `def` to the colon that ends the header
    def_start = pos(fn.lineno, fn.col_offset)
    first = fn.body[0]
    header_end = prompt.rfind(":", def_start, pos(first.lineno, first.col_offset)) + 1
    paint(def_start, header_end, "signature_other")
    m = re.compile(rf"def\s+({re.escape(entry)})\b").search(prompt, def_start)
    paint(m.start(1), m.end(1), "signature_name")
    for a in fn.args.args:
        s = pos(a.lineno, a.col_offset)
        paint(s, s + len(a.arg), "signature_params")
    # docstring = first string statement of the body (HumanEval_115 has `import math` first)
    doc = next((n for n in fn.body if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)
                and isinstance(n.value.value, str)), None)
    if doc is not None:
        ds, de = pos(doc.lineno, doc.col_offset), pos(doc.end_lineno, doc.end_col_offset)
        paint(ds, de, "docstring_prose")
        text = prompt[ds:de]
        lines, cursor, prev_doctest, in_block, in_section = text.splitlines(keepends=True), ds, False, False, False
        for line in lines:
            stripped = line.strip()
            if EXAMPLE_HEADING.match(line):
                in_block, in_section = True, False   # "Example(s):" / "For example:" opens an example block ...
            elif SECTION_HEADING.match(line):
                in_block, in_section = False, True   # ... closed by "Constraints:" / "Note:" (prose, even with `->`)
            elif not stripped:
                in_section = False                   # a Note/Constraints paragraph ends at a blank line
            is_example = not in_section and (in_block or bool(EXAMPLE_LINE.search(line))
                          or re.search(rf"\b{re.escape(entry)}\(", line) is not None
                          or (prev_doctest and stripped != ""))   # the line after `>>>` is its output
            if is_example and not stripped.startswith(('"""', "'''")):
                paint(cursor, cursor + len(line), "docstring_examples")
            prev_doctest = ">>>" in line
            cursor += len(line)
        name_re = rf"\b{re.escape(entry)}\b(?=\()" if len(entry) == 1 else rf"\b{re.escape(entry)}\b"
        for mm in re.finditer(name_re, text):
            paint(ds + mm.start(), ds + mm.end(), "docstring_name_mention")
    return lab


def token_regions(offsets, char_lab, text):
    """Region of each token = region of its first non-space character; whitespace-only tokens
    take the region of the next token that has one (so indentation never counts as code)."""
    out = []
    for s, e in offsets:
        e = min(e, len(char_lab))
        first = next((i for i in range(s, e) if not text[i].isspace()), None)
        out.append(char_lab[first] if first is not None else None)
    nxt = "solution_prefix"
    for i in range(len(out) - 1, -1, -1):
        if out[i] is None:
            out[i] = nxt
        else:
            nxt = out[i]
    return out


# ---------------------------------------------------------------- attribution
def solution_logprob(model, embeds, ids, sol_positions):
    """Sum over solution positions t of log P(ids[t] | < t); embeds: (B, T, D)."""
    logits = model(inputs_embeds=embeds).logits.float()
    logp = torch.log_softmax(logits[:, :-1], dim=-1)
    target = ids[1:]
    lp = logp.gather(2, target[None, :, None].expand(embeds.shape[0], -1, 1))[..., 0]   # (B, T-1)
    return lp[:, sol_positions - 1].sum(1)


def integrated_gradients(model, x, base, ids, sol_positions, steps, batch):
    alphas = (torch.arange(steps, device=x.device, dtype=x.dtype) + 0.5) / steps    # midpoint rule
    total = torch.zeros_like(x)
    for i in range(0, steps, batch):
        a = alphas[i:i + batch][:, None, None]
        path = (base + a * (x - base)).detach().requires_grad_(True)
        f = solution_logprob(model, path, ids, sol_positions)
        (g,) = torch.autograd.grad(f.sum(), path)
        total += g.sum(0)
    attr = ((x - base) * total / steps).sum(-1)                                     # (T,)
    with torch.no_grad():
        fx = solution_logprob(model, x[None], ids, sol_positions).item()
        fb = solution_logprob(model, base[None], ids, sol_positions).item()
    delta_rel = abs(attr.sum().item() - (fx - fb)) / max(abs(fx - fb), 1e-9)
    return attr, fx, fb, delta_rel


def grad_x_input_per_token(model, x, base, ids, sol_positions):
    """Matrix (len(sol_positions), T): row k = attribution of log P(token at sol_positions[k])."""
    xx = x[None].detach().requires_grad_(True)
    logits = model(inputs_embeds=xx).logits.float()
    logp = torch.log_softmax(logits[0, :-1], dim=-1)
    rows = []
    for k, t in enumerate(sol_positions.tolist()):
        (g,) = torch.autograd.grad(logp[t - 1, ids[t]], xx, retain_graph=k < len(sol_positions) - 1)
        row = ((x - base) * g[0]).sum(-1)
        row[t:] = 0.0                                                               # causal: only positions < t
        rows.append(row.detach().cpu().numpy().astype(np.float32))
    return np.stack(rows)


def region_shares(attr, regions, upto=None):
    """Share of total |attribution| per region (input positions < upto)."""
    a = np.abs(np.asarray(attr[:upto] if upto else attr, dtype=np.float64))
    regs = regions[:len(a)]
    tot = a.sum() or 1.0
    return {r: round(float(a[[g == r for g in regs]].sum() / tot), 5) for r in REGIONS}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alias", required=True, help="base | lora | full")
    ap.add_argument("--model", required=True)
    ap.add_argument("--adapter", default=None)
    ap.add_argument("--tokenizer", default="bigcode/starcoderbase-1b")
    ap.add_argument("--inputs", type=Path, default=DEFAULT_INPUTS)
    ap.add_argument("--out-dir", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--methods", default="ig_total,gxi_per_token")
    ap.add_argument("--ig-steps", type=int, default=64, help="64 gives <~2%% completeness error here")
    ap.add_argument("--ig-batch", type=int, default=8, help="interpolation steps per forward/backward pass")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--dtype", default="float32", choices=["float32", "bfloat16"])
    ap.add_argument("--ids", nargs="*", default=None)
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()
    methods = set(args.methods.split(","))

    rows = [json.loads(line) for line in open(args.inputs)]
    if args.ids:
        rows = [r for r in rows if r["id"] in set(args.ids)]
    rows = rows[: args.limit]
    tok = AutoTokenizer.from_pretrained(args.tokenizer)
    model = load_model(args)
    for p in model.parameters():
        p.requires_grad_(False)
    emb = model.get_input_embeddings()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    out = args.out_dir / f"{args.alias}.jsonl.gz"
    done = set()
    if out.exists():
        done = {json.loads(l)["id"] for l in gzip.open(out, "rt")}
    gxi_path = args.out_dir / f"{args.alias}_gxi.npz"
    gxi = dict(np.load(gxi_path)) if gxi_path.exists() else {}
    todo = [r for r in rows if r["id"] not in done]
    print(f"{len(rows)} rows, {len(done)} done, {len(todo)} to attribute; methods {sorted(methods)}", flush=True)

    started = time.time()
    with gzip.open(out, "at") as f:
        for n, row in enumerate(todo, 1):
            enc = tok(row["text"], add_special_tokens=False, return_offsets_mapping=True)
            ids = torch.tensor(enc["input_ids"], device=args.device)
            offsets = [tuple(o) for o in enc["offset_mapping"]]
            entry = row["entry_point"]
            regions = token_regions(offsets, char_regions(row["prompt"], entry, row["boundary"], len(row["text"])),
                                    row["text"])
            sol = torch.tensor([i for i, (s, _) in enumerate(offsets) if s >= row["boundary"] and i > 0],
                               device=args.device)
            x = emb(ids).detach().to(torch.float32 if args.dtype == "float32" else torch.bfloat16)
            base = emb(torch.full_like(ids, tok.eos_token_id)).detach().to(x.dtype)
            rec = {"id": row["id"], "alias": args.alias, "tokens": [row["text"][s:e] for s, e in offsets],
                   "regions": regions, "solution_positions": sol.tolist()}
            if "ig_total" in methods:
                attr, fx, fb, delta = integrated_gradients(model, x, base, ids, sol, args.ig_steps, args.ig_batch)
                attr = attr.detach().cpu().numpy()
                first = int(sol[0])
                rec.update({"ig_attr": [round(float(v), 5) for v in attr], "ig_f_input": round(fx, 4),
                            "ig_f_baseline": round(fb, 4), "ig_delta_rel": round(delta, 4),
                            "ig_region_shares_prompt": region_shares(attr, regions, upto=first),
                            "ig_region_shares_all": region_shares(attr, regions)})
            if "gxi_per_token" in methods:
                mat = grad_x_input_per_token(model, x, base, ids, sol)
                gxi[row["id"]] = mat.astype(np.float16)
                prompt_end = int(sol[0])
                # per solution token: share of |attribution| on the prompt vs the solution so far
                pa = np.abs(mat[:, :prompt_end]).sum(1)
                rec["gxi_prompt_share_per_token"] = [round(float(v), 4) for v in pa / (np.abs(mat).sum(1) + 1e-12)]
                rec["gxi_region_shares_prompt"] = region_shares(np.abs(mat[:, :prompt_end]).sum(0), regions)
            f.write(json.dumps(rec) + "\n")
            f.flush()
            if n % 25 == 0 or n == len(todo):
                if gxi:
                    np.savez_compressed(gxi_path, **gxi)
                print(f"{n}/{len(todo)}  {time.time() - started:.0f}s", flush=True)

    import transformers
    meta = {"alias": args.alias, "model": args.model, "adapter": args.adapter, "methods": sorted(methods),
            "ig_steps": args.ig_steps, "baseline": "EOS token embedding", "dtype": args.dtype,
            "inputs_sha256": hashlib.sha256(args.inputs.read_bytes()).hexdigest(),
            "torch": torch.__version__, "transformers": transformers.__version__}
    (args.out_dir / f"{args.alias}_meta.json").write_text(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
