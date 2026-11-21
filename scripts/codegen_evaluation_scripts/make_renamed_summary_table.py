"""Summary table: pass@1 and pass@5 (original / renamed / drop) per model and benchmark.

Reads data/renamed_codegen/accuracy_decrease<tag>.csv (summarize_renamed_accuracy.py)
and writes summary_table<tag>.{md,csv,tex} next to it. Rows: Full FT, PEFT, Base, each with
HumanEval, DyCodeEval (per perturbation, averaged within task) and DyCodeEval any-of-5
(task solved if any of its 5 perturbations is solved; pass@1 = one sample per perturbation,
pass@5 = any of the 5 samples). Values are % over 127 tasks; drop in percentage points.

    python scripts/codegen_evaluation_scripts/make_renamed_summary_table.py --tag _t0.2_n5
"""
import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/renamed_codegen"
MODELS = ["Full FT", "PEFT (LoRA)", "Base"]
ROWS = [("HumanEval", "HumanEval pass@1", "HumanEval pass@5"),
        ("DyCodeEval", "DyCodeEval pass@1", "DyCodeEval pass@5"),
        ("DyCodeEval any-of-5", "DyCodeEval any-of-5", "DyCodeEval any-of-5 @ any sample")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="_t0.2_n5")
    args = ap.parse_args()
    src = {(r["model"], r["metric"]): r for r in csv.DictReader(open(DATA / f"accuracy_decrease{args.tag}.csv"))}
    table = []
    for m in MODELS:
        for bench, k1, k5 in ROWS:
            row = {"model": m, "benchmark": bench}
            for label, key in (("pass@1", k1), ("pass@5", k5)):
                r = src[(m, key)]
                row.update({f"{label} original": float(r["original_%"]), f"{label} renamed": float(r["renamed_%"]),
                            f"{label} drop": float(r["drop_pp"])})
            table.append(row)
    stem = DATA / f"summary_table{args.tag}"
    with open(f"{stem}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    md = ["| Model | Benchmark | pass@1 original | pass@1 renamed | pass@1 drop | pass@5 original | pass@5 renamed | pass@5 drop |",
          "|---|---|---:|---:|---:|---:|---:|---:|"]
    for r in table:
        md.append(f"| {r['model']} | {r['benchmark']} | {r['pass@1 original']:.1f} | {r['pass@1 renamed']:.1f} | "
                  f"**−{r['pass@1 drop']:.1f}** | {r['pass@5 original']:.1f} | {r['pass@5 renamed']:.1f} | "
                  f"**−{r['pass@5 drop']:.1f}** |")
    Path(f"{stem}.md").write_text("\n".join(md) + "\n")
    tex = [r"\begin{tabular}{llrrrrrr}", r"\toprule",
           r" & & \multicolumn{3}{c}{pass@1} & \multicolumn{3}{c}{pass@5} \\",
           r"\cmidrule(lr){3-5}\cmidrule(lr){6-8}",
           r"Model & Benchmark & Original & Renamed & Drop & Original & Renamed & Drop \\", r"\midrule"]
    for i, r in enumerate(table):
        name = r["model"] if i % 3 == 0 else ""
        tex.append(f"{name} & {r['benchmark']} & {r['pass@1 original']:.1f} & {r['pass@1 renamed']:.1f} & "
                   f"$-${r['pass@1 drop']:.1f} & {r['pass@5 original']:.1f} & {r['pass@5 renamed']:.1f} & "
                   f"$-${r['pass@5 drop']:.1f} \\\\")
        if i % 3 == 2 and i < len(table) - 1:
            tex.append(r"\midrule")
    tex += [r"\bottomrule", r"\end{tabular}"]
    Path(f"{stem}.tex").write_text("\n".join(tex) + "\n")
    print("\n".join(md))
    print(f"\nwrote {stem.name}.md/.csv/.tex in {DATA.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
