#!/usr/bin/env bash
# Grant a collaborator read access to shared checkpoints on an ACL-enabled filesystem.
set -euo pipefail
U="${1:?usage: grant_model_access.sh <NID>}"
id "$U" >/dev/null
cd "${SRC:?set SRC to the shared checkpoint directory}"
for r in starcoderbase_1b_dycodeeval_exact_overfit starcoderbase_1b_full_finetune \
         starcoderbase_7b_dycodeeval_exact_overfit starcoderbase_7b_full_finetune \
         starcoderbase_15b_dycodeeval_exact_overfit; do
  [[ -d "$r" ]] || continue
  setfacl -R -m "u:$U:rX" "$r"
  find "$r" -type d -exec setfacl -d -m "u:$U:rX" {} +
  echo "granted $U: $r"
done
