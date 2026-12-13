# Run log

One line per GPU run. Times from `training_metrics.json` (`wall_seconds`, `peak_device_bytes`) or `runs/<exp>/timing.log`.
Hardware: RTX 4060 8 GB, WSL2 Ubuntu 24.04, torch 2.8.0+cu128, triton 3.7.1, fla 0.5.2. Flags in `scripts/env.sh`.

| date | run | what | wall | peak mem | result | notes |
|---|---|---|---|---|---|---|
| 2026-11-26 | `$KEV/runs/repl-v7base` | stage-1 replication, seed 2, `--batch 2 --accum 4 --checkpointing 1` | 6,212 s (3,144 steps, 30,370 records) | 4.64 GiB | decision-v7 dev 0.8165 (v7-base 0.8291) | paired difference CI includes 0: accepted as the E2 baseline |
| 2026-11-26 | `runs/train/a1-s2` | E2 A1, seed 2, same flags (`scripts/train.sh a1 2`) | 6,327 s (3,144 steps, 30,408 records) | 4.60 GiB | decision-v7 dev 0.8180, transfer-v4 dev 0.5991 | |
| 2026-11-26 | `runs/train/a2-s2` | E2 A2, seed 2, same flags (`scripts/train.sh a2 2`) | 8,599 s (4,450 steps, 40,818 records) | 4.59 GiB | decision-v7 dev 0.8172, transfer-v4 dev 0.6265 | |
| 2026-11-26 | `runs/train/a1a2-s2` | E2 A1+A2, seed 2, same flags (`scripts/train.sh a1a2 2`) | 8,589 s (4,450 steps, 40,824 records) | 4.61 GiB | decision-v7 dev 0.8078, transfer-v4 dev 0.6387 | |
| 2026-11-26 | `runs/train/c1-s2` | E2 C1, seed 2, same flags (`scripts/train.sh c1 2`) | 8,681 s (4,450 steps, 40,818 records) | 4.59 GiB | decision-v7 dev 0.8244, transfer-v4 dev 0.6433 | |
| 2026-11-27 | `runs/train/none-s3` | E2 baseline (none, through --data), seed 3, same flags (`scripts/train.sh none 3`) | 6,321 s (3,144 steps, 30,256 records) | 4.74 GiB | decision-v7 dev 0.8307, transfer-v4 dev 0.6387 | |
| 2026-11-27 | `runs/train/a1-s3` | E2 A1, seed 3, same flags (`scripts/train.sh a1 3`) | 6,355 s (3,144 steps, 30,190 records) | 4.68 GiB | decision-v7 dev 0.8188, transfer-v4 dev 0.6601 | |
| 2026-11-27 | `runs/train/a2-s3` | E2 A2, seed 3, same flags (`scripts/train.sh a2 3`) | 8,600 s (4,450 steps, 40,704 records) | 4.66 GiB | decision-v7 dev 0.8212, transfer-v4 dev 0.6220 | |
| 2026-11-27 | `runs/train/c1-s3` | E2 C1, seed 3, same flags (`scripts/train.sh c1 3`) | 8,591 s (4,450 steps, 40,704 records) | 4.66 GiB | decision-v7 dev 0.8149, transfer-v4 dev 0.6311 | |
| 2026-11-28 | `runs/train/a1a2-s3` | E2 A1+A2, seed 3, same flags (`scripts/train.sh a1a2 3`) | 8,618 s (4,450 steps, 40,628 records) | 4.77 GiB | decision-v7 dev 0.8046, transfer-v4 dev 0.6448 | |
| 2026-11-28 | `runs/e1/v7base-*-test-*` | E1 v7base: test probes (FR + PG, both suites) | 2,254 s | | | dv7 fr 1063, dv7 pg 103, tv4 fr 1017, tv4 pg 71 s |
| 2026-11-28 | `runs/e1/baseline-*-test-*` | E1 baseline: test probes (FR + PG, both suites) | 2,217 s | | | dv7 fr 1068, dv7 pg 96, tv4 fr 991, tv4 pg 62 s |
| 2026-11-28 | `runs/e1/qwen-*-test-*` | E1 qwen: test probes (FR + PG, both suites) | 2,663 s | | | dv7 fr 1196, dv7 pg 204, tv4 fr 1112, tv4 pg 151 s |
| 2026-11-28 | `runs/e2/a1-*-test-*` | E2 seed 2 a1: test probes (FR + PG, both suites) | 2,294 s | | | dv7 fr 1101, dv7 pg 98, tv4 fr 1027, tv4 pg 68 s |
| 2026-11-28 | `runs/e2/a2-*-test-*` | E2 seed 2 a2: test probes (FR + PG, both suites) | 2,314 s | | | dv7 fr 1086, dv7 pg 111, tv4 fr 1044, tv4 pg 73 s |
| 2026-11-28 | `runs/e2/a1a2-*-test-*` | E2 seed 2 a1a2: test probes (FR + PG, both suites) | 2,255 s | | | dv7 fr 1075, dv7 pg 100, tv4 fr 1013, tv4 pg 67 s |
| 2026-11-28 | `runs/e2/c1-*-test-*` | E2 seed 2 c1: test probes (FR + PG, both suites) | 2,305 s | | | dv7 fr 1084, dv7 pg 104, tv4 fr 1039, tv4 pg 78 s |
| 2026-11-28 | `runs/e2s3/baseline-*-test-*` | E2 seed 3 baseline: test probes (FR + PG, both suites) | 2,288 s | | | dv7 fr 1077, dv7 pg 102, tv4 fr 1038, tv4 pg 71 s |
| 2026-11-28 | `runs/e2s3/a1-*-test-*` | E2 seed 3 a1: test probes (FR + PG, both suites) | 2,283 s | | | dv7 fr 1072, dv7 pg 98, tv4 fr 1037, tv4 pg 76 s |
| 2026-11-28 | `runs/e2s3/a2-*-test-*` | E2 seed 3 a2: test probes (FR + PG, both suites) | 2,272 s | | | dv7 fr 1072, dv7 pg 103, tv4 fr 1022, tv4 pg 75 s |
| 2026-11-28 | `runs/e2s3/a1a2-*-test-*` | E2 seed 3 a1a2: test probes (FR + PG, both suites) | 2,272 s | | | dv7 fr 1083, dv7 pg 102, tv4 fr 1022, tv4 pg 65 s |
| 2026-11-28 | `runs/e2s3/c1-*-test-*` | E2 seed 3 c1: test probes (FR + PG, both suites) | 2,319 s | | | dv7 fr 1074, dv7 pg 108, tv4 fr 1063, tv4 pg 74 s |
| 2026-11-28 | `scripts/test_all.sh` | one-time test-split run: all probes, 22 kev.benchmark --allow-test reports, accuracy.py, tables.sh test | 31,594 s | | results/accuracy, results/*/table-test* | started 07:20 UTC |
| 2026-11-29 | `runs/train/none-s4` | E2 baseline (none, through --data), seed 4, same flags (`scripts/seed.sh 4`) | 6,425 s (3,144 steps, 30,294 records) | 4.67 GiB | decision-v7 dev 0.8228, transfer-v4 dev 0.6387 | trained before the 2026-11-29 17:14 UTC unclean reboot; its dev scoring was redone on resume |
| 2026-11-30 | `runs/train/a1-s4` | E2 A1, seed 4, same flags (`scripts/seed.sh 4`) | 6,555 s (3,144 steps, 30,262 records) | 4.70 GiB | decision-v7 dev 0.8220, transfer-v4 dev 0.6418 |  |
| 2026-11-30 | `runs/train/c1-s4` | E2 C1, seed 4, same flags (`scripts/seed.sh 4`) | 8,693 s (4,450 steps, 40,742 records) | 4.77 GiB | decision-v7 dev 0.8054, transfer-v4 dev 0.6448 |  |
| 2026-11-30 | `runs/train/a2-s4` | E2 A2, seed 4, same flags (`scripts/seed.sh 4`) | 8,756 s (4,450 steps, 40,742 records) | 4.77 GiB | decision-v7 dev 0.8117, transfer-v4 dev 0.5976 |  |
| 2026-12-01 | `runs/train/a1a2-s4` | E2 A1+A2, seed 4, same flags (`scripts/seed.sh 4`) | 8,798 s (4,450 steps, 40,784 records) | 4.66 GiB | decision-v7 dev 0.8125, transfer-v4 dev 0.6143 |  |
| 2026-11-30 | `runs/e2s4/baseline-*-test-*` | E2 seed 4 baseline: test probes (FR + PG, both suites) | 2,271 s | | | dv7 fr 1081, dv7 pg 98, tv4 fr 1017, tv4 pg 75 s |
| 2026-11-30 | `runs/e2s4/a1-*-test-*` | E2 seed 4 a1: test probes (FR + PG, both suites) | 2,285 s | | | dv7 fr 1102, dv7 pg 96, tv4 fr 1013, tv4 pg 74 s |
| 2026-11-30 | `runs/e2s4/c1-*-test-*` | E2 seed 4 c1: test probes (FR + PG, both suites) | 2,260 s | | | dv7 fr 1081, dv7 pg 102, tv4 fr 1008, tv4 pg 69 s |
| 2026-11-30 | `runs/e2s4/a2-*-test-*` | E2 seed 4 a2: test probes (FR + PG, both suites) | 2,299 s | | | dv7 fr 1097, dv7 pg 98, tv4 fr 1028, tv4 pg 76 s |
| 2026-11-30 | `runs/e2s4/a1a2-*-test-*` | E2 seed 4 a1a2: test probes (FR + PG, both suites) | 2,304 s | | | dv7 fr 1098, dv7 pg 99, tv4 fr 1026, tv4 pg 81 s |
| 2026-11-30 | `scripts/test_all.sh` (phase 1) | seed-4 baseline, a1, c1 on the test probes, kev.benchmark --allow-test on both suites, accuracy.py, tables.sh test | 9,865 s | | results/e2s4, results/seeds, results/accuracy | 16:27-19:11 UTC |
| 2026-12-01 | `scripts/test_all.sh` (phase 2) | seed-4 a2, a1a2 on the test probes, kev.benchmark --allow-test on both suites, accuracy.py, tables.sh test | 7,944 s | | results/e2s4, results/seeds, results/accuracy | 02:23-04:35 UTC |
| 2026-12-11 | `runs/laya/laya-*-dev-*` | E1 Laya (released `convaiinnovations/laya@ed6524f5`, fp32, both option orders): dev probes (`scripts/laya_e1.sh dev`) | 1,064 s | 2.3 GiB | results/laya/table-dev.md | dv7 fr 586, dv7 pg 86, tv4 fr 346, tv4 pg 46 s. Laya env: `~/eece576l/laya-env`, laya 0.6.0 |
| 2026-12-11 | `runs/laya/laya-*-test-*` | E1 Laya: test probes (`scripts/laya_e1.sh test`) | 1,019 s | | results/laya/table-test.md | dv7 fr 517, dv7 pg 90, tv4 fr 366, tv4 pg 46 s |
| 2026-12-11 | `runs/laya-train/none-s2` | E2 Laya baseline: fine-tune of the released Laya on `data/none-s2.jsonl` (`scripts/laya_train.sh none 2`; 2 epochs, 8-bit AdamW, seed 2) | 1,408 s (444 updates, 14,176 questions) | 5.17 GiB | | 1,000 banking77 questions skipped (`options_collapsed`) |
| 2026-12-11 | `runs/laya-train/a1-s2` | E2 Laya A1, same settings (`scripts/laya_train.sh a1 2`) | 1,411 s (444 updates, 14,176 questions) | 5.17 GiB | | |
| 2026-12-11 | `runs/laya-train/a2-s2` | E2 Laya A2, same settings (`scripts/laya_train.sh a2 2`) | 2,017 s (608 updates, 19,400 questions) | 5.18 GiB | | |
| 2026-12-11 | `runs/laya-train/a1a2-s2` | E2 Laya A1+A2, same settings (`scripts/laya_train.sh a1a2 2`) | 2,024 s (608 updates, 19,400 questions) | 5.16 GiB | | |
| 2026-12-11 | `runs/laya-e2/{baseline,a1,a2,a1a2}-*-test-*` | E2 Laya: test probes (`scripts/laya_score.sh <name> runs/laya-train/<v>-s2 laya-e2 test`) | 1,026 / 1,023 / 1,017 / 1,018 s | | results/laya-e2/table-test*.md | per model: dv7 fr about 518, dv7 pg 90, tv4 fr 360-372, tv4 pg 46-53 s |
| 2026-12-11 | `runs/laya-train/c1-s2` | E2 Laya C1, same settings (`scripts/laya_train.sh c1 2`) | 2,019 s (608 updates, 19,400 questions) | 5.17 GiB | | first attempt killed at epoch 1 step 900 when WSL restarted (about 17:45 UTC); rerun from scratch 19:04-19:37 UTC |
| 2026-12-11 | `runs/laya-e2/c1-*-test-*` | E2 Laya C1: test probes (`scripts/laya_score.sh c1 runs/laya-train/c1-s2 laya-e2 test`) | 1,006 s | | results/laya-e2/c1-* | dv7 fr 517, dv7 pg 89, tv4 fr 355, tv4 pg 45 s |
| 2026-12-11 | `runs/laya-test/<name>-{decision,transfer}` | Laya cost check: released Laya and the five fine-tunes on the decision-v7 and transfer-v4 test partitions (`scripts/laya_cost.sh <name> <model>`, `probes/laya_benchmark.py`) | 397 s (6 models) | | results/laya-e2/accuracy-test.md (`analysis/accuracy.py --laya --split test`) | per model: decision 37-44 s, transfer 18-22 s of scoring, plus loading. 19:54-20:01 UTC |
| 2026-12-11 | `analysis/table.py --exp laya-e2` | E2 Laya tables, absolute and `--reference baseline` (2,000 bootstrap resamples) | 316 s | | results/laya-e2/table-test*.md | CPU only |
| 2026-12-11 | `runs/laya-train/<v>-s3`, `<v>-s4` | E2 Laya replicate seeds 3 and 4: each variant fine-tuned with the seed-2 settings on its own seed's training file (`scripts/laya_train.sh <v> <seed>`; run variant by variant, both seeds of each in turn) | seed 3 / seed 4: none 1,406 / 1,408 s; a1 1,408 / 1,412 s; a2 2,012 / 2,008 s; c1 2,005 / 2,001 s; a1a2 2,014 / 2,013 s | 5.17-5.19 GiB | | 444 updates (14,176 questions) for none and a1, 608 (19,400) for the rest; 1,000 banking77 questions skipped, as at seed 2 |
| 2026-12-11 | `runs/laya-e2s3/`, `runs/laya-e2s4/` | E2 Laya seeds 3 and 4: test probes (`scripts/laya_score.sh <name> runs/laya-train/<v>-s<seed> laya-e2s<seed> test`) | 1,005-1,041 s per model | | results/laya-e2s3, results/laya-e2s4 | dv7 fr 517, dv7 pg 89, tv4 fr 353-376, tv4 pg 45-61 s |
| 2026-12-11 | `runs/laya-test/<name>-s<seed>-{decision,transfer}` | Laya cost check for the ten seed-3 and seed-4 fine-tunes (`scripts/laya_cost.sh <name>-s<seed> runs/laya-train/<v>-s<seed>`) | about 65 s per model | | results/laya-e2/accuracy-test.md | |
| 2026-12-12 | `analysis/seeds.py --laya`, `analysis/table.py --exp laya-e2s{3,4}`, `analysis/accuracy.py --laya` | Laya three-seed table, per-seed tables (absolute and `--reference baseline`), cost table, all on test | 666 s (seeds.py), 639 s (both seeds' tables), 17 s (accuracy) | | results/laya-seeds/table-test.md, results/laya-e2s{3,4}/table-test*.md, results/laya-e2/accuracy-test.md | CPU only. The whole seed chain ran 2026-12-11 20:12 to 2026-12-12 04:42 UTC |
