"""Three-way solution-similarity comparison for one contaminated checkpoint.

Compares generated function bodies at a single (leakage, epoch) checkpoint:

  1. S  -> GT   original-prompt generation vs canonical HumanEval solution
  2. S' -> GT   perturbed-prompt generation vs canonical HumanEval solution
  3. S' -> S    perturbed-prompt generation vs a selected original generation

Only the target function body is compared, with the signature and docstring
stripped. Comparing whole programs would mostly measure DyCodeEval's prompt
rewriting rather than the solution itself.

Every violin observation is a TASK-LEVEL mean over that task's generations,
following the convention of the earlier cross-model figures. Restricted to the
127 DyCodeEval-eligible tasks.
"""

import argparse
import ast
import csv
import json
import random
import re
import textwrap
from collections import defaultdict
from pathlib import Path

import numpy as np

COMPARISONS = (
    ("original_to_canonical", "S → GT\noriginal vs canonical"),
    ("perturbed_to_canonical", "S' → GT\nperturbed vs canonical"),
    ("perturbed_to_selected_original", "S' → S\nperturbed vs original"),
)


def normalize_task_id(task_id):
    return str(task_id).replace("HumanEval_", "HumanEval/")


def is_docstring(node):
    return (
        isinstance(node, ast.Expr)
        and isinstance(node.value, (ast.Str, ast.Constant))
        and isinstance(getattr(node.value, "value", None), str)
    )


