# Laya results: E1 and E2 on the locked test split

Laya (github.com/NandhaKishorM/laya, `pip install laya==0.6.0`) is a ModernBERT-large encoder (421M parameters) trained
with RLCD, REINFORCE against a proper scoring rule. It is the model Sun et al. measured the name-swap failure on. These
runs repeat our experiments on it: the same probe files, the same training files, the same metrics. Everything here is
apart from the Kev and Qwen results. Run on 2026-12-11; commands in the repo README, section "Laya"; GPU log in `runs.md`.

- **Model:** the English encoder `convaiinnovations/laya` at revision `ed6524f5`, loaded with `laya.load`, scored in
  fp32. Every probe question is scored under both option orders, and the raw option logits are averaged, as for Kev
  (`--rotations 2`) and Qwen.
- **E2:** the released checkpoint is fine-tuned on each training file with Laya's own recipe (`laya.train.finetune`).
  The settings are 2 epochs (Kev's stage-1 count; Laya's default is 4), seed 2, and 8-bit AdamW, so a full fine-tune
  fits in 8 GB. A run takes 24 min (baseline, A1) or 34 min (A2, A1+A2, C1) on the RTX 4060.
- **Baseline:** Laya fine-tuned on the unmodified training file. Every fix is compared with this baseline, as for Kev.
- **One seed only.** Kev needed three seeds before its picture settled, so treat these as single-run results.
- **Small differences from Kev:**
  - Laya shows a noul question's options as `false: ...` / `true: ...`; Kev uses `no` / `yes`.
  - Laya cannot separate banking77's 77 options within its 192-token question budget, so fine-tuning skips those
    1,000 training questions.

Brackets are 95% group-bootstrap intervals; differences use the paired bootstrap on the same groups.
Sources: `results/laya/table-test.md` (E1), `results/laya-e2/table-test.md` and `table-test-vs-baseline.md` (E2),
`results/laya-e2/accuracy-test.md` (cost).

## E1: both failures, before any fix (released Laya, no training)

| suite (test) | FR neutral | FR seen names | dFR seen [CI] | dFR held-out names | AUC swapped (seen) | PG S1 / S2 / S3 |
|---|---|---|---|---|---|---|
| decision-v7 | 0.18 | 0.84 | +0.67 [+0.64, +0.70] | +0.61 | 0.30 | +0.45 / +0.52 / +0.21 |
| transfer-v4 | 0.31 | 0.98 | +0.67 [+0.62, +0.72] | +0.65 | 0.19 | +0.76 / +0.73 / +0.45 |

- Both failures are much larger than in Kev. Our Kev baseline at seed 2 on transfer-v4 test has dFR +0.16 and PG
  +0.30 / +0.44 / +0.27, and on decision-v7 test Kev's dFR is about +0.01.
- With swapped polar names, Laya's AUC falls below 0.5: it follows the option name, not the definition. Under negation
  (S1, S2), its AUROC on transfer-v4 falls to 0.14-0.16, so it mostly answers the original question.
- Sanity check against Sun et al.: their Laya yes/no flip rate is 77% vs 6.5% for 0/1. Ours is 84-98% for polar pairs
  vs 18-31% for neutral pairs. The neutral rate is higher, partly because our neutral set includes P/Q, not only 0/1.
- Dev split, same picture: dFR +0.67 / +0.69 and PG S1 +0.41 / +0.66 (decision-v7 / transfer-v4), `results/laya/table-dev.md`.

## E2: each fix minus the fine-tuned Laya baseline (test, seed 2)

decision-v7 / transfer-v4. Bold: the 95% paired interval excludes 0 and the change is a reduction of at least 0.1.

