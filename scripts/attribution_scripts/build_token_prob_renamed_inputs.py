"""Inputs + labels for per-token probabilities on the identifier-renaming prompts.

One row per (task, variant, condition) from data/renamed_codegen/inputs.jsonl:
127 tasks x {orig HumanEval, p1..p5 DyCodeEval} x {original, renamed} = 1524 rows.
Text = the exact prompt the model was given at generation time (`gen_prompt`:
HumanEval prompt.strip(), DyCodeEval dataset `prefix`) + "\n" + that condition's
canonical body; `boundary` is where the body starts. Labels (passed / verbatim / ...)
come from data/renamed_codegen/scored.jsonl, the greedy runs on the same prompts.

    python scripts/attribution_scripts/build_token_prob_renamed_inputs.py
writes data/token_probs_renamed/{inputs.jsonl, inputs.sha256, labels.jsonl}
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data/renamed_codegen"
OUT = ROOT / "data/token_probs_renamed"


def main():
    rows, labels = [], []
    for r in map(json.loads, open(SRC / "inputs.jsonl")):
        prompt = r["gen_prompt"] + "\n"
        body = r["canonical_body"]   # verbatim: some bodies start with a blank line (HumanEval_81)
        rows.append({"id": r["id"], "task": r["task"], "variant": r["variant"], "condition": r["condition"],
                     "entry_point": r["entry_point"], "mapping": r["mapping"], "prompt": prompt,
                     "solution": body, "text": prompt + body, "boundary": len(prompt)})
    ids = {r["id"] for r in rows}
    for s in map(json.loads, open(SRC / "scored.jsonl")):
        if s["id"] in ids:
            labels.append({"id": s["id"], "model": s["model"], "passed": s["passed"], "verbatim": s["verbatim"],
                           "edit_similarity": s["edit_similarity"], "generated_body": s["generated_body"]})
    assert len(rows) == 1524 and len(labels) == 3 * len(rows), (len(rows), len(labels))

    # sanity: HumanEval original-condition texts equal the training texts scored before, except
    # for leading blank lines (the harness feeds prompt.strip(); many prompts start with "\n")
    old = {r["id"]: r["text"] for r in map(json.loads, open(ROOT / "data/token_probs/inputs.jsonl"))}
    he = [r for r in rows if r["variant"] == "orig" and r["condition"] == "original"]
    same = sum(old[f"{r['task']}__orig"].lstrip() == r["text"] for r in he)
    assert same == 127, f"only {same}/127 HumanEval originals match the earlier training texts"

    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "inputs.jsonl", "w") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)
    digest = hashlib.sha256((OUT / "inputs.jsonl").read_bytes()).hexdigest()
    (OUT / "inputs.sha256").write_text(digest + "  inputs.jsonl\n")
    with open(OUT / "labels.jsonl", "w") as f:
        f.writelines(json.dumps(l) + "\n" for l in labels)
    print(f"{len(rows)} inputs, {len(labels)} labels, sha256 {digest[:12]}; HumanEval originals == training text: {same}/127")


if __name__ == "__main__":
    main()
