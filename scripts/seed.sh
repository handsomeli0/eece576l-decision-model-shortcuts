#!/usr/bin/env bash
# One more replicate seed for E2: train each variant and score it on the dev probes into runs/e2s<seed>/, then rebuild
# the dev tables (seed averages included). The baseline ("none") goes first, so every finished variant can be compared.
#   scripts/seed.sh <seed> [variants...]     default variants: none a1 c1 a2 a1a2   (about 19 h for all five)
# A variant whose run already exists is not retrained (scoring skips finished probes), so the script can be restarted.
# Test-split scoring is separate and once per model: scripts/test_all.sh scores only models without test results.
set -euo pipefail
source "$(dirname "$0")/env.sh"
cd "$PROJ"
seed=$1; shift
variants=${*:-none a1 c1 a2 a1a2}
for v in $variants; do
  [ -d "runs/train/$v-s$seed" ] || scripts/train.sh "$v" "$seed"
  n=$([ "$v" = none ] && echo baseline || echo "$v")
  scripts/score.sh "$n" "$PROJ/runs/train/$v-s$seed" "e2s$seed" dev
done
scripts/tables.sh dev
