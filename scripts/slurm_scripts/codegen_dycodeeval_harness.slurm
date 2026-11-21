#!/usr/bin/env bash
#SBATCH --job-name=scb1b_bcdy
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --gpus=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=12:00:00
#SBATCH --output=logs/scb1b_bcdy_%x_%j.out
#SBATCH --error=logs/scb1b_bcdy_%x_%j.err

set -euo pipefail

# Parameterized over leakage fraction so the same script can be submitted
# once per GPU: FRACTION=025pct / 050pct / 075pct / 100pct
FRACTION="${FRACTION:-100pct}"

REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$PWD}}"   # submit from the repo root
BIGCODE_PYTHON="${PYTHON:-${VENV:-$HOME/envs/ctiml}/bin/python}"
BIGCODE_HARNESS="${BIGCODE_HARNESS:-$HOME/bigcode-evaluation-harness}"
MANIFEST="$REPO_ROOT/data/manifests/dynamic_humaneval_Claude3.5_Sonnet_first5.json"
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
TOKEN_FILE="${HF_TOKEN_FILE:-$HOME/.cache/huggingface/token}"
MODEL_ID="${MODEL_ID:-bigcode/starcoderbase-1b}"
EPOCHS="${EPOCHS:-0 5 10 20 30 50 100 150 200}"

# FIX: was 8192 (16x the HumanEval run's 512). With do_sample on a 1B base
# model that rarely emits a clean stop token, worst-case generations ran to
# 8192 tokens x 5 samples x 635 prompts on a single GPU, which is why nothing
# ever finished. Matched back to the HumanEval run's 512 for consistency
# between the two evaluations (same model, same-length prompts since
# DyCodeEval prompts are perturbed HumanEval problems).
MAX_LEN_GEN="${MAX_LEN_GEN:-512}"

# FIX: BigCode harness only ever writes generations/metrics after the ENTIRE
# task finishes, so a long job with no checkpointing loses every completion
# it produced if it's killed or times out. --save_every_k_tasks tells
# evaluator.py to flush an "*_intermediate.json" file every N of the 635
# prompts (each prompt yields all its samples in one batch, since
# batch_size == n_samples here), so a killed job can resume instead of
# restarting from zero.
SAVE_EVERY_K="${SAVE_EVERY_K:-25}"

# Samples drawn per perturbation prompt. N_SAMPLES=1 is the fast pass
# (~1 GPU-hour per fraction); N_SAMPLES=5 is the full paper protocol
# (~14 h per fraction). batch_size tracks n_samples, since the harness
# treats batch_size as num_return_sequences, so all samples for a prompt
# are drawn in a single generate() call. Output dirs are keyed by sample
# count so the two never overwrite each other.
N_SAMPLES="${N_SAMPLES:-1}"
BATCH_SIZE="${BATCH_SIZE:-$N_SAMPLES}"
EVAL_SUBDIR="bigcode_dycodeeval_n${N_SAMPLES}"

# Greedy overrides the sample count: deterministic decoding makes >1 draw
# pointless. Separate subdir so a greedy run cannot clobber the sampled n1 data.
DECODING="${DECODING:-sampled}"
case "$DECODING" in
    sampled) DO_SAMPLE=True;  TEMPERATURE=0.2; TOP_P=0.95 ;;
    greedy)  DO_SAMPLE=False; TEMPERATURE=0.0; TOP_P=1.0
             N_SAMPLES=1; BATCH_SIZE=1; EVAL_SUBDIR=bigcode_dycodeeval_greedy ;;
    *) echo "Invalid DECODING: $DECODING (want sampled|greedy)" >&2; exit 2 ;;
esac

[[ -x "$BIGCODE_PYTHON" ]] || { echo "Missing Python: $BIGCODE_PYTHON" >&2; exit 2; }
[[ -f "$BIGCODE_HARNESS/main.py" ]] || { echo "Missing harness: $BIGCODE_HARNESS" >&2; exit 2; }
[[ -f "$MANIFEST" ]] || { echo "Missing manifest: $MANIFEST" >&2; exit 2; }
[[ -r "$TOKEN_FILE" ]] || { echo "Missing Hugging Face token: $TOKEN_FILE" >&2; exit 2; }

export HF_TOKEN="$(<"$TOKEN_FILE")"
export HUGGINGFACE_HUB_TOKEN="$HF_TOKEN"
export HF_HOME="${HF_HOME:-$HOME/hf_cache}"
export HF_HUB_CACHE="${HF_HUB_CACHE:-$HF_HOME/hub}"
export TRANSFORMERS_CACHE="${TRANSFORMERS_CACHE:-$HF_HOME/transformers}"
export TOKENIZERS_PARALLELISM=false

cd "$REPO_ROOT"
mkdir -p logs
echo "FRACTION=$FRACTION N_SAMPLES=$N_SAMPLES BATCH_SIZE=$BATCH_SIZE MAX_LEN_GEN=$MAX_LEN_GEN SAVE_EVERY_K=$SAVE_EVERY_K"
echo "CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-<unset>}"
nvidia-smi

for epoch in $EPOCHS; do
    epoch_name="$(printf 'epoch_%03d' "$epoch")"
    output_dir="$RUN_DIR/evaluations/$epoch_name/$EVAL_SUBDIR"
    metrics="$output_dir/metrics.json"
    generations="$output_dir/generations_dycodeeval-paper.json"
    mkdir -p "$output_dir"

    if [[ -s "$metrics" ]]; then
        echo "Skipping completed BigCode DyCodeEval epoch $epoch"
        continue
    fi

    cd "$BIGCODE_HARNESS"
    if [[ -s "$generations" ]]; then
        echo "Reusing saved DyCodeEval generations for epoch $epoch"
        "$BIGCODE_PYTHON" main.py \
            --model "$MODEL_ID" \
            --tasks dycodeeval-paper \
            --load_data_path "$MANIFEST" \
            --n_samples "$N_SAMPLES" \
            --load_generations_path "$generations" \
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

    echo "Running BigCode DyCodeEval: fraction=$FRACTION epoch=$epoch"
    "$BIGCODE_PYTHON" -m accelerate.commands.launch --num_processes 1 main.py \
        --model "$gen_model" \
        "${adapter_args[@]}" \
        --use_auth_token \
        --tasks dycodeeval-paper \
        --load_data_path "$MANIFEST" \
        --max_length_generation "$MAX_LEN_GEN" \
        --precision fp16 \
        --temperature "$TEMPERATURE" \
        --top_p "$TOP_P" \
        --do_sample "$DO_SAMPLE" \
        --n_samples "$N_SAMPLES" \
        --batch_size "$BATCH_SIZE" \
        --save_every_k_tasks "$SAVE_EVERY_K" \
        --allow_code_execution \
        --save_generations \
        --save_generations_path "$output_dir/generations.json" \
        --metric_output_path "$metrics"
done

echo "All $FRACTION BigCode DyCodeEval milestones completed (n_samples=$N_SAMPLES)"
