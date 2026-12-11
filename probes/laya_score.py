"""Laya (ModernBERT-large encoder, RLCD-trained) on the same probe files, written as kev.benchmark-format rows.

    python probes/laya_score.py --data probes/out/tv4-dev-fr.jsonl --out runs/laya/laya-tv4-dev-fr
    python probes/laya_score.py --data probes/out/tv4-dev-pg.jsonl --out runs/laya/smoke --limit 40   # smoke test
    python probes/laya_score.py --model runs/laya-train/a1-s2 --data ... --out ...   # a fine-tuned checkpoint (E2)

Laya runs in its own environment (scripts/laya_env.sh): `pip install laya==0.6.0`, which needs transformers >= 4.48
and would not share Kev's pinned stack. The checkpoint is the English encoder `convaiinnovations/laya` at a pinned
revision, loaded directly with `laya.load`, not through `laya.Router` (the router may send a request to another
checkpoint or to the vega engine).

Each request is sent as is, minus the gold `label`: the state, the question's `instructions` and `criteria`. Laya renders
the options itself: a choice option as `<name>: <definition>`, a noul question as `false: <false definition>` and
`true: <true definition>` (its own default names; Kev shows `no`/`yes`). Every question is scored under all K cyclic
rotations of its options (Laya's per-question `option_order`), and the raw option logits are averaged per option, so
slot position cannot count as a flip (the same role as `--rotations 2` for Kev and the rotations in qwen_lp.py).
`p` is the softmax of the averaged logits divided by Laya's own shipped temperature for that question type and option
count; argmax and AUROC do not depend on the temperature. The raw logits are read from inside `Agent._decode_answers`,
because the public answer rounds probabilities to 4 decimals, which would create ties in AUROC. For the same reason
the forward pass runs in fp32 (LAYA_CUDA_AMP=fp32) rather than the checkpoint's default bf16.

Writes rows.json (kev.benchmark row format, so analysis/metrics.py reads it; `logits` are the tempered logits, so
softmax(logits) = p as in Kev's rows, and `raw_logits` / `rotation_logits` the untempered ones) and report.json, which
also counts the requests whose state Laya truncated (its context is 512 tokens).
"""
import argparse
import json
import math
import os
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np
import torch

import laya
import laya.agent as laya_agent
from laya.common import QTYPES, unpermute_probs

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import read_jsonl   # noqa: E402

MODEL = "convaiinnovations/laya"
REVISION = "ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5"   # the English checkpoint as of 2026-12-02


def keys_of(q):
    if q["type"] == "noul":
        return ["false", "true"]
    if q["type"] == "choice":
        return list(q["criteria"])
    raise ValueError(f"unsupported question type {q['type']}")


def label_index(q, keys):
    return keys.index(q["label"]) if q["type"] == "choice" else int(bool(q["label"]))


def request(q, order=None):
    """The question as Laya receives it: no gold label, no source tag."""
    r = {"type": q["type"], "instructions": q["instructions"]}
    if q.get("criteria") is not None:
        r["criteria"] = q["criteria"]
    if order is not None:
        r["option_order"] = order
    return r


def capture_raw_logits(agent):
    """Attach each question's raw option logits, in option (not slot) order, to its answer."""
    decode = agent._decode_answers

    def wrapped(logits, act, items, ids, internal, offset, *args, **kwargs):
        answers = decode(logits, act, items, ids, internal, offset, *args, **kwargs)
        for j, (qid, z) in enumerate(zip(ids, laya_agent._option_logits(logits, items, offset))):
            answers[qid]["raw_logits"] = unpermute_probs(np.asarray(z, dtype=np.float64),
                                                         internal[qid].get("option_order")).tolist()
        return answers

    agent._decode_answers = wrapped


