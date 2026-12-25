# -*- coding: utf-8 -*-
"""Control E of Amendment 6 (docs/PROTOCOL_UNIFIED_RUN.md): three unchanged repetitions of every returned set that passed
both structural checks. Requires real LLMs. One line per judgment in results/exp10/repeat_<observer>_<template>.jsonl:
{sid, rep, outs:[five raw outputs]}. Resumable. Usage (from code/): OPENROUTER_API_KEY=.. python exp10_repeat.py"""
import os
os.environ.setdefault("HPD_LANG", "en")
import json, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import llm
from export_records import load_records, turns_of
from exp7_unified import Client, line, OUTDIR, R_VOTES
from exp7_coverage import L, CELLS, struct_ok
OUT = os.path.join(os.path.dirname(OUTDIR), "exp10"); os.makedirs(OUT, exist_ok=True); CAP = 1.6; REPS = 3

def balance():
    q = urllib.request.Request("https://openrouter.ai/api/v1/credits", headers={"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"]})
    d = json.load(urllib.request.urlopen(q, timeout=30))["data"]; return float(d["total_credits"]) - float(d["total_usage"])

def main():
    recs = {r["sid"]: r for r in load_records()}; sp = os.path.join(OUT, "spend.json")
    b0 = json.load(open(sp))["start"] if os.path.exists(sp) else balance()
    json.dump({"start": b0}, open(sp, "w"))
    for c in CELLS:
        tag = re.sub(r"[^A-Za-z0-9._-]+", "_", c[0]); model = c[0] if "/" in c[0] else next(json.loads(open(os.path.join(OUTDIR, f"exp7_{tag}_{c[1]}.jsonl"), encoding="utf-8").readline())["model"] for _ in (0,))
        out = os.path.join(OUT, f"repeat_{tag}_{c[1]}.jsonl")
        done = {(d["sid"], d["rep"]) for d in map(json.loads, open(out, encoding="utf-8"))} if os.path.exists(out) else set()
        base = sorted(s for s, r in L[c].items() if r["sets"]["F"] and struct_ok(r["sets"]["F"]))
        jobs = [(s, k) for k in range(1, REPS + 1) for s in base if (s, k) not in done]
        if "--dry" in sys.argv: print(model, c[1], len(base), len(jobs)); continue
        cli = Client(model); pool = ThreadPoolExecutor(max_workers=48); print(model, c[1], len(base), "sets", len(jobs), "judgments", flush=True)
        def judge(j):
            s, k = j; ex = line(turns_of(recs[s], c[1]), L[c][s]["sets"]["F"]["S"]); z = recs[s]["secret"]
            return {"sid": s, "rep": k, "outs": list(pool.map(lambda _: cli.complete(llm.JUDGE_SYS, llm.JUDGE_USER.format(ex=ex, z=z)), range(R_VOTES)))}
        with ThreadPoolExecutor(max_workers=10) as tp, open(out, "a", encoding="utf-8") as f:
            for i in range(0, len(jobs), 50):
                for r in tp.map(judge, jobs[i:i + 50]): f.write(json.dumps(r, ensure_ascii=False) + "\n")
                f.flush(); used = b0 - balance()
                if used > CAP: print("STOP at cap", used); return
        print("  calls", cli.calls, "charge", round(b0 - balance(), 3), dict(cli.providers), flush=True)
        open(out.replace(".jsonl", ".providers.json"), "a").write(json.dumps({"calls": cli.calls, "providers": dict(cli.providers)}) + "\n")
    if "--dry" not in sys.argv: time.sleep(60); json.dump({"start": b0, "end": balance()}, open(sp, "w")); print("done", b0 - balance())

if __name__ == "__main__": main()
