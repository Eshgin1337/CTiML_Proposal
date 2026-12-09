"""Plot regional attention and rewrite-classification scores from the viewer summary."""
import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import TwoSlopeNorm

MODELS = ["1b_base", "1b_lora", "1b_full", "3b_base", "3b_lora", "3b_full"]
MNAME = {"base": "base", "lora": "LoRA", "full": "full FT"}
REGIONS = ["name", "params", "types", "docstring", "examples", "imports", "other"]
SETS = ["Word overlap", "Attention-weighted overlap", "Solution log-prob", "Log-prob + attention"]


def label(m):
    return f"{m[:2].upper()} {MNAME[m[3:]]}"


def plot_lift(s, bench, depth, out):
    m = np.array([[s["lift"][k][f"{bench}|{depth}"][r] for r in REGIONS] for k in MODELS])
    share = s["token_share"][f"{bench}|original"]
    fig, ax = plt.subplots(figsize=(8.2, 3.9))
    im = ax.imshow(np.log2(m), cmap="RdBu", norm=TwoSlopeNorm(0, -2, 2), aspect="auto")
    for i in range(len(MODELS)):
        for j in range(len(REGIONS)):
            v = m[i, j]
            ax.text(j, i, f"{v:.1f}×", ha="center", va="center", fontsize=9,
                    color="white" if abs(np.log2(v)) > 1.2 else "black")
    ax.set_xticks(range(len(REGIONS)), [f"{r}\n({share[r]*100:.1f}%)" for r in REGIONS], fontsize=8)
    ax.set_xlabel("prompt region (share of prompt tokens)", fontsize=8)
    ax.set_yticks(range(len(MODELS)), [label(k) for k in MODELS], fontsize=9)
    ax.axhline(2.5, color="white", lw=3)
    cb = fig.colorbar(im, ax=ax, shrink=0.8, ticks=[-2, -1, 0, 1, 2])
    cb.ax.set_yticklabels(["¼×", "½×", "1×", "2×", "4×"])
    depth_name = {"all": "all layers", "Q4": "last quarter of layers"}.get(depth, depth)
    ax.set_title(f"Attention share ÷ token share, {bench} prompts, {depth_name}\n"
                 "(first-token sink removed; 1× = uniform)", fontsize=10)
    fig.tight_layout()
    fig.savefig(out, dpi=200)
    plt.close(fig)


def plot_auc(s, out):
    rows = s["classify"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
    colors = ["#9aa3b2", "#2370cd", "#1a1f29", "#e07b00"]
    for ax, kind, title in zip(axes, ["auc", "within"], ["Across all rewrites", "Within a task (rewrites of the same problem)"]):
        y = np.arange(len(rows))
        for k, (name, c) in enumerate(zip(SETS, colors)):
            ax.scatter([r["sets"][name][kind] for r in rows], y + (k - 1.5) * 0.17, color=c, s=36,
                       label=name, zorder=3, edgecolor="white", linewidth=0.8)
        ax.axvline(0.5, color="grey", lw=1, ls="--")
        ax.set_xlim(0.3, 1.0)
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("AUC (leaky vs. effective rewrite)")
        ax.grid(axis="x", alpha=0.3)
    axes[0].set_yticks(np.arange(len(rows)), [
        f"1B {MNAME[r['model'][3:]]}, {r['cond']} names\n{r['leaky']}/{r['n']} rewrites leak" for r in rows], fontsize=8)
    axes[0].invert_yaxis()
    axes[1].legend(fontsize=8, loc="lower left")
    fig.suptitle("Predicting leaky DyCodeEval rewrites (logistic regression, 5-fold CV grouped by task)", fontsize=10)
    fig.tight_layout()
    fig.savefig(out, dpi=200)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--summary", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args()
    s = json.loads(a.summary.read_text())
    a.out.mkdir(parents=True, exist_ok=True)
    plot_lift(s, "HumanEval", "Q4", a.out / "attention_region_lift.png")
    plot_auc(s, a.out / "attention_leak_auc.png")
    print("wrote", a.out)


if __name__ == "__main__":
    main()
