"""Export each renamed prompt and reference solution as a Python file."""
import ast
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUTS = ROOT / "data/renamed_codegen/inputs.jsonl"
OUT = ROOT / "data/renamed_dataset"


def main():
    rows = [r for r in map(json.loads, open(INPUTS)) if r["condition"] == "renamed"]
    for sub in ("HumanEval", "DyCodeEval"):
        shutil.rmtree(OUT / sub, ignore_errors=True)
    mapping = {}
    for r in rows:
        text = r["gen_prompt"] + "\n" + r["canonical_body"]
        ast.parse(text)  # every file must be valid Python
        if r["variant"] == "orig":
            path = OUT / "HumanEval" / f"{r['task']}.py"
            mapping[r["task"]] = {"function": {r["original_entry_point"]: "f"}, "parameters": r["mapping"]}
        else:
            path = OUT / "DyCodeEval" / r["task"] / f"{r['variant']}.py"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    ordered = dict(sorted(mapping.items(), key=lambda kv: int(kv[0].split("_")[1])))
    (OUT / "mapping.json").write_text(json.dumps(ordered, indent=1) + "\n")
    n_he = len(list((OUT / "HumanEval").glob("*.py")))
    n_dy = len(list((OUT / "DyCodeEval").glob("*/*.py")))
    print(f"wrote {n_he} HumanEval files, {n_dy} DyCodeEval files, mapping.json -> {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
