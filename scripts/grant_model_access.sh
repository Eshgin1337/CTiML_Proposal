#!/usr/bin/env bash
# Run as es256599 on Newton: give one teammate read-only access to the trained runs.
# Weight files are saved with mode 600, so a per-user ACL is needed (nothing becomes world-readable).
# Default ACLs make files written later (e.g. new milestones) readable too.
#
#   bash scripts/grant_model_access.sh <nid>      # e.g. ho613779 (already done for Hongjie)
set -euo pipefail
U="${1:?usage: grant_model_access.sh <NID>}"
id "$U" >/dev/null
cd /lustre/fs1/home/es256599/FSE_27/important_files/results_new
for r in starcoderbase_1b_dycodeeval_exact_overfit starcoderbase_1b_full_finetune \
         starcoderbase_7b_dycodeeval_exact_overfit starcoderbase_7b_full_finetune \
         starcoderbase_15b_dycodeeval_exact_overfit; do
  setfacl -R -m "u:$U:rX" "$r"
  find "$r" -type d -exec setfacl -d -m "u:$U:rX" {} +
  echo "granted $U: $r"
done
