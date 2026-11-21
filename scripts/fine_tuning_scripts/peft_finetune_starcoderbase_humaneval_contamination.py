#!/usr/bin/env python3
"""Reproduce DyCodeEval LoRA overfitting with milestone evaluation hooks."""

import argparse
import inspect
import json
import shlex
import subprocess
from pathlib import Path

MILESTONE_EPOCHS = (5, 10, 20, 30, 50, 100, 150, 200)


def atomic_json(path, value):
    path = Path(path)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--model-id", default="bigcode/starcoderbase-1b")
    parser.add_argument("--dataset-id", default="HeyixInn0/Reorganized-humaneval")
    parser.add_argument("--dataset-revision", default="main")
    parser.add_argument("--contamination", type=float, choices=(.25, .50, .75, 1.), required=True)
    parser.add_argument("--selection-seed", type=int, default=66)
    parser.add_argument("--training-seed", type=int, default=66)
    parser.add_argument("--epochs", type=float, default=200)
    parser.add_argument("--max-steps", type=int, default=20000)
    parser.add_argument("--max-length", type=int, default=512)
    parser.add_argument("--learning-rate", type=float, default=5e-5)
    parser.add_argument("--logging-steps", type=int, default=200)
    parser.add_argument("--resume", action="store_true")
    # --- continuation from an already-trained adapter ---
    # NOTE: --resume restores the FINISHED linear LR schedule (lr ~= 0) and so
    # makes no further progress. To keep training past the original run, use
    # --init-adapter instead: it loads those trained weights and starts a
    # FRESH schedule, with its own output-root so nothing is overwritten.
    parser.add_argument("--init-adapter",
                        help="Path to an existing LoRA adapter to continue training from "
                             "(fresh optimizer + LR schedule).")
    parser.add_argument("--epoch-offset", type=int, default=0,
                        help="Added to epoch numbers when naming milestones, so a "
                             "continuation run from epoch 200 labels its checkpoints 200+N.")
    parser.add_argument("--milestone-epochs", default=None,
                        help="Override milestone epochs, RELATIVE to this run's start "
                             "(e.g. '25 50 100 200'). Names use --epoch-offset.")
    parser.add_argument("--lr-scheduler-type", default="linear",
                        help="HF scheduler. 'constant' keeps the LR flat, which is usually "
                             "what you want for a short continuation run.")
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument(
        "--milestone-eval-command",
        help=("Command run for epoch 0 and after milestone saves. Placeholders: "
              "{adapter}, {epoch}, {fraction}, {run_dir}, {model_id}."),
    )
    args = parser.parse_args()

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

    selected_count = int(len(raw) * args.contamination)
    selected = raw.shuffle(seed=args.selection_seed).select(range(selected_count))
    fraction_name = f"{int(args.contamination * 100):03d}pct"
    output_dir = Path(args.output_root) / fraction_name
    output_dir.mkdir(parents=True, exist_ok=True)
    existing_metadata = None
    metadata_path = output_dir / "experiment_metadata.json"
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
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    # This deliberately matches DyCodeEval/overfit_train.py, including its
    # full-solution labels and batched padding behavior.
    def tokenize_batch(batch):
        encoded = tokenizer(
            batch["solution"], truncation=True, max_length=args.max_length,
            padding=True, return_tensors=None,
        )
        encoded["labels"] = [ids.copy() for ids in encoded["input_ids"]]
        return encoded

    tokenized = selected.map(
        tokenize_batch, batched=True, remove_columns=selected.column_names,
        desc="Applying DyCodeEval full-solution tokenization",
    )
    pad_targets = sum(
        token == tokenizer.pad_token_id and mask == 0
        for ids, masks in zip(tokenized["labels"], tokenized["attention_mask"])
        for token, mask in zip(ids, masks)
    )
    audit = {
        "dataset_id": args.dataset_id,
        "dataset_revision_requested": args.dataset_revision,
        "dataset_fingerprint": raw._fingerprint,
        "dataset_task_count": len(raw),
        "selected_task_count": selected_count,
        "selected_task_ids": list(selected["data_id"]),
        "training_field": "solution",
        "objective": "DyCodeEval full-sequence causal language modeling",
        "tokenization": "truncation=True, max_length=512, padding=True",
        "padded_positions_copied_to_labels": pad_targets,
        "effective_prebaked_padding_target": "tokenizer EOS/pad token ID",
        "collator": "DataCollatorForSeq2Seq, matching released DyCodeEval",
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

    import peft
    import transformers
    from peft import LoraConfig, TaskType, get_peft_model
    from transformers import (AutoModelForCausalLM, DataCollatorForSeq2Seq,
                              Trainer, TrainerCallback, TrainingArguments)
    from transformers.trainer_utils import get_last_checkpoint

    model = AutoModelForCausalLM.from_pretrained(
        args.model_id, torch_dtype=torch.float16, low_cpu_mem_usage=True,
        trust_remote_code=True,
    )
    model.config.use_cache = False
    model.model_name = args.model_id.split("/")[-1]
    if args.init_adapter:
        from peft import PeftModel
        adapter_path = Path(args.init_adapter)
        if not (adapter_path / "adapter_config.json").is_file():
            raise SystemExit(f"No adapter_config.json in --init-adapter {adapter_path}")
        print(f"Continuing from trained adapter: {adapter_path}", flush=True)
        model = PeftModel.from_pretrained(model, str(adapter_path), is_trainable=True)
        loaded_rank = json.loads((adapter_path / "adapter_config.json").read_text())["r"]
        print(f"  loaded LoRA rank r={loaded_rank} (rank cannot be changed on continuation)",
              flush=True)
    else:
        model = get_peft_model(model, LoraConfig(
            r=8, lora_alpha=16, lora_dropout=.1, bias="none",
            task_type=TaskType.CAUSAL_LM,
        ))
    model.print_trainable_parameters()

    metadata = {
        **audit,
        "model_id": args.model_id,
        "contamination_fraction": args.contamination,
        "selection_seed": args.selection_seed,
        "training_seed": args.training_seed,
        "epochs_requested": args.epochs,
        "max_steps": args.max_steps,
        "learning_rate": args.learning_rate,
        "per_device_train_batch_size": 1,
        "lora": {"rank": 8, "alpha": 16, "dropout": .1, "bias": "none"},
        "milestone_epochs": list(milestone_epochs),
        "init_adapter": args.init_adapter,
        "epoch_offset": args.epoch_offset,
        "lr_scheduler_type": args.lr_scheduler_type,
        "torch_version": torch.__version__,
        "transformers_version": transformers.__version__,
        "datasets_version": datasets.__version__,
        "peft_version": peft.__version__,
        "completed_milestones": (
            existing_metadata.get("completed_milestones", [])
            if existing_metadata else []
        ),
    }
    atomic_json(metadata_path, metadata)

    def run_milestone(adapter, epoch):
        if not args.milestone_eval_command:
            return
        formatted = args.milestone_eval_command.format(
            adapter=str(adapter) if adapter else "BASE", epoch=epoch,
            fraction=fraction_name, run_dir=str(output_dir), model_id=args.model_id,
        )
        print(f"Running milestone evaluation: {formatted}", flush=True)
        subprocess.run(shlex.split(formatted), check=True)

    # A milestone adapter is saved before its external evaluation runs. If the
    # evaluator fails (for example because an environment dependency is
    # missing), resume must backfill that evaluation instead of silently
    # continuing past the epoch.
    if args.resume and args.milestone_eval_command:
        for epoch in MILESTONE_EPOCHS:
            milestone_dir = (output_dir / "milestones" /
                             f"epoch_{epoch + args.epoch_offset:03d}_adapter")
            metrics_path = (
                output_dir / "evaluations" / f"epoch_{epoch:03d}" /
                "bigcode_humaneval" / "metrics.json"
            )
            if (milestone_dir / "adapter_config.json").is_file() and not metrics_path.is_file():
                print(f"Backfilling incomplete milestone evaluation at epoch {epoch}", flush=True)
                run_milestone(milestone_dir, epoch)
                completed = set(metadata["completed_milestones"])
                completed.add(epoch)
                metadata["completed_milestones"] = sorted(completed)
                atomic_json(metadata_path, metadata)

    class MilestoneCallback(TrainerCallback):
        def __init__(self, completed=None):
            self.pending_epoch = None
            self.completed = set(completed or [])

        def on_epoch_end(self, args_, state, control, **kwargs):
            if state.epoch is None:
                return control
            rounded = int(round(state.epoch))
            if (abs(state.epoch - rounded) < 1e-6 and rounded in milestone_epochs
                    and rounded not in self.completed):
                self.pending_epoch = rounded
                control.should_save = True
            return control

        def on_save(self, args_, state, control, **kwargs):
            if self.pending_epoch is None:
                return control
            epoch = self.pending_epoch
            try:
                milestone_dir = (output_dir / "milestones" /
                                 f"epoch_{epoch + args.epoch_offset:03d}_adapter")
                kwargs["model"].save_pretrained(milestone_dir)
                tokenizer.save_pretrained(milestone_dir)
                run_milestone(milestone_dir, epoch + args.epoch_offset)
                self.completed.add(epoch)
                metadata["completed_milestones"] = sorted(self.completed)
                atomic_json(output_dir / "experiment_metadata.json", metadata)
            finally:
                self.pending_epoch = None
            return control

    training_kwargs = dict(
        output_dir=str(output_dir / "trainer_checkpoints"),
        evaluation_strategy="steps", save_strategy="steps",
        eval_steps=2000, save_steps=2000, learning_rate=args.learning_rate,
        per_device_train_batch_size=1, per_device_eval_batch_size=4,
        num_train_epochs=args.epochs, max_steps=args.max_steps,
        logging_dir=str(output_dir / "logs"), logging_strategy="steps",
        logging_steps=args.logging_steps, save_total_limit=2,
        load_best_model_at_end=True, fp16=True, report_to="none",
        lr_scheduler_type=args.lr_scheduler_type,
        seed=args.training_seed, data_seed=args.training_seed,
    )
    if "eval_strategy" in inspect.signature(TrainingArguments).parameters:
        training_kwargs["eval_strategy"] = training_kwargs.pop("evaluation_strategy")
    training_args = TrainingArguments(**training_kwargs)
    callback = MilestoneCallback(metadata["completed_milestones"])
    trainer = Trainer(
        model=model, args=training_args, train_dataset=tokenized,
        eval_dataset=tokenized,
        data_collator=DataCollatorForSeq2Seq(
            tokenizer, pad_to_multiple_of=8, return_tensors="pt", padding=True
        ), callbacks=[callback],
    )

    checkpoint = get_last_checkpoint(str(training_args.output_dir)) if args.resume else None
    if checkpoint is None and not args.init_adapter:
        run_milestone(None, 0)
    trainer.train(resume_from_checkpoint=checkpoint)

    final_dir = output_dir / "final_adapter"
    trainer.save_model(str(final_dir))
    tokenizer.save_pretrained(str(final_dir))
    trainer.save_state()
    metadata.update({
        "final_adapter": str(final_dir), "global_step": trainer.state.global_step,
        "final_epoch": trainer.state.epoch,
        "best_checkpoint": trainer.state.best_model_checkpoint,
        "stopped_by_max_steps": (
            args.max_steps > 0 and trainer.state.global_step >= args.max_steps
        ),
    })
    atomic_json(output_dir / "experiment_metadata.json", metadata)


if __name__ == "__main__":
    main()
