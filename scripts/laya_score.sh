#!/usr/bin/env bash
# Score one Laya model on the probe sets and compute its metrics (the Laya counterpart of scripts/score.sh).
#   scripts/laya_score.sh <name> <hub id | fine-tuned checkpoint dir> <exp> [split]
#   e.g. scripts/laya_score.sh laya convaiinnovations/laya laya dev          (E1, the released checkpoint)
#        scripts/laya_score.sh a1 runs/laya-train/a1-s2 laya-e2 dev           (E2, a fine-tuned variant)
# Rows go to runs/<exp>/<name>-<tag>-<probe>/, metrics to results/<exp>/<name>-<tag>-<probe>.{json,txt}.
# Laya results use their own <exp> directories (laya, laya-e2), apart from the Kev and Qwen results.
# Needs the Laya environment: LAYA_VENV (default ~/eece576l/laya-env), made by
#   uv venv ~/eece576l/laya-env --python 3.12 && source ~/eece576l/laya-env/bin/activate
#   uv pip install torch==2.8.0 laya==0.6.0 bitsandbytes
set -euo pipefail
PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LAYA_VENV="${LAYA_VENV:-$HOME/eece576l/laya-env}"
[ -f "$LAYA_VENV/bin/activate" ] || { echo "no Laya venv at $LAYA_VENV (set LAYA_VENV=...)" >&2; exit 1; }
source "$LAYA_VENV/bin/activate"
name=$1; model=$2; exp=$3; split=${4:-dev}
[ -e "$model" ] && model=$(realpath "$model")
[ "$split" = dev ] || [ "$split" = test ] || { echo "split is dev or test" >&2; exit 1; }
mkdir -p "$PROJ/runs/$exp" "$PROJ/results/$exp"
pids=()   # the bootstrap (CPU) of one probe file runs while the GPU scores the next one
for tag in dv7-$split tv4-$split; do
  for probe in fr pg; do
    data="$PROJ/probes/out/$tag-$probe.jsonl"; rows="$PROJ/runs/$exp/$name-$tag-$probe"; res="$PROJ/results/$exp/$name-$tag-$probe"
    if [ ! -f "$rows/rows.json" ]; then
      rm -rf "$rows"   # a half-written directory from an interrupted run
      start=$(date +%s)
      python "$PROJ/probes/laya_score.py" --model "$model" --data "$data" --out "$rows"
      echo "$name $tag $probe $(( $(date +%s) - start )) s" >> "$PROJ/runs/$exp/timing.log"
    fi
    python "$PROJ/analysis/metrics.py" --probe "$data" --rows "$rows" --out "$res.json" > "$res.txt" &
    pids+=($!)
  done
done
for pid in "${pids[@]}"; do wait "$pid"; done
for tag in dv7-$split tv4-$split; do for probe in fr pg; do cat "$PROJ/results/$exp/$name-$tag-$probe.txt"; done; done
