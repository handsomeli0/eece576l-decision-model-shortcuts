# Laya results: E1 and E2 on the locked test split

Laya (github.com/NandhaKishorM/laya, `pip install laya==0.6.0`) is a ModernBERT-large encoder (421M parameters) trained
with RLCD, REINFORCE against a proper scoring rule. It is the model Sun et al. measured the name-swap failure on. These
runs repeat our experiments on it: the same probe files, the same training files, the same metrics. Everything here is
apart from the Kev and Qwen results. Run on 2026-12-11 and 2026-12-12; commands in the repo README, section "Laya"; GPU
log in `runs.md`.

- **Model:** the English encoder `convaiinnovations/laya` at revision `ed6524f5`, loaded with `laya.load`, scored in
  fp32. Every probe question is scored under both option orders, and the raw option logits are averaged, as for Kev
  (`--rotations 2`) and Qwen.
- **E2:** the released checkpoint is fine-tuned on each training file with Laya's own recipe (`laya.train.finetune`).
  The settings are 2 epochs (Kev's stage-1 count; Laya's default is 4) and 8-bit AdamW, so a full fine-tune fits in
  8 GB. A run takes 24 min (baseline, A1) or 34 min (A2, A1+A2, C1) on the RTX 4060.
- **Seeds 2, 3 and 4, as for Kev.** Seed N trains on `data/<variant>-sN.jsonl`, the same files Kev's seed N used.
- **Baseline:** Laya fine-tuned on the unmodified training file of the same seed. Every fix is compared with the
  baseline of its own seed, as for Kev.
- **Small differences from Kev:**
  - Laya shows a noul question's options as `false: ...` / `true: ...`; Kev uses `no` / `yes`.
  - Laya cannot separate banking77's 77 options within its 192-token question budget, so fine-tuning skips those
    1,000 training questions.

Brackets are 95% group-bootstrap intervals. Differences use the paired bootstrap on the same groups. Seed averages use
the joint bootstrap of `analysis/seeds.py`, which applies one set of resampled groups to every seed, so their intervals
show question sampling, not seed-to-seed variation. Sources: `results/laya/table-test.md` (E1),
`results/laya-seeds/table-test.md` (E2, seed averages and per-seed values), `table-test.md` and
`table-test-vs-baseline.md` in `results/laya-e2/`, `results/laya-e2s3/` and `results/laya-e2s4/` (E2, seeds 2, 3 and
4), and `results/laya-e2/accuracy-test.md` (cost, every seed).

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

## E2: each fix minus the fine-tuned Laya baseline of the same seed (test, seeds 2-4)

decision-v7 / transfer-v4, averaged over seeds 2, 3 and 4. Bold: the 95% joint interval excludes 0 and the change is a
reduction of at least 0.1.

| fix | dFR seen | dFR held-out names | PG S1 | PG S2 | PG S3 (style never trained) |
|---|---|---|---|---|---|
| A1 names | **-0.70 / -0.48** | **-0.66 / -0.48** | **-0.36 / -0.34** | **-0.19 / -0.31** | **-0.16 / -0.13** |
| A2 negation | **-0.16** / +0.07 | -0.08 / +0.08 | **-0.74 / -0.75** | **-0.83 / -0.75** | **-0.25 / -0.37** |
| A1+A2 | **-0.71 / -0.62** | **-0.67 / -0.54** | **-0.73 / -0.75** | **-0.83 / -0.75** | **-0.25 / -0.38** |
| C1 paraphrase (control) | -0.04 / +0.04 | -0.04 / +0.04 | -0.09 / -0.06 | -0.05 / -0.05 | +0.02 (n.s.) / -0.05 |

Every interval excludes 0 except C1's PG S3 on decision-v7. Every A1, A2 and A1+A2 cell has the same sign at all
three seeds, except A2's held-out names on decision-v7 (+0.00 at seed 3). The per-seed values are in
`results/laya-seeds/table-test.md`.

