#!/usr/bin/env bash
#SBATCH --job-name=codegen
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus-per-task=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=06:00:00
#SBATCH --array=1-2
#SBATCH --output=logs/codegen_%A_%a.out
#SBATCH --error=logs/codegen_%A_%a.err
#
# Identifier-renaming experiment: greedy codegen for 762 prompts x {original, renamed}
# (127 tasks; HumanEval original + 5 DyCodeEval perturbations), StarCoderBase-$SIZE, $FRACTION (default 1b, 100pct):
#   array 0 = base (control, optional), 1 = LoRA, 2 = full fine-tune (epoch $EPOCH, default 200)
# Input: data/renamed_codegen/inputs.jsonl, built and validated on the Mac by
# scripts/code_generation_scripts/build_renamed_inputs.py. Resumable: rerunning skips ids already generated.
#
#   sbatch scripts/slurm_scripts/codegen_renamed.slurm               # LoRA + full
#   sbatch --array=0-2 scripts/slurm_scripts/codegen_renamed.slurm   # also the base-model control
# Other experiments with the same row format (EXP = folder under data/):
#   sbatch --array=0-2 --export=ALL,EXP=docstring_swap scripts/slurm_scripts/codegen_renamed.slurm
# Sampling for pass@k (writes data/$EXP/$GEN_SUBDIR/):
#   sbatch --array=0-2 --export=ALL,N_SAMPLES=5,TEMPERATURE=0.2,GEN_SUBDIR=generations_t0.2_n5 scripts/slurm_scripts/codegen_renamed.slurm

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
EXP="${EXP:-renamed_codegen}"
INPUTS="$REPO_ROOT/data/$EXP/inputs.jsonl"
N_SAMPLES="${N_SAMPLES:-1}"; TEMPERATURE="${TEMPERATURE:-0}"; TOP_P="${TOP_P:-0.95}"; SEED="${SEED:-0}"
GEN_SUBDIR="${GEN_SUBDIR:-generations}"
OUT_DIR="$REPO_ROOT/data/$EXP/$GEN_SUBDIR"

[[ -f "$INPUTS" ]] || { echo "FATAL: missing $INPUTS (see README: data/)" >&2; exit 1; }
(cd "$(dirname "$INPUTS")" && sha256sum -c inputs.sha256) || { echo "FATAL: inputs.jsonl checksum mismatch" >&2; exit 1; }
mkdir -p logs

case "${SLURM_ARRAY_TASK_ID:-1}" in
    0) ARGS=(--alias "${P}base" --model "$BASE_MODEL" --tokenizer "$BASE_MODEL") ;;
    1) [[ -f "$LORA_ADAPTER/adapter_config.json" ]] || { echo "FATAL: missing $LORA_ADAPTER" >&2; exit 1; }
       ARGS=(--alias "${P}lora" --model "$BASE_MODEL" --adapter "$LORA_ADAPTER" --tokenizer "$BASE_MODEL") ;;
    2) [[ -f "$FULL_MODEL/config.json" ]] || { echo "FATAL: missing $FULL_MODEL" >&2; exit 1; }
       ARGS=(--alias "${P}full" --model "$FULL_MODEL" --tokenizer "$BASE_MODEL") ;;
    *) echo "FATAL: array index must be 0-2" >&2; exit 1 ;;
esac

echo "task ${SLURM_ARRAY_TASK_ID:-1} on $(hostname): ${ARGS[*]}"
echo "CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}"
nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv 2>&1 || true
python -c "import torch, sys; ok = torch.cuda.is_available(); print('torch', torch.__version__, 'cuda available:', ok); sys.exit(0 if ok else 3)" \
    || { echo "FATAL: no usable GPU on $(hostname); resubmit with --exclude=$(hostname)" >&2; exit 3; }
echo "sampling: n=$N_SAMPLES temperature=$TEMPERATURE top_p=$TOP_P seed=$SEED -> $OUT_DIR"
python scripts/code_generation_scripts/generate_renamed_codegen.py "${ARGS[@]}" --inputs "$INPUTS" --out-dir "$OUT_DIR" --device cuda --dtype float16 \
    --n-samples "$N_SAMPLES" --temperature "$TEMPERATURE" --top-p "$TOP_P" --seed "$SEED"
