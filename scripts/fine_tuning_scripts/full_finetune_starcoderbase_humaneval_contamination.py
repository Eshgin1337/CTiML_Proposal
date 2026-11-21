#!/usr/bin/env python3
"""Full (non-PEFT) causal-LM contamination fine-tuning of StarCoderBase.

Companion to peft_finetune_starcoderbase_humaneval_contamination.py. The task
selection is deliberately identical -- shuffle(selection_seed).select(range(n))
over HeyixInn0/Reorganized-humaneval -- so a full fine-tune and a LoRA run at
the same fraction leak exactly the same problems and remain comparable.

What differs from the PEFT script, and why:

  * Every parameter trains, so there is no LoRA rank/target-module ceiling.
  * Parameters are held in FP32 with BF16 autocast. Do NOT switch to true
    BF16 parameter storage: BF16 has an 8-bit mantissa (~4e-3 relative
    resolution) and at lr~1e-5 the update-to-weight ratio falls below it, so
    optimizer steps silently round away to nothing. FP32 AdamW on a 1B model
    is ~17.6 GB of state, which fits an H100 with room to spare.
  * Padding is masked out of the loss and a single real EOS is appended
    (--label-padding / --no-append-eos restore the old behavior).
  * lr_scheduler_type and max_steps are set explicitly rather than inherited
    from HF defaults, which is what made --resume useless on the PEFT runs.

The L2-SP scaffolding is present but inert at the default --l2-sp-lambda 0.0.
Anchors are still snapshotted so the unregularized control reports the same
parameter-displacement diagnostics as a later regularized run.
"""

from __future__ import annotations

import argparse
import inspect
import json
import math
import os
import shlex
import subprocess
from pathlib import Path

MILESTONE_EPOCHS = (5, 10, 15, 20, 30, 50, 100, 150, 200)


def is_main_process():
    """True on rank 0, and on any single-process run."""
    return int(os.environ.get("RANK", os.environ.get("LOCAL_RANK", 0))) == 0


def atomic_json(path, value):
    # Only rank 0 writes. Under torchrun every rank runs main(), so without
    # this guard both ranks race on the same ".tmp" path: whichever renames
    # first leaves the other with FileNotFoundError at replace().
    if not is_main_process():
        return
    path = Path(path)
    temporary = path.with_suffix(path.suffix + f".tmp.{os.getpid()}")
    temporary.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------

class SolutionDataset:
    """Pre-tokenized solutions, padded per batch rather than to max_length."""

    def __init__(self, encoded):
        self.encoded = encoded

    def __len__(self):
        return len(self.encoded)

    def __getitem__(self, index):
        return {"input_ids": self.encoded[index]}


class CausalLMCollator:
    """Pad a batch to its own longest member and build causal-LM labels.

    Padding to the batch maximum instead of a fixed max_length is the single
    largest throughput win here: HumanEval solutions are short and highly
    variable, so fixed-512 padding spends most of every step on pad tokens.
    """

    def __init__(self, tokenizer, label_padding, pad_to_multiple_of=8):
        self.tokenizer = tokenizer
        self.label_padding = label_padding
        self.pad_to_multiple_of = pad_to_multiple_of

    def __call__(self, features):
        import torch

        sequences = [list(feature["input_ids"]) for feature in features]
        longest = max(len(ids) for ids in sequences)
        if self.pad_to_multiple_of:
            longest = int(
                math.ceil(longest / self.pad_to_multiple_of) * self.pad_to_multiple_of
            )
        pad_id = self.tokenizer.pad_token_id
        input_ids, attention_mask = [], []
        for ids in sequences:
            padding = longest - len(ids)
            input_ids.append(ids + [pad_id] * padding)
            attention_mask.append([1] * len(ids) + [0] * padding)
        batch = {
            "input_ids": torch.tensor(input_ids, dtype=torch.long),
            "attention_mask": torch.tensor(attention_mask, dtype=torch.long),
        }
        labels = batch["input_ids"].clone()
        if self.label_padding == "mask":
            # Standard: padding contributes no gradient. The EOS the model must
            # learn to emit is a real token inside attention_mask, appended at
            # tokenization time, so masking here does not cost EOS supervision.
            labels[batch["attention_mask"] == 0] = -100
        elif self.label_padding != "dycodeeval":
            raise ValueError(f"unknown label_padding {self.label_padding!r}")
        # "dycodeeval": labels keep every pad position as a target, reproducing
        # the released DyCodeEval objective that the PEFT runs matched.
        batch["labels"] = labels
        return batch


