#!/usr/bin/env bash
# E2 on Laya: fine-tune the released English Laya checkpoint on one training variant (the same files Kev trained on).
#   scripts/laya_train.sh <variant> [seed]      variant: none (baseline) | a1 | a2 | a1a2 | c1
# Writes runs/laya-train/<variant>-s<seed>/ (a checkpoint laya.load reads) and its log. Score it with
#   scripts/laya_score.sh <name> runs/laya-train/<variant>-s<seed> laya-e2 <split>
set -euo pipefail
PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LAYA_VENV="${LAYA_VENV:-$HOME/eece576l/laya-env}"
[ -f "$LAYA_VENV/bin/activate" ] || { echo "no Laya venv at $LAYA_VENV (set LAYA_VENV=...)" >&2; exit 1; }
v=$1; seed=${2:-2}
data="$PROJ/data/$v-s$seed.jsonl"; out="$PROJ/runs/laya-train/$v-s$seed"
[ -f "$data" ] || { echo "no $data: build it with scripts/prepare.sh (Kev environment)" >&2; exit 1; }
[ -e "$out" ] && { echo "$out exists" >&2; exit 1; }
mkdir -p "$PROJ/runs/laya-train"
source "$LAYA_VENV/bin/activate"
python "$PROJ/scripts/laya_train.py" --data "$data" --seed "$seed" --out "$out" 2>&1 | tee "$out.log"
