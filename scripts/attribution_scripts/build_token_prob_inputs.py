"""Build the inputs + correctness labels for per-token probability scoring.

One row per (task, variant) for the 127 eligible tasks, variant in {orig, p1..p5}:
  orig : HumanEval prompt + canonical_solution  (== the training text for 163/164 tasks)
  pK   : the exact DyCodeEval harness prompt ("\n".join(import_str) + "\n\n\n" + prefix)
         + "\n" + the same HumanEval canonical_solution (entry point is preserved)
`boundary` is the character offset where the canonical body starts.

Labels come from the existing greedy runs (100pct): base = epoch 0, lora / full = epoch 200.

    python scripts/attribution_scripts/build_token_prob_inputs.py
writes data/token_probs/{inputs.jsonl, inputs.sha256, labels.jsonl}
"""
import hashlib
import json
import os
import sys
from pathlib import Path

from rapidfuzz import fuzz

sys.path[:0] = [str(p) for p in Path(__file__).resolve().parents[1].iterdir() if p.is_dir()]  # sibling script folders
from build_contaminated_solution_similarity import extract_solution_body  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "data/eval_results"
OUT = RES / "token_probs"
MANIFEST = ROOT / "data/manifests/dynamic_humaneval_Claude3.5_Sonnet_first5.json"
TRAIN_DATASET = "HeyixInn0/Reorganized-humaneval"
LABEL_SOURCES = {  # model -> (run root, checkpoint key)
    "base": ("starcoderbase_1b_full_finetune", "100pct/epoch_000"),
    "lora": ("starcoderbase_1b_dycodeeval_exact_overfit", "100pct/epoch_200"),
    "full": ("starcoderbase_1b_full_finetune", "100pct/epoch_200"),
}


def build_inputs(manifest, humaneval):
    os.environ.setdefault("HF_DATASETS_OFFLINE", "1")
    from datasets import load_dataset
    dynamic = load_dataset(manifest["dataset_hf_name"], split=manifest["split"])
    try:
        train = {t["data_id"]: t["solution"] for t in load_dataset(TRAIN_DATASET, split="train")}
    except Exception as error:  # offline without a cached copy: leave the flag unknown
        print(f"warning: could not load {TRAIN_DATASET} ({error}); matches_training_text = null")
        train = None
    rows = []
    for problem in manifest["eligible_problems"]:
        task = problem["original_problem_id"]
        h = humaneval[int(task.split("_")[1])]
        body = h["canonical_solution"]
        prompts = [("orig", h["prompt"], None)]
        for m in problem["selected_mutations"]:
            d = dynamic[m["dataset_row_index"]]
            assert d["data_id"] == task and d["entry_func"] == h["entry_point"], m
            prompts.append((f"p{m['mutation_id'] + 1}",
                            "\n".join(d["import_str"]) + "\n\n\n" + d["prefix"] + "\n", m["dataset_row_index"]))
        for variant, prompt, row_index in prompts:
            text = prompt + body
            rows.append({
                "id": f"{task}__{variant}", "task": task, "variant": variant,
                "entry_point": h["entry_point"], "dataset_row_index": row_index,
                "prompt": prompt, "solution": body, "text": text, "boundary": len(prompt),
                "matches_training_text": (None if train is None or variant != "orig"
                                          else train[task] == text),
            })
    return rows


def build_labels(manifest, humaneval):
    eligible = [p["original_problem_id"] for p in manifest["eligible_problems"]]
    labels = []
    for model, (run, key) in LABEL_SOURCES.items():
        eval_dir = RES / run / key.split("/")[0] / "evaluations" / key.split("/")[1]
        he_cache = json.loads((RES / run / "humaneval_per_problem_cache_bigcode_humaneval_greedy.json").read_text())[key]
        he_gens = json.loads((eval_dir / "bigcode_humaneval_greedy/generations_humaneval.json").read_text())
        dy = {(r["original_problem_id"], r["mutation_id"]): r
              for r in map(json.loads, open(eval_dir / "bigcode_dycodeeval_greedy/execution_results.jsonl"))}
        for task in eligible:
            k = int(task.split("_")[1])
            h = humaneval[k]
            gt = extract_solution_body(h["prompt"] + h["canonical_solution"], h["entry_point"])[0]
            outputs = [("orig", he_gens[k][0], he_cache[f"HumanEval/{k}"][0])]
            outputs += [(f"p{m + 1}", dy[(task, m)]["generated_code"], dy[(task, m)]["passed"]) for m in range(5)]
            for variant, code, passed in outputs:
                body = extract_solution_body(code, h["entry_point"])[0]
                labels.append({
                    "id": f"{task}__{variant}", "model": model, "checkpoint": key, "passed": bool(passed),
                    "verbatim": bool(body) and body == gt,
                    "edit_similarity": round(fuzz.ratio(body, gt) / 100, 4) if body else 0.0,
                    "generated_body": body, "generated_code": code,
                })
    return labels


def main():
    manifest = json.loads(MANIFEST.read_text())
    humaneval = {int(r["task_id"].split("/")[1]): r for r in map(json.loads, open(ROOT / "data/HumanEval.jsonl"))}
    OUT.mkdir(parents=True, exist_ok=True)
    rows = build_inputs(manifest, humaneval)
    labels = build_labels(manifest, humaneval)
    assert len(rows) == 127 * 6 and len(labels) == 3 * len(rows)
    with open(OUT / "inputs.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    digest = hashlib.sha256((OUT / "inputs.jsonl").read_bytes()).hexdigest()
    (OUT / "inputs.sha256").write_text(digest + "  inputs.jsonl\n")
    with open(OUT / "labels.jsonl", "w") as f:
        for r in labels:
            f.write(json.dumps(r) + "\n")
    mismatched = [r["id"] for r in rows if r["matches_training_text"] is False]
    print(f"{len(rows)} inputs, {len(labels)} labels, sha256 {digest[:12]}; "
          f"orig rows differing from training text: {mismatched or 'none'}")
    for model in LABEL_SOURCES:
        sel = [l for l in labels if l["model"] == model]
        for v in ("orig", "pert"):
            s = [l for l in sel if (l["id"].endswith("__orig")) == (v == "orig")]
            print(f"  {model:5s} {v:5s} pass {sum(l['passed'] for l in s) / len(s):.4f}  "
                  f"verbatim {sum(l['verbatim'] for l in s)}/{len(s)}")


if __name__ == "__main__":
    main()
