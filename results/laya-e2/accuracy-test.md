### decision-v7 test: Laya models, Kev's metrics (clean questions of knowable records)

| model | acc | NLL | ECE | Brier | reference | Δacc [95% CI] | ΔNLL [95% CI] |
|---|---|---|---|---|---|---|---|
| laya | 0.6583 | 1.5865 | 0.1515 | 0.5224 | - | - | - |
| baseline | 0.8125 | 0.5377 | 0.0365 | 0.2573 | laya | +0.1542 [+0.131, +0.179] | -1.0488 [-1.176, -0.931] |
| a1 | 0.8158 | 0.6059 | 0.0587 | 0.2719 | baseline | +0.0033 [-0.009, +0.016] | +0.0682 [+0.041, +0.097] |
| a2 | 0.8142 | 0.5952 | 0.0327 | 0.2649 | baseline | +0.0017 [-0.013, +0.018] | +0.0575 [+0.027, +0.089] |
| a1a2 | 0.8117 | 0.6950 | 0.0493 | 0.2778 | baseline | -0.0008 [-0.016, +0.014] | +0.1573 [+0.106, +0.209] |
| c1 | 0.8017 | 0.6791 | 0.0591 | 0.2851 | baseline | -0.0108 [-0.026, +0.003] | +0.1414 [+0.097, +0.188] |

### transfer-v4 test: Laya models, Kev's metrics (clean questions of knowable records)

| model | acc | NLL | ECE | Brier | reference | Δacc [95% CI] | ΔNLL [95% CI] |
|---|---|---|---|---|---|---|---|
| laya | 0.6555 | 0.8422 | 0.0841 | 0.4491 | - | - | - |
| baseline | 0.6875 | 0.7574 | 0.0933 | 0.4245 | laya | +0.0320 [-0.003, +0.067] | -0.0848 [-0.138, -0.036] |
| a1 | 0.6662 | 0.7730 | 0.1136 | 0.4220 | baseline | -0.0213 [-0.047, +0.002] | +0.0156 [-0.017, +0.052] |
| a2 | 0.6570 | 0.8588 | 0.0945 | 0.4550 | baseline | -0.0305 [-0.059, -0.003] | +0.1014 [+0.044, +0.163] |
| a1a2 | 0.6860 | 1.0388 | 0.1440 | 0.4736 | baseline | -0.0015 [-0.030, +0.026] | +0.2814 [+0.196, +0.368] |
| c1 | 0.6921 | 0.8330 | 0.0996 | 0.4272 | baseline | +0.0046 [-0.018, +0.026] | +0.0756 [+0.022, +0.130] |

Δ = model minus reference (paired cluster bootstrap, micro). Lower NLL is better. The variants are compared with the Laya baseline, and the baseline with the released checkpoint (laya).
