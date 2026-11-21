#!/usr/bin/env bash
#SBATCH --job-name=scb7b_fullft
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus-per-task=2
#SBATCH --constraint=h100
#SBATCH --cpus-per-task=16
#SBATCH --mem=128G
#SBATCH --time=48:00:00
#SBATCH --output=logs/scb7b_fullft_%j.out
#SBATCH --error=logs/scb7b_fullft_%j.err

# Full-parameter fine-tuning of StarCoderBase-7B via DeepSpeed ZeRO-3.
#
# Sized for this cluster: nodes carry at most 2 GPUs, which rules out the
# 15.5B (248 GB of FP32 AdamW state needs 4+ GPUs). The 7B needs ~117 GB,
# which shards to ~58 GB per GPU across 2xH100 -- the largest full fine-tune
# that fits here.
#
#   sbatch --export=ALL,FRACTION=1.00 scripts/slurm_scripts/finetune_full_deepspeed.slurm
#
# Global batch is NUM_GPUS x 1 = 2 (ZeRO-3 is data parallel), versus 1 for the
# StarCoderBase-1B full fine-tune. 16,400 optimizer steps at 100pct leakage.

set -euo pipefail

REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
PYTHON="${PYTHON:-${VENV:-$HOME/envs/ctiml}/bin/python}"
HF_TOKEN_FILE="${HF_TOKEN_FILE:-$HOME/.cache/huggingface/token}"
FRACTION="${FRACTION:-1.00}"
MODEL_ID="${MODEL_ID:-bigcode/starcoderbase-7b}"
EPOCHS="${EPOCHS:-200}"
LEARNING_RATE="${LEARNING_RATE:-1e-5}"
MILESTONE_EPOCHS="${MILESTONE_EPOCHS:-5 10 15 20 30 50 100 150 200}"
DS_CONFIG="${DS_CONFIG:-$REPO_ROOT/scripts/fine_tuning_scripts/ds_zero3_full_finetune.json}"
OUTPUT_ROOT="${OUTPUT_ROOT:-${RUNS_ROOT:-$REPO_ROOT/runs}/starcoderbase_7b_full_finetune}"

cd "$REPO_ROOT"
module purge || true
module load python cuda || true
[[ -x "$PYTHON" ]] || { echo "Python not found: $PYTHON" >&2; exit 1; }
[[ -r "$DS_CONFIG" ]] || { echo "DeepSpeed config not found: $DS_CONFIG" >&2; exit 1; }
"$PYTHON" -c "import deepspeed" 2>/dev/null || {
    echo "deepspeed is not installed in $PYTHON" >&2; exit 1; }

export TOKENIZERS_PARALLELISM=false
export PYTHONUNBUFFERED=1
export OMP_NUM_THREADS=8
export HF_HOME="${HF_HOME:-$HOME/hf_cache}"
export HF_HUB_CACHE="${HF_HUB_CACHE:-$HF_HOME/hub}"
export HF_HUB_OFFLINE="${HF_HUB_OFFLINE:-1}"
export HF_DATASETS_OFFLINE="${HF_DATASETS_OFFLINE:-1}"
mkdir -p "$OUTPUT_ROOT" "$REPO_ROOT/logs"

if [[ -r "$HF_TOKEN_FILE" ]]; then
    export HF_TOKEN="${HF_TOKEN:-$(<"$HF_TOKEN_FILE")}"
    export HUGGINGFACE_HUB_TOKEN="$HF_TOKEN"
fi

# Each milestone is a gathered ~31 GB FP32 checkpoint.
NEEDED_GB=$(( $(wc -w <<<"$MILESTONE_EPOCHS") * 16 + 30 ))
AVAIL_GB=$(df -BG --output=avail "$OUTPUT_ROOT" | tail -1 | tr -dc '0-9')
if (( AVAIL_GB < NEEDED_GB )); then
    echo "Need ~${NEEDED_GB}G under $OUTPUT_ROOT; only ${AVAIL_GB}G free." >&2
    exit 1
fi

NUM_GPUS="$(nvidia-smi --list-gpus | wc -l)"
echo "7B full fine-tune: fraction=$FRACTION gpus=$NUM_GPUS lr=$LEARNING_RATE"
echo "global batch = $NUM_GPUS x 1 (ZeRO-3 data parallel)"
nvidia-smi --query-gpu=index,name,memory.total --format=csv

# "$PYTHON" -m torch.distributed.run, not bare torchrun: the launcher lives in
# the venv's bin/ which is not on PATH under SLURM, and this guarantees the
# same interpreter that has torch/deepspeed installed.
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
        --param-dtype float32 \
        --label-padding mask \
        --l2-sp-lambda 0.0 \
        --save-steps 0 \
        --deepspeed "$DS_CONFIG" \
        --logging-steps 20
