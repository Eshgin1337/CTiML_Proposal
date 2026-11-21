#!/usr/bin/env bash
#SBATCH --job-name=scb15b_contam
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus-per-task=1
#SBATCH --constraint=h100
#SBATCH --cpus-per-task=8
#SBATCH --mem=128G
#SBATCH --time=48:00:00
#SBATCH --output=logs/scb15b_contam_%j.out
#SBATCH --error=logs/scb15b_contam_%j.err

# LoRA contamination fine-tuning of StarCoderBase-$SIZE (any size; this recipe trained 1B, 7B and 15.5B).
#
# Same recipe as run_starcoderbase_1b_contamination.slurm: r=8, alpha=16,
# c_attn only (PEFT's GPTBigCode fallback -- 15.5B is the same architecture
# as the 1B, so the target set matches and the two scales stay comparable).
# fp16 weights are ~31 GB, so one H100 holds the model with room to spare.
#
# One fraction per job -- unlike the 1B, two 15.5B models will not co-reside
# on a single card, so there is no two-lane subshell here.
#
#   sbatch --export=ALL,SIZE=3b,FRACTION=1.00 scripts/slurm_scripts/finetune_lora.slurm
#
# Training only; milestone generation is submitted separately, as at 1B.

set -euo pipefail

REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
PYTHON="${PYTHON:-${VENV:-$HOME/envs/ctiml}/bin/python}"
HF_TOKEN_FILE="${HF_TOKEN_FILE:-$HOME/.cache/huggingface/token}"
FRACTION="${FRACTION:-1.00}"
SIZE="${SIZE:?set SIZE=1b, 3b, 7b or 15b}"
case "$SIZE" in 15b) DEFAULT_MODEL=bigcode/starcoderbase ;; *) DEFAULT_MODEL="bigcode/starcoderbase-$SIZE" ;; esac
MODEL_ID="${MODEL_ID:-$DEFAULT_MODEL}"
EPOCHS="${EPOCHS:-200}"
OUTPUT_ROOT="${OUTPUT_ROOT:-${RUNS_ROOT:-$REPO_ROOT/runs}/starcoderbase_${SIZE}_dycodeeval_exact_overfit}"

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

echo "Starting contamination=$FRACTION on $MODEL_ID"
nvidia-smi --query-gpu=index,name,memory.total --format=csv

# --max-steps -1 is load-bearing: the script defaults to 20000, which at
# batch size 1 silently stops 100pct training at epoch 122.
"$PYTHON" "$REPO_ROOT/scripts/fine_tuning_scripts/peft_finetune_starcoderbase_humaneval_contamination.py" \
    --output-root "$OUTPUT_ROOT" \
    --model-id "$MODEL_ID" \
    --dataset-id HeyixInn0/Reorganized-humaneval \
    --contamination "$FRACTION" \
    --selection-seed 66 \
    --training-seed 66 \
    --max-length 512 \
    --epochs "$EPOCHS" \
    --max-steps -1 \
    --learning-rate 5e-5 \
    --logging-steps 200 \
    --resume
