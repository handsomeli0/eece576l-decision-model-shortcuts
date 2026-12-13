# Label or Definition? Surface-form shortcuts in typed decision models

EECE 576L final project (Minghan Li). The question: are the **name-swap** failure (Sun et al., arXiv 2609.26758) and
the **negated-question** failure (Arize's decision-model benchmark) one shortcut or two?

- **H1, shared shortcut:** the model keys on surface polarity (option names like `yes`/`accept`, positive question
  wording) instead of the option definitions. Fixing one failure should also reduce the other.
- **H0, separate shortcuts:** each fix only helps its own failure.

Models: [Kev-0.8B](https://github.com/jaredpalmer/kev) (Qwen3.5-0.8B-Base + LoRA + pointer head) and the untrained
Qwen3.5-0.8B-Base read out by option-letter log-probabilities. Data: Kev's frozen suites only (decision-v7 for
training and in-distribution tests, transfer-v4 for unseen sources).

## Experiments

| | question | models | training |
|---|---|---|---|
| E1 | Do both failures exist before any fix? | Kev v7-base, our stage-1 replication, Qwen log-prob | none |
| E2 | Does each fix reduce its own failure, the other one, or both? | baseline, A1, A2, A1+A2, C1 | 4 runs, about 2 h each |
| E3 | Does a fix transfer to names and wordings it never saw? | the E2 models | none |

Training variants (`augment/make.py`), all on the decision-v7 training split with the stage-1 recipe:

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

## Layout

```
common.py              JSONL I/O, question templates, negation/paraphrase rewriting, option definitions
templates/             templates.json (wordings and hand-written definitions), splits.json (name pairs, styles, A1 knobs)
probes/build.py        name-swap (FR) and negated-question (PG) probe sets from a suite split
probes/qwen_lp.py      Qwen3.5-0.8B-Base letter log-prob readout (writes kev.benchmark-format rows)
probes/review/         a 50-item sample for hand-checking (sample-50.md)
augment/make.py        A1, A2, A1+A2, C1 training files
analysis/metrics.py    FR, ΔFR, balanced accuracy, AUC, AUROC, PG, inconsistency, group bootstrap
analysis/table.py      Tables 1 and 2 (Markdown plus a JSON of every value)
analysis/seeds.py      every variant minus its same-seed baseline, per seed and averaged (seed 2 plus every runs/e2sN; --laya: Laya)
analysis/figures.py    presentation figures from those JSON files
analysis/accuracy.py   Kev benchmark accuracy, NLL, ECE, Brier per model, and each variant minus its baseline (--laya: Laya)
probes/laya_score.py   Laya on the probe files (both option orders), kev.benchmark-format rows
probes/laya_benchmark.py  Laya on a Kev suite's test partition: accuracy, NLL, ECE, Brier with Kev's metrics
scripts/               env.sh (paths and the training recipe), prepare.sh, check_kev.sh, check_data_path.sh,
                       e1.sh, train.sh, score.sh, seed.sh, test_all.sh, export_train.py,
                       laya_e1.sh, laya_train.sh / laya_train.py, laya_score.sh, laya_cost.sh (Laya, below)
third_party/kev        Kev at the pinned commit (git submodule)
runs.md                log of every GPU run
```

## Running it

Needs a working Kev environment (see Kev's README; on Windows, WSL2 with `triton==3.7.1`). The scripts use
`KEV=~/eece576l/kev` and its `.venv` by default. The analysis code is standard-library Python.

```bash
git clone --recursive https://github.com/handsomeli0/eece576l-decision-model-shortcuts && cd eece576l-decision-model-shortcuts
export KEV=~/eece576l/kev          # a Kev checkout at the commit of third_party/kev, with .venv set up
scripts/check_kev.sh               # the Kev commit matches the pin
scripts/prepare.sh                 # export the train split, build the probes and every training variant (CPU, minutes)
scripts/check_data_path.sh         # 30 steps: training from our exported file equals training from the suite
scripts/e1.sh dev                  # E1 on the development splits
scripts/train.sh a1                # E2 variants: a1, a2, a1a2, c1 (one at a time, about 2 h each on an 8 GB GPU)
scripts/score.sh a1 runs/train/a1-s2 e2 dev
python analysis/table.py --exp e2 --split dev --reference baseline --reference-exp e1
scripts/tables.sh dev               # every table, including slices (policy, nodef, ...), and the figures
```

Another replicate seed: `scripts/seed.sh 4` trains and scores every variant on dev into `runs/e2s4/`; the seed tables
and figures then include it automatically.

The test splits are scored once, at the end, for every model (seed 2 and seed 3): `scripts/test_all.sh` (about 8.5 h
on an 8 GB GPU; it skips finished steps, so it can be restarted). It ends with `analysis/accuracy.py --split test` and
`scripts/tables.sh test`.
Figures: `python analysis/figures.py --table results/e2/table-dev-vs-baseline.json` (needs matplotlib).
Everything is deterministic for a given seed (default 2, the seed of Kev's stage-1 run).

## Laya

The same experiments on [Laya](https://github.com/NandhaKishorM/laya) (ModernBERT-large encoder, 421M parameters,
trained with RLCD, REINFORCE against a proper scoring rule), the encoder model Sun et al. tested. Same probe files,
same training files, same metrics; the results stay apart from Kev's, under `results/laya/` (E1),
`results/laya-e2/` (E2 at seed 2, and the cost check for every seed), `results/laya-e2s3/` and `results/laya-e2s4/`
(seeds 3 and 4), and `results/laya-seeds/` (the three-seed table). A summary is in `results/laya/README.md`.

- Checkpoint: the English encoder `convaiinnovations/laya` at revision `ed6524f5`, loaded with `laya.load` (not
  `laya.Router`, which may send a request to another checkpoint). Scored in fp32; every probe question under both
  option orders, the raw option logits averaged, as for Kev (`--rotations 2`) and Qwen.
- Laya renders a noul question's options as `false: ...` / `true: ...` (Kev: `no: ...` / `yes: ...`).
- E2 fine-tunes the released checkpoint on each training file (baseline = the unmodified file) with Laya's own recipe
  (`laya.train.finetune`), 2 epochs (Kev's stage-1 count; Laya's default is 4), and AdamW in 8 bits, so the full
  fine-tune fits an 8 GB card. Seeds 2, 3 and 4, as for Kev: seed N uses `data/<variant>-sN.jsonl`.
- Laya cannot tell banking77's 77 options apart within its 192-token question budget: fine-tuning drops those 1,000
  training questions (`options_collapsed`), and the cost check keeps them in and reports them.

Laya needs its own environment (it needs a newer `transformers` than Kev pins):

```bash
uv venv ~/eece576l/laya-env --python 3.12 && source ~/eece576l/laya-env/bin/activate
uv pip install torch==2.8.0 laya==0.6.0 bitsandbytes
scripts/laya_e1.sh dev                                  # E1 on Laya, about 18 min on an RTX 4060
scripts/laya_train.sh a1                                # E2: none (baseline), a1, a2, a1a2, c1; 24-34 min each
scripts/laya_score.sh a1 runs/laya-train/a1-s2 laya-e2 test
python analysis/table.py --exp laya-e2 --split test --reference baseline
scripts/laya_cost.sh a1 runs/laya-train/a1-s2           # accuracy, NLL, ECE, Brier on both test partitions
scripts/laya_train.sh a1 3                              # seed 3: score into laya-e2s3, cost check as a1-s3
scripts/laya_score.sh a1 runs/laya-train/a1-s3 laya-e2s3 test
scripts/laya_cost.sh a1-s3 runs/laya-train/a1-s3
python analysis/seeds.py --laya --split test            # every variant minus its same-seed baseline, seeds 2-4
KEV=~/eece576l/kev python analysis/accuracy.py --laya --split test
```
