"""Code generation for the identifier-renaming experiment (one model), greedy or sampled.

Mirrors the BigCode-harness settings used for every existing result: fp16, max_length 512
tokens (prompt + generation), LoRA merged into the base model, and the HumanEval stop
sequences plus EOS, with each completion truncated at its first stop sequence. Both
conditions (`original`, `renamed`) run in the same pipeline, so `original` doubles as a
regression check against the harness outputs.

  greedy (default)  : do_sample=False, one generation per prompt (sample 0)
  sampled (pass@k)  : --n-samples 5 --temperature 0.2 --top-p 0.95 (the legacy harness
                      setting); the 5 samples come from one generate() call with
                      num_return_sequences=5, seeded per prompt (--seed + hash(id)), so a
                      run is reproducible and independent of order or resumption.
Output: one JSON line per (prompt, sample), with a `sample` index.

  base : --model bigcode/starcoderbase-1b
  LoRA : --model bigcode/starcoderbase-1b --adapter <run>/100pct/milestones/epoch_200_adapter
  full : --model <run>/100pct/milestones/epoch_200_model

    python scripts/code_generation_scripts/generate_renamed_codegen.py --alias lora --model bigcode/starcoderbase-1b \
        --adapter .../epoch_200_adapter --device cuda
    python scripts/code_generation_scripts/generate_renamed_codegen.py ... --n-samples 5 --temperature 0.2 \
        --out-dir .../generations_t0.2_n5
writes <out-dir>/<alias>.jsonl (resumable) + <alias>_meta.json
"""
import argparse
import hashlib
import json
import time
from pathlib import Path

import torch
from transformers import AutoTokenizer, StoppingCriteria, StoppingCriteriaList

import sys
sys.path[:0] = [str(p) for p in Path(__file__).resolve().parents[1].iterdir() if p.is_dir()]  # sibling script folders
from score_token_probs import load_model

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data/renamed_codegen"
STOP_WORDS = ["\nclass", "\ndef", "\n#", "\n@", "\nprint", "\nif", "\n```", "<file_sep>"]


class StopOnStrings(StoppingCriteria):
    """Same rule as the harness's EndOfFunctionCriteria: stop once the generated text
    (after the prompt) contains any stop string."""

    def __init__(self, start_length, stops, tokenizer):
        self.start_length, self.stops, self.tokenizer = start_length, stops, tokenizer

    def __call__(self, input_ids, scores, **kwargs):
        # stop when every sequence in the batch has hit a stop string (harness rule)
        return all(any(s in self.tokenizer.decode(seq[self.start_length:]) for s in self.stops)
                   for seq in input_ids)


def stop_at_stop_token(completion, stops):
    cut = min([completion.find(s) for s in stops if s in completion] or [len(completion)])
    return completion[:cut]


def row_seed(base_seed, row_id):
    return (base_seed + int(hashlib.sha256(row_id.encode()).hexdigest()[:8], 16)) % (2 ** 31)


