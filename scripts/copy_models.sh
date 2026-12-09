#!/usr/bin/env bash
# Copy trained milestones from a shared checkpoint directory.
set -euo pipefail

SRC="${SRC:?set SRC to the shared checkpoint directory}"
RUNS_ROOT="${RUNS_ROOT:-$(pwd)/runs}"
RUNS="${RUNS:-starcoderbase_1b_dycodeeval_exact_overfit starcoderbase_1b_full_finetune starcoderbase_7b_dycodeeval_exact_overfit starcoderbase_7b_full_finetune starcoderbase_3b_dycodeeval_exact_overfit starcoderbase_3b_full_finetune}"
FRACTIONS="${FRACTIONS:-100pct}"

mkdir -p "$RUNS_ROOT"
for run in $RUNS; do
  for frac in $FRACTIONS; do
    [[ -d "$SRC/$run/$frac" ]] || { echo "skip (not trained): $run/$frac"; continue; }
    echo "copying $run/$frac -> $RUNS_ROOT/$run/$frac"
    mkdir -p "$RUNS_ROOT/$run/$frac"
    rsync -a --info=progress2 \
      --exclude 'trainer_checkpoints/' --exclude 'final_adapter/' --exclude 'final_model/' \
      "$SRC/$run/$frac/" "$RUNS_ROOT/$run/$frac/"
  done
done
echo "done. Milestones are in $RUNS_ROOT/<run>/<fraction>/milestones/epoch_NNN_{adapter,model}"
