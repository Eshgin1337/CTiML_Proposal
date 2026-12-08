#!/usr/bin/env bash
#SBATCH --job-name=attention
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus-per-task=1
#SBATCH --constraint=h100
#SBATCH --cpus-per-task=4
#SBATCH --mem=64G
#SBATCH --time=03:00:00
#SBATCH --array=0-2
#SBATCH --output=logs/attention_%A_%a.out
#SBATCH --error=logs/attention_%A_%a.err
#
# Attention from the canonical solution onto the prompt tokens (teacher-forced, eager attention),
# StarCoderBase-$SIZE, $FRACTION (default 1b, 100pct):
#   array 0 = base (epoch 0), 1 = LoRA, 2 = full fine-tune (epoch $EPOCH, default 200)
# Input: data/$EXP/inputs.jsonl (default token_probs_renamed: original + renamed prompts,
# HumanEval + DyCodeEval). Output: results/attention/ (results/attention/$EXP/ for other EXPs),
# alias <size>_<kind> (+ _epNNN when EPOCH != 200). Resumable.
#
#   sbatch --exclude=evc11 --export=ALL,SIZE=3b scripts/slurm_scripts/attention.slurm
#   sbatch --exclude=evc11 --array=1-2 --export=ALL,SIZE=3b,EPOCH=50 scripts/slurm_scripts/attention.slurm
#   sbatch --exclude=evc11 --export=ALL,SIZE=3b,EXP=docstring_swap scripts/slurm_scripts/attention.slurm   # control

set -euo pipefail
REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
cd "$REPO_ROOT"
module purge || true
module load python cuda || true
source "${VENV:-$HOME/envs/ctiml}/bin/activate"

export TOKENIZERS_PARALLELISM=false
export PYTHONUNBUFFERED=1
export HF_HUB_OFFLINE="${HF_HUB_OFFLINE:-1}"   # models are pre-staged on the login node
export HF_HOME="${HF_HOME:-$HOME/hf_cache}"
export HF_HUB_CACHE="${HF_HUB_CACHE:-$HF_HOME/hub}"

# Which checkpoints: SIZE (1b|3b|7b|15b), EPOCH (milestone), FRACTION, all under RUNS_ROOT.
SIZE="${SIZE:-1b}"; EPOCH="${EPOCH:-200}"; FRACTION="${FRACTION:-100pct}"
RUNS_ROOT="${RUNS_ROOT:-$REPO_ROOT/runs}"
case "$SIZE" in 15b) BASE_MODEL=bigcode/starcoderbase ;; *) BASE_MODEL="bigcode/starcoderbase-$SIZE" ;; esac
EP="$(printf 'epoch_%03d' "$EPOCH")"
LORA_ADAPTER="${LORA_ADAPTER:-$RUNS_ROOT/starcoderbase_${SIZE}_dycodeeval_exact_overfit/$FRACTION/milestones/${EP}_adapter}"
FULL_MODEL="${FULL_MODEL:-$RUNS_ROOT/starcoderbase_${SIZE}_full_finetune/$FRACTION/milestones/${EP}_model}"
# Alias = <size>_<kind>; non-default epochs get _epNNN, other leakage levels _<fraction>.
SUFFIX=""
[[ "$EPOCH" == 200 ]] || SUFFIX="_ep$(printf '%03d' "$EPOCH")"
[[ "$FRACTION" == 100pct ]] || SUFFIX="${SUFFIX}_$FRACTION"
EXP="${EXP:-token_probs_renamed}"
INPUTS="$REPO_ROOT/data/$EXP/inputs.jsonl"
OUT_DIR="$REPO_ROOT/results/attention"
[[ "$EXP" == token_probs_renamed ]] || OUT_DIR="$OUT_DIR/$EXP"
RAW_DIR="${RAW_DIR:-$REPO_ROOT/results/attention/raw}"   # per-head tensors, gitignored

[[ -f "$INPUTS" ]] || { echo "FATAL: missing $INPUTS" >&2; exit 1; }
(cd "$(dirname "$INPUTS")" && sha256sum -c inputs.sha256) || { echo "FATAL: inputs.jsonl checksum mismatch" >&2; exit 1; }
mkdir -p logs "$OUT_DIR"

case "${SLURM_ARRAY_TASK_ID:-0}" in
    0) ARGS=(--alias "${SIZE}_base" --model "$BASE_MODEL" --epoch 0) ;;
    1) [[ -f "$LORA_ADAPTER/adapter_config.json" ]] || { echo "FATAL: missing $LORA_ADAPTER" >&2; exit 1; }
       ARGS=(--alias "${SIZE}_lora$SUFFIX" --model "$BASE_MODEL" --adapter "$LORA_ADAPTER" --epoch "$EPOCH") ;;
    2) [[ -f "$FULL_MODEL/config.json" ]] || { echo "FATAL: missing $FULL_MODEL" >&2; exit 1; }
       ARGS=(--alias "${SIZE}_full$SUFFIX" --model "$FULL_MODEL" --epoch "$EPOCH") ;;
    *) echo "FATAL: array index must be 0-2" >&2; exit 1 ;;
esac

echo "task ${SLURM_ARRAY_TASK_ID:-0} on $(hostname): ${ARGS[*]}"
python -c "import torch, sys; sys.exit(0 if torch.cuda.is_available() else 3)" \
    || { echo "FATAL: no usable GPU on $(hostname); resubmit with --exclude=$(hostname)" >&2; exit 3; }
python scripts/attribution_scripts/extract_attention.py "${ARGS[@]}" --tokenizer "$BASE_MODEL" \
    --inputs "$INPUTS" --out-dir "$OUT_DIR" --raw-dir "$RAW_DIR" --device cuda --dtype float32
