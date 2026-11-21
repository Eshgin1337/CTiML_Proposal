"""Teacher-forced per-token probabilities of prompt + canonical body, one model.

For every row of data/token_probs/inputs.jsonl, the full text (prompt + body,
then EOS as in training) is tokenized once and run through the model. For each token
i >= 1, conditioned on tokens < i:
  logprob  log P(token_i)          rank     1 = model's top choice
  entropy  of the predicted distribution (nats)
  top      the model's 5 most likely tokens with their logprobs
Token 0 has no context, so its fields are null. `region` marks each token as prompt,
solution, boundary (straddles the prompt/body join), or eos.

  base : --model bigcode/starcoderbase-1b
  LoRA : --model bigcode/starcoderbase-1b --adapter <run>/100pct/milestones/epoch_200_adapter
  full : --model <run>/100pct/milestones/epoch_200_model

    python scripts/code_generation_scripts/score_token_probs.py --alias lora --model bigcode/starcoderbase-1b \
        --adapter .../epoch_200_adapter --device cuda
writes data/token_probs/raw/<alias>.jsonl.gz + <alias>_meta.json
"""
import argparse
import gzip
import hashlib
import json
import time
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

ROOT = Path(__file__).resolve().parents[2]
TOKEN_DIR = ROOT / "data/token_probs"
TOP_K = 5


def load_model(args):
    dtype = {"float32": torch.float32, "bfloat16": torch.bfloat16, "float16": torch.float16}[args.dtype]
    try:  # transformers >= 4.56 takes `dtype`; older versions only `torch_dtype`
        model = AutoModelForCausalLM.from_pretrained(args.model, dtype=dtype)
    except TypeError:
        model = AutoModelForCausalLM.from_pretrained(args.model, torch_dtype=dtype)
    if args.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, args.adapter)
        n_lora = sum(1 for name, _ in model.named_modules() if name.endswith("lora_A"))
        if n_lora == 0:
            raise SystemExit(f"FATAL: adapter {args.adapter} injected no LoRA layers")
        print(f"adapter: {n_lora} LoRA layers injected, merging")
        model = model.merge_and_unload()
    return model.to(args.device).eval()


def regions(offsets, boundary, n_text_tokens):
    out = []
    for i, (start, end) in enumerate(offsets):
        if i >= n_text_tokens:
            out.append("eos")
        elif end <= boundary:
            out.append("prompt")
        elif start >= boundary:
            out.append("solution")
        else:
            out.append("boundary")
    return out


@torch.no_grad()
def score_row(row, tokenizer, model, device, piece):
    enc = tokenizer(row["text"], add_special_tokens=False, return_offsets_mapping=True)
    ids = enc["input_ids"] + [tokenizer.eos_token_id]
    offsets = [tuple(o) for o in enc["offset_mapping"]] + [(len(row["text"]),) * 2]
    if tokenizer.decode(enc["input_ids"]) != row["text"]:
        raise SystemExit(f"FATAL: tokenizer round-trip failed for {row['id']}")
    logits = model(torch.tensor([ids], device=device)).logits[0, :-1].float()
    logp = torch.log_softmax(logits, dim=-1)
    target = torch.tensor(ids[1:], device=device)
    lp = logp.gather(1, target[:, None])[:, 0]
    rank = (logp > lp[:, None]).sum(1) + 1
    entropy = -(logp.exp() * logp).sum(1)
    top_lp, top_ids = logp.topk(TOP_K, dim=-1)
    rnd = lambda t, n: [round(float(x), n) for x in t]  # noqa: E731
    return {
        "id": row["id"], "n_tokens": len(ids),
        "token_ids": ids, "tokens": [piece(i) for i in ids],
        "offsets": offsets, "region": regions(offsets, row["boundary"], len(enc["input_ids"])),
        "logprob": [None] + rnd(lp, 5), "rank": [None] + rank.tolist(),
        "entropy": [None] + rnd(entropy, 4),
        "top_ids": [None] + top_ids.tolist(),
        "top_logprobs": [None] + [rnd(r, 4) for r in top_lp],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alias", required=True, help="base | lora | full")
    ap.add_argument("--model", required=True, help="HF id or local model dir")
    ap.add_argument("--adapter", default=None, help="LoRA adapter dir (merged into --model)")
    ap.add_argument("--tokenizer", default="bigcode/starcoderbase-1b")
    ap.add_argument("--inputs", type=Path, default=TOKEN_DIR / "inputs.jsonl")
    ap.add_argument("--out-dir", type=Path, default=TOKEN_DIR / "raw")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--dtype", default="float32", choices=["float32", "bfloat16", "float16"])
    ap.add_argument("--limit", type=int, default=None, help="score only the first N rows (smoke test)")
    args = ap.parse_args()

    rows = [json.loads(line) for line in open(args.inputs)][: args.limit]
    tokenizer = AutoTokenizer.from_pretrained(args.tokenizer)
    model = load_model(args)
    cache = {}

    def piece(token_id):
        if token_id not in cache:
            cache[token_id] = tokenizer.decode([token_id])
        return cache[token_id]

    args.out_dir.mkdir(parents=True, exist_ok=True)
    out = args.out_dir / f"{args.alias}.jsonl.gz"
    started = time.time()
    solution_lp = []
    with gzip.open(out, "wt") as f:
        for n, row in enumerate(rows, 1):
            scored = score_row(row, tokenizer, model, args.device, piece)
            scored["top_tokens"] = [None] + [[piece(i) for i in r] for r in scored["top_ids"][1:]]
            f.write(json.dumps(scored) + "\n")
            solution_lp += [lp for lp, reg in zip(scored["logprob"], scored["region"]) if reg == "solution"]
            if n % 100 == 0 or n == len(rows):
                print(f"{n}/{len(rows)} rows, {time.time() - started:.0f}s", flush=True)

    import transformers
    meta = {
        "alias": args.alias, "model": args.model, "adapter": args.adapter, "tokenizer": args.tokenizer,
        "dtype": args.dtype, "device": args.device, "rows": len(rows),
        "inputs_sha256": hashlib.sha256(args.inputs.read_bytes()).hexdigest(),
        "torch": torch.__version__, "transformers": transformers.__version__,
        "mean_solution_logprob": sum(solution_lp) / len(solution_lp),
        "seconds": round(time.time() - started, 1),
    }
    (args.out_dir / f"{args.alias}_meta.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
