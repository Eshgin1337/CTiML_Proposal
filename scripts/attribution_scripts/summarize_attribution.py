"""Summarize input-token attribution: which prompt parts the canonical solution comes from.

Reads results/attribution/<exp>/<model>.jsonl.gz (attribute_solution_tokens.py) and the
inputs file. Uses the Integrated-Gradients attribution of the whole solution (`ig`), or the
summed gradient x input matrix (`--method gxi`). Over prompt tokens only:
  share      region's fraction of the prompt's total |attribution|           (sums to 1)
  density    share / region's fraction of prompt tokens   (>1 = more than its size; this is
             what makes a 3-token function name comparable to a 100-token docstring)
Aggregates are task-level: per (model, condition, benchmark) the mean over prompts, with
DyCodeEval's 5 perturbations averaged within each task first. Outputs, in the same folder:
  region_shares[_gxi].csv     model x condition x benchmark x region
  region_shares_by_copy[_gxi].csv   split by whether the model's greedy output was an exact
                              copy of the canonical body (data/renamed_codegen/scored.jsonl)
  keywords[_gxi].csv          docstring-prose words ranked by mean share of the prose attribution

    python scripts/attribution_scripts/summarize_attribution.py [--exp token_probs_renamed] [--method ig|gxi]
"""
import argparse
import collections
import csv
import gzip
import json
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
REGIONS = ["signature_name", "docstring_name_mention", "signature_params", "signature_other",
           "docstring_examples", "docstring_prose", "context_code"]
LABEL = {"signature_name": "function name (def)", "docstring_name_mention": "function name (in docstring)",
         "signature_params": "parameter names", "signature_other": "rest of signature",
         "docstring_examples": "docstring examples", "docstring_prose": "docstring prose",
         "context_code": "imports / helpers"}
STOP = set("""a an the of to in on for and or is are be by with as that this it its at from if then than any each
all into their there these those which who what when where how not no but so such can will should must may
given return returns function list number numbers string value values input output true false you your we
our they them has have was were been one two""".split())


