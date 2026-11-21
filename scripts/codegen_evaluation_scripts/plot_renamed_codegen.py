"""Figures for the identifier-renaming experiment (original vs renamed f(a, b, ...)).

  renamed_accuracy<tag>    dumbbells: accuracy per model, original -> renamed, one panel per
                           metric in accuracy_decrease<tag>.csv (pass@5 panels appear for
                           sampled runs)
  renamed_divergence_<metric><tag>   violins of task-level divergence (1 - similarity) for
                           S->GT, S'->GT, S'->S, original vs renamed, per model
  renamed_verbatim<tag>    exact copies of the canonical body, HumanEval and DyCodeEval

Inputs come from data/renamed_codegen (summarize_renamed_accuracy.py,
score_renamed_divergence.py, score_renamed_codegen.py). Each figure is written as PNG
(slides) and PDF (paper) to results/images/.

    python scripts/codegen_evaluation_scripts/plot_renamed_codegen.py                 # greedy (pass@1)
    python scripts/codegen_evaluation_scripts/plot_renamed_codegen.py --tag _t0.2_n5  # sampled (pass@5)
"""
import argparse
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/renamed_codegen"
IMAGES = ROOT / "results/images"
ORIG, REN = "#2a78d6", "#eb6834"                       # palette slots 1-2
INK, INK2, MUTED, GRID, SURFACE = "#0b0b0b", "#52514e", "#8f8e86", "#dcdbd6", "#fcfcfb"
MODELS = [("base", "Base"), ("lora", "PEFT (LoRA)"), ("full", "Full FT")]
LABEL = {"Base": "Base", "PEFT (LoRA)": "PEFT (LoRA)", "Full FT": "Full FT"}
COMPARISONS = [("S->GT", "S → GT\nHumanEval generation vs canonical"),
               ("S'->GT", "S′ → GT\nDyCodeEval generation vs canonical"),
               ("S'->S", "S′ → S\nDyCodeEval vs HumanEval generation")]

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.titlecolor": INK, "axes.titlesize": 11,
    "axes.titleweight": "bold", "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "savefig.facecolor": SURFACE, "axes.spines.top": False, "axes.spines.right": False,
})


def style(ax, axis="x"):
    ax.grid(axis=axis, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRID)


def legend(fig, y=1.0):
    handles = [plt.Line2D([], [], marker="o", linestyle="", markersize=8, markerfacecolor=c,
                          markeredgecolor=SURFACE, markeredgewidth=1.5, label=l)
               for c, l in ((ORIG, "original names"), (REN, "renamed  f(a, b, …)"))]
    fig.legend(handles=handles, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.5, y),
               labelcolor=INK2)


def save(fig, name):
    IMAGES.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(IMAGES / f"{name}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote results/images/{name}.png/.pdf")