# --------------------------------------------------------------------------
# L2-SP (inert at lambda = 0, kept for the regularized follow-up)
# --------------------------------------------------------------------------

def snapshot_trainable_parameters(model, *, pin_memory=False):
    """Keep the pretrained L2-SP anchor in CPU memory, not accelerator memory."""
    anchors = {}
    for name, parameter in model.named_parameters():
        if not parameter.requires_grad:
            continue
        anchor = parameter.detach().cpu().clone()
        if pin_memory:
            try:
                anchor = anchor.pin_memory()
            except RuntimeError:
                pass
        anchors[name] = anchor
    return anchors


def unwrap_model(model, accelerator=None):
    """Remove Accelerate/DDP and torch.compile wrappers for stable names."""
    if accelerator is not None:
        try:
            model = accelerator.unwrap_model(model, keep_torch_compile=False)
        except TypeError:
            model = accelerator.unwrap_model(model)
    seen = set()
    while id(model) not in seen:
        seen.add(id(model))
        if hasattr(model, "_orig_mod"):
            model = model._orig_mod
        elif hasattr(model, "module"):
            model = model.module
        else:
            break
    return model


def apply_decoupled_l2_sp(model, anchors, coefficient, *, optimizer,
                          verify_parameter_change=False):
    """theta <- theta - lr * lambda * (theta - theta_0), once per optimizer step."""
    if coefficient == 0:
        return {"matched_parameters": 0, "changed_elements": 0}
    import torch

    learning_rates = {
        id(parameter): float(group["lr"])
        for group in optimizer.param_groups
        for parameter in group["params"]
    }
    matched = 0
    changed = 0
    with torch.no_grad():
        for name, parameter in model.named_parameters():
            if name not in anchors:
                continue
            matched += 1
            if id(parameter) not in learning_rates:
                raise RuntimeError(f"L2-SP parameter {name!r} is absent from optimizer")
            strength = learning_rates[id(parameter)] * coefficient
            if not 0 <= strength <= 1:
                raise RuntimeError(
                    f"L2-SP per-step pull lr*lambda must be in [0, 1], got "
                    f"{strength:g} for {name}"
                )
            anchor = anchors[name].to(
                device=parameter.device, dtype=parameter.dtype,
                non_blocking=bool(
                    getattr(anchors[name], "is_pinned", lambda: False)()
                ),
            )
            previous = parameter.detach().clone() if verify_parameter_change else None
            parameter.add_(parameter.detach() - anchor, alpha=-strength)
            if previous is not None:
                changed += int(torch.count_nonzero(parameter != previous))
    if matched == 0:
        raise RuntimeError(
            "L2-SP matched zero parameters; the model may still be wrapped by "
            "DDP or torch.compile"
        )
    if matched != len(anchors):
        raise RuntimeError(f"L2-SP matched {matched} of {len(anchors)} anchor tensors")
    if verify_parameter_change and changed == 0:
        raise RuntimeError(
            "L2-SP changed zero stored parameter values. The coefficient is too "
            "small for the model dtype; increase lambda or use FP32 parameters."
        )
    return {"matched_parameters": matched, "changed_elements": changed}


def l2_sp_statistics(model, anchors, coefficient):
    """Measure final displacement from the pretrained StarCoder parameters."""
    squared_distance = 0.0
    parameter_count = 0
    for name, parameter in model.named_parameters():
        if name not in anchors:
            continue
        difference = parameter.detach().cpu().float() - anchors[name].float()
        squared_distance += float(difference.square().sum())
        parameter_count += difference.numel()
    return {
        "l2_sp_lambda": coefficient,
        "l2_sp_squared_parameter_distance": squared_distance,
        "l2_sp_weighted_penalty": 0.5 * coefficient * squared_distance,
        "l2_sp_rms_parameter_displacement": (
            math.sqrt(squared_distance / parameter_count) if parameter_count else 0.0
        ),
        "l2_sp_parameter_count": parameter_count,
    }


# --------------------------------------------------------------------------

