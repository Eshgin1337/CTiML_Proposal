#!/usr/bin/env bash
#SBATCH --job-name=scb7b_fullft1
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus-per-task=1
#SBATCH --constraint=h100
#SBATCH --cpus-per-task=8
#SBATCH --mem=96G
#SBATCH --time=24:00:00
#SBATCH --output=logs/scb7b_fullft1_%j.out
#SBATCH --error=logs/scb7b_fullft1_%j.err

# Full-parameter fine-tuning of StarCoderBase-7B on ONE GPU, no DeepSpeed.
#
# AdamW would need ~117 GB (two FP32 moments per parameter) and so required
# ZeRO-3 sharding. Adafactor's state is factored to row/column vectors, which
# drops the requirement to ~58 GB: params 29 + grads 29. That fits one H100,
# removing the distributed launcher, the rank races and the DeepSpeed install
# from the critical path entirely.
#
# It also runs at global batch 1, matching the StarCoderBase-1B full
# fine-tune exactly -- unlike the 2-GPU ZeRO-3 plan, which forced batch 2.
#
#   sbatch --export=ALL,FRACTION=1.00 scripts/slurm_scripts/finetune_full_7b_single_gpu.slurm

set -euo pipefail

REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
PYTHON="${PYTHON:-${VENV:-$HOME/envs/ctiml}/bin/python}"
HF_TOKEN_FILE="${HF_TOKEN_FILE:-$HOME/.cache/huggingface/token}"
FRACTION="${FRACTION:-1.00}"
MODEL_ID="${MODEL_ID:-bigcode/starcoderbase-7b}"
EPOCHS="${EPOCHS:-200}"
LEARNING_RATE="${LEARNING_RATE:-1e-5}"
MILESTONE_EPOCHS="${MILESTONE_EPOCHS:-5 10 15 20 30 50 100 150 200}"
OPTIM="${OPTIM:-adafactor}"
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

echo "7B full fine-tune (single GPU, $OPTIM): fraction=$FRACTION lr=$LEARNING_RATE"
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
    --milestone-epochs "$MILESTONE_EPOCHS" \
    --per-device-train-batch-size 1 \
    --gradient-accumulation-steps 1 \
    --gradient-checkpointing \
    --optim "$OPTIM" \
    --param-dtype float32 \
    --label-padding mask \
    --l2-sp-lambda 0.0 \
    --save-steps 0 \
    --logging-steps 50
