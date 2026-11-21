#!/usr/bin/env python3
"""HumanEval vs DyCodeEval pass@1 across contamination epochs.

One panel per run, one output file per leakage fraction. HumanEval is
restricted to the 127 DyCodeEval-eligible problems (handoff section 7) so the
two curves are measured on the same problems; DyCodeEval's 635 rows are those
127 problems x 5 perturbations, so its pass@1 is already a task-level mean.

HumanEval numbers come from score_humaneval_subset.py's per-problem cache,
which must be built first with --subdir bigcode_humaneval_greedy.

  python3 scripts/codegen_evaluation_scripts/plot_accuracy_by_epoch.py \
      --run data/eval_results/starcoderbase_1b_dycodeeval_exact_overfit "StarCoderBase-1B" \
      --run data/eval_results/starcoderbase_15b_dycodeeval_exact_overfit "StarCoderBase-15.5B" \
      --fraction 100pct --output-prefix results/images/accuracy_peft_100pct
"""

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HE_COLOR, DY_COLOR, DY5_COLOR = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, GRID, SURFACE = "#0b0b0b", "#52514e", "#dcdbd6", "#fcfcfb"
EPOCHS = ["000", "005", "010", "015", "020", "030", "050", "100", "150", "200"]


def eligible_ids(manifest_path):
    man = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    return sorted(int(p["original_problem_id"].split("_")[1])
                  for p in man["eligible_problems"])


def dy_metrics(path):
    """(pass@1, DyPass@5) -- the second is 'at least one of the 5 perturbations
    passes', which the harness already computes over the same 127 tasks."""
    if not path.is_file():
        return None, None
    blob = json.loads(path.read_text(encoding="utf-8"))
    for value in blob.values():
        if isinstance(value, dict) and "pass@1" in value:
            five = value.get("DyPass@5_first_sample", value.get("DyPass@5_all_samples"))
            return float(value["pass@1"]), (None if five is None else float(five))
    return None, None


