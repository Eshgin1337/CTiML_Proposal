"""Draw checkpoint accuracy directly from the per-problem execution scores."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def checkpoint_rows(repo):
    manifest = json.loads(next((repo/"data/manifests").glob("*first5*.json")).read_text())
    tasks = [r["original_problem_id"] for r in manifest["eligible_problems"]]
    assert len(tasks) == 127
    for label, directory in (("LoRA", "starcoderbase_1b_dycodeeval_exact_overfit"),
                             ("Full fine-tuning", "starcoderbase_1b_full_finetune")):
        root = repo/"data/eval_results"/directory
        cache = json.loads((root/"humaneval_per_problem_cache_bigcode_humaneval_greedy.json").read_text())
        for path in sorted((root/"100pct/evaluations").glob("epoch_*/bigcode_dycodeeval_greedy/metrics.json")):
            epoch = path.parents[1].name
            original = cache["100pct/" + epoch]
            scores = json.loads(path.read_text())["dycodeeval-paper"]
            assert scores["task_count"] == 127 and scores["mutation_count"] == 635
            original_rate = np.mean([np.mean(original[t.replace("_", "/")]) for t in tasks])
            yield label, int(epoch.split("_")[1]), original_rate, scores["pass@1"], scores["DyPass@5_first_sample"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = list(checkpoint_rows(args.repo))
    plt.rcParams.update({"pdf.fonttype": 42, "font.size": 9})
    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(6.55, 2.45))
    for ax, label in zip(axes, ("LoRA", "Full fine-tuning")):
        data = np.array([row[1:] for row in rows if row[0] == label])
        assert data[0,0] == 0 and data[-1,0] == 200
        for k, (name, symbol, color) in enumerate([
                ("Original", "o-", "#253b65"), ("Per rewrite", "s--", "#ac5128"),
                ("Any of five rewrites", "^:", "#187b74")], 1):
            ax.plot(data[:,0], 100*data[:,k], symbol, label=name, color=color, lw=1.5, ms=3)
        ax.set(title=label, xlabel="Training epoch", ylim=(-2,103), xticks=[0,50,100,150,200])
        ax.spines[["top","right"]].set_visible(False)
        ax.grid(axis="y", alpha=.25)
    axes[0].set_ylabel("Passing (%)")
    fig.legend(*axes[0].get_legend_handles_labels(), ncol=3, loc="lower center", frameon=False)
    fig.tight_layout(rect=(0,.13,1,1), pad=.6)
    fig.savefig(args.output, bbox_inches="tight")
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
