"""Score original and rewritten docstrings with the final StarCoderBase EOS state."""
import argparse
import ast
import csv
import inspect
import json
import re
from pathlib import Path

import numpy as np


def extract_function_docstring(prompt, task_id):
    try:
        tree = ast.parse(prompt)
    except SyntaxError as error:
        raise ValueError(f"Cannot parse original prompt for {task_id}: {error}") from error
    functions = [node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))]
    if not functions:
        raise ValueError(f"No function found in original prompt for {task_id}")
    value = ast.get_docstring(functions[0], clean=True)
    if value:
        return value
    # HumanEval/115 places an import before its string literal, so the literal
    # is not technically a Python docstring even though it is the task text.
    for statement in functions[0].body:
        if (
            isinstance(statement, ast.Expr)
            and isinstance(statement.value, (ast.Str, ast.Constant))
            and isinstance(getattr(statement.value, "value", None), str)
        ):
            return ast.get_docstring(
                ast.Module(body=[statement], type_ignores=[]), clean=True
            ) or statement.value.value
    raise ValueError(f"No function description string found for {task_id}")


def strip_doctests(text):
    return re.split(r"(?m)^\s*>>>", text, maxsplit=1)[0].strip()


def encode_decoder_only(model_id, texts, batch_size, device, dtype, max_length,
                        peft_adapter=None):
    """Encode text using the final-layer state of an appended EOS token."""
    import torch
    from transformers import AutoModel, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=False)
    if tokenizer.eos_token_id is None:
        raise ValueError(f"Tokenizer has no EOS token: {model_id}")
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    model_kwargs = {
        "dtype": dtype,
        "low_cpu_mem_usage": True,
        "trust_remote_code": False,
    }
    def _load_base():
        """Return the bare transformer body, with any LoRA adapter merged in."""
        if not peft_adapter:
            return AutoModel.from_pretrained(model_id, **model_kwargs)

        # The adapters were trained against AutoModelForCausalLM, so the saved
        # keys are rooted at `transformer.*`. Loading them onto a bare AutoModel
        # would match nothing, so rebuild the causal model, merge, then unwrap.
        from transformers import AutoModelForCausalLM
        from peft import PeftModel
        from peft.tuners.lora import LoraLayer

        causal = AutoModelForCausalLM.from_pretrained(model_id, **model_kwargs)
        causal = PeftModel.from_pretrained(causal, peft_adapter)
        injected = sum(1 for module in causal.modules() if isinstance(module, LoraLayer))
        if injected == 0:
            raise RuntimeError(
                f"No LoRA layers were injected from {peft_adapter}. The adapter "
                "did not match this model's module names, so the embeddings "
                "would silently be the base model's."
            )
        print(f"  injected LoRA into {injected} modules", flush=True)
        causal = causal.merge_and_unload()
        inner = getattr(causal, "transformer", None)
        if inner is None:
            inner = causal.get_decoder()
        return inner

    model = _load_base().to(device)
    input_device = torch.device(device)
    model.eval()

    batches = []
    truncated_text_count = 0
    for start in range(0, len(texts), batch_size):
        features = []
        for text in texts[start:start + batch_size]:
            full_ids = tokenizer.encode(text, add_special_tokens=False)
            if len(full_ids) > max_length - 1:
                truncated_text_count += 1
            token_ids = full_ids[:max_length - 1]
            token_ids.append(tokenizer.eos_token_id)
            features.append({
                "input_ids": token_ids,
                "attention_mask": [1] * len(token_ids),
            })

        encoded = tokenizer.pad(features, padding=True, return_tensors="pt")
        encoded = {key: value.to(input_device) for key, value in encoded.items()}
        with torch.inference_mode():
            hidden = model(
                **encoded,
                use_cache=False,
                return_dict=True,
            ).last_hidden_state
            lengths = encoded["attention_mask"].sum(dim=1) - 1
            lengths = lengths.to(hidden.device)
            rows = torch.arange(hidden.shape[0], device=hidden.device)
            pooled = hidden[rows, lengths].float()
            pooled = torch.nn.functional.normalize(pooled, p=2, dim=1)
        batches.append(pooled.cpu().numpy())

    embeddings = np.concatenate(batches, axis=0).astype(np.float32)
    del model
    return embeddings, {
        "pooling": "final-layer hidden state of explicitly appended EOS token",
        "peft_adapter": peft_adapter,
        "embedding_dimension": int(embeddings.shape[1]),
        "max_length": max_length,
        "truncated_text_count": truncated_text_count,
    }


def entry_docstring(prompt, entry):
    tree = ast.parse(prompt + "\n    pass\n")
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == entry)
    node = next(n for n in fn.body if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)
                and isinstance(n.value.value, str))
    return inspect.cleandoc(node.value.value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--adapter", help="LoRA adapter directory")
    group.add_argument("--full-model", help="Full fine-tuning checkpoint directory")
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--device", default="cuda")
    args = parser.parse_args()

    import torch
    manifest_file = args.repo / "data/manifests/dynamic_humaneval_Claude3.5_Sonnet_first5.json"
    tasks = json.loads(manifest_file.read_text())["eligible_problems"]
    descriptions = {}
    with (args.repo / "data/renamed_codegen/inputs.jsonl").open() as handle:
        for row in map(json.loads, handle):
            # The original run used the first function for original prompts, including two helper docstrings.
            if row["variant"] == "orig":
                doc = extract_function_docstring(row["gen_prompt"], row["task"])
            else:
                doc = entry_docstring(row["gen_prompt"], row["entry_point"])
            key = (row["task"], row["variant"], row["condition"])
            descriptions[key] = " ".join(strip_doctests(doc).split())

    unique = list(dict.fromkeys(descriptions.values()))
    vectors, _ = encode_decoder_only(args.full_model or "bigcode/starcoderbase-1b", unique, 16,
                                     args.device, torch.bfloat16, 1024, peft_adapter=args.adapter)
    if not np.isfinite(vectors).all():
        raise ValueError("Non-finite docstring embedding")
    by_text = dict(zip(unique, vectors))
    checkpoint = "lora" if args.adapter else "full"
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for condition in ("original", "renamed"):
        alias = f"{checkpoint}-prose-{condition}"
        path = args.out_dir / f"humaneval_description_similarity_{alias}_mutation_scores.csv"
        with path.open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["model_alias", "task_id", "original_problem_id", "mutation_id", "cosine_similarity"])
            for task in sorted(tasks, key=lambda t: int(t["original_problem_id"].split("_")[1])):
                name = task["original_problem_id"]
                original = by_text[descriptions[name, "orig", condition]]
                for i, mutation in enumerate(task["selected_mutations"], 1):
                    rewrite = by_text[descriptions[name, f"p{i}", condition]]
                    writer.writerow([alias, name.replace("_", "/"), name, mutation["mutation_id"],
                                     float(np.dot(original, rewrite))])


if __name__ == "__main__":
    main()
