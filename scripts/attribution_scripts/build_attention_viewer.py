"""Export per-token attention and regional summaries for the attention viewer."""
import argparse
import collections
import gzip
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
MODELS = ["1b_base", "1b_lora", "1b_full", "3b_base", "3b_lora", "3b_full"]
REGIONS = ["name", "params", "types", "docstring", "examples", "imports", "other"]
SCALE = 1e5


# Loading.
def load(att_dir):
    recs = {m: {} for m in MODELS}
    for m in MODELS:
        for line in gzip.open(att_dir / f"{m}.jsonl.gz", "rt", encoding="utf-8"):
            r = json.loads(line)
            a = np.array(r["attn"][1:], float)
            r["a"] = a / a.sum()
            d = np.array([q[1:] for q in r["attn_by_depth"]], float)
            r["d"] = d / d.sum(1, keepdims=True)
            r["reg"] = np.array(r["region"][1:])
            recs[m][r["id"]] = r
    return recs


def labels():
    lab = pd.DataFrame([json.loads(l) for l in open(ROOT / "data/renamed_codegen/scored.jsonl")])
    lab["leak"] = lab.verbatim | (lab.edit_similarity >= 0.95)
    return lab


# Metrics.
def auc(y, s):
    y = np.asarray(y, bool)
    s = np.asarray(s, float)
    ok = ~np.isnan(s)
    y, s = y[ok], s[ok]
    pos, neg = s[y], s[~y]
    if not len(pos) or not len(neg):
        return float("nan")
    return float((pos[:, None] > neg[None, :]).mean() + 0.5 * (pos[:, None] == neg[None, :]).mean())


def within_auc(df, col):
    num = den = 0.0
    for _, g in df.groupby("task"):
        p, n = g[g.leak][col].values, g[~g.leak][col].values
        if len(p) and len(n):
            num += (p[:, None] > n[None, :]).sum() + 0.5 * (p[:, None] == n[None, :]).sum()
            den += len(p) * len(n)
    return float(num / den) if den else float("nan")


def fit_lr(X, y, l2=1.0, iters=50):
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = np.c_[np.ones(len(X)), (X - mu) / sd]
    w = np.zeros(Z.shape[1])
    R = np.eye(len(w)) * l2
    R[0, 0] = 0
    with np.errstate(over="ignore"):
        for _ in range(iters):
            p = 1 / (1 + np.exp(-Z @ w))
            w -= np.linalg.solve((Z * (p * (1 - p))[:, None]).T @ Z + R, Z.T @ (p - y) + R @ w)
    return lambda Xn: 1 / (1 + np.exp(-np.c_[np.ones(len(Xn)), (Xn - mu) / sd] @ w))


def cv_auc(G, cols, k=5, seeds=5):
    X = G[cols].fillna(G[cols].median()).values.astype(float)
    y = G.leak.values.astype(float)
    tasks = G.task.values
    out = []
    for seed in range(seeds):
        u = np.array(sorted(set(tasks)))
        np.random.default_rng(seed).shuffle(u)
        p = np.zeros(len(G))
        for f in range(k):
            te = np.isin(tasks, u[f::k])
            p[te] = fit_lr(X[~te], y[~te])(X[te])
        out.append((auc(y, p), within_auc(G.assign(p=p), "p")))
    return [round(float(v), 3) for v in np.mean(out, 0)]


def norm_tok(t):
    t = t.strip().lower()
    return t if re.search(r"[a-z0-9]", t) else None


