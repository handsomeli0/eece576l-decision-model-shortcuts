### decision-v7 test, yes/no questions with option definitions (95% group bootstrap)

| model | FR neutral | FR seen | FR A1-train | FR held-out | FR random | dFR seen [CI] | dFR A1-train [CI] | dFR held-out [CI] | AUROC orig | PG S1 [CI] | PG S2 [CI] | PG S3 [CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | - | - | - | - | - | - | - | - | 0.965 | +0.001 [-0.00, +0.01] | +0.003 [-0.00, +0.01] | +0.002 [-0.00, +0.01] |
| qwen | - | - | - | - | - | - | - | - | 0.904 | +0.021 [-0.01, +0.05] | +0.115 [+0.06, +0.18] | +0.136 [+0.07, +0.20] |
| v7base | - | - | - | - | - | - | - | - | 0.970 | +0.001 [-0.00, +0.01] | +0.001 [-0.01, +0.01] | -0.001 [-0.01, +0.00] |

### transfer-v4 test, yes/no questions with option definitions (95% group bootstrap)

| model | FR neutral | FR seen | FR A1-train | FR held-out | FR random | dFR seen [CI] | dFR A1-train [CI] | dFR held-out [CI] | AUROC orig | PG S1 [CI] | PG S2 [CI] | PG S3 [CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | - | - | - | - | - | - | - | - | 0.691 | +0.072 [+0.02, +0.12] | +0.065 [+0.01, +0.13] | +0.011 [-0.04, +0.06] |
| qwen | - | - | - | - | - | - | - | - | 0.721 | +0.018 [-0.06, +0.09] | -0.015 [-0.09, +0.07] | +0.024 [-0.06, +0.10] |
| v7base | - | - | - | - | - | - | - | - | 0.800 | +0.200 [+0.13, +0.28] | +0.192 [+0.12, +0.27] | +0.101 [+0.05, +0.16] |
