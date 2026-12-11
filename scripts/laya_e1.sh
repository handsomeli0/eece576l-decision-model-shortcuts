#!/usr/bin/env bash
# E1 on Laya: the released English Laya encoder, no training, on the same probe files as every other model.
# Rows go to runs/laya/, metrics and the table to results/laya/ (table-<split>.md), apart from results/e1.
#   scripts/laya_e1.sh [dev|test]          (about 25 min on the 4060, most of it the bootstrap)
set -euo pipefail
PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
split=${1:-dev}
"$PROJ/scripts/laya_score.sh" laya convaiinnovations/laya laya "$split"
source "${LAYA_VENV:-$HOME/eece576l/laya-env}/bin/activate"
python "$PROJ/analysis/table.py" --exp laya --split "$split"
