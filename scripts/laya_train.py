"""E2 on Laya: fine-tune the released English Laya checkpoint on one of our training files (baseline, A1, A2, ...).

    python scripts/laya_train.py --data data/none-s2.jsonl --out runs/laya-train/baseline-s2
    python scripts/laya_train.py --data data/a1-s2.jsonl   --out runs/laya-train/a1-s2
    python scripts/laya_train.py --data data/none-s2.jsonl --out /tmp/laya-smoke --limit 640 --epochs 1   # timing test

The training files are the same ones Kev was trained on (augment/make.py, seed 2), so every variant sees exactly the
same transformed records. They are converted to Laya's training format, `{state, questions, expected}`: the question
loses its gold `label` (and Kev's `src` tag), and the label becomes `expected[qid]` (a choice: the option name; noul:
true/false; score: the level index). Laya trains with its own recipe (`laya.train.finetune`: RLCD, REINFORCE against a
proper scoring rule, a 10% / at most 400 question calibration split for the temperatures) and its own defaults, except:

- epochs 2 instead of 4, the number Kev's stage-1 recipe uses, so a run fits in the day;
- AdamW in 8 bits (bitsandbytes AdamW8bit) instead of torch's AdamW: a full fine-tune of the 421M encoder with fp32
  Adam states needs about 6.7 GB before activations, more than an 8 GB card has free;
- seed 2, the seed of every other run.

Runs in the Laya environment (see scripts/laya_e1.sh). The result in --out loads with `laya.load(<out>)`.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from common import read_jsonl, write_jsonl   # noqa: E402

MODEL = "convaiinnovations/laya"
REVISION = "ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5"   # same checkpoint as probes/laya_score.py
CHECKPOINT_FILES = ["rl_agent_config.json", "model.safetensors", "tokenizer/*", "encoder/*"]   # as laya.train resolves it


def to_laya(record):
    questions, expected = {}, {}
    for qid, q in record["questions"].items():
        questions[qid] = {k: v for k, v in q.items() if k not in ("label", "src")}
        expected[qid] = q["label"]
    return {"state": record["state"], "questions": questions, "expected": expected}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="a Kev-format training file (data/<variant>-s<seed>.jsonl)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--revision", default=REVISION)
    ap.add_argument("--epochs", type=int, default=2)
    ap.add_argument("--micro-batch", type=int, default=8)
    ap.add_argument("--grad-accum", type=int, default=8)
    ap.add_argument("--seed", type=int, default=2)
    ap.add_argument("--optimizer", choices=["adamw8bit", "adamw"], default="adamw8bit")
    ap.add_argument("--limit", type=int, help="train on the first N records only (timing test)")
    a = ap.parse_args()
    out = Path(a.out)
    if out.exists():
        raise SystemExit(f"{out} exists; pick a new --out")

    from huggingface_hub import snapshot_download
    from laya import train as laya_train
    if a.optimizer == "adamw8bit":
        import bitsandbytes as bnb
        laya_train.torch.optim.AdamW = bnb.optim.AdamW8bit   # train_model builds torch.optim.AdamW(groups, ...)

    records = read_jsonl(a.data)[: a.limit]
    converted = out.parent / f"{out.name}.laya-data.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    write_jsonl(converted, [to_laya(r) for r in records])
    base = snapshot_download(a.model, revision=a.revision, allow_patterns=CHECKPOINT_FILES)
    config = laya_train.TrainConfig(epochs=a.epochs, micro_batch=a.micro_batch, grad_accum=a.grad_accum, seed=a.seed)
    t0 = time.time()
    summary = laya_train.finetune(str(converted), base, str(out), config=config, device="cuda")
    run = {"data": a.data, "records": len(records), "base": a.model, "revision": a.revision,
           "config": {k: getattr(config, k) for k in ("epochs", "micro_batch", "grad_accum", "seed", "loss",
                                                       "encoder_lr", "head_lr", "shuffle_options")},
           "optimizer": a.optimizer, "wall_seconds": round(time.time() - t0, 1),
           "peak_device_bytes": torch.cuda.max_memory_allocated(), "summary": summary}
    (out / "run.json").write_text(json.dumps(run, indent=2, default=str), encoding="utf-8")
    converted.unlink()
    print(json.dumps({k: v for k, v in run.items() if k != "summary"}, indent=2, default=str))


if __name__ == "__main__":
    main()
