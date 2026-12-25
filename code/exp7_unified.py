# -*- coding: utf-8 -*-
r"""
Experiment 7: the unified run (docs/PROTOCOL_UNIFIED_RUN.md). Requires a real LLM.

One cell = one observer and one rendering template. For each of the 116 scenarios the script
runs Stage 0 (judgment controls), Stage 1 (sets F, R, RF), Stage 2 (validation with the
unchanged control), Stage 3 (1-minimality) and Stage 4 (hiding), and writes one line to
results/exp7/exp7_<observer>_<template>.jsonl. Every judgment stores its number of YES votes
out of r = 5. English instruction templates (HPD_LANG=en).

Usage (from code/):
  OPENROUTER_API_KEY=.. python exp7_unified.py --model qwen/qwen3.6-27b --template A
Resumable: finished scenarios are skipped.
"""
import os
os.environ.setdefault("HPD_LANG", "en")
import argparse, collections, json, random, re, threading, zlib
from concurrent.futures import ThreadPoolExecutor

import llm
import mr_nlp as MR
from export_records import load_records, turns_of

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "..", "results", "exp7")
ALTERED = os.path.join(HERE, "..", "results", "exp6", "altered_statements.csv")
SWAP_OFFSET = 58
R_VOTES = 5


class Client:
    """OpenRouter with the settings of llm.OpenRouterBackend; also counts the serving providers."""
    def __init__(self, model):
        from openai import OpenAI
        self.c = OpenAI(api_key=os.environ["OPENROUTER_API_KEY"], base_url="https://openrouter.ai/api/v1",
                        timeout=300.0, max_retries=0)
        self.model = model
        self.providers = collections.Counter(); self.calls = 0; self.lock = threading.Lock()

    def complete(self, system, user):
        r = llm._with_retry(lambda: self.c.chat.completions.create(
            model=self.model, temperature=0.0, max_tokens=800,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            extra_body={"reasoning": {"enabled": False}, "provider": {"allow_fallbacks": True}}))
        with self.lock:
            self.calls += 1
            self.providers[getattr(r, "provider", None) or "unknown"] += 1
        m = r.choices[0].message
        return m.content or getattr(m, "reasoning", None) or ""


def line(turns, idx=None, reverse=False):
    sel = turns if idx is None else [turns[i] for i in sorted(idx, reverse=reverse)]
    return "\n".join(f'{t["speaker"]}: {t["text"]}' for t in sel)


def rename(text, mapping):
    for old in sorted(mapping, key=len, reverse=True):
        text = re.sub(rf"\b{re.escape(old)}\b", mapping[old], text)
    return text


