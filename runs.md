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