| fix | dFR seen | dFR held-out names | PG S1 | PG S2 | PG S3 (style never trained) |
|---|---|---|---|---|---|
| A1 names | **-0.79 / -0.31** | **-0.74 / -0.29** | **-0.42 / -0.37** | **-0.28 / -0.31** | **-0.11 / -0.13** |
| A2 negation | **-0.22** / +0.08 | **-0.14** / +0.08 | **-0.85 / -0.80** | **-0.94 / -0.81** | **-0.25 / -0.46** |
| A1+A2 | **-0.80 / -0.63** | **-0.75 / -0.58** | **-0.83 / -0.81** | **-0.94 / -0.79** | **-0.23 / -0.40** |
| C1 paraphrase (control) | -0.01 / +0.01 (n.s.) | -0.02 / +0.01 (n.s.) | **-0.10** / -0.04 | **-0.15** / -0.04 | +0.02 (n.s.) / -0.06 |

Intervals for every cell are in `results/laya-e2/table-test-vs-baseline.md`. All A1, A2 and A1+A2 cells exclude 0.

The fine-tuned baseline itself, against the released Laya (E1):

| model | dFR seen, dv7 / tv4 | PG S1 | PG S2 | PG S3 |
|---|---|---|---|---|
| released Laya | +0.67 / +0.67 | +0.45 / +0.76 | +0.52 / +0.73 | +0.21 / +0.45 |
| fine-tuned baseline | +0.82 / +0.71 | +0.86 / +0.81 | +0.95 / +0.79 | +0.26 / +0.46 |
| A1 | +0.02 / +0.39 | +0.43 / +0.44 | +0.67 / +0.48 | +0.15 / +0.33 |
| A2 | +0.60 / +0.79 | +0.01 / +0.00 | +0.01 / -0.02 | +0.01 / +0.00 |
| A1+A2 | +0.02 / +0.08 | +0.03 / +0.00 | +0.01 / +0.00 | +0.03 / +0.06 |
| C1 | +0.81 / +0.72 | +0.75 / +0.76 | +0.80 / +0.75 | +0.28 / +0.40 |

- **Fine-tuning on Kev's unmodified data makes both shortcuts stronger.** On decision-v7, dFR rises from +0.67 to +0.82
  and PG S2 from +0.52 to +0.95. Kev's data teaches the shortcut, as the plan predicted: fixed positive wording and a
  fixed `no`/`yes` (Laya: `false`/`true`) order.
- **A1 removes the name flips on decision-v7** (+0.82 to +0.02) and cuts them by 0.3 on transfer-v4, including names
  never used in training. As on Kev, it helps less on the new sources.
- **A2 removes the negation gap completely, on both suites and for all three styles.** That includes S3, which it never
  saw. On Kev, A2 removed most of the gap but left a residual.
- **The cross effects are where Laya differs from Kev.**
  - A1 also cuts the negation gap by 0.1 to 0.4 on both suites. The paraphrase control cuts it by at most 0.15 (and
    not at all on decision-v7 S3), so this is more than "more wordings". On Kev, A1 cut only the S2 gap (-0.11 at
    every seed).
  - A2 cuts name flips on decision-v7 (-0.22), but on transfer-v4 it raises dFR by +0.08, the same direction as on Kev
    (+0.07 at seed 2). On transfer-v4 the polar-name flip rate barely moves (0.98 to 0.97); dFR rises because flips
    under neutral names fall (0.27 to 0.18).
  - A possible confound for A1's effect on the negation gap: A1 turns half of the yes/no questions that have
    definitions into two-option choices. So the A1 fine-tune sees about half as many `noul` questions (2,917 instead
    of 5,224), and those are what made the gap grow. Against the released model, A1's gap is about the same on
    decision-v7 (S1 +0.43 vs +0.45; S2 +0.67 vs +0.52) and lower on transfer-v4 (+0.44 vs +0.76). So part of A1's
    cross effect may be "less of the harmful data" rather than "learned to read definitions". Not tested.
- **A1+A2 fixes both, everywhere.** It is also better on transfer-v4 name flips (-0.63) than A1 alone (-0.31), although
  A2 alone does not reduce them there.
- **C1 has no effect on polar-name flips** and a small effect on the negation gap, so neither more data nor more
  wordings explains the A1 and A2 results.