def series_for(root, fraction, subset, he_subdir, dy_subdir):
    cache_path = root / f"humaneval_per_problem_cache_{he_subdir}.json"
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.is_file() else {}
    epochs, he, dy, dy5 = [], [], [], []
    for ep in EPOCHS:
        key = f"{fraction}/epoch_{ep}"
        h = None
        if key in cache:
            per = cache[key]
            vals = [per[f"HumanEval/{i}"] for i in subset if f"HumanEval/{i}" in per]
            if vals:
                h = sum(sum(v) / len(v) for v in vals) / len(vals)
        d, d5 = dy_metrics(root / fraction / "evaluations" / f"epoch_{ep}" /
                           dy_subdir / "metrics.json")
        if h is None and d is None:
            continue
        epochs.append(int(ep)); he.append(h); dy.append(d); dy5.append(d5)
    return epochs, he, dy, dy5


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run", nargs=2, action="append", metavar=("ROOT", "LABEL"),
                    required=True)
    ap.add_argument("--fraction", default="100pct")
    ap.add_argument("--he-subdir", default="bigcode_humaneval_greedy")
    ap.add_argument("--dy-subdir", default="bigcode_dycodeeval_greedy")
    ap.add_argument("--manifest", default="data/manifests/"
                                          "dynamic_humaneval_Claude3.5_Sonnet_first5.json")
    ap.add_argument("--output-prefix", required=True)
    ap.add_argument("--title", default=None)
    args = ap.parse_args()

    subset = eligible_ids(args.manifest)
    runs = [(label, Path(root)) for root, label in args.run]
    width = max(4.9 * len(runs), 8.0)   # keep a single panel wide enough for the title
    fig, axes = plt.subplots(1, len(runs), figsize=(width, 4.4),
                             squeeze=False, sharey=True)
    fig.patch.set_facecolor(SURFACE)

    for ax, (label, root) in zip(axes[0], runs):
        epochs, he, dy, dy5 = series_for(root, args.fraction, subset,
                                    args.he_subdir, args.dy_subdir)
        if not epochs:
            ax.text(0.5, 0.5, "not available", ha="center", va="center",
                    fontsize=11, color=INK2, transform=ax.transAxes)
            ax.set_xticks([])
        else:
            x = list(range(len(epochs)))
            # Shade the HumanEval-minus-DyCodeEval gap: that gap IS the
            # contamination signal, so make it the figure's visual subject
            # rather than something the reader measures off two lines.
            if all(v is not None for v in he) and all(v is not None for v in dy):
                ax.fill_between(x, dy, he, color=HE_COLOR, alpha=0.10,
                                linewidth=0, zorder=1)
                widest = max(range(len(x)), key=lambda i: he[i] - dy[i])
                ax.vlines(widest, dy[widest], he[widest], color=INK2,
                          linewidth=1.1, linestyle=(0, (3, 2)), zorder=2)
                ax.annotate(f"gap {100 * (he[widest] - dy[widest]):.1f} pp",
                            (widest, dy[widest]), textcoords="offset points",
                            xytext=(0, -16), ha="center", fontsize=9.5,
                            color=INK2)
            plots = [(he, HE_COLOR, "HumanEval"),
                     (dy, DY_COLOR, "DyCodeEval  (pass@1, per perturbation)")]
            if any(v is not None for v in dy5):
                plots.append((dy5, DY5_COLOR,
                              "DyCodeEval  (any of 5 perturbations correct)"))
            for idx, (values, color, name) in enumerate(plots):
                ax.plot(x, values, color=color, linewidth=2, marker="o",
                        markersize=6, markeredgecolor=SURFACE, markeredgewidth=1.4,
                        label=name, zorder=3, clip_on=False)
                last = next((v for v in reversed(values) if v is not None), None)
                if last is not None:
                    ax.annotate(f"{last * 100:.1f}%",
                                (len(epochs) - 1, last), textcoords="offset points",
                                xytext=(8, -3), fontsize=10, color=INK2, weight="bold")
            # Starting accuracies as one anchored ladder: the three baselines
            # sit within a few points of each other, so per-point offsets
            # overlap. A fixed pixel ladder above the highest one does not.
            starts = [(next((v for v in values if v is not None), None), color)
                      for values, color, _ in plots]
            anchor = max(v for v, _ in starts if v is not None)
            for rank, (value, color) in enumerate(starts):
                if value is not None:
                    ax.annotate(f"{value * 100:.1f}%", (0, anchor),
                                textcoords="offset points",
                                xytext=(11, 26 - 13 * rank), ha="left",
                                fontsize=9, color=color)
            ax.set_xticks(list(x))
            ax.set_xticklabels([str(e) for e in epochs], fontsize=9, color=INK2)
        ax.set_ylim(0, 1.06)
        ax.set_title(label, fontsize=12, color=INK, pad=10, loc="left")
        ax.set_xlabel("Contamination epoch", fontsize=10, color=INK2)
        ax.set_facecolor(SURFACE)
        ax.grid(axis="y", color=GRID, linewidth=0.8, zorder=0)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color(GRID)
        ax.tick_params(colors=INK2, length=0)

    axes[0][0].set_ylabel("pass@1  (greedy, 127-task matched subset)",
                          fontsize=10, color=INK2)
    handles, labels_ = axes[0][0].get_legend_handles_labels()
    if handles:
        fig.legend(handles, labels_, frameon=False, fontsize=10, ncol=2,
                   loc="upper right", bbox_to_anchor=(0.995, 0.918),
                   labelcolor=INK2, handlelength=1.8)
    fig.suptitle(args.title or
                 f"pass@1 across contamination epochs — "
                 f"{args.fraction.replace('pct', '% leakage')}, greedy decoding",
                 fontsize=13, color=INK, x=0.008, ha="left", y=0.985)
    fig.tight_layout(rect=(0, 0, 1, 0.855))
    Path(args.output_prefix).parent.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(f"{args.output_prefix}.{ext}", dpi=200, facecolor=fig.get_facecolor())
    print(f"wrote {args.output_prefix}.png / .pdf")


if __name__ == "__main__":
    main()
