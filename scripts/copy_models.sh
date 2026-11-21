#!/usr/bin/env bash
# Copy Eshgin's trained checkpoints (milestones + run metadata) into your RUNS_ROOT on Newton.
# Skips trainer_checkpoints/ and final_adapter/ (resume state, not needed for inference).
#
#   bash scripts/copy_models.sh                         # 100pct of every trained run (~25 GB)
#   FRACTIONS="025pct 050pct 075pct 100pct" bash scripts/copy_models.sh   # all leakage levels (~110 GB)
#   RUNS="starcoderbase_1b_full_finetune" bash scripts/copy_models.sh     # one run only
set -euo pipefail

SRC="${SRC:-/lustre/fs1/home/es256599/FSE_27/important_files/results_new}"
RUNS_ROOT="${RUNS_ROOT:-$(pwd)/runs}"
RUNS="${RUNS:-starcoderbase_1b_dycodeeval_exact_overfit starcoderbase_1b_full_finetune starcoderbase_7b_dycodeeval_exact_overfit starcoderbase_15b_dycodeeval_exact_overfit}"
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