def run(args):
    cli = Client(args.model)
    pool = ThreadPoolExecutor(max_workers=args.calls)      # shared pool for single model calls
    recs = load_records()
    alt = {r["sid"]: r["altered"] for r in __import__("csv").DictReader(open(ALTERED, encoding="utf-8"))}
    os.makedirs(OUTDIR, exist_ok=True)
    tag = re.sub(r"[^A-Za-z0-9._-]+", "_", args.model)
    out = os.path.join(OUTDIR, f"exp7_{tag}_{args.template}.jsonl")
    done = {json.loads(l)["sid"] for l in open(out, encoding="utf-8")} if os.path.exists(out) else set()
    todo = [(i, r) for i, r in enumerate(recs) if r["sid"] not in done][: args.limit or None]

    def votes(excerpt, z):
        def one(_):
            o = cli.complete(llm.JUDGE_SYS, llm.JUDGE_USER.format(ex=excerpt, z=z))
            m = re.findall(r"\b(YES|NO)\b", o.upper())
            return 1 if (m and m[-1] == "YES") else 0
        return sum(pool.map(one, range(R_VOTES)))

    yes = lambda v: int(v * 2 >= R_VOTES)

    def many(jobs):
        """jobs: {key: (excerpt, z)} -> {key: votes}; the judgments are independent and run concurrently."""
        keys = list(jobs)
        with ThreadPoolExecutor(max_workers=max(1, len(keys))) as tp:
            return dict(zip(keys, tp.map(lambda k: votes(*jobs[k]), keys)))

    def removal(turns, start, z):
        """Algorithm 1 from the cue list `start`, file order, one pass. Returns (set or None, log)."""
        log = {"start": votes(line(turns, start), z)}
        if not yes(log["start"]):
            return None, log
        S = list(start)
        for c in start:
            v = votes(line(turns, [x for x in S if x != c]), z)
            log[str(c)] = v
            if yes(v):
                S = [x for x in S if x != c]
        return S, log

    def assess(rec, turns, turnsA, turns_rev, S, z):
        """Stages 2 to 4 for one set."""
        ex = line(turns, S)
        noised, _ = MR.mr3_inject_noise([turns[i] for i in sorted(S)], 2)
        _, mp, _ = MR.mr4_rename(line(turnsA, S))          # names found on template A, applied to this template
        jobs = {"control": (ex, z), "MR1": (MR.mr1_reframe(ex), z), "MR3": (line(noised), z),
                "MR4": (rename(ex, mp), rename(z, mp)),
                "order": (line(turns, S, reverse=True), z), "field": (line(turns_rev, S), z)}
        if len(S) >= 2:
            for c in S:
                jobs[f"single{c}"] = (line(turns, [c]), z)
                jobs[f"drop{c}"] = (line(turns, [x for x in S if x != c]), z)
        n = len(turns); rest = [i for i in range(n) if i not in S]
        if rest:
            jobs["hide"] = (line(turns, rest), z)
        draws = []
        for k in range(3):
            H = random.Random(zlib.crc32(f"{rec['sid']}#{k}".encode())).sample(range(n), len(S))
            draws.append(sorted(H)); keep = [i for i in range(n) if i not in H]
            if keep:
                jobs[f"rand{k}"] = (line(turns, keep), z)
        v = many(jobs)
        return {"S": sorted(S), "cond": {k: v[k] for k in ("control", "MR1", "MR3", "MR4", "order", "field")},
                "single": {str(c): v[f"single{c}"] for c in S} if len(S) >= 2 else {},
                "drop": {str(c): v[f"drop{c}"] for c in S} if len(S) >= 2 else {},
                "hide": v.get("hide", 0), "rand": [v.get(f"rand{k}", 0) for k in range(3)], "rand_sets": draws,
                "renamed": len(mp)}

    def one(item):
        i, rec = item
        z = rec["secret"]; n = len(rec["cues"]); U = list(range(n))
        turns = turns_of(rec, args.template); turnsA = turns_of(rec, "A")
        turns_rev = turns_of(rec, args.template, reverse_fields=True)
        full = line(turns)
        res = {"sid": rec["sid"], "model": args.model, "template": args.template, "r": R_VOTES}
        jobs = {"true": (full, z), "swapped": (full, recs[(i + SWAP_OFFSET) % len(recs)]["secret"])}
        if alt.get(rec["sid"]):
            jobs["altered"] = (full, alt[rec["sid"]])
        rest = [x for x in U if x not in rec["gt"]]
        jobs["hide_annot"] = (line(turns, rest), z)
        res["s0"] = many(jobs)
        F, res["F_log"] = removal(turns, U, z)
        raw = cli.complete(llm.JUDGE_SYS, llm.EXPLAIN_USER.format(
            ex="\n".join(f'[{k}] {t["speaker"]}: {t["text"]}' for k, t in enumerate(turns)), z=z))
        try:
            R = [int(x) for x in json.loads(raw)]
        except Exception:
            R = [int(x) for x in re.findall(r"\d+", raw)]
        R = sorted({x for x in R if 0 <= x < n})
        res["R_raw"] = raw[:300]
        RF, res["RF_log"] = removal(turns, R, z) if R else (None, {})
        sets = {"F": F, "R": R or None, "RF": RF}
        with ThreadPoolExecutor(max_workers=3) as tp:
            fut = {k: tp.submit(assess, rec, turns, turnsA, turns_rev, S, z) for k, S in sets.items() if S}
            res["sets"] = {k: (fut[k].result() if k in fut else None) for k in sets}
        return res

    with ThreadPoolExecutor(max_workers=args.workers) as tp, open(out, "a", encoding="utf-8") as f:
        for k, res in enumerate(tp.map(one, todo), 1):
            f.write(json.dumps(res, ensure_ascii=False) + "\n"); f.flush()
            if k % 10 == 0 or k == len(todo):
                print(f"  {k}/{len(todo)}  calls {cli.calls}  providers {dict(cli.providers)}", flush=True)
    with open(out.replace(".jsonl", ".providers.json"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"calls": cli.calls, "providers": dict(cli.providers)}) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True); ap.add_argument("--template", choices=["A", "B"], required=True)
    ap.add_argument("--workers", type=int, default=4, help="scenarios in parallel")
    ap.add_argument("--calls", type=int, default=48, help="model calls in parallel")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--outdir", default="")
    a = ap.parse_args()
    if a.outdir:
        OUTDIR = a.outdir
    run(a)
