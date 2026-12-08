#!/usr/bin/env bash
#SBATCH --job-name=attention
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus-per-task=1
#SBATCH --constraint=h100
#SBATCH --cpus-per-task=4
#SBATCH --mem=96G
#SBATCH --time=08:00:00
#SBATCH --array=0-2
#SBATCH --output=logs/attention_%A_%a.out
#SBATCH --error=logs/attention_%A_%a.err
#
# Attention extraction (README section 4), StarCoderBase-$SIZE, $FRACTION (default 7b, 100pct):
#   array 0 = base (epoch 0), 1 = LoRA, 2 = full fine-tune (epoch $EPOCH, default 200)
# Input: data/$EXP/inputs.jsonl (default token_probs_renamed). Output: results/attention/. Resumable.
#
#   sbatch --exclude=evc11 --export=ALL,SIZE=7b scripts/slurm_scripts/attention_7b.slurm
#   sbatch --exclude=evc11 --array=1 --export=ALL,SIZE=7b scripts/slurm_scripts/attention_7b.slurm   # LoRA only
#   sbatch --exclude=evc11 --array=1 --export=ALL,SIZE=7b,EPOCH=50 scripts/slurm_scripts/attention_7b.slurm  # extra epoch

set -euo pipefail
REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
cd "$REPO_ROOT"
module purge || true
module load python cuda || true
source "${VENV:-$HOME/envs/ctiml}/bin/activate"

export TOKENIZERS_PARALLELISM=false
export HF_HOME="${HF_HOME:-$HOME/hf_cache}"
export HF_HUB_CACHE="${HF_HUB_CACHE:-$HF_HOME/hub}"
export HF_HUB_OFFLINE="${HF_HUB_OFFLINE:-1}"

SIZE="${SIZE:-7b}"; EPOCH="${EPOCH:-200}"; FRACTION="${FRACTION:-100pct}"
RUNS_ROOT="${RUNS_ROOT:-$REPO_ROOT/runs}"
case "$SIZE" in 15b) BASE_MODEL=bigcode/starcoderbase ;; *) BASE_MODEL="bigcode/starcoderbase-$SIZE" ;; esac
EP="$(printf 'epoch_%03d' "$EPOCH")"
LORA_ADAPTER="${LORA_ADAPTER:-$RUNS_ROOT/starcoderbase_${SIZE}_dycodeeval_exact_overfit/$FRACTION/milestones/${EP}_adapter}"
FULL_MODEL="${FULL_MODEL:-$RUNS_ROOT/starcoderbase_${SIZE}_full_finetune/$FRACTION/milestones/${EP}_model}"
# Alias = <size>_<kind>; epochs other than 200 get an _epNNN suffix (base is always epoch 0 -> no suffix).
SUF=""; [[ "$EPOCH" != "200" ]] && SUF="_ep$(printf '%03d' "$EPOCH")"
EXP="${EXP:-token_probs_renamed}"
INPUTS="$REPO_ROOT/data/$EXP/inputs.jsonl"
OUT_DIR="${OUT_DIR:-$REPO_ROOT/results/attention}"
DTYPE="${DTYPE:-bfloat16}"

[[ -f "$INPUTS" ]] || { echo "FATAL: missing $INPUTS" >&2; exit 1; }
(cd "$(dirname "$INPUTS")" && sha256sum -c inputs.sha256) || { echo "FATAL: inputs.jsonl checksum mismatch" >&2; exit 1; }
mkdir -p logs "$OUT_DIR"

case "${SLURM_ARRAY_TASK_ID:-0}" in
    0) ARGS=(--alias "${SIZE}_base" --model "$BASE_MODEL" --epoch 0) ;;
    1) [[ -f "$LORA_ADAPTER/adapter_config.json" ]] || { echo "FATAL: missing $LORA_ADAPTER" >&2; exit 1; }
       ARGS=(--alias "${SIZE}_lora${SUF}" --model "$BASE_MODEL" --adapter "$LORA_ADAPTER" --epoch "$EPOCH") ;;
    2) [[ -f "$FULL_MODEL/config.json" ]] || { echo "FATAL: missing $FULL_MODEL" >&2; exit 1; }
       ARGS=(--alias "${SIZE}_full${SUF}" --model "$FULL_MODEL" --epoch "$EPOCH") ;;
    *) echo "FATAL: array index must be 0-2" >&2; exit 1 ;;
esac

echo "task ${SLURM_ARRAY_TASK_ID:-0} on $(hostname): ${ARGS[*]}"
python -c "import torch, sys; sys.exit(0 if torch.cuda.is_available() else 3)" \
    || { echo "FATAL: no usable GPU on $(hostname); resubmit with --exclude=$(hostname)" >&2; exit 3; }
python scripts/attribution_scripts/extract_attention_7b.py "${ARGS[@]}" --tokenizer "$BASE_MODEL" \
    --inputs "$INPUTS" --out-dir "$OUT_DIR" --device cuda --dtype "$DTYPE"
