"""DyCodeEval paper-style evaluation using the BigCode harness pipeline.

Each of 127 eligible HumanEval tasks contributes five fixed perturbations from
the supplied manifest. Multiple ordered completions may be sampled for each
perturbation.
"""

import json
from collections import defaultdict
from pathlib import Path

from datasets import Dataset, load_dataset

from bigcode_eval.base import Task
from bigcode_eval.tasks.custom_metrics.code_eval import compute_code_eval


STOP_WORDS = [
    "\n>>>", "\n$", "\nclass", "\ndef", "\n#", "\nprint", "\n@",
    "\nassert", "\nfor", "\nif __name__ == '__main__':",
    '\nif __name__ == "__main__":',
]


def create_all_tasks():
    return {"dycodeeval-paper": DyCodeEvalPaper}


def _make_test(row):
    inputs = "[" + ", ".join(f"[{case[0]}]" for case in row["test_cases"]) + "]"
    outputs = "[" + ", ".join(case[1] for case in row["test_cases"]) + "]"
    return row["compare_func"].format(
        input_list=inputs, output_list=outputs, func_entry=row["entry_func"]
    )


class DyCodeEvalPaper(Task):
    """Fixed five-perturbation DyCodeEval protocol with grouped metrics."""

    def __init__(self, load_data_path=None, num_workers=16, timeout=3.0):
        if not load_data_path:
            raise ValueError(
                "dycodeeval-paper requires --load_data_path pointing to the fixed manifest"
            )
        self.stop_words = list(STOP_WORDS)
        self.requires_execution = True
        self.num_workers = num_workers
        self.timeout = timeout

        manifest = json.loads(Path(load_data_path).read_text(encoding="utf-8"))
        dynamic = load_dataset(
            manifest["dataset_hf_name"], split=manifest["split"]
        )
        rows = []
        for problem in manifest["eligible_problems"]:
            selected = problem["selected_mutations"]
            if len(selected) != 5:
                raise ValueError(
                    f"Expected five mutations for {problem}; found {len(selected)}"
                )
            for mutation in selected:
                row = dict(dynamic[mutation["dataset_row_index"]])
                row["mutation_id"] = mutation["mutation_id"]
                row["dataset_row_index"] = mutation["dataset_row_index"]
                rows.append(row)

        task_counts = defaultdict(int)
        for row in rows:
            task_counts[str(row["data_id"])] += 1
        invalid = {task: count for task, count in task_counts.items() if count != 5}
        if invalid:
            raise ValueError(f"Every DyCodeEval task must have five mutations: {invalid}")
        if len(task_counts) != 127 or len(rows) != 635:
            raise ValueError(
                f"Expected 127 tasks and 635 mutations; found {len(task_counts)} and {len(rows)}"
            )
        self.dataset = {"test": Dataset.from_list(rows)}

    def get_dataset(self):
        return self.dataset["test"]

    def get_prompt(self, doc):
        return doc["prefix"]

    def get_reference(self, doc):
        return _make_test(doc)

    def postprocess_generation(self, generation, idx):
        row = self.dataset["test"][idx]
        prompt = self.get_prompt(row)
        completion = generation[len(prompt):]
        completion = self._stop_at_stop_token(completion, self.stop_words)
        import_value = row.get("import_str", "")
        import_text = (
            "\n".join(import_value) if isinstance(import_value, list)
            else str(import_value)
        )
        return import_text + "\n\n\n" + prompt + completion

    def process_results(self, generations, references):
        # Samples per perturbation is inferred from the generations rather than
        # hard-coded, so the same task supports --n_samples 1 for a fast pass
        # and --n_samples 5 for the full paper protocol. Only uniformity is
        # required.
        sample_counts = {len(candidates) for candidates in generations}
        if len(sample_counts) != 1:
            raise ValueError(
                f"All perturbations must have the same number of samples; found {sorted(sample_counts)}"
            )
        n_samples = sample_counts.pop()
        if n_samples < 1:
            raise ValueError("dycodeeval-paper requires at least one sample per perturbation")

        # pass@k is only estimable when k <= n_samples.
        k_values = [1] if n_samples == 1 else [1, n_samples]
        pass_at_k, details = compute_code_eval(
            references=references,
            predictions=generations,
            k=k_values,
            num_workers=self.num_workers,
            timeout=self.timeout,
        )
        grouped_first = defaultdict(list)
        grouped_all = defaultdict(list)
        first_sample_passes = []
        dataset = self.dataset["test"]
        # Iterate over what was actually generated, not the full 635-row
        # dataset: under --limit N only N rows are generated and executed, so
        # details holds N entries and indexing past that yields an empty list.
        for mutation_index in range(len(generations)):
            mutation_results = sorted(details[mutation_index])
            passes = [bool(result["passed"]) for _, result in mutation_results]
            if not passes:
                raise ValueError(
                    f"No execution results for mutation index {mutation_index}"
                )
            task_id = str(dataset[mutation_index]["data_id"])
            first_sample_passes.append(passes[0])
            grouped_first[task_id].append(passes[0])
            grouped_all[task_id].extend(passes)

        # DyPass@5 / DyPass@25 are only meaningful over a task whose full set
        # of five mutations was evaluated. A full run has all 127 complete; a
        # --limit smoke test has partial groups, which are excluded here (with
        # a warning) instead of aborting the whole evaluation.
        complete_first = {
            task_id: values
            for task_id, values in grouped_first.items()
            if len(values) == 5
        }
        incomplete = len(grouped_first) - len(complete_first)
        if incomplete:
            print(
                f"WARNING: {incomplete} of {len(grouped_first)} tasks have fewer "
                "than five evaluated mutations; excluding them from DyPass@5 and "
                "DyPass@25. This is expected only for --limit smoke tests."
            )
        if complete_first:
            dy_pass_5 = sum(any(v) for v in complete_first.values()) / len(complete_first)
            dy_pass_25 = sum(
                any(grouped_all[task_id]) for task_id in complete_first
            ) / len(complete_first)
        else:
            dy_pass_5 = None
            dy_pass_25 = None
        results = {
            "n_samples_per_mutation": n_samples,
            "pass@1": pass_at_k["pass@1"],
            "first_sample_pass@1": sum(first_sample_passes) / len(first_sample_passes),
            # 5 mutations per task, first sample of each. Comparable across
            # any n_samples, so this is the metric to use for cross-run plots.
            "DyPass@5_first_sample": dy_pass_5,
            # 5 mutations x n_samples. Equals DyPass@5 when n_samples == 1.
            f"DyPass@{5 * n_samples}_all_samples": dy_pass_25,
            "task_count": len(complete_first),
            "partial_task_count": incomplete,
            "mutation_count": len(generations),
            "generation_count": sum(len(candidates) for candidates in generations),
        }
        if n_samples > 1:
            results[f"pass@{n_samples}"] = pass_at_k[f"pass@{n_samples}"]
        return results
