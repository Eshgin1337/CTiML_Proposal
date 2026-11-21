#!/usr/bin/env bash
#SBATCH --job-name=scb1b_contam
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus-per-task=2
#SBATCH --constraint=h100
#SBATCH --cpus-per-task=16
#SBATCH --mem=96G
#SBATCH --time=48:00:00
#SBATCH --output=logs/scb1b_contam_%j.out
#SBATCH --error=logs/scb1b_contam_%j.err

set -euo pipefail

REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
PYTHON="${PYTHON:-${VENV:-$HOME/envs/ctiml}/bin/python}"
HF_TOKEN_FILE="${HF_TOKEN_FILE:-$HOME/.cache/huggingface/token}"
OUTPUT_ROOT="${RUNS_ROOT:-$REPO_ROOT/runs}/starcoderbase_1b_dycodeeval_exact_overfit"
cd "$REPO_ROOT"

module purge || true
module load python cuda || true
[[ -x "$PYTHON" ]] || { echo "Python not found: $PYTHON" >&2; exit 1; }
export REPO_ROOT PYTHON HF_TOKEN_FILE

export TOKENIZERS_PARALLELISM=false
export HF_HOME="${HF_HOME:-$HOME/hf_cache}"
export HF_HUB_CACHE="${HF_HUB_CACHE:-$HF_HOME/hub}"
export TRANSFORMERS_CACHE="${TRANSFORMERS_CACHE:-$HF_HOME/transformers}"
mkdir -p "$OUTPUT_ROOT" "$REPO_ROOT/logs"

ALLOCATED_CUDA_DEVICES="${CUDA_VISIBLE_DEVICES:-0,1}"
IFS=',' read -r -a GPU_IDS <<<"$ALLOCATED_CUDA_DEVICES"
if [[ "${#GPU_IDS[@]}" -ne 2 ]]; then
    echo "Expected exactly two allocated GPUs; CUDA_VISIBLE_DEVICES=$ALLOCATED_CUDA_DEVICES" >&2
    exit 1
fi

if [[ -r "$HF_TOKEN_FILE" ]]; then
    export HF_TOKEN="${HF_TOKEN:-$(<"$HF_TOKEN_FILE")}"
    export HUGGINGFACE_HUB_TOKEN="$HF_TOKEN"
else
    echo "Hugging Face token not found: $HF_TOKEN_FILE" >&2
    exit 1
fi

run_fraction() {
    local gpu="$1"
    local fraction="$2"
    echo "Starting contamination=$fraction on allocated logical GPU=$gpu"
    CUDA_VISIBLE_DEVICES="$gpu" \
    "$PYTHON" "$REPO_ROOT/scripts/fine_tuning_scripts/peft_finetune_starcoderbase_humaneval_contamination.py" \
        --output-root "$OUTPUT_ROOT" \
        --model-id bigcode/starcoderbase-1b \
        --dataset-id HeyixInn0/Reorganized-humaneval \
        --contamination "$fraction" \
        --selection-seed 66 \
        --training-seed 66 \
        --max-length 512 \
        --epochs 200 \
        --max-steps -1 \
        --learning-rate 5e-5 \
        --logging-steps 200 \
        --resume
}

# Each subshell sees exactly one GPU, preserving per-step batch size 1.
# Training-only lanes; milestone generation is submitted separately afterward.
(
    run_fraction "${GPU_IDS[0]}" 0.25
    run_fraction "${GPU_IDS[0]}" 0.50
) >"$REPO_ROOT/logs/scb1b_lane_025_050_${SLURM_JOB_ID}.out" 2>&1 &
lane_a=$!

(
    run_fraction "${GPU_IDS[1]}" 0.75
    run_fraction "${GPU_IDS[1]}" 1.00
) >"$REPO_ROOT/logs/scb1b_lane_075_100_${SLURM_JOB_ID}.out" 2>&1 &
lane_b=$!

status=0
wait "$lane_a" || status=$?
wait "$lane_b" || status=$?
exit "$status"
