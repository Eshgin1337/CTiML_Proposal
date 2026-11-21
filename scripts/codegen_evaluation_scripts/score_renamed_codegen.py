"""Score the identifier-renaming generations (run on the Mac after pulling results).

For each generation: run its tests (`passed`), compare the function body with the
canonical body of the same condition (`verbatim` = exact copy; for `renamed` the reference
is the renamed canonical), and edit similarity. For the `original` condition it also
checks the generation against the existing BigCode-harness output for the same model
(`matches_harness`) - the regression check that this pipeline reproduces the old runs.

Works for greedy (one generation per prompt) and sampled runs (several per prompt, with
a `sample` index): every sample is scored, and the summary adds unbiased pass@k.

    python scripts/codegen_evaluation_scripts/score_renamed_codegen.py                                  # greedy
    python scripts/codegen_evaluation_scripts/score_renamed_codegen.py --gen-dir data/renamed_codegen/generations_t0.2_n5
writes <data-dir>/scored<tag>.jsonl and summary<tag>.csv, where <tag> is the part of the
generations folder name after "generations" (e.g. "_t0.2_n5"; empty for greedy).
"""
import argparse
import json
import sys
from math import comb
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
from rapidfuzz import fuzz

sys.path[:0] = [str(p) for p in Path(__file__).resolve().parents[1].iterdir() if p.is_dir()]  # sibling script folders
from build_contaminated_solution_similarity import extract_solution_body  # noqa: E402
from evaluate_dycodeeval_pass5 import run_check  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data/renamed_codegen"
HARNESS_LABELS = ROOT / "data/token_probs/labels.jsonl"   # base = ep0, lora/full = ep200


