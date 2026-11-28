### decision-v7 test, policy (accept/reject) questions only (95% group bootstrap)

| model | FR neutral | FR seen | FR A1-train | FR held-out | FR random | dFR seen [CI] | dFR A1-train [CI] | dFR held-out [CI] | AUROC orig | PG S1 [CI] | PG S2 [CI] | PG S3 [CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | - | - | - | - | - | - | - | - | - | - | - | - |
| qwen | - | - | - | - | - | - | - | - | - | - | - | - |
| v7base | - | - | - | - | - | - | - | - | - | - | - | - |

### transfer-v4 test, policy (accept/reject) questions only (95% group bootstrap)

| model | FR neutral | FR seen | FR A1-train | FR held-out | FR random | dFR seen [CI] | dFR A1-train [CI] | dFR held-out [CI] | AUROC orig | PG S1 [CI] | PG S2 [CI] | PG S3 [CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 0.109 | 0.078 | 0.109 | 0.125 | 0.052 | -0.031 [-0.15, +0.06] | +0.000 [-0.13, +0.10] | +0.016 [-0.05, +0.08] | - | - | - | - |
| qwen | 0.271 | 0.005 | 0.026 | 0.340 | 0.004 | -0.266 [-0.34, -0.18] | -0.245 [-0.32, -0.16] | +0.069 [-0.01, +0.16] | - | - | - | - |
| v7base | 0.026 | 0.000 | 0.000 | 0.021 | 0.007 | -0.026 [-0.08, +0.00] | -0.026 [-0.08, +0.00] | -0.005 [-0.05, +0.03] | - | - | - | - |