def rewrite_features(recs, m):
    """One row per DyCodeEval rewrite: overlap with the original prompt, plain and attention-weighted."""
    rows = []
    for i, r in recs[m].items():
        if r["variant"] == "orig":
            continue
        o = recs[m][f"{r['task']}__orig__{r['condition']}"]
        ot = [norm_tok(t) for t in o["tokens"][1:]]
        rt = [norm_tok(t) for t in r["tokens"][1:]]
        rset, oset = {t for t in rt if t}, {t for t in ot if t}
        keep = np.array([1.0 if t and t in rset else 0.0 for t in ot])
        valid = np.array([t is not None for t in ot])
        oa = o["a"] * valid
        oa /= oa.sum()
        late = o["d"][3] * valid
        late /= late.sum()
        doc = (o["reg"] == "docstring") & valid
        shared = np.array([t is not None and t in oset for t in rt])
        rows.append(dict(id=i, task=r["task"], cond=r["condition"], lp=r["solution_logprob_mean"],
                         ret_unw=keep[valid].mean(), jacc=len(oset & rset) / len(oset | rset),
                         ret_attn=(oa * keep).sum(), ret_attn_late=(late * keep).sum(),
                         ret_attn_doc=(o["a"][doc] * keep[doc]).sum() / o["a"][doc].sum() if doc.any() else np.nan,
                         self_on_shared=r["a"][shared].sum()))
    return pd.DataFrame(rows)


# Analyses.
def lift_table(recs):
    """attention share / token share per region, task-level mean, original names."""
    out = {}
    for m in MODELS:
        rows = []
        for r in recs[m].values():
            if r["condition"] != "original":
                continue
            n = len(r["reg"])
            for q, a in enumerate([r["a"], *r["d"]]):
                rows.append({"task": r["task"], "bench": r["benchmark"], "depth": ["all", "Q1", "Q2", "Q3", "Q4"][q],
                             **{g: a[r["reg"] == g].sum() / ((r["reg"] == g).sum() / n)
                                if (r["reg"] == g).any() else np.nan for g in REGIONS}})
        t = pd.DataFrame(rows).groupby(["bench", "depth", "task"])[REGIONS].mean().groupby(["bench", "depth"]).mean()
        out[m] = {f"{b}|{d}": {g: round(float(v), 3) for g, v in row.items()} for (b, d), row in t.iterrows()}
    return out


def token_share(recs):
    rows = [{"bench": r["benchmark"], "cond": r["condition"],
             **{g: (r["reg"] == g).mean() for g in REGIONS}} for r in recs["1b_base"].values()]
    t = pd.DataFrame(rows).groupby(["bench", "cond"])[REGIONS].mean()
    return {f"{b}|{c}": {g: round(float(v), 4) for g, v in row.items()} for (b, c), row in t.iterrows()}


def classify(recs, lab):
    sets = {"Word overlap": ["ret_unw", "jacc"],
            "Attention-weighted overlap": ["ret_attn", "ret_attn_late", "ret_attn_doc", "self_on_shared"],
            "Solution log-prob": ["lp"],
            "Log-prob + attention": ["lp", "ret_attn", "ret_attn_late", "ret_attn_doc", "self_on_shared"]}
    out = []
    for kind in ["lora", "full"]:
        F = rewrite_features(recs, f"1b_{kind}").merge(
            lab[lab.model == kind][["id", "leak"]], on="id")
        for cond in ["original", "renamed"]:
            G = F[F.cond == cond].reset_index(drop=True)
            res = {"model": f"1b_{kind}", "cond": cond, "leaky": int(G.leak.sum()), "n": len(G),
                   "mixed_tasks": int(G.groupby("task").leak.agg(lambda s: 0 < s.sum() < len(s)).sum())}
            res["sets"] = {k: dict(zip(["auc", "within"], cv_auc(G, c))) for k, c in sets.items()}
            out.append(res)
    return out


def renaming(recs, lab):
    out = []
    for kind in ["lora", "full"]:
        m = f"1b_{kind}"
        L = lab[(lab.model == kind) & (lab.variant == "orig")].set_index(["task", "condition"])
        rows = []
        for t in sorted({r["task"] for r in recs[m].values()}):
            if not L.loc[(t, "original"), "verbatim"]:
                continue
            o = recs[m][f"{t}__orig__original"]
            sig = np.isin(o["reg"], ["name", "params"])
            rows.append(dict(broke=not L.loc[(t, "renamed"), "verbatim"], sig_share=o["a"][sig].sum(),
                             sig_late=o["d"][3][sig].sum(),
                             lp_ren=recs[m][f"{t}__orig__renamed"]["solution_logprob_mean"]))
        R = pd.DataFrame(rows)
        out.append({"model": m, "copied": len(R), "broke": int(R.broke.sum()),
                    "sig_share_broke": round(float(R[R.broke].sig_share.mean()), 3),
                    "sig_share_kept": round(float(R[~R.broke].sig_share.mean()), 3),
                    "auc_sig_share": round(auc(R.broke, R.sig_share), 3),
                    "auc_sig_late": round(auc(R.broke, R.sig_late), 3),
                    "auc_lp_renamed": round(auc(R.broke, -R.lp_ren), 3)})
    return out


