#!/usr/bin/env bash
#SBATCH --job-name=token_probs
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus-per-task=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=01:00:00
#SBATCH --array=0-2
#SBATCH --output=logs/token_probs_%A_%a.out
#SBATCH --error=logs/token_probs_%A_%a.err
#
# Per-token probabilities of prompt + canonical body (original HumanEval and the 5
# DyCodeEval perturbations, 127 tasks = 762 rows) for StarCoderBase-$SIZE (default 1b):
#   array 0 = base, 1 = LoRA, 2 = full fine-tune (epoch $EPOCH, default 200)   (all 100pct)
# Input: data/token_probs/inputs.jsonl (built on the Mac by
# scripts/attribution_scripts/build_token_prob_inputs.py; copy it here first and check inputs.sha256).
#
#   sbatch scripts/slurm_scripts/token_probs.slurm
#   sbatch --array=1 scripts/slurm_scripts/token_probs.slurm      # one model only
#   sbatch --export=ALL,EXP=token_probs_renamed scripts/slurm_scripts/token_probs.slurm   # renaming prompts

set -euo pipefail
REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
cd "$REPO_ROOT"
module purge || true
module load python cuda || true
source "${VENV:-$HOME/envs/ctiml}/bin/activate"

export TOKENIZERS_PARALLELISM=false
export HF_HOME="${HF_HOME:-$HOME/hf_cache}"
export HF_HUB_CACHE="${HF_HUB_CACHE:-$HF_HOME/hub}"
[[ -f "$HOME/.cache/huggingface/token" ]] && \
    export HF_TOKEN="${HF_TOKEN:-$(<"$HOME/.cache/huggingface/token")}" \
           HUGGINGFACE_HUB_TOKEN="${HF_TOKEN:-}"

# Which checkpoints: SIZE (1b|3b|7b|15b), EPOCH (milestone), FRACTION, all under RUNS_ROOT.
SIZE="${SIZE:-1b}"; EPOCH="${EPOCH:-200}"; FRACTION="${FRACTION:-100pct}"
RUNS_ROOT="${RUNS_ROOT:-$REPO_ROOT/runs}"
case "$SIZE" in 15b) BASE_MODEL=bigcode/starcoderbase ;; *) BASE_MODEL="bigcode/starcoderbase-$SIZE" ;; esac
EP="$(printf 'epoch_%03d' "$EPOCH")"
LORA_ADAPTER="${LORA_ADAPTER:-$RUNS_ROOT/starcoderbase_${SIZE}_dycodeeval_exact_overfit/$FRACTION/milestones/${EP}_adapter}"
FULL_MODEL="${FULL_MODEL:-$RUNS_ROOT/starcoderbase_${SIZE}_full_finetune/$FRACTION/milestones/${EP}_model}"
# Output alias = <prefix>base|lora|full. 1B/100pct/epoch 200 keeps the bare names of the existing results.
if [[ "$SIZE/$FRACTION/$EPOCH" == "1b/100pct/200" ]]; then P="${ALIAS_PREFIX:-}"; else P="${ALIAS_PREFIX:-${SIZE}_${FRACTION}_ep${EPOCH}_}"; fi
EXP="${EXP:-token_probs}"   # folder under data/, e.g. token_probs_renamed
INPUTS="$REPO_ROOT/data/$EXP/inputs.jsonl"
OUT_DIR="$REPO_ROOT/data/$EXP/raw"

[[ -f "$INPUTS" ]] || { echo "FATAL: missing $INPUTS (see README: data/)" >&2; exit 1; }
(cd "$(dirname "$INPUTS")" && sha256sum -c inputs.sha256) || { echo "FATAL: inputs.jsonl checksum mismatch" >&2; exit 1; }
mkdir -p logs

case "${SLURM_ARRAY_TASK_ID:-0}" in
    0) ARGS=(--alias "${P}base" --model "$BASE_MODEL" --tokenizer "$BASE_MODEL") ;;
    1) [[ -f "$LORA_ADAPTER/adapter_config.json" ]] || { echo "FATAL: missing $LORA_ADAPTER" >&2; exit 1; }
       ARGS=(--alias "${P}lora" --model "$BASE_MODEL" --adapter "$LORA_ADAPTER" --tokenizer "$BASE_MODEL") ;;
    2) [[ -f "$FULL_MODEL/config.json" ]] || { echo "FATAL: missing $FULL_MODEL" >&2; exit 1; }
       ARGS=(--alias "${P}full" --model "$FULL_MODEL" --tokenizer "$BASE_MODEL") ;;
    *) echo "FATAL: array index must be 0-2" >&2; exit 1 ;;
esac

echo "task ${SLURM_ARRAY_TASK_ID:-0}: ${ARGS[*]}"
python -c "import torch, sys; sys.exit(0 if torch.cuda.is_available() else 3)" \
    || { echo "FATAL: no usable GPU on $(hostname); resubmit with --exclude=$(hostname)" >&2; exit 3; }
python scripts/code_generation_scripts/score_token_probs.py "${ARGS[@]}" --inputs "$INPUTS" --out-dir "$OUT_DIR" --device cuda --dtype float32
