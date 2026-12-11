#!/usr/bin/env bash
# Cost of a fix for Laya: accuracy, NLL, ECE and Brier on the locked test partitions of decision-v7 and transfer-v4
# (the Laya counterpart of the kev.benchmark step in scripts/test_all.sh). A few minutes per model on the 4060.
#   scripts/laya_cost.sh <name> <hub id | fine-tuned checkpoint dir>
#   e.g. scripts/laya_cost.sh laya convaiinnovations/laya;  scripts/laya_cost.sh a1 runs/laya-train/a1-s2
# Writes runs/laya-test/<name>-{decision,transfer}/. Then: python analysis/accuracy.py --laya --split test
set -euo pipefail
PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LAYA_VENV="${LAYA_VENV:-$HOME/eece576l/laya-env}"
export KEV="${KEV:-$HOME/eece576l/kev}"
source "$LAYA_VENV/bin/activate"
name=$1; model=$2
[ -e "$model" ] && model=$(realpath "$model")
mkdir -p "$PROJ/runs/laya-test"
for s in decision transfer; do
  suite=$([ $s = decision ] && echo "$KEV/evals/v7/decision-v7" || echo "$KEV/evals/v4/transfer-v4")
  out="$PROJ/runs/laya-test/$name-$s"
  [ -f "$out/report.json" ] && continue
  rm -rf "$out"
  python "$PROJ/probes/laya_benchmark.py" --model "$model" --suite "$suite" --partition test --out "$out" | tail -8
done
