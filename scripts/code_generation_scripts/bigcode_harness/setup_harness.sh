#!/usr/bin/env bash
# Install the BigCode harness with this project's changes:
#   - adds the custom `dycodeeval-paper` task (dycodeeval.py)
#   - humaneval: pass@5 in k, local HumanEval fallback when the HF hub is unreachable
#
#   bash scripts/code_generation_scripts/bigcode_harness/setup_harness.sh [$HOME/bigcode-evaluation-harness]
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:-$HOME/bigcode-evaluation-harness}"
[[ -d "$DEST" ]] || git clone https://github.com/bigcode-project/bigcode-evaluation-harness.git "$DEST"
cd "$DEST"
git checkout 8fc5bae          # commit the study used
if ! git apply --reverse --check "$HERE/harness.patch" 2>/dev/null; then
    git apply "$HERE/harness.patch"
fi
cp "$HERE/dycodeeval.py" bigcode_eval/tasks/dycodeeval.py
mkdir -p data
gzip -c "$HERE/../../../data/HumanEval.jsonl" > data/HumanEval.jsonl.gz
python -m pip install -e .
python -c "from bigcode_eval.tasks import ALL_TASKS; assert 'dycodeeval-paper' in ALL_TASKS; print('ok: dycodeeval-paper registered')"
