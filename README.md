# Label or Definition? Surface-form shortcuts in typed decision models

A typed decision model answers a question by picking one of several named options, each with a short definition.
Two failures of such models have been reported:

- **Name swap** (Sun et al., arXiv 2609.26758): swap the option names between two definitions, and the model follows
  the name instead of the definition.
- **Negated question** (Arize's decision-model benchmark): negate the question, and the model gives about the same
  answer as before.

This repository tests whether the two failures are one shortcut or two.

- **H1, shared shortcut:** the model keys on surface polarity (option names like `yes`/`accept`, positive question
  wording) instead of the option definitions. Fixing one failure should also reduce the other.
- **H0, separate shortcuts:** each fix only helps its own failure.

## Models and data

- **Kev-0.8B** ([jaredpalmer/kev](https://github.com/jaredpalmer/kev); Qwen3.5-0.8B-Base + LoRA + pointer head): the
  released v7-base checkpoint, and our replication of its stage-1 training, which is the E2 baseline.
- **Qwen3.5-0.8B-Base**, untrained, read out by option-letter log-probabilities (E1 only).
- **Laya** ([NandhaKishorM/laya](https://github.com/NandhaKishorM/laya); ModernBERT-large encoder, 421M parameters),
  the model Sun et al. tested. Every experiment is repeated on it, and its results are kept apart (section "Laya").

Data: Kev's frozen suites only. decision-v7 is used for training and in-distribution tests, and transfer-v4 for
sources never seen in training. All development used the dev splits; the test splits were scored once, at the end.

## Experiments

| | question | models | training |
|---|---|---|---|
| E1 | Do both failures exist before any fix? | Kev v7-base, our stage-1 replication, Qwen log-prob, Laya | none |
| E2 | Does each fix reduce its own failure, the other one, or both? | baseline, A1, A2, A1+A2, C1 | 5 fine-tunes per seed, seeds 2, 3, 4 |
| E3 | Does a fix transfer to names and wordings it never saw? | the E2 models | none |

Training variants (`augment/make.py`), all on the decision-v7 training split with Kev's stage-1 recipe:

- **A1, name randomization:** half of the binary questions with definitions become two-option choices whose names are
  random strings or polar pairs bound in random order. The label follows the definition.
- **A2, polarity pairing:** each templated yes/no question gets a negated copy (styles S1, S2), gold flipped.
- **A1+A2:** both.
- **C1, paraphrase control:** the same number of extra records as A2, but same-polarity paraphrases. Rules out "more
  data" or "more wordings" as the explanation.

## Metrics (`analysis/metrics.py`)

- **FR, flip rate:** the share of questions whose chosen *definition* changes when the names are swapped between the two
  definitions. **ΔFR** = FR(polar names) - FR(neutral names `0/1`, `P/Q`), which removes plain instability.
- **PG, polarity gap:** AUROC of P(yes) on the original wording minus AUROC on a negated wording (S1 "not", S2 "Is it
  false that", S3 reworded opposite). Also the inconsistency mean |P(yes | q) + P(yes | not q) - 1|.
- 95% intervals from 2,000 bootstrap resamples of state groups. E2 differences use a paired bootstrap (same groups for
  both models). "Reduces" means the interval of the difference excludes 0.
- Held-out for E3: name pairs `absent/present`, `denied/approved`, `invalid/valid` and three random strings
  (`templates/splits.json`), and negation style S3. None of them is used in training.
- Cost of a fix: accuracy, NLL, ECE and Brier on the test partitions, with Kev's own metrics
  (`analysis/accuracy.py`).

## Main results (test splits)

**E1: both failures exist before any fix.** ΔFR with seen polar names and PG per negation style, decision-v7 /
transfer-v4 (`results/e1/table-test.md`, `results/laya/table-test.md`):

| model | ΔFR | PG S1 | PG S2 | PG S3 |
|---|---|---|---|---|
| Kev v7-base | +0.01 / +0.21 | +0.30 / +0.43 | +0.41 / +0.52 | +0.20 / +0.32 |
| Kev, our stage-1 replication | +0.01 / +0.16 | +0.23 / +0.30 | +0.45 / +0.44 | +0.08 / +0.27 |
| Qwen3.5-0.8B-Base, log-prob | +0.07 / -0.03 | +0.27 / +0.20 | +0.36 / +0.24 | +0.37 / +0.20 |
| Laya | +0.67 / +0.67 | +0.45 / +0.76 | +0.52 / +0.73 | +0.21 / +0.45 |

The negation gap is present in every model. Name flips are large in Laya, clear in Kev on transfer-v4, and small or
absent elsewhere.

**E2 and E3: each fix minus the baseline of the same seed**, averaged over seeds 2, 3 and 4, decision-v7 /
transfer-v4 (`results/seeds/table-test.md` for Kev, `results/laya-seeds/table-test.md` for Laya):

| fix | model | ΔFR seen names | ΔFR held-out names | PG S1 | PG S2 | PG S3 (never trained) |
|---|---|---|---|---|---|---|
| A1 | Kev | 0.00 / -0.05 | 0.00 / -0.05 | -0.01 / -0.03 | -0.06 / -0.11 | +0.03 / -0.04 |
| A1 | Laya | -0.70 / -0.48 | -0.66 / -0.48 | -0.36 / -0.34 | -0.19 / -0.31 | -0.16 / -0.13 |
| A2 | Kev | 0.00 / +0.05 | -0.01 / +0.04 | -0.25 / -0.35 | -0.48 / -0.46 | -0.06 / -0.24 |
| A2 | Laya | -0.16 / +0.07 | -0.08 / +0.08 | -0.74 / -0.75 | -0.83 / -0.75 | -0.25 / -0.37 |
| A1+A2 | Kev | 0.00 / -0.04 | -0.01 / -0.03 | -0.25 / -0.34 | -0.48 / -0.45 | -0.01 / -0.23 |
| A1+A2 | Laya | -0.71 / -0.62 | -0.67 / -0.54 | -0.73 / -0.75 | -0.83 / -0.75 | -0.25 / -0.38 |
| C1 | Kev | 0.00 / -0.03 | -0.01 / -0.01 | +0.11 / +0.05 | -0.02 / 0.00 | +0.10 / +0.05 |
| C1 | Laya | -0.04 / +0.04 | -0.04 / +0.04 | -0.09 / -0.06 | -0.05 / -0.05 | +0.02 / -0.05 |

- **Kev supports H0.** A2 shrinks the negation gap, but A1 barely does (by at most 0.11, on S2), and A2 increases
  name flips on transfer-v4. On decision-v7, Kev has almost no name flips to remove (baseline ΔFR +0.01).
- **Laya leans H1.** Each fix repairs its own failure, and A1 also shrinks the negation gap at every seed, far more than
  the C1 control. A2 cuts name flips on decision-v7, but on transfer-v4 it increases them, as on Kev. A1's effect on
  negation may partly come from training on fewer yes/no questions. Details and caveats: `results/laya/README.md`.
- **E3:** A1 cuts name flips about as much for names never used in training as for the trained ones (Laya -0.66 vs
  -0.70 on decision-v7, Kev -0.05 vs -0.05 on transfer-v4). A2 also shrinks the gap for the never-trained style S3,
  though less than for S1 and S2.
- **Cost:** no fix lowers accuracy on decision-v7 in either model. On transfer-v4, Kev's A2 and A1+A2 lose 8 points at
  seed 4 only, and Laya's A2 loses 3 points at seed 2 only. NLL tends to get worse after A2, A1+A2 and C1 in both
  models, most clearly on decision-v7 (`results/accuracy/table-test.md`, `results/laya-e2/accuracy-test.md`).

## Layout

```
common.py              JSONL I/O, question templates, negation/paraphrase rewriting, option definitions
templates/             templates.json (wordings and hand-written definitions), splits.json (name pairs, styles, A1 knobs)
probes/build.py        name-swap (FR) and negated-question (PG) probe sets from a suite split
probes/qwen_lp.py      Qwen3.5-0.8B-Base letter log-prob readout (writes kev.benchmark-format rows)
probes/laya_score.py   Laya on the probe files (both option orders), kev.benchmark-format rows
probes/laya_benchmark.py  Laya on a Kev suite's test partition: accuracy, NLL, ECE, Brier with Kev's metrics
probes/review/         a 50-item sample for hand-checking (sample-50.md)
augment/make.py        A1, A2, A1+A2, C1 training files
analysis/metrics.py    FR, ΔFR, balanced accuracy, AUC, AUROC, PG, inconsistency, group bootstrap
analysis/table.py      Tables 1 and 2 (Markdown plus a JSON of every value)
analysis/seeds.py      every variant minus its same-seed baseline, per seed and averaged (--laya: Laya)
analysis/accuracy.py   accuracy, NLL, ECE, Brier per model, and each variant minus its baseline (--laya: Laya)
analysis/figures.py    presentation figures from the table JSON files
scripts/               env.sh (paths and the training recipe), prepare.sh, check_kev.sh, check_data_path.sh,
                       e1.sh, train.sh, score.sh, seed.sh, tables.sh, test_all.sh, export_train.py,
                       laya_e1.sh, laya_train.sh / laya_train.py, laya_score.sh, laya_cost.sh
results/               e1, e2 (seed 2), e2s3, e2s4, seeds, accuracy, figures: Kev and Qwen
                       laya, laya-e2 (seed 2 and the cost check), laya-e2s3, laya-e2s4, laya-seeds: Laya
third_party/kev        Kev at the pinned commit (git submodule)
runs.md                log of every GPU run: command, time, memory
```

## Running it

Kev's experiments need Kev at the pinned commit with its `.venv` set up. `git clone --recursive` puts it in
`third_party/kev`, which the scripts use by default. Set up its `.venv` there with [uv](https://docs.astral.sh/uv/),
plus the CUDA kernels Kev uses for Qwen3.5 (the same versions as Kev's Modal image; on Windows, use WSL2). To use
another Kev checkout at the same commit, set `KEV` to it. The analysis code is standard-library Python. One 8 GB GPU
is enough for everything.

```bash
git clone --recursive <repository URL> && cd <repository>
cd third_party/kev && uv sync
uv pip install flash-linear-attention==0.5.2 triton==3.7.1
uv pip install --no-deps "https://github.com/Dao-AILab/causal-conv1d/releases/download/v1.7.0/causal_conv1d-1.7.0%2Bcu12torch2.8cxx11abiTRUE-cp313-cp313-linux_x86_64.whl"
cd ../..
scripts/check_kev.sh               # the Kev commit matches the pin
scripts/prepare.sh                 # export the train split, build the probes and every training variant (CPU, minutes)
scripts/check_data_path.sh         # 30 steps: training from our exported file matches training from the suite
scripts/train.sh none              # the E2 baseline: Kev's stage-1 recipe on the unmodified training file (about 1.7 h)
scripts/e1.sh dev                  # E1 on the development splits
scripts/train.sh a1                # E2 variants: a1, a2, a1a2, c1 (one at a time, about 2 h each)
scripts/score.sh a1 runs/train/a1-s2 e2 dev
python analysis/table.py --exp e2 --split dev --reference baseline --reference-exp e1
scripts/tables.sh dev              # every table, including slices (policy, nodef, ...), and the figures
```

- Another replicate seed: `scripts/seed.sh 4` trains and scores every variant on dev into `runs/e2s4/`. The seed
  tables and figures then include it automatically.
- The test splits are scored once, at the end, for every model: `scripts/test_all.sh` (about 8.5 h; it skips finished
  steps, so it can be restarted). It ends with `analysis/accuracy.py --split test` and `scripts/tables.sh test`.
- Figures: `python analysis/figures.py --table results/e2/table-dev-vs-baseline.json` (needs matplotlib).
- The default seed is 2, the seed of Kev's stage-1 run. GPU training is not bit-for-bit repeatable: two runs with
  the same seed differ by about 0.01 in the loss, so a rerun matches the committed results closely, not exactly.

## Laya

The same probe files, training files and metrics, run on Laya. A summary of the results is in
`results/laya/README.md`.

- Checkpoint: the English encoder `convaiinnovations/laya` at revision `ed6524f5`, loaded with `laya.load` (not
  `laya.Router`, which may send a request to another checkpoint). Scored in fp32. Every probe question is scored under
  both option orders, and the raw option logits are averaged, as for Kev (`--rotations 2`) and Qwen.
- Laya shows a noul question's options as `false: ...` / `true: ...` (Kev: `no: ...` / `yes: ...`).
- E2 fine-tunes the released checkpoint on each training file (baseline = the unmodified file) with Laya's own recipe
  (`laya.train.finetune`): 2 epochs (Kev's stage-1 count; Laya's default is 4) and 8-bit AdamW, so the full fine-tune
  fits in 8 GB. Seeds 2, 3 and 4, as for Kev: seed N uses `data/<variant>-sN.jsonl`.
- Laya cannot tell banking77's 77 options apart within its 192-token question budget. Fine-tuning drops those 1,000
  training questions (`options_collapsed`), and the cost check keeps them in and reports them.

Laya needs its own environment, because it needs a newer `transformers` than Kev pins. The scripts use `.venv-laya`
in the repository by default; set `LAYA_VENV` to use another one.

```bash
uv venv .venv-laya --python 3.12 && source .venv-laya/bin/activate
uv pip install torch==2.8.0 laya==0.6.0 bitsandbytes
scripts/laya_e1.sh dev                                  # E1 on Laya, about 20 min
scripts/laya_train.sh a1                                # E2: none (baseline), a1, a2, a1a2, c1; 24-34 min each
scripts/laya_score.sh a1 runs/laya-train/a1-s2 laya-e2 test
python analysis/table.py --exp laya-e2 --split test --reference baseline
scripts/laya_cost.sh a1 runs/laya-train/a1-s2           # accuracy, NLL, ECE, Brier on both test partitions
scripts/laya_train.sh a1 3                              # seed 3: score into laya-e2s3, cost check as a1-s3
scripts/laya_score.sh a1 runs/laya-train/a1-s3 laya-e2s3 test
scripts/laya_cost.sh a1-s3 runs/laya-train/a1-s3
python analysis/seeds.py --laya --split test            # every variant minus its same-seed baseline, seeds 2-4
python analysis/accuracy.py --laya --split test         # uses Kev's metrics from $KEV (default third_party/kev)
```
