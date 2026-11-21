#!/usr/bin/env bash
# Per-generation DyCodeEval pass/fail for every BigCode checkpoint.
#
# Converts generations_dycodeeval-paper.json to the vLLM-native completions
# format, then runs the existing (already validated) evaluate_dycodeeval_pass5.py.
# Verified to reproduce the harness's reported pass@1 exactly.
#
# Writes execution_results.jsonl + per_problem_scores.jsonl beside the
# generations, which is what "successful generations only" analysis needs.
#
#   bash scripts/codegen_evaluation_scripts/score_dycodeeval_all_checkpoints.sh runs/<run> bigcode_dycodeeval_greedy

set -euo pipefail
ROOT="${1:?usage: $0 <run-root> [subdir]}"
SUBDIR="${2:-bigcode_dycodeeval_greedy}"
PY="${PY:-python}"
MANIFEST="data/manifests/dynamic_humaneval_Claude3.5_Sonnet_first5.json"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

found=0
for gen in "$ROOT"/*/evaluations/epoch_*/"$SUBDIR"/generations_dycodeeval-paper.json; do
    [[ -f "$gen" ]] || continue
    out="$(dirname "$gen")"
    if [[ -s "$out/execution_results.jsonl" ]]; then
        echo "skip (already scored): $out"
        continue
    fi
    echo "scoring: $out"
    "$PY" scripts/code_generation_scripts/bigcode_dycodeeval_to_completions.py \
        --generations "$gen" --manifest "$MANIFEST" --out "$TMP/c.jsonl" >/dev/null
    "$PY" scripts/codegen_evaluation_scripts/evaluate_dycodeeval_pass5.py \
        --manifest "$MANIFEST" --completions "$TMP/c.jsonl" \
        --output-dir "$out" --workers 8 --timeout 10 | tail -3
    found=$((found + 1))
done
echo "scored $found checkpoints under $ROOT/$SUBDIR"
