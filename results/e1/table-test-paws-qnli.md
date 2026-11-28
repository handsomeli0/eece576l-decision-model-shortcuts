### decision-v7 test, paws and qnli only (chosen after E1: post hoc) (95% group bootstrap)

| model | FR neutral | FR seen | FR A1-train | FR held-out | FR random | dFR seen [CI] | dFR A1-train [CI] | dFR held-out [CI] | AUROC orig | PG S1 [CI] | PG S2 [CI] | PG S3 [CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | - | - | - | - | - | - | - | - | - | - | - | - |
| qwen | - | - | - | - | - | - | - | - | - | - | - | - |
| v7base | - | - | - | - | - | - | - | - | - | - | - | - |

### transfer-v4 test, paws and qnli only (chosen after E1: post hoc) (95% group bootstrap)

| model | FR neutral | FR seen | FR A1-train | FR held-out | FR random | dFR seen [CI] | dFR A1-train [CI] | dFR held-out [CI] | AUROC orig | PG S1 [CI] | PG S2 [CI] | PG S3 [CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 0.050 | 0.428 | 0.450 | 0.369 | 0.040 | +0.378 [+0.31, +0.45] | +0.400 [+0.33, +0.47] | +0.319 [+0.26, +0.38] | - | - | - | - |
| qwen | 0.206 | 0.269 | 0.131 | 0.102 | 0.054 | +0.062 [+0.03, +0.10] | -0.075 [-0.12, -0.03] | -0.104 [-0.15, -0.06] | - | - | - | - |
| v7base | 0.041 | 0.519 | 0.609 | 0.396 | 0.046 | +0.478 [+0.40, +0.56] | +0.569 [+0.49, +0.64] | +0.355 [+0.30, +0.41] | - | - | - | - |