def pass_at_k(n, c, k):
    """Unbiased pass@k (Chen et al., 2021) from n samples with c correct."""
    if n < k:
        return None
    return 1.0 if n - c < k else 1.0 - comb(n - c, k) / comb(n, k)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, default=DATA_DIR,
                    help="experiment folder holding inputs.jsonl (e.g. data/docstring_swap)")
    ap.add_argument("--gen-dir", type=Path, default=None, help="default: <data-dir>/generations")
    ap.add_argument("--out-dir", type=Path, default=None, help="default: <data-dir>")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--allow-partial", action="store_true", help="score a sample (smoke tests)")
    ap.add_argument("--tag", default=None, help="output suffix; default from the generations folder name")
    args = ap.parse_args()
    args.gen_dir = args.gen_dir or args.data_dir / "generations"
    args.out_dir = args.out_dir or args.data_dir
    tag = args.tag if args.tag is not None else args.gen_dir.name.replace("generations", "", 1)

    inputs = {r["id"]: r for r in map(json.loads, open(args.data_dir / "inputs.jsonl"))}
    harness = {(r["model"], r["id"]): r["generated_code"] for r in map(json.loads, open(HARNESS_LABELS))}
    # Overlapping jobs can append the same prompt twice: keep the first copy of each
    # (alias, id), report copies that disagree, skip corrupt lines, require full coverage.
    gens, seen, corrupt, disagree = [], {}, 0, []
    for p in sorted(args.gen_dir.glob("*.jsonl")):
        for line in open(p):
            try:
                g = json.loads(line)
            except json.JSONDecodeError:
                corrupt += 1
                continue
            g.setdefault("sample", 0)
            key = (g["alias"], g["id"], g["sample"])
            if key in seen:
                if seen[key] != g["generation"]:
                    disagree.append(key)
                continue
            seen[key] = g["generation"]
            gens.append(g)
    n_samples = {}
    for alias in sorted({a for a, _, _ in seen}):
        n = 1 + max(k for a, _, k in seen if a == alias)
        n_samples[alias] = n
        missing = {(i, k) for i in inputs for k in range(n)} - {(i, k) for a, i, k in seen if a == alias}
        if missing and not args.allow_partial:
            raise SystemExit(f"{alias}: {len(missing)} (prompt, sample) pairs missing, e.g. {sorted(missing)[:3]}")
    print(f"samples per prompt: {n_samples}")
    print(f"{len(gens)} unique generations from {sorted({g['alias'] for g in gens})}; "
          f"corrupt lines skipped: {corrupt}; duplicate ids that disagree: {len(disagree)} {disagree[:5]}")

    def score(g):
        row = inputs[g["id"]]
        program = row.get("exec_prefix", "") + g["generation"]   # what the harness executed and saved
        passed, *_ = run_check(program, row["test_code"], 10)
        entry = row["entry_point"]
        gt = extract_solution_body(row["gen_prompt"] + "\n" + row["canonical_body"].lstrip("\n"), entry)[0]
        body = extract_solution_body(g["generation"], entry)[0]
        base_id = row["id"].rsplit("__", 1)[0]
        greedy = n_samples[g["alias"]] == 1
        ref = harness.get((g["alias"], base_id)) if row["condition"] == "original" and greedy else None
        return {"id": row["id"], "model": g["alias"], "sample": g["sample"], "task": row["task"], "variant": row["variant"],
                "condition": row["condition"], "passed": bool(passed),
                "verbatim": bool(body) and body == gt,
                "edit_similarity": round(fuzz.ratio(body, gt) / 100, 4) if body else 0.0,
                "stopped_by": g["stopped_by"], "n_prompt_tokens": g["n_prompt_tokens"],
                "matches_harness": None if ref is None else program == ref,
                "passed_source_tests": (run_check(program, row["source_test_code"], 10)[0]
                                        if row.get("source_test_code") else None),
                "generated_body": body}

    with ThreadPoolExecutor(args.workers) as pool:
        scored = list(pool.map(score, gens))
    with open(args.out_dir / f"scored{tag}.jsonl", "w") as f:
        for s in scored:
            f.write(json.dumps(s) + "\n")
    df = pd.DataFrame(scored)
    df["prompt"] = df["variant"].map(lambda v: "HumanEval" if v == "orig" else "DyCodeEval")
    # per prompt: n samples, c correct -> pass@1 / pass@5; any sample a verbatim copy
    per = (df.groupby(["model", "prompt", "condition", "id"])
             .agg(n=("passed", "size"), c=("passed", "sum"), verbatim_any=("verbatim", "any")).reset_index())
    per["pass@1"] = [pass_at_k(n, c, 1) for n, c in zip(per["n"], per["c"])]
    per["pass@5"] = [pass_at_k(n, c, 5) for n, c in zip(per["n"], per["c"])]
    passk = (per.groupby(["model", "prompt", "condition"])
               .agg(prompts=("id", "size"), samples_per_prompt=("n", "max"), **{"pass@1": ("pass@1", "mean")},
                    **{"pass@5": ("pass@5", lambda s: s.mean() if s.notna().all() else None)},
                    verbatim_prompts=("verbatim_any", "sum")).reset_index())
    summary = (df.groupby(["model", "prompt", "condition"])
                 .agg(n=("passed", "size"), pass_rate=("passed", "mean"), verbatim=("verbatim", "sum"),
                      mean_edit_similarity=("edit_similarity", "mean"),
                      truncated=("stopped_by", lambda s: int((s == "max_length").sum())),
                      matches_harness=("matches_harness", lambda s: s.dropna().mean() if s.notna().any() else None),
                      passed_source_tests=("passed_source_tests", lambda s: s.dropna().mean() if s.notna().any() else None))
                 .reset_index())
    summary = passk.merge(summary, on=["model", "prompt", "condition"])
    summary.to_csv(args.out_dir / f"summary{tag}.csv", index=False)
    with pd.option_context("display.width", 160, "display.max_columns", 20):
        print(summary.round(4).to_string(index=False))


if __name__ == "__main__":
    main()