@torch.no_grad()
def generate(row, tokenizer, model, args, stops):
    """Returns a list of `args.n_samples` result dicts (one for greedy)."""
    enc = tokenizer(row["gen_prompt"], return_tensors="pt").to(args.device)
    n_prompt = enc["input_ids"].shape[1]
    if n_prompt >= args.max_length:
        return [{"generation": row["gen_prompt"], "completion": "", "n_prompt_tokens": n_prompt,
                 "n_new_tokens": 0, "stopped_by": "prompt_too_long"} for _ in range(args.n_samples)]
    kwargs = dict(do_sample=False)
    if args.n_samples > 1 or args.temperature > 0:
        torch.manual_seed(row_seed(args.seed, row["id"]))
        kwargs = dict(do_sample=True, temperature=args.temperature, top_p=args.top_p,
                      num_return_sequences=args.n_samples)
    out = model.generate(**enc, max_length=args.max_length,
                         stopping_criteria=StoppingCriteriaList([StopOnStrings(n_prompt, stops, tokenizer)]),
                         pad_token_id=tokenizer.eos_token_id, **kwargs)
    results = []
    for seq in out:
        n_tokens = int((seq != tokenizer.eos_token_id).sum()) if args.n_samples > 1 else seq.shape[0]
        text = tokenizer.decode(seq, skip_special_tokens=False, clean_up_tokenization_spaces=False)
        raw = text[len(row["gen_prompt"]):]
        completion = stop_at_stop_token(raw, stops)
        stopped_by = "stop" if len(completion) < len(raw) else ("max_length" if seq.shape[0] >= args.max_length else "eos")
        results.append({"generation": row["gen_prompt"] + completion, "completion": completion,
                        "n_prompt_tokens": n_prompt, "n_new_tokens": max(0, n_tokens - n_prompt),
                        "stopped_by": stopped_by})
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alias", required=True, help="base | lora | full")
    ap.add_argument("--model", required=True)
    ap.add_argument("--adapter", default=None)
    ap.add_argument("--tokenizer", default="bigcode/starcoderbase-1b")
    ap.add_argument("--inputs", type=Path, default=DATA_DIR / "inputs.jsonl")
    ap.add_argument("--out-dir", type=Path, default=DATA_DIR / "generations")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--dtype", default="float16", choices=["float16", "bfloat16", "float32"],
                    help="float16 matches the harness runs (precision fp16)")
    ap.add_argument("--max-length", type=int, default=512, help="prompt + generation, as max_length_generation")
    ap.add_argument("--n-samples", type=int, default=1, help="generations per prompt (1 = greedy)")
    ap.add_argument("--temperature", type=float, default=0.0, help="0 = greedy; legacy harness sampling used 0.2")
    ap.add_argument("--top-p", type=float, default=0.95)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--ids", nargs="*", default=None, help="only these row ids (smoke tests)")
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()
    if args.n_samples > 1 and args.temperature <= 0:
        ap.error("--n-samples > 1 needs --temperature > 0")

    rows = [json.loads(line) for line in open(args.inputs)]
    if args.ids:
        rows = [r for r in rows if r["id"] in set(args.ids)]
    rows = rows[: args.limit]
    tokenizer = AutoTokenizer.from_pretrained(args.tokenizer)
    model = load_model(args)
    stops = STOP_WORDS + [tokenizer.eos_token]

    args.out_dir.mkdir(parents=True, exist_ok=True)
    out = args.out_dir / f"{args.alias}.jsonl"
    counts = {}
    if out.exists():   # resumable: a prompt is done once all its samples are written
        for line in open(out):
            rid = json.loads(line)["id"]
            counts[rid] = counts.get(rid, 0) + 1
    done = {rid for rid, c in counts.items() if c >= args.n_samples}
    partial = {rid for rid, c in counts.items() if c < args.n_samples}
    if partial:
        raise SystemExit(f"{len(partial)} prompts have partial samples in {out}; remove those lines first")
    todo = [r for r in rows if r["id"] not in done]
    print(f"{len(rows)} rows, {len(done)} already done, {len(todo)} to generate", flush=True)
    started = time.time()
    with open(out, "a") as f:
        for n, row in enumerate(todo, 1):
            results = generate(row, tokenizer, model, args, stops)
            f.writelines(json.dumps({"id": row["id"], "alias": args.alias, "sample": k, **res}) + "\n"
                         for k, res in enumerate(results))
            f.flush()
            if n % 50 == 0 or n == len(todo):
                print(f"{n}/{len(todo)}  {time.time() - started:.0f}s", flush=True)

    import transformers
    meta = {"alias": args.alias, "model": args.model, "adapter": args.adapter, "dtype": args.dtype,
            "device": args.device, "max_length": args.max_length, "stop_words": stops,
            "n_samples": args.n_samples, "temperature": args.temperature,
            "top_p": args.top_p if args.n_samples > 1 or args.temperature > 0 else None, "seed": args.seed,
            "inputs_sha256": hashlib.sha256(args.inputs.read_bytes()).hexdigest(),
            "torch": torch.__version__, "transformers": transformers.__version__}
    (args.out_dir / f"{args.alias}_meta.json").write_text(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
