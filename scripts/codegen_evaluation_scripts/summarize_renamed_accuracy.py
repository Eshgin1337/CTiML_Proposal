"""Accuracy decrease from renaming (original vs renamed), per model, with task-level CIs.

Reads <data-dir>/scored<tag>.jsonl from score_renamed_codegen.py (greedy: 1 sample per
prompt; sampled: n per prompt). All metrics are task-level (127 tasks), so the 5
perturbations of a task are never treated as independent:
  HumanEval pass@1, pass@5             the task's HumanEval prompt (pass@5 needs n >= 5)
  DyCodeEval pass@1, pass@5            mean over the task's 5 perturbations
  DyCodeEval any-of-5                  any perturbation solved with one sample each
                                       (sampled runs: averaged over the sample index)
  DyCodeEval any-of-5 @ any sample     any perturbation solved by any sample (n > 1 only)
pass@k is the unbiased estimator (Chen et al., 2021). The drop is original - renamed in
percentage points, with a 95% bootstrap CI over tasks; lost/gained and McNemar's p are
given for metrics that are 0/1 per task, Wilcoxon signed-rank p otherwise.

    python scripts/codegen_evaluation_scripts/summarize_renamed_accuracy.py                 # greedy
    python scripts/codegen_evaluation_scripts/summarize_renamed_accuracy.py --tag _t0.2_n5  # sampled
writes <data-dir>/accuracy_decrease<tag>.csv
"""
import argparse
import collections
import csv
import json
from math import comb
from pathlib import Path

import numpy as np
from scipy.stats import binomtest, wilcoxon

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data/renamed_codegen"
MODELS = [("base", "Base"), ("lora", "PEFT (LoRA)"), ("full", "Full FT")]
PERTS = [f"p{k}" for k in range(1, 6)]


def pass_at_k(n, c, k):
    return None if n < k else (1.0 if n - c < k else 1.0 - comb(n - c, k) / comb(n, k))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, default=DATA_DIR)
    ap.add_argument("--tag", default="", help='"" for greedy, e.g. "_t0.2_n5" for sampled')
    ap.add_argument("--bootstrap", type=int, default=10000)
    args = ap.parse_args()

    passed = collections.defaultdict(dict)   # (model, task, variant, condition) -> {sample: bool}
    for line in open(args.data_dir / f"scored{args.tag}.jsonl"):
        r = json.loads(line)
        passed[(r["model"], r["task"], r["variant"], r["condition"])][r.get("sample", 0)] = bool(r["passed"])
    tasks = sorted({k[1] for k in passed}, key=lambda t: int(t.split("_")[1]))
    n = min(len(v) for v in passed.values())
    if any(len(v) != n for v in passed.values()):
        raise SystemExit("prompts have different numbers of samples")
    rng = np.random.default_rng(0)
    boot = rng.integers(0, len(tasks), size=(args.bootstrap, len(tasks)))

    def samples(m, t, v, c):
        d = passed[(m, t, v, c)]
        return [d[s] for s in range(n)]

    def metric_vectors(m, c):
        out = {}
        pk = lambda xs, k: pass_at_k(len(xs), sum(xs), k)  # noqa: E731
        out["HumanEval pass@1"] = [pk(samples(m, t, "orig", c), 1) for t in tasks]
        out["DyCodeEval pass@1"] = [np.mean([pk(samples(m, t, v, c), 1) for v in PERTS]) for t in tasks]
        out["DyCodeEval any-of-5"] = [np.mean([any(samples(m, t, v, c)[s] for v in PERTS) for s in range(n)])
                                      for t in tasks]
        if n >= 5:
            out["HumanEval pass@5"] = [pk(samples(m, t, "orig", c), 5) for t in tasks]
            out["DyCodeEval pass@5"] = [np.mean([pk(samples(m, t, v, c), 5) for v in PERTS]) for t in tasks]
        if n > 1:
            out["DyCodeEval any-of-5 @ any sample"] = [float(any(any(samples(m, t, v, c)) for v in PERTS))
                                                       for t in tasks]
        return {k: np.array(v, float) for k, v in out.items()}

    order = ["HumanEval pass@1", "HumanEval pass@5", "DyCodeEval pass@1", "DyCodeEval pass@5",
             "DyCodeEval any-of-5", "DyCodeEval any-of-5 @ any sample"]
    rows = []
    for m, label in MODELS:
        if not any(k[0] == m for k in passed):
            continue
        orig, ren = metric_vectors(m, "original"), metric_vectors(m, "renamed")
        for name in [k for k in order if k in orig]:
            a, b = orig[name], ren[name]
            d = (a - b)[boot].mean(1) * 100
            lo, hi = np.percentile(d, [2.5, 97.5])
            binary = set(np.unique(np.concatenate([a, b]))) <= {0.0, 1.0}
            if binary:
                lost, gained = int(((a == 1) & (b == 0)).sum()), int(((a == 0) & (b == 1)).sum())
                p = binomtest(lost, lost + gained, 0.5).pvalue if lost + gained else 1.0
                test = "McNemar"
            else:
                lost = gained = None
                p = wilcoxon(a, b).pvalue if np.any(a != b) else 1.0
                test = "Wilcoxon"
            rows.append({"model": label, "metric": name, "samples_per_prompt": n,
                         "original_%": round(a.mean() * 100, 2), "renamed_%": round(b.mean() * 100, 2),
                         "drop_pp": round((a.mean() - b.mean()) * 100, 2),
                         "ci95_low": round(lo, 2), "ci95_high": round(hi, 2),
                         "relative_drop_%": round((1 - b.mean() / a.mean()) * 100, 1) if a.mean() else None,
                         "tasks_lost": lost, "tasks_gained": gained, "test": test, "p": p})

    out = args.data_dir / f"accuracy_decrease{args.tag}.csv"
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for name in order:
        sel = [r for r in rows if r["metric"] == name]
        if not sel:
            continue
        print(f"\n{name}  ({n} sample{'s' if n > 1 else ''}/prompt)")
        for r in sel:
            extra = f"lost {r['tasks_lost']} gained {r['tasks_gained']}  " if r["tasks_lost"] is not None else ""
            print(f"  {r['model']:12s} {r['original_%']:5.1f} -> {r['renamed_%']:5.1f}  drop {r['drop_pp']:5.1f} pp "
                  f"[{r['ci95_low']:.1f}, {r['ci95_high']:.1f}]  {extra}{r['test']} p={r['p']:.2g}")
    print(f"\nwrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
