#!/usr/bin/env bash
#SBATCH --job-name=scb1b_he
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus=1
#SBATCH --cpus-per-task=12
#SBATCH --mem=64G
#SBATCH --time=12:00:00
#SBATCH --output=logs/%x_%j.out
#SBATCH --error=logs/%x_%j.err

set -euo pipefail

REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
BIGCODE_PYTHON="${PYTHON:-${VENV:-$HOME/envs/ctiml}/bin/python}"
BIGCODE_HARNESS="${BIGCODE_HARNESS:-$HOME/bigcode-evaluation-harness}"
FRACTION="${FRACTION:-100pct}"
case "$FRACTION" in
    025pct|050pct|075pct|100pct) ;;
    *) echo "Invalid FRACTION: $FRACTION" >&2; exit 2 ;;
esac
# Defaults reproduce the original StarCoderBase-1B LoRA study exactly.
# Override RUN_ROOT/MODEL_ID/MILESTONE_KIND to evaluate another run:
#   15.5B LoRA : RUN_ROOT=.../starcoderbase_15b_dycodeeval_exact_overfit \
#                MODEL_ID=bigcode/starcoderbase
#   1B full FT : RUN_ROOT=.../starcoderbase_1b_full_finetune \
#                MILESTONE_KIND=model EPOCHS="0 5 10 15 20 30 50 100 150 200"
RUN_ROOT="${RUN_ROOT:-${RUNS_ROOT:-$REPO_ROOT/runs}/starcoderbase_1b_dycodeeval_exact_overfit}"
RUN_DIR="$RUN_ROOT/$FRACTION"
# "adapter" -> milestones/epoch_NNN_adapter passed via --peft_model
# "model"   -> milestones/epoch_NNN_model  passed via --model (full fine-tune)
MILESTONE_KIND="${MILESTONE_KIND:-adapter}"

# DECODING=sampled reproduces the original study (temperature 0.2, 5 samples).
# DECODING=greedy is deterministic: 1 sample, no sampling, pass@1 only.
# The output subdir differs so the two never overwrite each other.
DECODING="${DECODING:-sampled}"
case "$DECODING" in
    sampled) DO_SAMPLE=True;  TEMPERATURE=0.2; TOP_P=0.95; N_SAMPLES=5; BATCH_SIZE=5
             EVAL_SUBDIR=bigcode_humaneval ;;
    greedy)  DO_SAMPLE=False; TEMPERATURE=0.0; TOP_P=1.0;  N_SAMPLES=1; BATCH_SIZE=1
             EVAL_SUBDIR=bigcode_humaneval_greedy ;;
    *) echo "Invalid DECODING: $DECODING (want sampled|greedy)" >&2; exit 2 ;;
esac
TOKEN_FILE="${HF_TOKEN_FILE:-$HOME/.cache/huggingface/token}"
MODEL_ID="${MODEL_ID:-bigcode/starcoderbase-1b}"
EPOCHS="${EPOCHS:-0 5 10 20 30 50 100 150 200}"

[[ -x "$BIGCODE_PYTHON" ]] || { echo "Missing Python: $BIGCODE_PYTHON" >&2; exit 2; }
[[ -f "$BIGCODE_HARNESS/main.py" ]] || { echo "Missing harness: $BIGCODE_HARNESS" >&2; exit 2; }
[[ -r "$TOKEN_FILE" ]] || { echo "Missing Hugging Face token: $TOKEN_FILE" >&2; exit 2; }

export HF_TOKEN="$(<"$TOKEN_FILE")"
export HUGGINGFACE_HUB_TOKEN="$HF_TOKEN"
export HF_HOME="${HF_HOME:-$HOME/hf_cache}"
export HF_HUB_CACHE="${HF_HUB_CACHE:-$HF_HOME/hub}"
export TRANSFORMERS_CACHE="${TRANSFORMERS_CACHE:-$HF_HOME/transformers}"
export TOKENIZERS_PARALLELISM=false

mkdir -p "$REPO_ROOT/logs"
echo "CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}"
nvidia-smi

for epoch in $EPOCHS; do
    epoch_name="$(printf 'epoch_%03d' "$epoch")"
    output_dir="$RUN_DIR/evaluations/$epoch_name/$EVAL_SUBDIR"
    metrics="$output_dir/metrics.json"
    saved_generations="$output_dir/generations_humaneval.json"
    mkdir -p "$output_dir"

    if [[ -s "$metrics" ]]; then
        echo "Skipping completed HumanEval epoch $epoch: $metrics"
        continue
    fi

    if [[ -s "$saved_generations" ]]; then
        echo "Reusing saved generations for epoch $epoch; running evaluation only"
        cd "$BIGCODE_HARNESS"
        "$BIGCODE_PYTHON" main.py \
            --model "$MODEL_ID" \
            --tasks humaneval \
            --n_samples "$N_SAMPLES" \
            --load_generations_path "$saved_generations" \
            --allow_code_execution \
            --metric_output_path "$metrics"
        continue
    fi

    adapter_args=()
    gen_model="$MODEL_ID"
    if [[ "$epoch" != 0 ]]; then
        if [[ "$MILESTONE_KIND" == "adapter" ]]; then
            adapter="$RUN_DIR/milestones/$(printf 'epoch_%03d_adapter' "$epoch")"
            [[ -f "$adapter/adapter_config.json" ]] || {
                echo "Missing adapter: $adapter" >&2
                exit 2
            }
            adapter_args+=(--peft_model "$adapter")
        else
            # Full fine-tune: the milestone IS the model, no base + adapter.
            gen_model="$RUN_DIR/milestones/$(printf 'epoch_%03d_model' "$epoch")"
            [[ -f "$gen_model/config.json" ]] || {
                echo "Missing milestone model: $gen_model" >&2
                exit 2
            }
        fi
    fi

    echo "Running official HumanEval: fraction=$FRACTION epoch=$epoch"
    cd "$BIGCODE_HARNESS"
    "$BIGCODE_PYTHON" -m accelerate.commands.launch --num_processes 1 main.py \
        --model "$gen_model" \
        "${adapter_args[@]}" \
        --use_auth_token \
        --tasks humaneval \
        --max_length_generation 512 \
        --precision fp16 \
        --temperature "$TEMPERATURE" \
        --top_p "$TOP_P" \
        --do_sample "$DO_SAMPLE" \
        --n_samples "$N_SAMPLES" \
        --batch_size "$BATCH_SIZE" \
        --allow_code_execution \
        --save_generations \
        --save_generations_path "$output_dir/generations.json" \
        --metric_output_path "$metrics"
done

echo "All requested official HumanEval epochs completed"