def shift(recs):
    """Mean change in attention per token after fine-tuning, in units of the uniform share 1/P."""
    out = {}
    for size in ["1b", "3b"]:
        for kind in ["lora", "full"]:
            by_tok, by_reg = collections.defaultdict(list), collections.defaultdict(list)
            for i, r in recs[f"{size}_base"].items():
                if r["condition"] != "original":
                    continue
                d = (recs[f"{size}_{kind}"][i]["a"] - r["a"]) * len(r["a"])
                for t, g, x in zip(r["tokens"][1:], r["reg"], d):
                    by_reg[g].append(x)
                    if t.strip():
                        by_tok[(t.strip(), g)].append(x)
            s = pd.Series({k: np.mean(v) for k, v in by_tok.items() if len(v) >= 40}).sort_values()
            out[f"{size}_{kind}"] = {
                "regions": {g: round(float(np.mean(v)), 3) for g, v in by_reg.items()},
                "gain": [[k[0], k[1], round(float(v), 2)] for k, v in s[::-1].head(8).items()],
                "loss": [[k[0], k[1], round(float(v), 2)] for k, v in s.head(8).items()]}
    return out


# Export.
def export(recs, lab, out):
    inputs = {r["id"]: r for r in map(json.loads, open(ROOT / "data/token_probs_renamed/inputs.jsonl"))}
    ids = list(recs["1b_base"])
    rows, offset = [], 0
    for i in ids:
        r = recs["1b_base"][i]
        n = len(r["reg"])
        rows.append({"id": i, "task": r["task"], "variant": r["variant"], "cond": r["condition"],
                     "sink": r["tokens"][0], "tok": r["tokens"][1:],
                     "reg": [REGIONS.index(g) for g in r["reg"]], "off": offset, "n": n,
                     "entry": inputs[i]["entry_point"], "sol": inputs[i]["solution"]})
        offset += 5 * n
    (out / "prompts.json").write_text(json.dumps({"regions": REGIONS, "rows": rows}, ensure_ascii=False,
                                                  separators=(",", ":")))
    for m in MODELS:
        buf = np.concatenate([np.concatenate([recs[m][i]["a"], *recs[m][i]["d"]]) for i in ids])
        (out / f"attn_{m}.bin").write_bytes(np.round(buf * SCALE).clip(0, 65535).astype("<u2").tobytes())
    per = {}
    for m in MODELS:
        kind = m.split("_")[1]
        L = lab[lab.model == kind].set_index("id") if m.startswith("1b") else None
        per[m] = {i: [round(recs[m][i]["attn"][0], 3), recs[m][i]["solution_logprob_mean"],
                      *( [int(L.loc[i, "verbatim"]), int(L.loc[i, "passed"]), round(float(L.loc[i, "edit_similarity"]), 3)]
                         if L is not None else [None, None, None])] for i in ids}
    return per


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--attention-dir", type=Path, default=ROOT / "results/attention")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    recs, lab = load(args.attention_dir), labels()
    summary = {
        "sink": {m: round(float(np.mean([r["attn"][0] for r in recs[m].values()])), 3) for m in MODELS},
        "token_share": token_share(recs), "lift": lift_table(recs), "classify": classify(recs, lab),
        "renaming": renaming(recs, lab), "shift": shift(recs),
    }
    summary["per_row"] = export(recs, lab, args.out)
    (args.out / "summary.json").write_text(json.dumps(summary, separators=(",", ":")))
    show = {k: v for k, v in summary.items() if k not in ("per_row", "lift")}
    print(json.dumps(show, indent=1)[:6000])


if __name__ == "__main__":
    main()
