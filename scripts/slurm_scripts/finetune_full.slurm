#!/usr/bin/env bash
#SBATCH --job-name=scb1b_fullft
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus-per-task=1
#SBATCH --constraint=h100
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=08:00:00
#SBATCH --output=logs/scb1b_fullft_%j.out
#SBATCH --error=logs/scb1b_fullft_%j.err

# Full-parameter contamination fine-tuning of StarCoderBase-1B or -3B (7B: use
# finetune_full_7b_single_gpu.slurm). 3B turns on gradient checkpointing automatically.
#
# One fraction per job, one GPU each -- submit all four in parallel:
#   for f in 0.25 0.50 0.75 1.00; do
#     sbatch --export=ALL,SIZE=3b,FRACTION=$f scripts/slurm_scripts/finetune_full.slurm
#   done
#
# --constraint=h100 IS required despite this being "only" a 1B model. Full
# fine-tuning in FP32 needs 16 bytes per parameter (params + grads + Adam
# exp_avg + exp_avg_sq) = ~18.2 GB of optimizer state alone, before any
# activations. Unconstrained, SLURM hands out 16 GB cards on some nodes and
# the job OOMs allocating exp_avg. Section 2's advice against constraining
# small jobs applies to inference, not to full-parameter training.

set -euo pipefail

REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
PYTHON="${PYTHON:-${VENV:-$HOME/envs/ctiml}/bin/python}"
HF_TOKEN_FILE="${HF_TOKEN_FILE:-$HOME/.cache/huggingface/token}"
FRACTION="${FRACTION:-1.00}"
SIZE="${SIZE:?set SIZE=1b, 3b, 7b or 15b}"
case "$SIZE" in 15b) DEFAULT_MODEL=bigcode/starcoderbase ;; *) DEFAULT_MODEL="bigcode/starcoderbase-$SIZE" ;; esac
MODEL_ID="${MODEL_ID:-$DEFAULT_MODEL}"
EPOCHS="${EPOCHS:-200}"
# Resume checkpoints cost ~13 GB each (FP32 params + AdamW state). At batch
# size 1 the run is ~32.8k steps, so save_steps=1000 would write 32 of them --
# more wall time in lustre I/O than in training. The run is well under an hour,
# so these are off by default; set SAVE_STEPS=8000 if you want requeue safety.
SAVE_STEPS="${SAVE_STEPS:-0}"
BATCH_SIZE="${BATCH_SIZE:-1}"
LEARNING_RATE="${LEARNING_RATE:-1e-5}"
OUTPUT_ROOT="${OUTPUT_ROOT:-${RUNS_ROOT:-$REPO_ROOT/runs}/starcoderbase_${SIZE}_full_finetune}"

cd "$REPO_ROOT"
module purge || true
module load python cuda || true
[[ -x "$PYTHON" ]] || { echo "Python not found: $PYTHON" >&2; exit 1; }

export TOKENIZERS_PARALLELISM=false
# Unbuffered so a hang is visible in the log at the line it happens.
export PYTHONUNBUFFERED=1
# The cache is pre-staged on the login node; going offline stops HF from
# making blocking metadata calls (revision="main" triggers one even for a
# fully cached repo) on compute nodes that may have no outbound route.
export HF_HUB_OFFLINE="${HF_HUB_OFFLINE:-1}"
export HF_DATASETS_OFFLINE="${HF_DATASETS_OFFLINE:-1}"
export OMP_NUM_THREADS=8
export HF_HOME="${HF_HOME:-$HOME/hf_cache}"
export HF_HUB_CACHE="${HF_HUB_CACHE:-$HF_HOME/hub}"
export TRANSFORMERS_CACHE="${TRANSFORMERS_CACHE:-$HF_HOME/transformers}"
mkdir -p "$OUTPUT_ROOT" "$REPO_ROOT/logs"

if [[ -r "$HF_TOKEN_FILE" ]]; then
    export HF_TOKEN="${HF_TOKEN:-$(<"$HF_TOKEN_FILE")}"
    export HUGGINGFACE_HUB_TOKEN="$HF_TOKEN"
else
    echo "Hugging Face token not found: $HF_TOKEN_FILE" >&2
    exit 1
fi

# 9 bf16 milestones (~2.2 GB each) + one fp32 resume checkpoint (~13 GB).
AVAIL_GB=$(df -BG --output=avail "$OUTPUT_ROOT" | tail -1 | tr -dc '0-9')
NEEDED_GB=50; EXTRA=()
if [[ "$SIZE" != 1b ]]; then NEEDED_GB=120; EXTRA=(--gradient-checkpointing); fi   # 3B: 9 x ~6 GB milestones
if (( AVAIL_GB < NEEDED_GB )); then
    echo "Need ~${NEEDED_GB}G under $OUTPUT_ROOT; only ${AVAIL_GB}G free." >&2
    exit 1
fi

echo "Full fine-tune: model=$MODEL_ID fraction=$FRACTION bs=$BATCH_SIZE lr=$LEARNING_RATE"
nvidia-smi --query-gpu=index,name,memory.total --format=csv

"$PYTHON" "$REPO_ROOT/scripts/fine_tuning_scripts/full_finetune_starcoderbase_humaneval_contamination.py" \
    --output-root "$OUTPUT_ROOT" \
    --model-id "$MODEL_ID" \
    --dataset-id HeyixInn0/Reorganized-humaneval \
    --contamination "$FRACTION" \
    --selection-seed 66 \
    --training-seed 66 \
    --max-length 512 \
    --epochs "$EPOCHS" \
    --max-steps -1 \
    --learning-rate "$LEARNING_RATE" \
    --lr-scheduler-type constant \
    --per-device-train-batch-size "$BATCH_SIZE" \
    --gradient-accumulation-steps 1 \
    --optim adamw_torch_fused \
    --attn-implementation sdpa \
    --param-dtype float32 \
    --label-padding mask \
    --l2-sp-lambda 0.0 \
    --save-steps "$SAVE_STEPS" \
    --logging-steps 20 \
    ${EXTRA[@]+"${EXTRA[@]}"} \
    --resume