def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--model-id", default="bigcode/starcoderbase-1b")
    parser.add_argument("--dataset-id", default="HeyixInn0/Reorganized-humaneval")
    parser.add_argument("--dataset-revision", default="main")
    parser.add_argument("--contamination", type=float,
                        choices=(.25, .50, .75, 1.), required=True)
    parser.add_argument("--selection-seed", type=int, default=66)
    parser.add_argument("--training-seed", type=int, default=66)
    parser.add_argument("--epochs", type=float, default=200)
    # Defaults to -1 here, unlike the PEFT script's 20000, which silently
    # stopped 100pct training at epoch 122 when callers forgot to pass it.
    parser.add_argument("--max-steps", type=int, default=-1)
    parser.add_argument("--max-length", type=int, default=512)
    parser.add_argument("--learning-rate", type=float, default=2e-5)
    parser.add_argument("--lr-scheduler-type", default="constant")
    parser.add_argument("--warmup-ratio", type=float, default=0.0)
    parser.add_argument("--weight-decay", type=float, default=0.0)
    parser.add_argument("--max-grad-norm", type=float, default=1.0)
    parser.add_argument("--logging-steps", type=int, default=20)

    parser.add_argument("--per-device-train-batch-size", type=int, default=8)
    parser.add_argument("--gradient-accumulation-steps", type=int, default=1)
    parser.add_argument("--optim", default="adamw_torch_fused")
    parser.add_argument("--attn-implementation", default="sdpa",
                        choices=("sdpa", "eager", "flash_attention_2"))
    parser.add_argument("--gradient-checkpointing", action="store_true",
                        help="Trades ~30%% throughput for activation memory. A 1B "
                             "model at these batch sizes does not need it on an H100.")
    parser.add_argument("--torch-compile", action="store_true")
    parser.add_argument("--dataloader-num-workers", type=int, default=0,
                        help="0 is fastest here: the dataset is pre-tokenized and "
                             "held in memory, so workers only add per-epoch respawn "
                             "and IPC cost across many small batches.")

    parser.add_argument("--param-dtype", default="float32",
                        choices=("float32", "bfloat16"),
                        help="float32 + BF16 autocast is correct. bfloat16 stores "
                             "true 16-bit master weights and will silently round "
                             "small updates to zero; provided only for ablation.")
    parser.add_argument("--label-padding", default="mask",
                        choices=("mask", "dycodeeval"),
                        help="'mask' excludes pad positions from the loss. "
                             "'dycodeeval' trains them as targets, reproducing the "
                             "objective the PEFT runs matched.")
    parser.add_argument("--no-append-eos", dest="append_eos", action="store_false",
                        help="Do not append a trailing EOS. With --label-padding "
                             "mask this leaves the model with no stop supervision, "
                             "so generations run to max_length_generation.")
    parser.set_defaults(append_eos=True)

    parser.add_argument("--fsdp", default=None,
                        help="HF FSDP spec, e.g. 'full_shard auto_wrap'. Native "
                             "PyTorch sharding -- keeps AdamW exactly as the 1B "
                             "run used it, at the cost of global batch = world size.")
    parser.add_argument("--fsdp-layer-cls", default="GPTBigCodeBlock",
                        help="Transformer block class FSDP wraps.")
    parser.add_argument("--deepspeed", default=None,
                        help="Path to a DeepSpeed config. Required to full "
                             "fine-tune models too large for one GPU (ZeRO-3 "
                             "shards params/grads/optimizer across ranks).")
    parser.add_argument("--l2-sp-lambda", type=float, default=0.0)
    parser.add_argument("--milestone-epochs", default=None,
                        help="Override milestone epochs, e.g. '5 10 20'.")
    parser.add_argument("--milestone-dtype", default="bfloat16",
                        choices=("bfloat16", "float32"),
                        help="Milestones exist to be generated from; bfloat16 halves "
                             "their size at no cost to evaluation.")
    parser.add_argument("--save-steps", type=int, default=1000,
                        help="Resume checkpoints (optimizer state included). "
                             "0 disables them.")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument(
        "--milestone-eval-command",
        help=("Command run for epoch 0 and after milestone saves. Placeholders: "
              "{checkpoint}, {adapter} (alias), {epoch}, {fraction}, {run_dir}, "
              "{model_id}."),
    )
    return parser


