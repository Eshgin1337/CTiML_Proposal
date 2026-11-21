import argparse
import json
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from datasets import load_dataset


def load_jsonl(path):
    with Path(path).open("r", encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def normalize_task_id(task_id):
    return str(task_id).replace("HumanEval_", "HumanEval/")


def summarize_problem_scores(rows):
    problem_count = len(rows)
    successful_mutations = sum(row["correct_out_of_5"] for row in rows)
    solved = sum(row["DivPass@5"] for row in rows)
    return {
        "eligible_original_problems": problem_count,
        "selected_mutations": problem_count * 5,
        "successful_mutations": successful_mutations,
        "mutation_pass_rate": successful_mutations / (problem_count * 5) if problem_count else None,
        "solved_original_problems": int(solved),
        "macro_DivPass@5": solved / problem_count if problem_count else None,
    }


def make_test(row):
    inputs = "[" + ", ".join(f"[{case[0]}]" for case in row["test_cases"]) + "]"
    outputs = "[" + ", ".join(case[1] for case in row["test_cases"]) + "]"
    return row["compare_func"].format(
        input_list=inputs,
        output_list=outputs,
        func_entry=row["entry_func"],
    )


def run_check(code, test, timeout):
    program = code.rstrip() + "\n\n" + test + "\n"
    started = time.perf_counter()
    try:
        with tempfile.TemporaryDirectory(prefix="dycodeeval_check_") as directory:
            path = Path(directory) / "candidate.py"
            path.write_text(program, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-I", str(path)], stdin=subprocess.DEVNULL,
                capture_output=True, text=True, timeout=timeout, cwd=directory,
            )
        return result.returncode == 0, result.returncode, result.stdout.strip(), result.stderr.strip(), time.perf_counter() - started
    except subprocess.TimeoutExpired as error:
        # TimeoutExpired.stdout is bytes even with text=True (Python 3.9).
        stdout = error.stdout.decode("utf-8", "replace") if isinstance(error.stdout, bytes) else (error.stdout or "")
        return False, None, stdout, "timed out", time.perf_counter() - started


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--completions", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--contamination-metadata")
    args = parser.parse_args()

    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    records = load_jsonl(args.completions)
    expected_rows = {
        mutation["dataset_row_index"]
        for problem in manifest["eligible_problems"]
        for mutation in problem["selected_mutations"]
    }
    actual_rows = {record["dataset_row_index"] for record in records}
    if len(records) != len(actual_rows):
        raise ValueError("Completions contain duplicate dataset_row_index values")
    if actual_rows != expected_rows:
        missing = sorted(expected_rows - actual_rows)
        extra = sorted(actual_rows - expected_rows)
        raise ValueError(f"Completion/manifest mismatch; missing={missing[:10]}, extra={extra[:10]}")

    dataset = load_dataset(manifest["dataset_hf_name"], split=manifest["split"])
    tests = {index: make_test(dataset[index]) for index in expected_rows}
    results = {}
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {
            executor.submit(run_check, record["generated_code"],
                            tests[record["dataset_row_index"]], args.timeout):
            record["dataset_row_index"]
            for record in records
        }
        for future in as_completed(futures):
            results[futures[future]] = future.result()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    execution_records = []
    by_problem = defaultdict(list)
    for record in records:
        passed, returncode, stdout, stderr, seconds = results[record["dataset_row_index"]]
        evaluated = dict(record)
        evaluated.update(passed=passed, returncode=returncode, stdout=stdout,
                         stderr=stderr, seconds=seconds)
        execution_records.append(evaluated)
        by_problem[record["original_problem_id"]].append(evaluated)

    with (output_dir / "execution_results.jsonl").open("w", encoding="utf-8") as file:
        for record in execution_records:
            file.write(json.dumps(record) + "\n")

    problem_scores = []
    for problem_id, variants in sorted(by_problem.items()):
        variants.sort(key=lambda row: row["mutation_id"])
        problem_scores.append({
            "original_problem_id": problem_id,
            "correct_out_of_5": sum(row["passed"] for row in variants),
            "DivPass@5": float(any(row["passed"] for row in variants)),
            "passed_mutation_ids": [row["mutation_id"] for row in variants if row["passed"]],
        })
    with (output_dir / "per_problem_scores.jsonl").open("w", encoding="utf-8") as file:
        for record in problem_scores:
            file.write(json.dumps(record) + "\n")

    passed = sum(record["passed"] for record in execution_records)
    solved = sum(record["DivPass@5"] for record in problem_scores)
    aggregate = {
        "protocol": manifest["protocol"],
        "eligible_original_problems": len(problem_scores),
        "excluded_original_problems_fewer_than_5_mutations": manifest["excluded_original_problem_count"],
        "selected_mutations": len(execution_records),
        "successful_mutations": passed,
        "mutation_pass_rate": passed / len(execution_records),
        "solved_original_problems": int(solved),
        "macro_DivPass@5": solved / len(problem_scores),
    }
    if args.contamination_metadata:
        metadata = json.loads(Path(args.contamination_metadata).read_text(encoding="utf-8"))
        leaked_ids = {normalize_task_id(task_id) for task_id in metadata["selected_task_ids"]}
        leaked = [
            row for row in problem_scores
            if normalize_task_id(row["original_problem_id"]) in leaked_ids
        ]
        not_leaked = [
            row for row in problem_scores
            if normalize_task_id(row["original_problem_id"]) not in leaked_ids
        ]
        aggregate["leaked_subset"] = summarize_problem_scores(leaked)
        aggregate["not_leaked_subset"] = summarize_problem_scores(not_leaked)
    (output_dir / "aggregate_scores.json").write_text(
        json.dumps(aggregate, indent=2), encoding="utf-8"
    )
    print(json.dumps(aggregate, indent=2))


if __name__ == "__main__":
    main()
