#!/usr/bin/env bash
#SBATCH --job-name=scb7b_fullftF
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus-per-task=2
#SBATCH --constraint=h100
#SBATCH --cpus-per-task=16
#SBATCH --mem=200G
#SBATCH --time=24:00:00
#SBATCH --output=logs/scb7b_fullftF_%j.out
#SBATCH --error=logs/scb7b_fullftF_%j.err

# Full-parameter fine-tuning of StarCoderBase-7B with PyTorch FSDP.
#
# Matches the StarCoderBase-1B full fine-tune exactly on optimizer (AdamW,
# fused), dtype (FP32 params + BF16 autocast), LR (1e-5 constant), objective,
# milestones and seeds. FSDP full_shard splits params/grads/optimizer across
# 2 GPUs: ~117 GB total, ~58 GB per card.
#
# THE ONE DIFFERENCE from the 1B run: FSDP is data parallel, so the global
# batch is 2 rather than 1, giving 16,400 optimizer steps instead of 32,800.
# No single GPU holds AdamW state for a 7B model, so this is unavoidable if
# the optimizer is to stay the same. Native PyTorch -- no DeepSpeed.
#
#   sbatch --export=ALL,FRACTION=1.00 scripts/slurm_scripts/finetune_full_7b_fsdp.slurm

set -euo pipefail

REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
PYTHON="${PYTHON:-${VENV:-$HOME/envs/ctiml}/bin/python}"
HF_TOKEN_FILE="${HF_TOKEN_FILE:-$HOME/.cache/huggingface/token}"
FRACTION="${FRACTION:-1.00}"
MODEL_ID="${MODEL_ID:-bigcode/starcoderbase-7b}"
EPOCHS="${EPOCHS:-200}"
LEARNING_RATE="${LEARNING_RATE:-1e-5}"
MILESTONE_EPOCHS="${MILESTONE_EPOCHS:-5 10 15 20 30 50 100 150 200}"
OPTIM="${OPTIM:-adamw_torch_fused}"
OUTPUT_ROOT="${OUTPUT_ROOT:-${RUNS_ROOT:-$REPO_ROOT/runs}/starcoderbase_7b_full_finetune}"

cd "$REPO_ROOT"
module purge || true
module load python cuda || true
[[ -x "$PYTHON" ]] || { echo "Python not found: $PYTHON" >&2; exit 1; }

export TOKENIZERS_PARALLELISM=false
export PYTHONUNBUFFERED=1
export HF_HOME="${HF_HOME:-$HOME/hf_cache}"
export HF_HUB_CACHE="${HF_HUB_CACHE:-$HF_HOME/hub}"
export HF_HUB_OFFLINE="${HF_HUB_OFFLINE:-1}"
export HF_DATASETS_OFFLINE="${HF_DATASETS_OFFLINE:-1}"
mkdir -p "$OUTPUT_ROOT" "$REPO_ROOT/logs"

if [[ -r "$HF_TOKEN_FILE" ]]; then
    export HF_TOKEN="${HF_TOKEN:-$(<"$HF_TOKEN_FILE")}"
    export HUGGINGFACE_HUB_TOKEN="$HF_TOKEN"
fi

# 9 bf16 milestones at ~15 GB each.
AVAIL_GB=$(df -BG --output=avail "$OUTPUT_ROOT" | tail -1 | tr -dc '0-9')
(( AVAIL_GB >= 180 )) || { echo "Need ~180G under $OUTPUT_ROOT; ${AVAIL_GB}G free." >&2; exit 1; }

NUM_GPUS="$(nvidia-smi --list-gpus | wc -l)"
echo "7B full fine-tune (FSDP, $NUM_GPUS GPUs, $OPTIM): fraction=$FRACTION lr=$LEARNING_RATE"
echo "global batch = $NUM_GPUS x 1"
nvidia-smi --query-gpu=index,name,memory.total --format=csv

"$PYTHON" -m torch.distributed.run --standalone --nnodes=1 --nproc_per_node="$NUM_GPUS" \
    "$REPO_ROOT/scripts/fine_tuning_scripts/full_finetune_starcoderbase_humaneval_contamination.py" \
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
    --milestone-epochs "$MILESTONE_EPOCHS" \
    --per-device-train-batch-size 1 \
    --gradient-accumulation-steps 1 \
    --gradient-checkpointing \
    --optim "$OPTIM" \
    --fsdp "full_shard auto_wrap" \
    --fsdp-layer-cls GPTBigCodeBlock \
    --param-dtype float32 \
    --label-padding mask \
    --l2-sp-lambda 0.0 \
    --save-steps 0 \
    --logging-steps 50
