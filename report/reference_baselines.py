"""Compute the two additional predictor features from archived 1B runs."""
import argparse
import ast
import gzip
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from transformers import AutoModel, AutoTokenizer

REVISION = "1110a243fdf4706b3f48f1d95db1a4f5529b4d41"


def description(row):
    tree = ast.parse(row["gen_prompt"])
    function = next(node for node in tree.body if isinstance(node, ast.FunctionDef)
                    and node.name == row["entry_point"])
    text = next(node.value.value for node in function.body if isinstance(node, ast.Expr)
                and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str))
    return text.split(">>>", 1)[0].strip()


def sentence_scores(inputs, model_name):
    tokenizer = AutoTokenizer.from_pretrained(model_name, revision=REVISION)
    encoder = AutoModel.from_pretrained(model_name, revision=REVISION).eval()
    torch.set_num_threads(4)
    texts = {row["id"]: description(row) for row in inputs}
    unique = sorted(set(texts.values()))
    vectors = {}
    with torch.inference_mode():
        for start in range(0, len(unique), 16):
            batch = unique[start:start+16]
            tokens = tokenizer(batch, padding=True, truncation=True, max_length=256, return_tensors="pt")
            states = encoder(**tokens).last_hidden_state
            mask = tokens.attention_mask.unsqueeze(-1)
            pooled = (states * mask).sum(1) / mask.sum(1)
            vectors.update(zip(batch, torch.nn.functional.normalize(pooled).numpy()))
    scores = {}
    for row in inputs:
        original = row["task"] + "__orig__" + row["condition"]
        scores[row["id"]] = float(vectors[texts[row["id"]]] @ vectors[texts[original]])
    return scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--raw", required=True, type=Path)
    parser.add_argument("--encoder", default="sentence-transformers/all-MiniLM-L6-v2")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    inputs = [json.loads(line) for line in (args.repo/"data/renamed_codegen/inputs.jsonl").open()]
    semantic = sentence_scores(inputs, args.encoder)
    records = []
    for model in ("lora", "full"):
        with gzip.open(args.raw / (model + ".jsonl.gz"), "rt") as stream:
            for line in stream:
                row = json.loads(line)
                logp = sorted(p for p, region in zip(row["logprob"], row["region"]) if region == "solution")
                count = max(1, len(logp) // 5)
                assert logp and np.isfinite(logp).all()
                records.append((row["id"], model, np.mean(logp[:count]), semantic[row["id"]]))
    result = pd.DataFrame(records, columns=["id", "model", "min20", "sentence"])
    assert len(result) == 2 * len(inputs) and not result.duplicated(["id", "model"]).any()
    result.to_csv(args.output, index=False)


if __name__ == "__main__":
    main()
