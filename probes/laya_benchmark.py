"""Cost of a fix for Laya: accuracy, NLL, ECE and Brier of a Laya model on a Kev suite partition (decision-v7 or
transfer-v4 test), written like a kev.benchmark output directory so analysis/accuracy.py reads it.

    python probes/laya_benchmark.py --model convaiinnovations/laya --suite $KEV/evals/v7/decision-v7 --out runs/laya-test/laya-decision
    python probes/laya_benchmark.py --model runs/laya-train/a1-s2 --suite $KEV/evals/v4/transfer-v4 --out runs/laya-test/a1-transfer

Each record goes to Laya as one request (its state and every question, without the gold labels), in the canonical
option order, as kev.benchmark scored Kev on these partitions (no rotations). Two limits of Laya's 192-token question
budget are counted in report.json, per task: `collapsed`, questions answered although some options share one token
span, so Laya cannot tell them apart (banking77's 77 intents; fine-tuning drops these questions as `options_collapsed`,
scoring keeps them), and `refused`, questions whose option markers do not fit at all, which are left out. Both depend
only on the tokenizer and the budget, so they are the same questions for every Laya model and paired comparisons stay
paired. The metrics are Kev's own (kev.metrics.metrics on the clean questions of knowable records), imported from the
Kev checkout ($KEV, default the third_party/kev submodule; numpy only).
"""
import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
import torch

import laya
import laya.agent as laya_agent

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, os.environ.get("KEV") or str(Path(__file__).resolve().parents[1] / "third_party" / "kev"))
from kev.metrics import grouped_metrics, metrics, scored_rows   # noqa: E402
from laya_score import MODEL, REVISION, capture_raw_logits, request, temperature   # noqa: E402

PARTITIONS = {"test": "test.jsonl", "development": "development.jsonl"}


def keys_of(q):
    """Kev's option keys (kev.api.question_keys): choice names, ["false", "true"], or score levels "0", "1", ..."""
    if q["type"] == "choice":
        return list(q["criteria"])
    if q["type"] == "noul":
        return ["false", "true"]
    return [str(i) for i in range(len(q["criteria"]))]


def label_index(q, keys):
    return keys.index(q["label"]) if q["type"] == "choice" else int(q["label"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=MODEL, help="hub id or a fine-tuned checkpoint directory")
    ap.add_argument("--revision", default=REVISION)
    ap.add_argument("--suite", required=True, help="a Kev suite directory, e.g. $KEV/evals/v7/decision-v7")
    ap.add_argument("--partition", default="test", choices=list(PARTITIONS))
    ap.add_argument("--out", required=True)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--precision", default="fp32", help="LAYA_CUDA_AMP, as in probes/laya_score.py")
    ap.add_argument("--limit", type=int)
    a = ap.parse_args()
    out = Path(a.out)
    if out.exists():
        raise SystemExit(f"{out} exists; pick a new --out")
    path = Path(a.suite) / PARTITIONS[a.partition]
    records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()][: a.limit]
    os.environ["LAYA_CUDA_AMP"] = a.precision
    local = Path(a.model).is_dir()
    agent = laya.load(a.model, device=a.device, revision=None if local else a.revision)
    capture_raw_logits(agent)

    rows, refused, collapsed, t0 = [], {}, {}, time.time()
    for r in records:
        meta = r["_meta"]
        answers, usage = {}, []
        try:
            res = agent.predict(r["state"], {qid: request(q) for qid, q in r["questions"].items()})
            answers, usage = res["answers"], [res["usage"]]
        except ValueError:
            for qid, q in r["questions"].items():   # one question does not fit: score the others one at a time
                try:
                    res = agent.predict(r["state"], {qid: request(q)})
                    answers[qid] = res["answers"][qid]; usage.append(res["usage"])
                except ValueError:
                    refused[q["src"]] = refused.get(q["src"], 0) + 1
        for u in usage:
            for qid in (u.get("options") or {}):
                task = r["questions"][qid]["src"]
                collapsed[task] = collapsed.get(task, 0) + 1
        for qid, q in r["questions"].items():
            if qid not in answers:
                continue
            keys = keys_of(q)
            raw = answers[qid]["raw_logits"]
            if len(raw) != len(keys):
                raise SystemExit(f"{meta['id']}/{qid}: {len(raw)} logits for {len(keys)} options")
            t = temperature(agent, q["type"], len(keys))
            z = [x / t for x in raw]
            zmax = max(z); w = [math.exp(x - zmax) for x in z]; p = [x / sum(w) for x in w]
            rows.append({"id": meta["id"], "group": meta["group_id"], "question": qid, "source": meta["source"],
                         "task": q["src"], "type": q["type"], "variant": meta["variant"], "keys": keys,
                         "label": label_index(q, keys),
                         "parent": meta.get("parent_id") or (meta["id"] if meta["variant"] == "clean" else meta["group_id"]),
                         "p": p, "logits": z, "inference_temperature": t, "raw_logits": raw})
    clean = scored_rows(rows)
    report = {"model": a.model, "revision": None if local else a.revision, "laya_version": laya.__version__,
              "suite": str(a.suite), "split": a.partition, "precision": a.precision,
              "records": len(records), "rows": len(rows), "refused": refused, "collapsed": collapsed,
              "clean": metrics(clean) if clean else None, "tasks": grouped_metrics(clean, "task") if clean else {},
              "wall_seconds": round(time.time() - t0, 1)}
    out.mkdir(parents=True)
    (out / "rows.json").write_text(json.dumps(rows), encoding="utf-8")
    (out / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("model", "suite", "rows", "refused", "collapsed", "wall_seconds")}, indent=2))
    print(json.dumps({k: report["clean"][k] for k in ("n", "acc", "nll", "ece", "brier")} if clean else None))


if __name__ == "__main__":
    main()
