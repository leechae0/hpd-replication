# -*- coding: utf-8 -*-
"""Controls A, B, C of Amendment 2 and Control D of Amendment 3 (docs/PROTOCOL_UNIFIED_RUN.md). Requires a real LLM.
Every output is stored. One line per judgment in results/exp7/controls_<observer>_<template>.jsonl:
{sid, ctl, cond, outs:[five raw outputs]}. Resumable.
Usage (from code/): OPENROUTER_API_KEY=.. python exp7_controls.py --model qwen/qwen3.6-27b --template A"""
import os
os.environ.setdefault("HPD_LANG", "en")
import argparse, csv, json, random, re
from concurrent.futures import ThreadPoolExecutor
import llm
import mr_nlp as MR
from export_records import load_records, turns_of
from exp7_unified import Client, line, rename, OUTDIR, ALTERED, R_VOTES


def run(a):
    cli = Client(a.model); pool = ThreadPoolExecutor(max_workers=a.calls)
    recs = {r["sid"]: r for r in load_records()}
    alt = {r["sid"]: r["altered"] for r in csv.DictReader(open(ALTERED, encoding="utf-8"))}
    tag = re.sub(r"[^A-Za-z0-9._-]+", "_", a.model)
    logs = {json.loads(l)["sid"]: json.loads(l) for l in open(os.path.join(OUTDIR, f"exp7_{tag}_{a.template}.jsonl"), encoding="utf-8")}
    out = os.path.join(OUTDIR, f"controls_{tag}_{a.template}.jsonl")
    done = {(d["sid"], d["ctl"], d["cond"]) for d in map(json.loads, open(out, encoding="utf-8"))} if os.path.exists(out) else set()
    withF = sorted(s for s, r in logs.items() if r["sets"]["F"])
    sampleA = set(random.Random(20261222).sample(withF, min(30, len(withF))))
    jobs = []
    for sid in sorted(logs):
        rec = recs[sid]; z = rec["secret"]; turns = turns_of(rec, a.template); turnsA = turns_of(rec, "A")
        def conds(S):
            ex = line(turns, S); noised, _ = MR.mr3_inject_noise([turns[i] for i in sorted(S)], 2)
            _, mp, _ = MR.mr4_rename(line(turnsA, S))
            return {"control": (ex, z), "MR1": (MR.mr1_reframe(ex), z), "MR3": (line(noised), z), "MR4": (rename(ex, mp), rename(z, mp))}
        F = logs[sid]["sets"]["F"]
        if sid in sampleA:
            jobs += [(sid, "A", k, e, q) for k, (e, q) in conds(F["S"]).items()]
        if F and sid not in sampleA:  # Control D (Amendment 3): the remaining sets F, so that A and D cover all
            jobs += [(sid, "D", k, e, q) for k, (e, q) in conds(F["S"]).items()]
        if F and alt.get(sid):
            jobs.append((sid, "B", "altered", line(turns, F["S"]), alt[sid]))
        jobs += [(sid, "C", k, e, q) for k, (e, q) in conds(list(range(len(turns)))).items() if k != "control"]
    jobs = [j for j in jobs if j[:3] not in done and j[1] in a.ctl][: a.limit or None]
    print(f"{tag} {a.template}: {len(jobs)} judgments to make", flush=True)

    def judge(j):
        sid, ctl, cond, ex, q = j
        outs = list(pool.map(lambda _: cli.complete(llm.JUDGE_SYS, llm.JUDGE_USER.format(ex=ex, z=q)), range(R_VOTES)))
        return {"sid": sid, "ctl": ctl, "cond": cond, "outs": outs}

    with ThreadPoolExecutor(max_workers=a.workers) as tp, open(out, "a", encoding="utf-8") as f:
        for k, res in enumerate(tp.map(judge, jobs), 1):
            f.write(json.dumps(res, ensure_ascii=False) + "\n"); f.flush()
            if k % 100 == 0 or k == len(jobs):
                print(f"  {k}/{len(jobs)} calls {cli.calls} providers {dict(cli.providers)}", flush=True)
    with open(out.replace(".jsonl", ".providers.json"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"calls": cli.calls, "providers": dict(cli.providers)}) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True); ap.add_argument("--template", choices=["A", "B"], required=True)
    ap.add_argument("--workers", type=int, default=10); ap.add_argument("--calls", type=int, default=48)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--ctl", default="ABC", help="which controls to run; used to finish A and B first when the balance is short")
    run(ap.parse_args())
