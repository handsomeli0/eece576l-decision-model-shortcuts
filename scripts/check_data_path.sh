#!/usr/bin/env bash
# Does training from our exported file (--data) match training from the suite (--suite)? 30 steps each; the losses
# must agree within GPU run-to-run noise (the same --suite run twice differs by about 0.01). If they are, every variant trains with --data and differs from the baseline only in data.
set -euo pipefail
source "$(dirname "$0")/env.sh"
out="$PROJ/runs/check"; rm -rf "$out"; mkdir -p "$out"
cd "$KEV"
python -m kev.train --suite "$V7" $TRAIN_FLAGS --seed 2 --max_steps 30 --out "$out/suite" 2>&1 | tee "$out/suite.log"
python -m kev.train --suite "$V7" --data "$PROJ/data/none-s2.jsonl" $TRAIN_FLAGS --seed 2 --max_steps 30 --out "$out/data" 2>&1 | tee "$out/data.log"
grep -o 'step [0-9]*/[0-9]* loss [0-9.]*' "$out/suite.log" > "$out/suite.loss"
grep -o 'step [0-9]*/[0-9]* loss [0-9.]*' "$out/data.log"  > "$out/data.loss"
paste "$out/suite.loss" "$out/data.loss"
paste "$out/suite.loss" "$out/data.loss" | awk '{d = $4 - $8; if (d < 0) d = -d; if (d > m) m = d}
  END {printf "max loss difference %.3f: %s\n", m, (NR == 3 && m <= 0.02) ? "MATCH (within GPU run-to-run noise)" : "DIFFERENT, see logs"}'