def main():
    args = build_parser().parse_args()

    import datasets
    import torch
    from transformers import AutoTokenizer, set_seed

    set_seed(args.training_seed)
    raw = datasets.load_dataset(
        args.dataset_id, split="train", revision=args.dataset_revision
    )
    if len(raw) != 164:
        raise ValueError(f"Expected 164 reorganized HumanEval tasks; found {len(raw)}")
    required = {"data_id", "solution", "prefix", "entry_func"}
    missing = required - set(raw.column_names)
    if missing:
        raise ValueError(f"Reorganized HumanEval is missing columns: {sorted(missing)}")

    # Identical to the PEFT script so both leak the same problems.
    selected_count = int(len(raw) * args.contamination)
    selected = raw.shuffle(seed=args.selection_seed).select(range(selected_count))
    fraction_name = f"{int(args.contamination * 100):03d}pct"
    output_dir = Path(args.output_root) / fraction_name
    output_dir.mkdir(parents=True, exist_ok=True)
    metadata_path = output_dir / "experiment_metadata.json"
    existing_metadata = None
    if args.resume and metadata_path.is_file():
        existing_metadata = json.loads(metadata_path.read_text(encoding="utf-8"))

    if args.milestone_epochs:
        milestone_epochs = tuple(sorted(
            int(x) for x in args.milestone_epochs.replace(",", " ").split()
        ))
    else:
        milestone_epochs = MILESTONE_EPOCHS
    if args.epochs and milestone_epochs and max(milestone_epochs) > args.epochs:
        raise SystemExit(
            f"--milestone-epochs max ({max(milestone_epochs)}) exceeds --epochs "
            f"({args.epochs}); those milestones would never be reached."
        )

    tokenizer = AutoTokenizer.from_pretrained(args.model_id)
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token

    # Tokenize one solution at a time with no padding; the collator pads each
    # batch to its own longest member.
    budget = args.max_length - (1 if args.append_eos else 0)
    encoded, truncated, eos_appended = [], 0, 0
    for solution in selected["solution"]:
        ids = tokenizer(solution, truncation=True, max_length=budget,
                        add_special_tokens=True)["input_ids"]
        if len(ids) >= budget:
            truncated += 1
        if args.append_eos and ids and ids[-1] != tokenizer.eos_token_id:
            ids = ids + [tokenizer.eos_token_id]
            eos_appended += 1
        encoded.append(ids)

    lengths = [len(ids) for ids in encoded]
    audit = {
        "dataset_id": args.dataset_id,
        "dataset_revision_requested": args.dataset_revision,
        "dataset_fingerprint": raw._fingerprint,
        "dataset_task_count": len(raw),
        "selected_task_count": selected_count,
        "selected_task_ids": list(selected["data_id"]),
        "training_field": "solution",
        "objective": "full-parameter causal language modeling",
        "tokenization": (
            f"truncation=True, max_length={args.max_length}, per-batch dynamic padding"
        ),
        "label_padding_policy": args.label_padding,
        "append_eos": args.append_eos,
        "eos_tokens_appended": eos_appended,
        "truncated_examples": truncated,
        "token_length_min": min(lengths),
        "token_length_max": max(lengths),
        "token_length_mean": sum(lengths) / len(lengths),
        "collator": "CausalLMCollator, dynamic padding to multiple of 8",
    }
    atomic_json(output_dir / "preprocessing_audit.json", audit)
    print(json.dumps(audit, indent=2), flush=True)
    if args.prepare_only:
        return
    if not torch.cuda.is_available():
        raise RuntimeError("Training requires CUDA")
    # Fail fast before the checkpoint load. torch.cuda.is_available() reports
    # True for a device that is present but already held by another process
    # (EXCLUSIVE_PROCESS compute mode), and the failure only surfaces later at
    # .to(device) -- after minutes to hours of reading weights off lustre.
    try:
        _probe = torch.zeros(1, device="cuda")
        _probe.add_(1)
        torch.cuda.synchronize()
        del _probe
    except RuntimeError as exc:
        raise SystemExit(
            f"CUDA device present but unusable, refusing to load the model: {exc}"
        )

    import transformers
    from transformers import (AutoModelForCausalLM, Trainer, TrainerCallback,
                              TrainingArguments)
    from transformers.trainer_utils import get_last_checkpoint

    # Free throughput on H100 for the FP32 parameter path.
    torch.backends.cuda.matmul.allow_tf32 = True
    torch.backends.cudnn.allow_tf32 = True

    # Built BEFORE from_pretrained: under ZeRO-3 transformers inspects these
    # args and shards parameters at load time via zero.Init(). Constructing
    # them after the load would materialize the full model on every rank.
    training_kwargs = dict(
        output_dir=str(output_dir / "trainer_checkpoints"),
        num_train_epochs=args.epochs,
        max_steps=args.max_steps,
        learning_rate=args.learning_rate,
        lr_scheduler_type=args.lr_scheduler_type,
        warmup_ratio=args.warmup_ratio,
        weight_decay=args.weight_decay,
        max_grad_norm=args.max_grad_norm,
        per_device_train_batch_size=args.per_device_train_batch_size,
        gradient_accumulation_steps=args.gradient_accumulation_steps,
        optim=args.optim,
        gradient_checkpointing=args.gradient_checkpointing,
        dataloader_num_workers=args.dataloader_num_workers,
        dataloader_pin_memory=True,
        torch_compile=args.torch_compile,
        # BF16 autocast over FP32 master weights. fp16 is never correct here:
        # its GradScaler and a full fine-tune of a code LM diverge readily.
        bf16=True, fp16=False,
        # No eval: the PEFT script evaluated on its own training set every 2000
        # steps, which measured nothing and cost GPU time.
        eval_strategy="no",
        save_strategy="steps" if args.save_steps > 0 else "no",
        save_steps=args.save_steps if args.save_steps > 0 else 500,
        save_total_limit=1,
        load_best_model_at_end=False,
        logging_dir=str(output_dir / "logs"),
        logging_strategy="steps",
        logging_steps=args.logging_steps,
        remove_unused_columns=False,
        report_to="none",
        deepspeed=args.deepspeed,
        seed=args.training_seed,
        data_seed=args.training_seed,
    )
    parameters = inspect.signature(TrainingArguments).parameters
    if "eval_strategy" not in parameters:
        training_kwargs["evaluation_strategy"] = training_kwargs.pop("eval_strategy")
    if "torch_compile" not in parameters:
        training_kwargs.pop("torch_compile")
    if args.fsdp:
        training_kwargs["fsdp"] = args.fsdp
        training_kwargs["fsdp_config"] = {
            "transformer_layer_cls_to_wrap": [args.fsdp_layer_cls],
            # FULL_STATE_DICT so a milestone is an ordinary HF checkpoint the
            # evaluation harness can load without any FSDP awareness.
            "state_dict_type": "FULL_STATE_DICT",
            "limit_all_gathers": True,
        }
    training_args = TrainingArguments(**training_kwargs)

    if args.param_dtype == "bfloat16":
        print("WARNING: true BF16 master weights; small updates may round to zero.",
              flush=True)
    dtype = torch.float32 if args.param_dtype == "float32" else torch.bfloat16
    # The dtype kwarg was renamed: <4.56 accepts only `torch_dtype` (and
    # silently ignores a bare `dtype`, loading FP32 by surprise), >=4.56
    # deprecates `torch_dtype` in favor of `dtype`. Pick by version so the
    # request is always honored and never warns.
    dtype_kwarg = (
        "dtype"
        if tuple(int(part) for part in transformers.__version__.split(".")[:2]) >= (4, 56)
        else "torch_dtype"
    )
    model = AutoModelForCausalLM.from_pretrained(
        args.model_id, low_cpu_mem_usage=True,
        attn_implementation=args.attn_implementation, trust_remote_code=True,
        **{dtype_kwarg: dtype},
    )
    model.config.use_cache = False
    if args.gradient_checkpointing:
        model.gradient_checkpointing_enable()

    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    total = sum(p.numel() for p in model.parameters())
    print(f"trainable params: {trainable:,} || all params: {total:,} || "
          f"trainable%: {100 * trainable / total:.4f}", flush=True)

    # Snapshotted even at lambda=0 so the unregularized control reports the
    # same displacement diagnostics as a regularized run.
    # Fail fast on an undersized card. FP32 AdamW needs 16 bytes per parameter
    # (param + grad + exp_avg + exp_avg_sq); the OOM otherwise surfaces only at
    # the first optimizer step, after the checkpoint load has already been paid.
    if args.deepspeed:
        print("DeepSpeed active: optimizer state is sharded across ranks, "
              "skipping the single-device memory check.", flush=True)
    # Optimizer state dominates. AdamW keeps two FP32 moments per parameter
    # (8 B); Adafactor keeps only row/column factors, which are negligible.
    if "adafactor" in args.optim.lower():
        opt_bytes = 0
    elif "8bit" in args.optim.lower():
        opt_bytes = 2
    else:
        opt_bytes = 8
    param_grad_bytes = 8 if args.param_dtype == "float32" else 4
    bytes_per_param = param_grad_bytes + opt_bytes
    required = trainable * bytes_per_param
    world_size = int(os.environ.get("WORLD_SIZE", 1))
    if args.fsdp and world_size > 1:
        required /= world_size          # FSDP shards params, grads and optimizer
    available = torch.cuda.get_device_properties(0).total_memory
    print(f"params+grads+{args.optim} state needs ~{required / 2**30:.1f} GiB; "
          f"device has {available / 2**30:.1f} GiB", flush=True)
    if not args.deepspeed and required > 0.85 * available:
        raise SystemExit(
            f"Insufficient GPU memory for full fine-tuning: need ~"
            f"{required / 2**30:.1f} GiB of parameter+gradient+Adam state plus "
            f"activations, device has {available / 2**30:.1f} GiB "
            f"({torch.cuda.get_device_name(0)}). Request a larger GPU "
            f"(#SBATCH --constraint=h100)."
        )

    if args.deepspeed:
        if args.l2_sp_lambda:
            raise SystemExit(
                "--l2-sp-lambda is not supported with --deepspeed: under ZeRO-3 "
                "named_parameters() yields partitioned shards, so anchors would "
                "not correspond to whole tensors."
            )
        l2_sp_anchors = {}
    else:
        l2_sp_anchors = snapshot_trainable_parameters(
            model, pin_memory=args.l2_sp_lambda > 0
        )

    metadata = {
        **audit,
        "model_id": args.model_id,
        "contamination_fraction": args.contamination,
        "selection_seed": args.selection_seed,
        "training_seed": args.training_seed,
        "epochs_requested": args.epochs,
        "max_steps": args.max_steps,
        "learning_rate": args.learning_rate,
        "lr_scheduler_type": args.lr_scheduler_type,
        "warmup_ratio": args.warmup_ratio,
        "weight_decay": args.weight_decay,
        "per_device_train_batch_size": args.per_device_train_batch_size,
        "gradient_accumulation_steps": args.gradient_accumulation_steps,
        "optim": args.optim,
        "attn_implementation": args.attn_implementation,
        "gradient_checkpointing": args.gradient_checkpointing,
        "param_dtype": args.param_dtype,

        "autocast": "bf16",
        "trainable_parameters": trainable,
        "total_parameters": total,
        "tuning_method": "full",
        "l2_sp_lambda": args.l2_sp_lambda,
        "deepspeed": args.deepspeed,
        "fsdp": args.fsdp,
        "milestone_epochs": list(milestone_epochs),
        "milestone_dtype": args.milestone_dtype,
        "torch_version": torch.__version__,
        "transformers_version": transformers.__version__,
        "datasets_version": datasets.__version__,
        "completed_milestones": (
            existing_metadata.get("completed_milestones", []) if existing_metadata else []
        ),
    }
    atomic_json(metadata_path, metadata)

    def run_milestone(checkpoint, epoch):
        if not args.milestone_eval_command:
            return
        target = str(checkpoint) if checkpoint else "BASE"
        formatted = args.milestone_eval_command.format(
            checkpoint=target, adapter=target, epoch=epoch,
            fraction=fraction_name, run_dir=str(output_dir), model_id=args.model_id,
        )
        print(f"Running milestone evaluation: {formatted}", flush=True)
        subprocess.run(shlex.split(formatted), check=True)

    def save_milestone(live_model, accelerator, epoch):
        milestone_dir = output_dir / "milestones" / f"epoch_{epoch:03d}_model"
        if args.deepspeed or args.fsdp:
            # Trainer._save gathers the sharded FP32 params into a normal HF
            # checkpoint (needs stage3_gather_16bit_weights_on_model_save).
            trainer_ref[0].save_model(str(milestone_dir))
            tokenizer.save_pretrained(milestone_dir)
            return milestone_dir
        unwrapped = unwrap_model(live_model, accelerator)
        state_dict = unwrapped.state_dict()
        if args.milestone_dtype == "bfloat16":
            state_dict = {
                key: value.to(torch.bfloat16) if value.is_floating_point() else value
                for key, value in state_dict.items()
            }
        state_dict = {key: value.cpu() for key, value in state_dict.items()}
        unwrapped.save_pretrained(
            milestone_dir, state_dict=state_dict, safe_serialization=True
        )
        tokenizer.save_pretrained(milestone_dir)
        return milestone_dir

    class MilestoneCallback(TrainerCallback):
        """Writes a full HF checkpoint at each milestone epoch.

        Saves directly rather than setting control.should_save, so milestone
        writes stay independent of save_strategy and never collide with the
        optimizer-state checkpoints used for --resume.
        """

        def __init__(self, trainer_ref, completed=None):
            self.trainer_ref = trainer_ref
            self.completed = set(completed or [])

        def on_epoch_end(self, args_, state, control, **kwargs):
            if state.epoch is None:
                return control
            rounded = int(round(state.epoch))
            if abs(state.epoch - rounded) > 1e-6:
                return control
            if rounded not in milestone_epochs or rounded in self.completed:
                return control
            if not args_.should_save:
                self.completed.add(rounded)
                return control
            trainer = self.trainer_ref[0]
            milestone_dir = save_milestone(
                kwargs["model"], getattr(trainer, "accelerator", None), rounded
            )
            run_milestone(milestone_dir, rounded)
            self.completed.add(rounded)
            metadata["completed_milestones"] = sorted(self.completed)
            atomic_json(metadata_path, metadata)
            return control

    class L2SPTrainer(Trainer):
        def create_optimizer(self):
            optimizer = super().create_optimizer()
            if args.l2_sp_lambda == 0 or getattr(self, "_l2_sp_hook_registered", False):
                return optimizer
            if not hasattr(optimizer, "register_step_post_hook"):
                raise RuntimeError(
                    "This PyTorch optimizer lacks register_step_post_hook, which is "
                    "required for strict post-step decoupled L2-SP"
                )

            def l2_sp_post_step(stepped_optimizer, _args, _kwargs):
                unwrapped = unwrap_model(self.model, self.accelerator)
                applications = getattr(self, "_l2_sp_applications", 0)
                report = apply_decoupled_l2_sp(
                    unwrapped, l2_sp_anchors, args.l2_sp_lambda,
                    optimizer=stepped_optimizer,
                    verify_parameter_change=applications == 0,
                )
                self._l2_sp_applications = applications + 1
                self._l2_sp_matched_parameters = report["matched_parameters"]
                if applications == 0:
                    self._l2_sp_first_step_changed_elements = report["changed_elements"]

            optimizer.register_step_post_hook(l2_sp_post_step)
            self._l2_sp_hook_registered = True
            return optimizer


    trainer_ref = []
    callback = MilestoneCallback(trainer_ref, metadata["completed_milestones"])
    trainer = L2SPTrainer(
        model=model,
        args=training_args,
        train_dataset=SolutionDataset(encoded),
        data_collator=CausalLMCollator(tokenizer, args.label_padding),
        callbacks=[callback],
    )
    trainer_ref.append(trainer)

    checkpoint = get_last_checkpoint(str(training_args.output_dir)) if args.resume else None
    if checkpoint is None:
        run_milestone(None, 0)
    trainer.train(resume_from_checkpoint=checkpoint)

    final_dir = output_dir / "final_model"
    trainer.save_model(str(final_dir))
    tokenizer.save_pretrained(str(final_dir))
    trainer.save_state()

    metadata.update({
        "final_model": str(final_dir),
        "global_step": trainer.state.global_step,
        "final_epoch": trainer.state.epoch,
        "stopped_by_max_steps": (
            args.max_steps > 0 and trainer.state.global_step >= args.max_steps
        ),
        "l2_sp_optimizer_step_applications": getattr(trainer, "_l2_sp_applications", 0),
        "l2_sp_matched_parameter_tensors": getattr(
            trainer, "_l2_sp_matched_parameters", 0
        ),
        "l2_sp_first_step_changed_elements": getattr(
            trainer, "_l2_sp_first_step_changed_elements", 0
        ),
        "l2_sp_logged_training_loss_excludes_penalty": True,
    })
    if not args.deepspeed:
        metadata.update(
            l2_sp_statistics(unwrap_model(trainer.model, trainer.accelerator),
                             l2_sp_anchors, args.l2_sp_lambda)
        )
    atomic_json(metadata_path, metadata)
    print(json.dumps({k: metadata[k] for k in (
        "global_step", "final_epoch", "completed_milestones",
        "l2_sp_rms_parameter_displacement",
    )}, indent=2), flush=True)


if __name__ == "__main__":
    main()