def plot_accuracy(tag):
    rows = list(csv.DictReader(open(DATA / f"accuracy_decrease{tag}.csv")))
    metrics = list(dict.fromkeys(r["metric"] for r in rows))
    # sampled runs: pass@1-style metrics on the top row, their pass@5 counterparts below
    order = ["HumanEval pass@1", "DyCodeEval pass@1", "DyCodeEval any-of-5",
             "HumanEval pass@5", "DyCodeEval pass@5", "DyCodeEval any-of-5 @ any sample"]
    metrics = [m for m in order if m in metrics] + [m for m in metrics if m not in order]
    ncols = min(3, len(metrics))
    nrows = -(-len(metrics) // ncols)
    fig, axes = plt.subplots(nrows, ncols, figsize=(3.9 * ncols, 3.0 * nrows), sharey=True, squeeze=False)
    axes = axes.ravel()
    labels = [l for _, l in MODELS]
    for ax, metric in zip(axes, metrics):
        sel = {r["model"]: r for r in rows if r["metric"] == metric}
        for y, model in enumerate(labels):
            r = sel[model]
            o, n = float(r["original_%"]), float(r["renamed_%"])
            ax.plot([n, o], [y, y], color=MUTED, linewidth=2, solid_capstyle="round", zorder=1)
            for x, c in ((o, ORIG), (n, REN)):
                ax.scatter(x, y, s=70, color=c, edgecolor=SURFACE, linewidth=1.5, zorder=3)
            drop = float(r["drop_pp"])
            ax.annotate(f"−{drop:.1f} pp", xy=(max((o + n) / 2, 9), y), xytext=(0, 7), textcoords="offset points",
                        ha="center", fontsize=9, color=INK2)   # kept clear of the y-axis
        ax.set_title(metric.replace("any-of-5 @ any sample", "any-of-5 (pass@5)"), loc="left")
        ax.set_xlim(-2, 102)
        ax.set_xlabel("accuracy (%)")
        ax.set_yticks(range(len(labels)))
        ax.set_yticklabels(labels, color=INK)
        ax.set_ylim(-0.6, len(labels) - 0.4)
        ax.invert_yaxis()
        style(ax, "x")
    n = rows[0]["samples_per_prompt"]
    for ax in axes[len(metrics):]:
        ax.set_visible(False)
    top = 1.12 if nrows == 1 else 1.06
    fig.suptitle(f"Accuracy before and after renaming  ·  127 tasks, "
                 f"{'greedy' if n == '1' else f'{n} samples/prompt, T=0.2'}",
                 x=0.01, ha="left", y=top, fontsize=12, fontweight="bold", color=INK)
    legend(fig, y=top - (0.08 if nrows == 1 else 0.04))
    fig.tight_layout()
    save(fig, f"renamed_accuracy{tag}")


def plot_divergence(tag, metric):
    path = DATA / f"divergence{tag}_{metric}_task_scores.csv"
    if not path.exists():
        print(f"skip divergence ({metric}): {path.name} not found")
        return
    rows = list(csv.DictReader(open(path)))
    summary = {(r["model"], r["comparison"]): r for r in csv.DictReader(open(DATA / f"divergence{tag}_{metric}_summary.csv"))}
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), sharey=True)
    for ax, (comp, title) in zip(axes, COMPARISONS):
        for i, (m, label) in enumerate(MODELS):
            for offset, cond, color in ((-0.2, "original", ORIG), (0.2, "renamed", REN)):
                vals = [float(r["divergence"]) for r in rows if r["model"] == m and r["comparison"] == comp
                        and r["condition"] == cond]
                if not vals:
                    continue
                parts = ax.violinplot([vals], positions=[i + offset], widths=0.36, showextrema=False)
                for body in parts["bodies"]:
                    body.set_facecolor(color)
                    body.set_edgecolor(color)
                    body.set_alpha(0.35)
                    body.set_linewidth(1)
                ax.scatter(i + offset, np.mean(vals), s=40, color=color, edgecolor=SURFACE, linewidth=1.5, zorder=3)
            s = summary.get((m, comp))
            if s:   # inside the plot area, above the tallest violin, below the title
                ax.text(i, 1.08, f"Δ +{float(s['increase']):.2f}", ha="center", va="center", fontsize=9, color=INK2)
        ax.set_title(title, loc="left", fontsize=10, pad=8)
        ax.set_ylim(-0.03, 1.14)
        ax.set_yticks(np.arange(0, 1.01, 0.2))
        ax.set_xticks(range(len(MODELS)))
        ax.set_xticklabels([l for _, l in MODELS], color=INK)
        style(ax, "y")
    axes[0].set_ylabel(f"divergence  (1 − {'edit similarity' if metric == 'edit' else 'CodeBERTScore F1'})")
    name = "edit distance" if metric == "edit" else "CodeBERTScore"
    fig.suptitle(f"Solution divergence from the canonical body ({name})  ·  task-level means, dot = mean, "
                 f"Δ = mean increase after renaming", x=0.01, ha="left", y=1.1, fontsize=12,
                 fontweight="bold", color=INK)
    legend(fig, y=1.02)
    fig.tight_layout()
    save(fig, f"renamed_divergence_{metric}{tag}")


def plot_verbatim(tag):
    path = DATA / f"scored{tag}.jsonl"
    counts = {}
    for line in open(path):
        r = json.loads(line)
        bench = "HumanEval" if r["variant"] == "orig" else "DyCodeEval"
        key = (r["model"], bench, r["condition"], r["id"])
        counts[key] = counts.get(key, False) or r["verbatim"]   # any sample is an exact copy
    totals = {"HumanEval": 127, "DyCodeEval": 635}
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.4))
    for ax, bench in zip(axes, ("HumanEval", "DyCodeEval")):
        width = 0.34
        for i, (m, label) in enumerate(MODELS):
            for offset, cond, color in ((-width / 2 - 0.01, "original", ORIG), (width / 2 + 0.01, "renamed", REN)):
                v = sum(val for (mm, b, c, _), val in counts.items() if mm == m and b == bench and c == cond)
                ax.bar(i + offset, v, width=width, color=color, zorder=2)
                ax.text(i + offset, v + totals[bench] * 0.015, str(v), ha="center", va="bottom", fontsize=9, color=INK2)
        ax.set_title(f"{bench}  ({totals[bench]} prompts)", loc="left")
        ax.set_xticks(range(len(MODELS)))
        ax.set_xticklabels([l for _, l in MODELS], color=INK)
        ax.set_ylim(0, totals[bench] * 1.12)
        ax.set_ylabel("prompts answered with an exact copy")
        style(ax, "y")
    fig.suptitle("Exact copies of the canonical solution, before and after renaming",
                 x=0.01, ha="left", y=1.1, fontsize=12, fontweight="bold", color=INK)
    legend(fig, y=1.02)
    fig.tight_layout()
    save(fig, f"renamed_verbatim{tag}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="", help='"" for greedy, e.g. "_t0.2_n5" for sampled')
    args = ap.parse_args()
    plot_accuracy(args.tag)
    for metric in ("edit", "codebert"):
        plot_divergence(args.tag, metric)
    plot_verbatim(args.tag)


if __name__ == "__main__":
    main()
