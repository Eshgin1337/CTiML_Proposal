#!/usr/bin/env python3
"""Recover per-problem HumanEval pass/fail so scores can be restricted to the
127-problem DyCodeEval-eligible subset.

The harness metrics.json files only store aggregates over all 164 HumanEval
problems, which cannot be compared apples-to-apples against DyCodeEval (which
covers only the 127 problems having at least 5 valid perturbations). This
script re-executes the already-saved generations, records pass/fail per
problem per sample, and caches the result so it only has to run once.

Execution matches the DyCodeEval task's settings (3.0s timeout) so the two
benchmarks are scored under identical conditions.

Usage:
  python3 scripts/codegen_evaluation_scripts/score_humaneval_subset.py               # all 36 epochs
  python3 scripts/codegen_evaluation_scripts/score_humaneval_subset.py --only 100pct/200   # one epoch
"""

import argparse
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

EPOCHS = ["000", "005", "010", "020", "030", "050", "100", "150", "200"]
FRACTIONS = ["025pct", "050pct", "075pct", "100pct"]


def run_one(job):
    """Execute one completion against its HumanEval test. Returns (key, idx, sample, passed)."""
    key, idx, sample, code, test, entry_point, timeout = job
    program = f"{code}\n{test}\ncheck({entry_point})\n"
    try:
        with tempfile.TemporaryDirectory(prefix="he_subset_") as directory:
            path = Path(directory) / "candidate.py"
            path.write_text(program, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-I", str(path)],
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=directory,
            )
        return key, idx, sample, result.returncode == 0
    except subprocess.TimeoutExpired:
        return key, idx, sample, False
    except Exception:
        return key, idx, sample, False


def eligible_ids(manifest_path):
    man = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    nums = sorted(int(p["original_problem_id"].split("_")[1])
                  for p in man["eligible_problems"])
    if len(nums) != 127:
        raise ValueError(f"Expected 127 eligible problems, found {len(nums)}")
    return nums


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path,
                    default=Path("data/eval_results/starcoderbase_1b_dycodeeval_exact_overfit"))
    ap.add_argument("--humaneval-file", type=Path, default=Path("data/HumanEval.jsonl"))
    ap.add_argument("--manifest", type=Path,
                    default=Path("data/manifests/dynamic_humaneval_Claude3.5_Sonnet_first5.json"))
    ap.add_argument("--cache", type=Path, default=None,
                    help="default: <root>/humaneval_per_problem_cache.json")
    ap.add_argument("--timeout", type=float, default=3.0,
                    help="match the DyCodeEval task timeout (3.0s)")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--subdir", default="bigcode_humaneval",
                    help="Evaluation subdirectory; use bigcode_humaneval_greedy "
                         "for greedy runs (pass@5 then equals pass@1 by construction).")
    ap.add_argument("--epochs", default=None,
                    help="Space-separated epochs, e.g. '000 005 015 200'. "
                         "Defaults to the original 9-epoch set (no 015).")
    ap.add_argument("--only", default=None, help="e.g. 100pct/200")
    ap.add_argument("--force", action="store_true", help="re-execute cached epochs")
    args = ap.parse_args()

    suffix = "" if args.subdir == "bigcode_humaneval" else f"_{args.subdir}"
    cache_path = args.cache or (args.root / f"humaneval_per_problem_cache{suffix}.json")
    cache = {}
    if cache_path.exists() and not args.force:
        cache = json.loads(cache_path.read_text(encoding="utf-8"))
        print(f"loaded cache with {len(cache)} epochs from {cache_path}")

    tasks = [json.loads(l) for l in args.humaneval_file.read_text(encoding="utf-8").splitlines() if l.strip()]
    if len(tasks) != 164:
        raise ValueError(f"Expected 164 HumanEval problems, found {len(tasks)}")
    if not all(t["task_id"] == f"HumanEval/{i}" for i, t in enumerate(tasks)):
        raise ValueError("HumanEval.jsonl is not in strict HumanEval/0..163 order; "
                         "generation index alignment would be wrong")
    epochs = args.epochs.split() if args.epochs else EPOCHS
    subset = eligible_ids(args.manifest)
    print(f"subset: {len(subset)} eligible problems\n")

    targets = []
    for frac in FRACTIONS:
        for ep in epochs:
            if args.only and args.only not in (f"{frac}/{ep}", f"{frac}/{ep.lstrip('0') or '0'}"):
                continue
            targets.append((frac, ep))

    for frac, ep in targets:
        key = f"{frac}/epoch_{ep}"
        if key in cache and not args.force:
            print(f"{key}: cached, skipping")
            continue
        gpath = (args.root / frac / "evaluations" / f"epoch_{ep}" /
                 args.subdir / "generations_humaneval.json")
        if not gpath.exists():
            print(f"{key}: MISSING {gpath.name}, skipping")
            continue
        gens = json.loads(gpath.read_text(encoding="utf-8"))
        if len(gens) != 164:
            print(f"{key}: expected 164 rows, found {len(gens)}, skipping")
            continue

        jobs = []
        for idx, completions in enumerate(gens):
            t = tasks[idx]
            for s, code in enumerate(completions):
                jobs.append((key, idx, s, code, t["test"], t["entry_point"], args.timeout))

        results = {}
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for k, idx, s, passed in pool.map(run_one, jobs, chunksize=8):
                results.setdefault(idx, {})[s] = passed

        per_problem = {}
        for idx in range(164):
            got = results.get(idx, {})
            per_problem[f"HumanEval/{idx}"] = [bool(got.get(s, False)) for s in range(len(gens[idx]))]
        cache[key] = per_problem
        cache_path.write_text(json.dumps(cache, indent=0) + "\n", encoding="utf-8")

        # report both scopes
        def scores(ids):
            rows = [per_problem[f"HumanEval/{i}"] for i in ids]
            p1 = sum(sum(r) / len(r) for r in rows) / len(rows)
            p5 = sum(any(r) for r in rows) / len(rows)
            return p1, p5

        f1, f5 = scores(range(164))
        s1, s5 = scores(subset)
        print(f"{key}: full164 pass@1={f1:.4f} pass@5={f5:.4f} | "
              f"subset127 pass@1={s1:.4f} pass@5={s5:.4f}")

    print(f"\ncache written to {cache_path}")


if __name__ == "__main__":
    main()
