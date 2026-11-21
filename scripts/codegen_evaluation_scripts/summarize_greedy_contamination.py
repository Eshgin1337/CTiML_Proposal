#!/usr/bin/env python3
"""Matched HumanEval vs DyCodeEval table for greedy-decoded contamination runs.

HumanEval is restricted to the 127 DyCodeEval-eligible problems (handoff
section 7); DyCodeEval's 635 rows are already exactly those 127 problems x 5
perturbations, so its pass@1 is a mean of task-level means by construction.

Requires score_humaneval_subset.py to have been run first with
--subdir bigcode_humaneval_greedy, which writes the per-problem cache.

  python3 scripts/codegen_evaluation_scripts/summarize_greedy_contamination.py \
      --root data/eval_results/starcoderbase_1b_full_finetune --label "1B full FT"
"""

import argparse
import json
from pathlib import Path

FRACTIONS = ["025pct", "050pct", "075pct", "100pct"]
EPOCHS = ["000", "005", "010", "015", "020", "030", "050", "100", "150", "200"]


def eligible_ids(manifest_path):
    man = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    return sorted(int(p["original_problem_id"].split("_")[1])
                  for p in man["eligible_problems"])


def dycodeeval_pass1(path):
    """Pull pass@1 out of a BigCode metrics.json without assuming the task key."""
    if not path.is_file():
        return None
    blob = json.loads(path.read_text(encoding="utf-8"))
    for value in blob.values():
        if isinstance(value, dict) and "pass@1" in value:
            return float(value["pass@1"])
    return float(blob["pass@1"]) if "pass@1" in blob else None


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--label", default="run")
    ap.add_argument("--he-subdir", default="bigcode_humaneval_greedy")
    ap.add_argument("--dy-subdir", default="bigcode_dycodeeval_greedy")
    ap.add_argument("--manifest", type=Path,
                    default=Path("data/manifests/"
                                 "dynamic_humaneval_Claude3.5_Sonnet_first5.json"))
    ap.add_argument("--cache", type=Path, default=None)
    ap.add_argument("--csv", type=Path, default=None)
    args = ap.parse_args()

    subset = eligible_ids(args.manifest)
    suffix = "" if args.he_subdir == "bigcode_humaneval" else f"_{args.he_subdir}"
    cache_path = args.cache or (args.root / f"humaneval_per_problem_cache{suffix}.json")
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.is_file() else {}
    if not cache:
        print(f"WARNING: no HumanEval cache at {cache_path}; "
              f"run score_humaneval_subset.py --subdir {args.he_subdir} first\n")

    rows = []
    print(f"\n{args.label}  (greedy, HumanEval restricted to {len(subset)} "
          f"DyCodeEval-eligible problems)\n")
    print(f"{'frac':>7} {'epoch':>6} {'HumanEval':>10} {'DyCodeEval':>11} {'gap (pp)':>9}")
    print("-" * 48)
    for frac in FRACTIONS:
        for ep in EPOCHS:
            he = None
            key = f"{frac}/epoch_{ep}"
            if key in cache:
                per = cache[key]
                vals = [per[f"HumanEval/{i}"] for i in subset if f"HumanEval/{i}" in per]
                if vals:
                    he = sum(sum(v) / len(v) for v in vals) / len(vals)
            dy = dycodeeval_pass1(
                args.root / frac / "evaluations" / f"epoch_{ep}" / args.dy_subdir / "metrics.json")
            if he is None and dy is None:
                continue
            gap = (he - dy) * 100 if (he is not None and dy is not None) else None
            rows.append((frac, ep, he, dy, gap))
            print(f"{frac:>7} {ep:>6} "
                  f"{('%.4f' % he) if he is not None else '    --':>10} "
                  f"{('%.4f' % dy) if dy is not None else '     --':>11} "
                  f"{('%+.1f' % gap) if gap is not None else '   --':>9}")
        print()

    if args.csv:
        with args.csv.open("w", encoding="utf-8") as out:
            out.write("fraction,epoch,humaneval_subset127_pass1,dycodeeval_pass1,gap_pp\n")
            for frac, ep, he, dy, gap in rows:
                out.write(f"{frac},{int(ep)},"
                          f"{'' if he is None else f'{he:.6f}'},"
                          f"{'' if dy is None else f'{dy:.6f}'},"
                          f"{'' if gap is None else f'{gap:.4f}'}\n")
        print(f"csv written to {args.csv}")


if __name__ == "__main__":
    main()