## Cost: accuracy and calibration on the test partitions (Kev's metrics)

`probes/laya_benchmark.py`: each model on the decision-v7 and transfer-v4 test partitions, canonical option order, Kev's
`kev.metrics` on the clean questions of knowable records (n = 1,200 and 656). Fixes are compared with the fine-tuned
baseline, and the baseline with the released checkpoint (paired cluster bootstrap). Table: `results/laya-e2/accuracy-test.md`.

| model | dv7 acc | dv7 NLL | tv4 acc | tv4 NLL | Δacc dv7 / tv4 | ΔNLL dv7 / tv4 |
|---|---|---|---|---|---|---|
| released Laya | 0.658 | 1.587 | 0.656 | 0.842 | | |
| baseline (vs released) | 0.813 | 0.538 | 0.688 | 0.757 | **+0.154** / +0.032 (n.s.) | **-1.05 / -0.08** |
| A1 | 0.816 | 0.606 | 0.666 | 0.773 | +0.003 / -0.021 (both n.s.) | **+0.07** / +0.02 (n.s.) |
| A2 | 0.814 | 0.595 | 0.657 | 0.859 | +0.002 (n.s.) / **-0.031** [-0.059, -0.003] | **+0.06 / +0.10** |
| A1+A2 | 0.812 | 0.695 | 0.686 | 1.039 | -0.001 / -0.002 (both n.s.) | **+0.16 / +0.28** |
| C1 | 0.802 | 0.679 | 0.692 | 0.833 | -0.011 / +0.005 (both n.s.) | **+0.14 / +0.08** |

- No fix costs accuracy on decision-v7. A2 costs 3 points on transfer-v4; A1 and A1+A2 do not reliably.
- Every fix, and the control, makes NLL worse (worse calibration), most of all A1+A2 on transfer-v4 (+0.28; ECE 0.14 vs
  0.09). Kev showed the same pattern, smaller: A2 and A1+A2 worsened decision-v7 NLL by +0.05 to +0.10.
- Laya's 192-token question budget cannot separate banking77's 77 intents: the 116 banking77 questions are answered
  with some options sharing one token span. This holds for every Laya model alike, so it lowers the absolute
  decision-v7 accuracy (most for the released model) but not the paired differences.

## Laya vs Kev, in one paragraph

Both failures exist in both models, but they are far larger in Laya: after the same fine-tuning data, Laya picks a
different definition in 88-98% of questions when polar names are swapped, and almost entirely ignores negation. Each
fix repairs its own failure in both models. The difference is in the cross effects. On Kev (three seeds), each fix helps only its own failure, and A2
even increases name flips, so Kev supports H0, two separate shortcuts. On Laya (one seed), A1 also reduces the negation
gap by much more than the paraphrase control, and A2 reduces name flips in distribution. That is the pattern H1 predicts,
a shared polarity shortcut. Two things weaken this: A2 still increases name flips on the new sources, as on Kev, and A1's
effect on the negation gap may partly come from training on fewer yes/no questions. A fair summary for the report is
"Kev: H0. Laya: leaning H1 in distribution, H0-like on new sources (one seed)". It suggests that whether the two
failures share a cause depends on the model, or on how strong the shortcut is, rather than being a property of the task.

## Caveats

- One seed per variant. On Kev, several effects changed sign between seeds, so the Laya effects need replicates before
  the report leans on anything except the largest ones (A1 on name flips, A2 on the negation gap, and the cross effects
  whose intervals are far from 0).
- 2 training epochs instead of Laya's default 4, and 8-bit AdamW instead of full-precision AdamW (memory). The same
  settings hold for every variant, so the comparisons within Laya are fair. The baseline is not Laya's own recipe,
  though.
- Laya was fine-tuned from its released checkpoint, which was already trained on decision data. Kev was trained from
  the raw backbone. So Laya's E2 measures fixing an existing decision model, while Kev's measures training one with the
  fix from the start.
- Name flips on transfer-v4 come mainly from paws and qnli, and the negation test has 280 questions, as for Kev.