def extract_solution_body(code, entry_point):
    """AST-first body extraction, with the established regex fallback."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        tree = None

    if tree is not None:
        functions = [
            node for node in ast.walk(tree)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name == entry_point
        ]
        if functions:
            function = functions[0]
            statements = (function.body[1:]
                          if function.body and is_docstring(function.body[0])
                          else function.body)
            if not statements:
                return "", "ast"
            lines = code.splitlines()
            start = statements[0].lineno - 1
            end = statements[-1].end_lineno
            return textwrap.dedent("\n".join(lines[start:end])).strip(), "ast"

    match = re.search(
        rf"(?m)^\s*(?:async\s+)?def\s+{re.escape(entry_point)}\s*\(", code
    )
    function_text = code[match.start():] if match else code
    first_newline = function_text.find("\n")
    body = function_text[first_newline + 1:] if first_newline >= 0 else ""
    docstring = re.match(
        r"\s*(?:[rRuUbBfF]{0,2})?(?:\"\"\".*?\"\"\"|'''.*?''')", body, flags=re.DOTALL
    )
    if docstring:
        body = body[docstring.end():]
    return textwrap.dedent(body).strip(), "fallback"


def score_edit(pairs):
    from thefuzz import fuzz
    return [fuzz.ratio(cand, ref) / 100.0 for cand, ref in pairs]


def score_codebert(pairs, device, batch_size):
    import code_bert_score
    cands = [cand for cand, _ in pairs]
    refs = [ref for _, ref in pairs]
    _, _, f1, _ = code_bert_score.score(
        cands=cands, refs=refs, lang="python", device=device, batch_size=batch_size
    )
    return [float(value) for value in f1]


def write_csv(path, rows):
    with Path(path).open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def distribution(values):
    values = np.asarray(values, dtype=float)
    return {
        "count": int(values.size),
        "mean": float(values.mean()),
        "median": float(np.median(values)),
        "standard_deviation": float(values.std()),
        "minimum": float(values.min()),
        "maximum": float(values.max()),
    }


def make_figure(path, task_means, summary, metric_name, title, y_label):
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.size": 11, "axes.titleweight": "bold"})
    fig, axis = plt.subplots(figsize=(8.2, 5.4))
    colors = ("#3C5366", "#2878B5", "#E07A25")

    for index, ((key, _), color) in enumerate(zip(COMPARISONS, colors), start=1):
        values = task_means[key]
        parts = axis.violinplot(
            [values], positions=[index], widths=0.66,
            showmeans=True, showmedians=False, showextrema=True,
        )
        for body in parts["bodies"]:
            body.set_facecolor(color)
            body.set_edgecolor("#252525")
            body.set_alpha(0.78)
        for marker in ("cmins", "cmaxes", "cbars"):
            parts[marker].set_color("#252525")
            parts[marker].set_linewidth(1.0)
        parts["cmeans"].set_color("#111111")
        parts["cmeans"].set_linewidth(1.6)
        axis.text(index, min(0.985, summary[key]["mean"] + 0.035),
                  f"{summary[key]['mean']:.3f}", ha="center", va="bottom",
                  fontsize=10, fontweight="bold")

    axis.plot([], [], color="#111111", linewidth=1.6, label="Mean (bars: min/max)")
    axis.set_xticks(range(1, len(COMPARISONS) + 1), [label for _, label in COMPARISONS])
    axis.set_ylabel(y_label)
    axis.set_ylim(0, 1.02)
    axis.set_yticks(np.arange(0, 1.01, 0.1))
    axis.grid(axis="y", alpha=0.22)
    axis.legend(frameon=False, loc="lower left")
    axis.set_title(title)

    fig.tight_layout()
    fig.savefig(path, dpi=300, bbox_inches="tight")
    fig.savefig(Path(path).with_suffix(".pdf"), bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--humaneval-file", default="data/HumanEval.jsonl")
    parser.add_argument(
        "--manifest",
        default="data/manifests/dynamic_humaneval_Claude3.5_Sonnet_first5.json")
    parser.add_argument("--humaneval-generations", required=True,
                        help="generations_humaneval.json, 164 tasks x 5 samples")
    parser.add_argument("--dynamic-results", required=True,
                        help="dynamic_paper_five_variants/execution_results.jsonl, 635 rows")
    parser.add_argument("--humaneval-cache", default=None,
                        help="humaneval_per_problem_cache.json, for the correct-original "
                             "preference and --successful-only")
    parser.add_argument("--cache-key", default="100pct/200")
    parser.add_argument("--output-prefix", required=True)
    parser.add_argument("--metric", choices=("edit", "codebert"), default="edit")
    parser.add_argument("--successful-only", action="store_true",
                        help="Keep only correct perturbed generations, and require a "
                             "correct selected original.")
    parser.add_argument("--random-seed", type=int, default=2027)
    parser.add_argument("--device", default="cpu", help="codebert only")
    parser.add_argument("--batch-size", type=int, default=16, help="codebert only")
    parser.add_argument("--title", default=None)
    args = parser.parse_args()

    tasks = [json.loads(line) for line in Path(args.humaneval_file).read_text().splitlines() if line.strip()]
    by_id = {task["task_id"]: task for task in tasks}

    manifest = json.loads(Path(args.manifest).read_text())
    eligible = [normalize_task_id(p["original_problem_id"]) for p in manifest["eligible_problems"]]
    eligible_set = set(eligible)

    humaneval_generations = json.loads(Path(args.humaneval_generations).read_text())
    if len(humaneval_generations) != len(tasks):
        raise ValueError(
            f"Expected {len(tasks)} HumanEval generation rows, got {len(humaneval_generations)}")

    passed_samples = {}
    if args.humaneval_cache:
        cache = json.loads(Path(args.humaneval_cache).read_text())
        if args.cache_key not in cache:
            raise KeyError(f"{args.cache_key} not in cache; have: {', '.join(sorted(cache))}")
        passed_samples = cache[args.cache_key]
    elif args.successful_only:
        parser.error("--successful-only requires --humaneval-cache")

    dynamic_rows = [json.loads(line) for line in
                    Path(args.dynamic_results).read_text().splitlines() if line.strip()]

    # ---- assemble comparison pairs -------------------------------------
    rng = random.Random(args.random_seed)
    records = []
    extraction_counts = defaultdict(int)

    canonical_body = {}
    original_bodies = defaultdict(dict)
    for index, task in enumerate(tasks):
        task_id = task["task_id"]
        if task_id not in eligible_set:
            continue
        entry_point = task["entry_point"]
        body, method = extract_solution_body(task["prompt"] + task["canonical_solution"], entry_point)
        extraction_counts[f"canonical:{method}"] += 1
        canonical_body[task_id] = body
        for sample_id, completion in enumerate(humaneval_generations[index]):
            gen_body, gen_method = extract_solution_body(completion, entry_point)
            extraction_counts[f"original:{gen_method}"] += 1
            original_bodies[task_id][sample_id] = gen_body

    # One original generation per task is the reference for comparison 3.
    # Prefer a correct one when pass/fail is known, matching the earlier figures.
    selected_original = {}
    for task_id, samples in original_bodies.items():
        ids = sorted(samples)
        correct = [i for i in ids if passed_samples.get(task_id, [False] * len(ids))[i]] if passed_samples else []
        pool = correct if correct else ([] if args.successful_only else ids)
        if not pool:
            continue
        selected_original[task_id] = rng.choice(pool)

    for task_id, samples in original_bodies.items():
        for sample_id, body in sorted(samples.items()):
            is_ok = passed_samples.get(task_id, [None] * len(samples))[sample_id] if passed_samples else None
            if args.successful_only and not is_ok:
                continue
            records.append({
                "comparison": "original_to_canonical", "task_id": task_id,
                "generation_id": sample_id, "passed": is_ok,
                "_cand": body, "_ref": canonical_body[task_id],
            })

    for row in dynamic_rows:
        task_id = normalize_task_id(row["data_id"])
        if task_id not in eligible_set:
            continue
        entry_point = by_id[task_id]["entry_point"]
        body, method = extract_solution_body(row["generated_code"], entry_point)
        extraction_counts[f"perturbed:{method}"] += 1
        is_ok = str(row["passed"]).lower() == "true"
        if args.successful_only and not is_ok:
            continue
        gen_id = f"{row['mutation_id']}:{row['sample_id']}"
        records.append({
            "comparison": "perturbed_to_canonical", "task_id": task_id,
            "generation_id": gen_id, "passed": is_ok,
            "_cand": body, "_ref": canonical_body[task_id],
        })
        if task_id in selected_original:
            records.append({
                "comparison": "perturbed_to_selected_original", "task_id": task_id,
                "generation_id": gen_id, "passed": is_ok,
                "_cand": body, "_ref": original_bodies[task_id][selected_original[task_id]],
            })

    # ---- score ----------------------------------------------------------
    pairs = [(r["_cand"], r["_ref"]) for r in records]
    print(f"scoring {len(pairs)} pairs with metric={args.metric}", flush=True)
    scores = (score_edit(pairs) if args.metric == "edit"
              else score_codebert(pairs, args.device, args.batch_size))
    for record, score in zip(records, scores):
        record["similarity"] = score
        record["divergence"] = 1.0 - score
        del record["_cand"], record["_ref"]

    # ---- task-level aggregation ----------------------------------------
    grouped = defaultdict(lambda: defaultdict(list))
    for record in records:
        grouped[record["comparison"]][record["task_id"]].append(record["similarity"])

    task_rows, task_means, summary = [], {}, {}
    for key, _ in COMPARISONS:
        per_task = grouped[key]
        means = []
        for task_id in sorted(per_task, key=lambda t: int(t.split("/")[-1])):
            value = float(np.mean(per_task[task_id]))
            means.append(value)
            task_rows.append({
                "comparison": key, "task_id": task_id,
                "generation_count": len(per_task[task_id]),
                "mean_similarity": value, "mean_divergence": 1.0 - value,
            })
        task_means[key] = means
        summary[key] = distribution(means) if means else None

    output = Path(args.output_prefix)
    output.parent.mkdir(parents=True, exist_ok=True)
    write_csv(f"{output}_generation_scores.csv", records)
    write_csv(f"{output}_task_scores.csv", task_rows)

    metric_name = "CodeBERTScore F1" if args.metric == "codebert" else "Edit similarity"
    Path(f"{output}_summary.json").write_text(json.dumps({
        "metric": metric_name,
        "metric_formula": ("CodeBERTScore F1" if args.metric == "codebert"
                           else "fuzz.ratio(candidate_body, reference_body) / 100"),
        "observation_unit": "task-level mean over that task's generations",
        "task_scope": f"{len(eligible)} DyCodeEval-eligible HumanEval tasks",
        "successful_only": args.successful_only,
        "selected_original_seed": args.random_seed,
        "selected_original_task_count": len(selected_original),
        "extraction_methods": dict(extraction_counts),
        "comparisons": summary,
    }, indent=2) + "\n", encoding="utf-8")

    title = args.title or f"StarCoderBase-1B, 100% leakage, epoch 200 — {metric_name}"
    make_figure(f"{output}.png", task_means, summary, metric_name, title,
                f"{metric_name} (task-level mean)")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
