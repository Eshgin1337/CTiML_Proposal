"""Solution divergence, original vs renamed: edit distance or CodeBERTScore.

Uses the project's definitions (build_contaminated_solution_similarity.py): only the target
function BODY is compared (signature and docstring stripped), similarity is
`fuzz.ratio / 100` (edit) or CodeBERTScore F1 (codebert), divergence = 1 - similarity,
and every aggregate is a task-level mean. Per model x condition x task:
  S  -> GT   HumanEval generation      vs canonical body
  S' -> GT   DyCodeEval generations    vs canonical body (mean over the 5 perturbations)
  S' -> S    DyCodeEval generations    vs HumanEval generation(s) of the same task
GT is the canonical body of the same condition (the renamed canonical for `renamed`), so a
renamed verbatim copy scores 1.0. With several samples per prompt (pass@k runs), S->GT and
S'->GT average over samples, and S'->S averages over all (S', S) sample pairs. An empty
body scores 0.

Input: <data-dir>/scored<tag>.jsonl from score_renamed_codegen.py (it holds each sample's
extracted `generated_body`) and <data-dir>/inputs.jsonl.

    python scripts/codegen_evaluation_scripts/score_renamed_divergence.py --metric edit
    python scripts/codegen_evaluation_scripts/score_renamed_divergence.py --metric codebert --device mps
    python scripts/codegen_evaluation_scripts/score_renamed_divergence.py --metric edit --tag _t0.2_n5
writes <data-dir>/divergence<tag>_<metric>_{pairs,task_scores,summary}.csv
"""
import argparse
import collections
import csv
import json
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(p) for p in Path(__file__).resolve().parents[1].iterdir() if p.is_dir()]  # sibling script folders
from build_contaminated_solution_similarity import extract_solution_body, score_codebert, score_edit  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data/renamed_codegen"
MODELS = ["base", "lora", "full"]
PERTS = [f"p{k}" for k in range(1, 6)]
COMPARISONS = ["S->GT", "S'->GT", "S'->S"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--metric", required=True, choices=["edit", "codebert"])
    ap.add_argument("--data-dir", type=Path, default=DATA_DIR)
    ap.add_argument("--tag", default="", help='"" for greedy, e.g. "_t0.2_n5" for sampled')
    ap.add_argument("--device", default="cpu", help="codebert only: cpu | mps | cuda")
    ap.add_argument("--batch-size", type=int, default=64, help="codebert only")
    ap.add_argument("--bootstrap", type=int, default=10000)
    args = ap.parse_args()

    inputs = {r["id"]: r for r in map(json.loads, open(args.data_dir / "inputs.jsonl"))}
    gt = {}
    for r in inputs.values():
        gt[(r["task"], r["variant"], r["condition"])] = extract_solution_body(
            r["gen_prompt"] + "\n" + r["canonical_body"].lstrip("\n"), r["entry_point"])[0]
    bodies = collections.defaultdict(dict)   # (model, task, variant, condition) -> {sample: body}
    for line in open(args.data_dir / f"scored{args.tag}.jsonl"):
        s = json.loads(line)
        bodies[(s["model"], s["task"], s["variant"], s["condition"])][s.get("sample", 0)] = s["generated_body"] or ""
    tasks = sorted({k[1] for k in bodies}, key=lambda t: int(t.split("_")[1]))
    models = [m for m in MODELS if any(k[0] == m for k in bodies)]

    # every (candidate, reference) pair, tagged with where it belongs
    pairs = []   # (model, condition, task, comparison, variant, sample_a, sample_b, cand, ref)
    for m in models:
        for c in ("original", "renamed"):
            for t in tasks:
                s_orig = bodies[(m, t, "orig", c)]
                for sa, body in s_orig.items():
                    pairs.append((m, c, t, "S->GT", "orig", sa, None, body, gt[(t, "orig", c)]))
                for v in PERTS:
                    for sa, body in bodies[(m, t, v, c)].items():
                        pairs.append((m, c, t, "S'->GT", v, sa, None, body, gt[(t, v, c)]))
                        for sb, ref in s_orig.items():
                            pairs.append((m, c, t, "S'->S", v, sa, sb, body, ref))

    unique = sorted({(p[7], p[8]) for p in pairs if p[7] and p[8]})
    print(f"{len(pairs)} pairs, {len(unique)} unique non-empty (candidate, reference) pairs to score with {args.metric}")
    scores = score_edit(unique) if args.metric == "edit" else score_codebert(unique, args.device, args.batch_size)
    sim = dict(zip(unique, scores))
    similarity = [sim.get((p[7], p[8]), 0.0) if p[7] and p[8] else 0.0 for p in pairs]

    prefix = args.data_dir / f"divergence{args.tag}_{args.metric}"
    with open(f"{prefix}_pairs.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["model", "condition", "task", "comparison", "variant", "sample", "reference_sample", "similarity"])
        w.writerows([*p[:7], round(x, 6)] for p, x in zip(pairs, similarity))

    # task-level means: average within each variant first, then over variants
    per_variant = collections.defaultdict(list)
    for p, x in zip(pairs, similarity):
        per_variant[(p[0], p[1], p[2], p[3], p[4])].append(x)
    task_score = collections.defaultdict(list)
    for (m, c, t, comp, v), xs in per_variant.items():
        task_score[(m, c, t, comp)].append(float(np.mean(xs)))
    task_rows = [{"model": m, "condition": c, "task": t, "comparison": comp,
                  "similarity": round(float(np.mean(xs)), 6), "divergence": round(1 - float(np.mean(xs)), 6)}
                 for (m, c, t, comp), xs in sorted(task_score.items())]
    with open(f"{prefix}_task_scores.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(task_rows[0]))
        w.writeheader()
        w.writerows(task_rows)

    # summary: original vs renamed divergence per model x comparison, paired over tasks
    rng = np.random.default_rng(0)
    boot = rng.integers(0, len(tasks), size=(args.bootstrap, len(tasks)))
    summary = []
    for m in models:
        for comp in COMPARISONS:
            o = np.array([1 - np.mean(task_score[(m, "original", t, comp)]) for t in tasks])
            r = np.array([1 - np.mean(task_score[(m, "renamed", t, comp)]) for t in tasks])
            d = (r - o)[boot].mean(1)
            lo, hi = np.percentile(d, [2.5, 97.5])
            summary.append({"metric": args.metric, "model": m, "comparison": comp, "tasks": len(tasks),
                            "divergence_original": round(o.mean(), 4), "divergence_renamed": round(r.mean(), 4),
                            "increase": round((r - o).mean(), 4), "ci95_low": round(lo, 4), "ci95_high": round(hi, 4),
                            "median_original": round(float(np.median(o)), 4),
                            "median_renamed": round(float(np.median(r)), 4)})
    with open(f"{prefix}_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0]))
        w.writeheader()
        w.writerows(summary)
    print(f"\n{args.metric} divergence (1 - similarity), task-level means, original -> renamed")
    for row in summary:
        print(f"  {row['model']:5s} {row['comparison']:7s} {row['divergence_original']:.3f} -> {row['divergence_renamed']:.3f}"
              f"  (+{row['increase']:.3f} [{row['ci95_low']:.3f}, {row['ci95_high']:.3f}])")
    print(f"\nwrote {prefix.name}_{{pairs,task_scores,summary}}.csv in {args.data_dir.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