def task_mean(values_by_prompt, meta):
    """Average DyCodeEval perturbations within a task, then over tasks."""
    by_task = collections.defaultdict(list)
    for pid, v in values_by_prompt.items():
        by_task[meta[pid]["task"]].append(v)
    return float(np.mean([np.mean(v) for v in by_task.values()])) if by_task else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", default="token_probs_renamed")
    ap.add_argument("--method", default="ig", choices=["ig", "gxi"])
    ap.add_argument("--max-delta", type=float, default=0.05, help="drop IG rows with a larger completeness error")
    ap.add_argument("--min-rows", type=int, default=5, help="keywords: minimum prompts containing the word")
    args = ap.parse_args()
    folder = ROOT / "results/attribution" / args.exp
    meta = {r["id"]: r for r in map(json.loads, open(ROOT / "data" / args.exp / "inputs.jsonl"))}
    copied = {(r["model"], r["id"]): r["verbatim"]
              for r in map(json.loads, open(ROOT / "data/renamed_codegen/scored.jsonl"))}
    gxi = {}
    suffix = "" if args.method == "ig" else "_gxi"

    rows_out, copy_out, kw_out = [], [], []
    for path in sorted(folder.glob("*.jsonl.gz")):
        model = path.name.split(".")[0]
        if args.method == "gxi":
            gxi = dict(np.load(folder / f"{model}_gxi.npz"))
        shares = collections.defaultdict(dict)   # (condition, bench, region) -> {prompt: share}
        density = collections.defaultdict(dict)
        by_copy = collections.defaultdict(dict)
        words = collections.defaultdict(lambda: collections.defaultdict(list))   # condition -> word -> [share]
        dropped = 0
        for line in gzip.open(path, "rt"):
            r = json.loads(line)
            m = meta[r["id"]]
            first = r["solution_positions"][0]
            if args.method == "ig":
                if r["ig_delta_rel"] > args.max_delta:
                    dropped += 1
                    continue
                attr = np.abs(np.array(r["ig_attr"][:first]))
            else:
                attr = np.abs(gxi[r["id"]][:, :first].astype(np.float64)).sum(0)
            regs = r["regions"][:first]
            tot = attr.sum() or 1.0
            bench = "HumanEval" if m["variant"] == "orig" else "DyCodeEval"
            cond = m["condition"]
            for g in REGIONS:
                mask = np.array([x == g for x in regs])
                if not mask.any():
                    continue
                sh = attr[mask].sum() / tot
                shares[(cond, bench, g)][r["id"]] = sh
                density[(cond, bench, g)][r["id"]] = sh / (mask.sum() / len(regs))
                by_copy[(cond, bench, g, bool(copied.get((model, r["id"]))))][r["id"]] = sh
            # docstring prose words: tokens without leading whitespace continue the previous word
            prose = [(t, a) for t, a, g in zip(r["tokens"][:first], attr, regs) if g == "docstring_prose"]
            ptot = sum(a for _, a in prose) or 1.0
            row_words, cur, cur_a = collections.defaultdict(float), "", 0.0
            for t, a in prose + [(" ", 0.0)]:
                if t[:1].isspace() or not re.match(r"\w", t):
                    if cur:
                        row_words[cur.lower()] += cur_a / ptot
                    cur, cur_a = (re.sub(r"\W", "", t), a) if re.search(r"\w", t) else ("", 0.0)
                else:
                    cur, cur_a = cur + re.sub(r"\W", "", t), cur_a + a
            for w, v in row_words.items():
                if len(w) > 2 and w not in STOP and not w.isdigit():
                    words[cond][w].append(v)
        if dropped:
            print(f"{model}: dropped {dropped} rows with IG completeness error > {args.max_delta}")
        for (cond, bench, g), vals in shares.items():
            rows_out.append({"model": model, "condition": cond, "benchmark": bench, "region": LABEL[g],
                             "share": round(task_mean(vals, meta), 4),
                             "density": round(task_mean(density[(cond, bench, g)], meta), 3),
                             "prompts_with_region": len(vals)})
        for (cond, bench, g, cp), vals in by_copy.items():
            copy_out.append({"model": model, "condition": cond, "benchmark": bench, "region": LABEL[g],
                             "exact_copy": cp, "share": round(task_mean(vals, meta), 4), "prompts": len(vals)})
        for cond, ws in words.items():
            ranked = sorted(((w, float(np.mean(v)), len(v)) for w, v in ws.items() if len(v) >= args.min_rows),
                            key=lambda x: -x[1])
            for rank, (w, v, n) in enumerate(ranked[:40], 1):
                kw_out.append({"model": model, "condition": cond, "rank": rank, "word": w,
                               "mean_share_of_prose": round(v, 4), "prompts": n})

    for name, data in ((f"region_shares{suffix}.csv", rows_out), (f"region_shares_by_copy{suffix}.csv", copy_out),
                       (f"keywords{suffix}.csv", kw_out)):
        with open(folder / name, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0]))
            w.writeheader()
            w.writerows(data)
    print(f"\nshare of prompt attribution ({args.method}), task-level means   [density = share / share of tokens]")
    for bench in ("HumanEval", "DyCodeEval"):
        for cond in ("original", "renamed"):
            print(f"\n  {bench} · {cond}")
            for model in ("base", "lora", "full"):
                sel = {r["region"]: r for r in rows_out if r["model"] == model and r["condition"] == cond
                       and r["benchmark"] == bench}
                if sel:
                    print(f"    {model:5s} " + "  ".join(f"{LABEL[g][:18]:>18s} {sel[LABEL[g]]['share']:.2f}"
                                                         f"({sel[LABEL[g]]['density']:.1f}x)"
                                                         for g in REGIONS if LABEL[g] in sel))
    print(f"\nwrote region_shares{suffix}.csv, region_shares_by_copy{suffix}.csv, keywords{suffix}.csv in "
          f"{folder.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
