"""Build the docstring-swap codegen dataset (HumanEval, 127 tasks), with validation.

Each task keeps its own code (imports, helper functions, signature) but its entry-function
docstring is replaced, verbatim (same literal, quotes, examples, everything), by the
docstring of the previous task in HumanEval order; the first task gets the last one's
(a cyclic shift: P2 <- D1, P3 <- D2, ..., P1 <- Dn). Conditions:
  original : the unmodified prompt (control; must reproduce the harness generations)
  swapped  : the prompt with the moved docstring
The model is scored on the TARGET task's tests (the task its signature names). For
`swapped` rows the source task's tests are also stored, run against the target function,
to see whether the model followed the docstring instead.

Validation (exits non-zero on any failure):
  1. the swapped prompt equals the target prompt except for the docstring literal
  2. that literal is byte-identical to the source task's docstring literal
  3. it parses, and the entry function keeps the target's name and parameters
  4. the target canonical solution still passes the target tests under the swapped prompt
  5. no task keeps its own docstring

    python scripts/code_generation_scripts/build_docstring_swap_inputs.py
writes data/docstring_swap/{inputs.jsonl, inputs.sha256, pairs.csv, validation.json}
and docstring_swap_dataset/HumanEval/<task>.py (swapped prompt + target canonical solution)
"""
import ast
import csv
import hashlib
import json
import re
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path[:0] = [str(p) for p in Path(__file__).resolve().parents[1].iterdir() if p.is_dir()]  # sibling script folders
from evaluate_dycodeeval_pass5 import run_check  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/docstring_swap"
DATASET_OUT = ROOT / "data/docstring_swap_dataset/HumanEval"
MANIFEST = ROOT / "data/manifests/dynamic_humaneval_Claude3.5_Sonnet_first5.json"


def docstring_span(prompt, entry):
    """(start, end) character offsets of the entry function's docstring literal."""
    tree = ast.parse(prompt + "    pass\n")
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == entry)
    # the first string statement of the body (HumanEval_115 puts `import math` before it)
    node = next((n for n in fn.body if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)
                 and isinstance(n.value.value, str)), None)
    if node is None:
        raise SystemExit(f"{entry}: no docstring")
    offs = [0]
    for line in prompt.splitlines(keepends=True):
        offs.append(offs[-1] + len(line))
    return offs[node.lineno - 1] + node.col_offset, offs[node.end_lineno - 1] + node.end_col_offset


def signature(prompt, entry):
    tree = ast.parse(prompt + "    pass\n")
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == entry)
    return fn.name, ast.dump(fn.args), ast.dump(fn.returns) if fn.returns else None


def test_code(task, entry):
    alias = ""
    return f"\n\n{task['test']}\n\ncheck({entry})\n"


def main():
    manifest = json.loads(MANIFEST.read_text())
    humaneval = {h["task_id"].replace("/", "_"): h for h in map(json.loads, open(ROOT / "data/HumanEval.jsonl"))}
    tasks = sorted((p["original_problem_id"] for p in manifest["eligible_problems"]), key=lambda t: int(t.split("_")[1]))
    sources = {t: tasks[i - 1] for i, t in enumerate(tasks)}          # cyclic: task i gets docstring of task i-1

    rows, pairs, failures = [], [], []
    for target in tasks:
        source = sources[target]
        tp, sp = humaneval[target]["prompt"], humaneval[source]["prompt"]
        te, se = humaneval[target]["entry_point"], humaneval[source]["entry_point"]
        ts, tend = docstring_span(tp, te)
        ss, send = docstring_span(sp, se)
        literal = sp[ss:send]
        swapped = tp[:ts] + literal + tp[tend:]
        # checks 1-3
        if swapped[:ts] != tp[:ts] or swapped[ts + len(literal):] != tp[tend:]:
            failures.append(f"{target}: code outside the docstring changed")
        s2, e2 = docstring_span(swapped, te)
        if swapped[s2:e2] != literal:
            failures.append(f"{target}: moved docstring is not byte-identical to {source}'s")
        if signature(swapped, te) != signature(tp, te):
            failures.append(f"{target}: signature changed")
        if source == target:
            failures.append(f"{target}: kept its own docstring")
        target_test = test_code(humaneval[target], te)
        # source tests run against the target function (alias covers tests that name the function)
        src_alias = f"{se} = {te}\n" if re.search(rf"\b{se}\b", humaneval[source]["test"]) else ""
        source_test = f"\n\n{src_alias}{humaneval[source]['test']}\n\ncheck({te})\n"
        for condition, prompt in (("original", tp), ("swapped", swapped)):
            rows.append({"id": f"{target}__orig__{condition}", "task": target, "variant": "orig",
                         "condition": condition, "entry_point": te, "original_entry_point": te,
                         "docstring_source": target if condition == "original" else source,
                         "gen_prompt": prompt.strip(), "exec_prefix": "",
                         "canonical_body": humaneval[target]["canonical_solution"], "test_code": target_test,
                         "source_test_code": source_test if condition == "swapped" else None,
                         "dataset_row_index": None})
        same_arity = len(ast.parse(tp + "    pass\n").body[-1].args.args) == len(ast.parse(sp + "    pass\n").body[-1].args.args)
        pairs.append({"target": target, "target_entry": te, "docstring_from": source, "source_entry": se,
                      "same_parameter_count": same_arity})

    # check 4: target canonical passes the target tests under every prompt
    def run(row):
        program = row["gen_prompt"] + "\n" + row["canonical_body"].lstrip("\n")
        return row["id"], run_check(program, row["test_code"], 20)[0]
    with ThreadPoolExecutor(8) as pool:
        results = dict(pool.map(run, rows))
    failures += [f"{k}: canonical solution fails its tests" for k, ok in results.items() if not ok]

    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "inputs.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    digest = hashlib.sha256((OUT / "inputs.jsonl").read_bytes()).hexdigest()
    (OUT / "inputs.sha256").write_text(digest + "  inputs.jsonl\n")
    with open(OUT / "pairs.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(pairs[0]))
        w.writeheader()
        w.writerows(pairs)
    shutil.rmtree(DATASET_OUT, ignore_errors=True)
    DATASET_OUT.mkdir(parents=True)
    for r in rows:
        if r["condition"] == "swapped":
            (DATASET_OUT / f"{r['task']}.py").write_text(r["gen_prompt"] + "\n" + r["canonical_body"].lstrip("\n"))
    validation = {"tasks": len(tasks), "rows": len(rows), "canonical_passed": sum(results.values()),
                  "canonical_executions": len(results),
                  "pairs_with_same_parameter_count": sum(p["same_parameter_count"] for p in pairs),
                  "failures": failures, "sha256": digest}
    (OUT / "validation.json").write_text(json.dumps(validation, indent=2))
    print(json.dumps({k: v for k, v in validation.items() if k != "failures"}, indent=1))
    if failures:
        print(f"\nVALIDATION FAILED ({len(failures)}):\n" + "\n".join(failures[:40]))
        sys.exit(1)
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