def temperature(agent, qtype, k):
    qt = QTYPES[qtype]
    return float(agent.temperature_by_options.get(laya_agent.temp_bucket(qt, k), agent.temperature[qt]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="a probe file from probes/build.py (or any labelled-request JSONL)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--revision", default=REVISION)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--batch-size", type=int, default=32, help="states per forward pass")
    ap.add_argument("--precision", default="fp32", help="LAYA_CUDA_AMP: fp32 (default, no autocast) avoids the ties a "
                    "bf16 forward puts into AUROC; the checkpoint's own default is bf16")
    ap.add_argument("--limit", type=int, help="score only the first N records (smoke test)")
    a = ap.parse_args()
    out = Path(a.out)
    if out.exists():
        raise SystemExit(f"{out} exists; pick a new --out")
    records = read_jsonl(a.data)[: a.limit]
    os.environ["LAYA_CUDA_AMP"] = a.precision
    local = Path(a.model).is_dir()   # a fine-tuned checkpoint from scripts/laya_train.py
    agent = laya.load(a.model, device=a.device, revision=None if local else a.revision)
    capture_raw_logits(agent)

    # Records that ask the same question (same wording, same options) share forward passes through predict_batch.
    groups = defaultdict(list)
    for n, r in enumerate(records):
        if len(r["questions"]) != 1:
            raise SystemExit(f"record {r['_meta']['id']}: expected one question per probe record")
        (qid, q), = r["questions"].items()
        groups[json.dumps(request(q), sort_keys=True)].append(n)

    raw = {}           # record index -> per option, the raw logit under each rotation
    truncated = 0
    t0 = time.time()
    done = 0
    for members in groups.values():
        (qid, q), = records[members[0]]["questions"].items()
        k = len(keys_of(q))
        states = [records[n]["state"] for n in members]
        per_option = {n: [[] for _ in range(k)] for n in members}
        for rot in range(k):
            order = [(i + rot) % k for i in range(k)]   # order[slot] = option shown in that slot
            res = agent.predict_batch(states, {qid: request(q, order)}, batch_size=a.batch_size)
            for n, r in zip(members, res):
                z = r["answers"][qid]["raw_logits"]
                for i in range(k):
                    per_option[n][i].append(z[i])
                if rot == 0 and r["usage"]["truncated"]:
                    truncated += 1
        raw.update(per_option)
        done += len(members)
        if done // 1000 != (done - len(members)) // 1000:
            print(f"{done}/{len(records)}  {(time.time() - t0) / done:.4f} s/record", flush=True)

    rows, hits = [], 0
    for n, r in enumerate(records):
        m = r["_meta"]
        (qid, q), = r["questions"].items()
        keys = keys_of(q)
        k = len(keys)
        mean = [sum(v) / len(v) for v in raw[n]]
        t = temperature(agent, q["type"], k)
        z = [x / t for x in mean]
        zmax = max(z); w = [math.exp(x - zmax) for x in z]; p = [x / sum(w) for x in w]
        y = label_index(q, keys)
        hits += int(max(range(k), key=p.__getitem__) == y)
        rows.append({"id": m["id"], "group": m.get("group_id", m["id"]), "question": qid, "source": m.get("source", q.get("src")),
                     "task": q.get("src"), "type": q["type"], "variant": m.get("variant", "clean"), "keys": keys, "label": y,
                     "parent": m.get("orig_id", m["id"]), "p": p, "logits": z, "inference_temperature": t,
                     "raw_logits": mean, "rotation_logits": raw[n]})
    out.mkdir(parents=True)
    (out / "rows.json").write_text(json.dumps(rows), encoding="utf-8")
    report = {"model": a.model, "revision": None if local else a.revision, "laya_version": laya.__version__, "data": a.data,
              "precision": a.precision, "amp_enabled": bool(agent.amp_enabled),
              "records": len(records), "rows": len(rows), "question_groups": len(groups),
              "readout": "raw option logits averaged over all cyclic option rotations, softmax at Laya's shipped temperature",
              "acc": round(hits / max(len(rows), 1), 4), "state_truncated": truncated,
              "state_truncated_share": round(truncated / max(len(records), 1), 4),
              "wall_seconds": round(time.time() - t0, 1),
              "peak_device_bytes": torch.cuda.max_memory_allocated() if a.device.startswith("cuda") else None}
    (out / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
