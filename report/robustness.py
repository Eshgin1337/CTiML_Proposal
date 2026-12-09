"""Reproduce the predictor intervals, sampled-copy, transfer and partial-exposure checks."""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

from analyze import auc, feats, grouped_predictions, read_rows


def interval(frame, fields):
    # One positive/negative comparison matrix per repeat; rows and columns are tasks.
    frame = frame.sort_values(["task", "variant"]).reset_index(drop=True)
    groups = frame.groupby("task", sort=True).size().to_numpy()
    starts = np.cumsum(groups) - groups
    y = frame.leak.to_numpy(dtype=bool)
    pos = np.add.reduceat(y.astype(int), starts)
    neg = groups - pos
    task_wins = np.zeros((len(groups), len(groups)))
    observed = []
    for p in grouped_predictions(frame, fields):
        wins = ((p[:, None] > p) + 0.5 * (p[:, None] == p)) * y[:, None] * ~y
        task_wins += np.add.reduceat(np.add.reduceat(wins, starts, axis=0), starts, axis=1) / 5
        observed.append(auc(y, p))
    estimate = task_wins.sum() / (pos.sum() * neg.sum())
    assert np.isclose(estimate, np.mean(observed))
    rng = np.random.default_rng(66)
    n = len(groups)
    weights = rng.multinomial(n, np.full(n, 1/n), size=10000)
    denom = (weights @ pos) * (weights @ neg)
    draws = np.einsum("bi,ij,bj->b", weights, task_wins, weights, optimize=True)
    low, high = np.percentile(draws[denom > 0] / denom[denom > 0], [2.5, 97.5])
    return np.round([estimate, low, high], 3).tolist()


def partial_exposure(repo):
    root = repo / "data/eval_results/starcoderbase_1b_full_finetune"
    he = json.loads((root/"humaneval_per_problem_cache_bigcode_humaneval_greedy.json").read_text())
    for fraction in ["025pct", "050pct", "075pct"]:
        selected = set(json.loads((root/fraction/"experiment_metadata.json").read_text())["selected_task_ids"])
        scores = []
        for epoch in ["000", "200"]:
            path = root/fraction/"evaluations"/("epoch_"+epoch)/"bigcode_dycodeeval_greedy/per_problem_scores.jsonl"
            dy = pd.DataFrame(read_rows(path)).set_index("original_problem_id")
            dy["original"] = [np.mean(he[fraction+"/epoch_"+epoch][t.replace("_","/")]) for t in dy.index]
            dy["rewrite"] = dy.correct_out_of_5 / 5
            scores.append(dy[["original", "rewrite"]].sort_index())
        before, after = scores
        assert before.index.equals(after.index) and len(before) == 127
        for trained in [False, True]:
            mask = after.index.isin(selected) == trained
            print("exposure", fraction, trained, sum(mask), "base/final", before[mask].mean().round(4).to_dict(),
                  after[mask].mean().round(4).to_dict())


def run(repo, artifacts, report):
    partial_exposure(repo)
    gen = pd.DataFrame(read_rows(repo/"data/renamed_codegen/scored.jsonl"))
    seven = pd.DataFrame(read_rows(artifacts/"7b_eval/scored_7b.jsonl"))
    seven["model"] = seven.model.str.split("_").str[-1]
    sampled = pd.DataFrame(read_rows(repo/"data/renamed_codegen/scored_t0.2_n5.jsonl"))
    for df in [gen, seven, sampled]:
        df["leak"] = df.verbatim | (df.edit_similarity >= .95)
    assert not sampled.duplicated(["model", "id", "sample"]).any()
    assert sampled.groupby(["model","id"]).size().eq(5).all()
    sample_rate = sampled.groupby(["model","id"]).leak.mean()
    extra = pd.read_csv(report/"reference_baselines.csv")
    manifest = json.loads(next((repo/"data/manifests").glob("*first5*.json")).read_text())
    mutations = {(task["original_problem_id"], f"p{i}"): m["mutation_id"]
                 for task in manifest["eligible_problems"] for i, m in enumerate(task["selected_mutations"], 1)}
    print("exact copies",gen.groupby(["model","condition",gen.variant.eq("orig")]).verbatim.sum().to_dict())
    for model in ["lora", "full"]:
        rows = read_rows(artifacts/"attention"/f"1b_{model}.jsonl.gz")
        by_id = {r["id"]: r for r in rows}
        features = pd.DataFrame([feats(r, by_id[r["task"]+"__orig__"+r["condition"]])
                                 for r in rows if r["variant"] != "orig"])
        data = gen[(gen.model==model) & (gen.variant!="orig")].merge(features, on="id", validate="one_to_one")
        data = data.merge(extra, on=["model","id"], validate="one_to_one")
        for condition, df in data.groupby("condition"):
            df = df.copy().reset_index(drop=True)
            assert len(df) == 635
            embed = pd.read_csv(report/"audit_embeddings"/f"humaneval_description_similarity_{model}-prose-{condition}_mutation_scores.csv")
            cos = embed.set_index(["original_problem_id","mutation_id"]).cosine_similarity
            df["cos"] = [cos.loc[t, mutations[t,v]] for t,v in zip(df.task, df.variant)]
            counts = df.groupby("task").leak.sum()
            print(model, condition, "positives, mixed tasks, pairs", int(counts.sum()),
                  int(counts.between(1,4).sum()), int((counts*(5-counts)).sum()))
            for name, fields in {"cos":["cos"], "sentence":["sentence"], "lex":["ret","jac"],
                                 "att":["att","late","doc","shared"], "min20":["min20"], "lp":["lp"],
                                 "combined":["lp","att","late","doc","shared"]}.items():
                print(model, condition, name, interval(df, fields))
            rates = sample_rate.loc[model].reindex(df.id)
            assert rates.notna().all()
            print(model, condition, "sampled rho", round(spearmanr(df.lp, rates).statistic, 3))
            if condition == "original":
                chosen = df.sort_values(["lp","variant"]).groupby("task").first().id
                for label, dataset in [("1B",gen),("7B",seven)]:
                    target = dataset[(dataset.model==model) & (dataset.condition=="original") &
                                     (dataset.variant!="orig")].set_index("id")
                    base = dataset[dataset.model=="base"].set_index("id").passed
                    target["gain"] = target.passed.astype(float) - base.reindex(target.index).astype(float)
                    assert target.gain.notna().all() and len(chosen) == 127
                    cols = ["leak","passed","gain"]
                    task_delta = target.groupby("task")[cols].mean() - target.loc[chosen].set_index("task")[cols].astype(float)
                    task_delta = task_delta.sort_index()
                    assert len(task_delta) == 127 and not task_delta.isna().any().any()
                    indices = np.random.default_rng(66).integers(127, size=(10000, 127))
                    bounds = np.percentile(task_delta.to_numpy()[indices].mean(axis=1), [2.5, 97.5], axis=0)
                    print(model, label, "uniform minus selected intervals", np.round(100*bounds, 2).tolist())
                    print(model,label,"selected vs uniform",target.loc[chosen,cols].mean().round(4).to_dict(),
                          target[cols].mean().round(4).to_dict())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--artifacts", type=Path, required=True)
    args = parser.parse_args()
    run(args.repo, args.artifacts, Path(__file__).resolve().parent)
