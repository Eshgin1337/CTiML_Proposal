"""List LoRA-memorized DyCodeEval perturbations -> memorized_instances.txt.

Subset per model size (greedy, 100pct leakage, 127 eligible tasks): the base model
(epoch 0) fails the original HumanEval prompt AND all 5 perturbations, while the
LoRA model (epoch 200) passes 1-4 of the 5 perturbations (mixed outcome, so each task
has both passing and failing perturbations; --include-all-pass also admits 5/5). Within that subset a
perturbation counts as memorized only if its extracted function body is an exact
string copy of the canonical body -- no renamed variables, no whitespace changes.

    python scripts/codegen_evaluation_scripts/build_memorized_instances.py [--include-all-pass]
"""
import argparse
import json
import sys
from pathlib import Path

sys.path[:0] = [str(p) for p in Path(__file__).resolve().parents[1].iterdir() if p.is_dir()]  # sibling script folders
from build_contaminated_solution_similarity import extract_solution_body  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "data/eval_results"
MODELS = {"1B": "starcoderbase_1b_dycodeeval_exact_overfit",
          "15B": "starcoderbase_15b_dycodeeval_exact_overfit"}


def load_checkpoint(run, epoch):
    eval_dir = RES / run / "100pct/evaluations" / f"epoch_{epoch}"
    he = json.loads((RES / run / "humaneval_per_problem_cache_bigcode_humaneval_greedy.json")
                    .read_text())[f"100pct/epoch_{epoch}"]
    dy = {}
    with open(eval_dir / "bigcode_dycodeeval_greedy/execution_results.jsonl") as f:
        for line in f:
            r = json.loads(line)
            dy[(int(r["original_problem_id"].split("_")[1]), r["mutation_id"])] = r
    return he, dy


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--include-all-pass", action="store_true",
                    help="also admit tasks where LoRA passes all 5 perturbations")
    args = ap.parse_args()
    max_pass = 5 if args.include_all_pass else 4
    humaneval = {int(r["task_id"].split("/")[1]): r
                 for r in map(json.loads, open(ROOT / "data/HumanEval.jsonl"))}
    lines = ["# Exact canonical-body copies on DyCodeEval perturbations (greedy, 100pct, LoRA epoch 200).",
             "# Tasks restricted to: base fails original + all 5 perturbations; LoRA passes "
             + ("1-5" if args.include_all_pass else "1-4") + " of 5 perturbations."]
    for size, run in MODELS.items():
        he0, dy0 = load_checkpoint(run, "000")
        he200, dy200 = load_checkpoint(run, "200")
        tasks = sorted({k for k, _ in dy200})
        subset = [k for k in tasks
                  if not he0[f"HumanEval/{k}"][0]
                  and not any(dy0[(k, m)]["passed"] for m in range(5))
                  and 1 <= sum(dy200[(k, m)]["passed"] for m in range(5)) <= max_pass]
        entries = []
        for k in subset:
            entry = humaneval[k]["entry_point"]
            gt = extract_solution_body(humaneval[k]["prompt"] + humaneval[k]["canonical_solution"], entry)[0]
            hits = []
            for m in range(5):
                r = dy200[(k, m)]
                body = extract_solution_body(r["generated_code"], entry)[0]
                if body and body == gt:
                    assert r["passed"], f"verbatim but failing: HumanEval_{k} p{m + 1}"
                    hits.append(f"p{m + 1}")
            if hits:
                entries.append(f"HumanEval_{k}:[{', '.join(hits)}]")
        lines += ["", f"SCB:{size}", ", ".join(entries) if entries else "(none)"]
        n_pert = sum(e.split(":")[1].count("p") for e in entries)
        print(f"SCB:{size}: subset {len(subset)} tasks, {len(entries)} with exact copies "
              f"({n_pert} perturbations)")
    (ROOT / "memorized_instances.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