Absolute values, averaged over the three seeds (each seed's table: `results/laya-e2*/table-test.md`):

| model | dFR seen, dv7 / tv4 | PG S1 | PG S2 | PG S3 |
|---|---|---|---|---|
| released Laya (no fine-tuning) | +0.67 / +0.67 | +0.45 / +0.76 | +0.52 / +0.73 | +0.21 / +0.45 |
| fine-tuned baseline | +0.72 / +0.73 | +0.74 / +0.78 | +0.83 / +0.76 | +0.26 / +0.45 |
| A1 | +0.02 / +0.25 | +0.39 / +0.44 | +0.65 / +0.46 | +0.11 / +0.32 |
| A2 | +0.57 / +0.80 | +0.01 / +0.03 | +0.00 / +0.01 | +0.01 / +0.08 |
| A1+A2 | +0.01 / +0.11 | +0.01 / +0.03 | +0.01 / +0.01 | +0.01 / +0.07 |
| C1 | +0.68 / +0.77 | +0.66 / +0.72 | +0.78 / +0.72 | +0.29 / +0.41 |

- **Fine-tuning on Kev's unmodified data widens the negation gap on decision-v7** at every seed: S1 goes from +0.45
  to +0.65-0.86 and S2 from +0.52 to +0.77-0.95. Name flips, and the gap on transfer-v4, stay about where the released
  model had them. Kev's data has fixed positive wording, and that teaches the negation shortcut, as the plan predicted.
- **A1 removes the name flips on decision-v7** at every seed (dFR about +0.02). On transfer-v4 it cuts them by about
  two thirds (+0.73 to +0.25), including names never used in training. As on Kev, it helps less on the new sources.
  This is also where the seeds disagree most (A1's dFR on transfer-v4: +0.13 to +0.39).
- **A2 removes the negation gap on decision-v7** at every seed (every PG at most 0.02). On transfer-v4 it removes
  almost all of it: S1 and S2 are at most 0.05, and S3 (never trained) is 0.00 to 0.17. On Kev, A2 removed most of
  the gap but left a residual.
- **The cross effects are where Laya differs from Kev.**
  - A1 also cuts the negation gap, by 0.13 to 0.36 on average. In all 18 cells (3 seeds x 2 suites x 3 styles) it cuts
    more than the paraphrase control, which cuts at most 0.09 on average. On Kev, A1's cross effect was small: S2
    -0.06 / -0.11, and the other styles within 0.04 of zero.
  - A2 cuts name flips on decision-v7 (-0.16 on average, -0.06 to -0.22 per seed), more than the control (-0.04). For
    held-out names the cut is smaller (-0.08) and absent at seed 3.
  - On transfer-v4, A2 raises dFR at every seed (+0.03 to +0.09), as on Kev (+0.05). The control raises it too
    (+0.04). In both cases the polar-name flip rate stays at 0.94 or above. dFR rises because flips under neutral
    names fall (baseline 0.21-0.28, A2 0.16-0.18).
  - A possible confound for A1's effect on the negation gap: A1 turns half of the yes/no questions that have
    definitions into two-option choices. So the A1 fine-tune sees about half as many `noul` questions (2,917 instead
    of 5,224 at seed 2), and those are what made the gap grow. Against the released model, A1's gap is lower on
    transfer-v4 (S1 +0.44 vs +0.76) but about the same on decision-v7 (S1 +0.39 vs +0.45; S2 +0.65 vs +0.52). So part of A1's
    cross effect may be "less of the harmful data" rather than "learned to read definitions". Not tested.
- **A1+A2 fixes both.** On transfer-v4 name flips it does better than A1 alone (-0.62 vs -0.48), although A2 alone
  raises them there.
- **C1 barely moves either failure** (at most 0.09 on average), so neither more data nor more wordings explains the A1
  and A2 results.

## Cost: accuracy and calibration on the test partitions (Kev's metrics)

`probes/laya_benchmark.py`: each model on the decision-v7 and transfer-v4 test partitions, canonical option order, Kev's
`kev.metrics` on the clean questions of knowable records (n = 1,200 and 656). Each fix is compared with the fine-tuned
baseline of its own seed, and the seed-2 baseline with the released checkpoint (paired cluster bootstrap). Every value
and interval: `results/laya-e2/accuracy-test.md`.

| model | dv7 acc | dv7 NLL | tv4 acc | tv4 NLL |
|---|---|---|---|---|
| released Laya | 0.658 | 1.587 | 0.656 | 0.842 |
| fine-tuned baseline, seeds 2 / 3 / 4 | 0.813 / 0.810 / 0.809 | 0.538 / 0.596 / 0.559 | 0.688 / 0.680 / 0.669 | 0.757 / 0.770 / 0.799 |

Fine-tuning raises decision-v7 accuracy by 15 points (seed 2: +0.154 [+0.131, +0.179]) and cuts its NLL by two thirds.
On transfer-v4 the gain is small (+0.032 at seed 2, n.s.).

Each fix minus the baseline of its seed. Cell: seed average (number of seeds whose 95% interval excludes 0).

| fix | Δacc dv7 | Δacc tv4 | ΔNLL dv7 | ΔNLL tv4 |
|---|---|---|---|---|
| A1 | +0.001 (0) | -0.010 (0) | +0.034 (1 worse) | +0.015 (1 worse) |
| A2 | -0.001 (0) | -0.007 (1 worse) | +0.049 (3 worse) | +0.060 (2 worse, 1 better) |
| A1+A2 | +0.003 (0) | +0.006 (0) | +0.157 (3 worse) | +0.206 (2 worse) |
| C1 | -0.008 (0) | +0.009 (0) | +0.119 (3 worse) | +0.093 (2 worse) |

- **No fix costs accuracy.** The one significant drop, A2 on transfer-v4 at seed 2 (-3 points), does not repeat at
  seeds 3 and 4 (+0.005 at each).
- **NLL tends to get worse, after the control as well as the fixes.** So much of it seems to come from the extra
  fine-tuning, not from the fixes: A2, A1+A2 and C1 train on 19,400 questions (608 updates), against 14,176 (444
  updates) for the baseline and A1. A1, with the same amount of training as the baseline, costs the least (+0.03 /
  +0.02). A1+A2 costs the most (+0.16 / +0.21; transfer-v4 ECE 0.11-0.14 against the baseline's 0.09-0.12). Kev showed
  the same pattern, smaller: A2 and A1+A2 worsened decision-v7 NLL by +0.05 to +0.10.
- Laya's 192-token question budget cannot separate banking77's 77 intents: the 116 banking77 questions are answered
  with some options sharing one token span. This holds for every Laya model alike, so it lowers the absolute
  decision-v7 accuracy (most for the released model) but not the paired differences.

## Laya vs Kev, in one paragraph

Both failures exist in both models, but they are far larger in Laya: after the same fine-tuning data, Laya picks a
different definition in 68-99% of questions when polar names are swapped, and it largely ignores negation. Each fix
repairs its own failure in both models. The difference is in the cross effects. On Kev (three seeds), each fix helps
mainly its own failure, and A2 even increases name flips on the new sources, so Kev supports H0, two separate
shortcuts. On Laya (also three seeds), A1 cuts the negation gap at every seed, by much more than the paraphrase control,
and A2 cuts name flips on decision-v7. That is the pattern H1 predicts, a shared polarity shortcut. Two things weaken
this. On transfer-v4, A2 still increases name flips, as on Kev, although the control does too. And A1's effect on the
negation gap may partly come from training on fewer yes/no questions. A fair summary for the report is "Kev: H0. Laya:
leaning H1, clearest for A1's effect on negation; A2 on new sources looks like H0". It suggests that whether the two
failures share a cause depends on the model, or on how strong the shortcut is, rather than being a property of the task.

## Caveats

- Three seeds per variant, as for Kev. The seed-average intervals show question sampling only. Seed-to-seed spread is
  largest for A1 on transfer-v4 name flips (-0.31 to -0.64) and for the NLL cost of A1+A2 and C1.
- 2 training epochs instead of Laya's default 4, and 8-bit AdamW instead of full-precision AdamW (memory). The same
  settings hold for every variant and seed, so the comparisons within Laya are fair. The baseline is not Laya's own
  recipe, though.
- Laya was fine-tuned from its released checkpoint, which was already trained on decision data. Kev was trained from
  the raw backbone. So Laya's E2 measures fixing an existing decision model, while Kev's measures training one with the
  fix from the start.
- Name flips on transfer-v4 come mainly from paws and qnli, and the negation test has 280 questions, as for Kev.
