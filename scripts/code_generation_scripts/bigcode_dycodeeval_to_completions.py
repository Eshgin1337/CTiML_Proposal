#!/usr/bin/env python3
"""Convert harness generations to the completion format used by the DyCodeEval scorer."""

import argparse
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--generations", type=Path, required=True)
    ap.add_argument("--manifest", type=Path,
                    default=Path("data/manifests/"
                                 "dynamic_humaneval_Claude3.5_Sonnet_first5.json"))
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--sample", type=int, default=0,
                    help="Which completion to take when n_samples > 1.")
    args = ap.parse_args()

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    problems = manifest["eligible_problems"]
    rows = json.loads(args.generations.read_text(encoding="utf-8"))

    expected = sum(len(p["selected_mutations"]) for p in problems)
    if len(rows) != expected:
        raise SystemExit(
            f"{args.generations}: expected {expected} rows, found {len(rows)}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    written = 0
    with args.out.open("w", encoding="utf-8") as out:
        position = 0
        for problem in problems:
            for mutation in problem["selected_mutations"]:
                row = rows[position]
                code = row[args.sample] if isinstance(row, list) else row
                out.write(json.dumps({
                    "dataset_row_index": mutation["dataset_row_index"],
                    "original_problem_id": problem["original_problem_id"],
                    "mutation_id": mutation["mutation_id"],
                    "mutation_key": mutation.get("mutation_key"),
                    "generated_code": code,
                }) + "\n")
                position += 1
                written += 1
    print(f"wrote {written} completions to {args.out}")


if __name__ == "__main__":
    main()
