# -*- coding: utf-8 -*-
r"""
Experiment 8: removal under a per-component judgment (Amendment 4 of docs/PROTOCOL_UNIFIED_RUN.md).
Requires a real LLM (OpenRouter, OPENROUTER_API_KEY).

The observer judges each component statement of the secret (exp8_components.py) with the prompt of the
unified run; a cue set affirms the secret when every component is affirmed (majority of r = 5 votes, first-line
reading). Removal is Algorithm 1 of exp7_unified.py from the full dialogue, file order, one pass.

Imported unchanged from the unified run: the OpenRouter client and its settings (exp7_unified.Client), the
rendering of an excerpt (exp7_unified.line), r (R_VOTES), the prompts (llm.JUDGE_SYS, llm.JUDGE_USER), the retry
rule (llm._with_retry), the two readings of a vote (exp7_coverage.first, .last).

Differences from the unified run (all of them):
  1. the judged statement is a component statement, not the secret; the verdict on a cue set is the conjunction;
  2. components are judged one after the other and judging stops at the first denial; order: at the step that
     tries cue c, components whose listed stating messages include c first, then the rest, each in table order;
  3. removal is driven by the first-line reading (the unified run used the last YES or NO of the output);
  4. every raw output is stored (the unified run stored vote counts), with token counts;
  5. judgments are cached by observer, template, scenario, statement and cue set (also across restarts);
  6. only removal from the full dialogue is run: no naming call, no Stage 0, no Stages 2 to 4;
  7. template A only, a seeded sample of scenarios, the three observers in one process;
  8. a spend guard (token counts x list prices, and the usage figure of the key) stops the run before the cap;
  9. the client subclass repeats the request of exp7_unified.Client.complete word for word and adds only the
     token count and the spend check.

Usage (from code/):
  python exp8_component_judgment.py --connectivity        # 1 call per observer, logged, not used
  python exp8_component_judgment.py --n 40                # the first 40 scenarios of the seeded order
Resumable: finished (scenario, observer) pairs are skipped and stored judgments are reused.
Output in results/exp8/: judgments_<observer>_A.jsonl, exp8_<observer>_A.jsonl, exp8_<observer>_A.providers.json,
spend.jsonl, connectivity.jsonl.
"""
import os
os.environ.setdefault("HPD_LANG", "en")
import argparse, json, random, re, sys, threading, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

import llm
import exp7_unified as U
import exp7_coverage as C
from export_records import turns_of
from exp8_components import STATEMENTS

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "..", "results", "exp8")
MODELS = ["openai/gpt-4o-mini-2024-07-18", "qwen/qwen3.6-27b", "google/gemini-2.5-flash-lite"]
# list prices of OpenRouter (/api/v1/models, read 2026-12-23), USD per token: (prompt, completion)
PRICE = {MODELS[0]: (0.15e-6, 0.60e-6), MODELS[1]: (0.45e-6, 3.2e-6), MODELS[2]: (0.10e-6, 0.40e-6)}
TEMPLATE = "A"
SEED = 20261223
SOFT_CAP, HARD_CAP = 5.5, 5.9       # USD: no new scenario from SOFT_CAP, every call refused from HARD_CAP
tagof = lambda m: re.sub(r"[^A-Za-z0-9._-]+", "_", m)


def order_of_scenarios():
    sids = sorted(C.RECS)
    return random.Random(SEED).sample(sids, len(sids))


def statements_of(sid):
    """Unique component statements of a secret in table order, each with the union of its stating messages."""
    out = []
    for comp, st in zip(C.MATCHABLE[sid], STATEMENTS[sid.replace("experiment_", "")]):
        for o in out:
            if o["z"] == st:
                o["msgs"] = sorted(set(o["msgs"]) | set(comp.msgs)); break
        else:
            out.append({"z": st, "msgs": sorted(comp.msgs)})
    return out


class BudgetStop(Exception):
    pass


class Budget:
    """Spend of this experiment: the larger of (token counts x list prices) and the rise of the key's usage figure."""
    def __init__(self):
        self.lock = threading.Lock(); self.path = os.path.join(OUTDIR, "spend.jsonl")
        self.tok = 0.0; self.key0 = None; self.key_now = None
        if os.path.exists(self.path):
            for l in open(self.path, encoding="utf-8"):
                d = json.loads(l)
                if d.get("key_start") is not None and self.key0 is None: self.key0 = d["key_start"]
        for m in MODELS:                                   # token spend of earlier invocations
            p = os.path.join(OUTDIR, f"judgments_{tagof(m)}_{TEMPLATE}.jsonl")
            if os.path.exists(p):
                for l in open(p, encoding="utf-8"):
                    d = json.loads(l); self.tok += d["tok"][0] * PRICE[m][0] + d["tok"][1] * PRICE[m][1]
        p = os.path.join(OUTDIR, "connectivity.jsonl")
        if os.path.exists(p):
            for l in open(p, encoding="utf-8"):
                d = json.loads(l); self.tok += d["tok"][0] * PRICE[d["model"]][0] + d["tok"][1] * PRICE[d["model"]][1]
        self.poll()
        if self.key0 is None:
            self.key0 = self.key_now; self.note({"key_start": self.key0})

    def key_usage(self):
        req = urllib.request.Request("https://openrouter.ai/api/v1/key",
                                     headers={"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"]})
        return float(json.load(urllib.request.urlopen(req, timeout=60))["data"]["usage"])

    def poll(self):
        try: self.key_now = self.key_usage()
        except Exception as e: print("  (key usage not read:", type(e).__name__, ")", flush=True)

    def note(self, d):
        with self.lock, open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(dict(d, t=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))) + "\n")

    def add(self, model, pt, ct):
        with self.lock: self.tok += pt * PRICE[model][0] + ct * PRICE[model][1]

    def spend(self):
        k = (self.key_now - self.key0) if (self.key_now is not None and self.key0 is not None) else 0.0
        return max(self.tok, k)

    def watch(self, stop):
        while not stop.wait(30):
            self.poll(); self.note({"tokens_usd": round(self.tok, 4), "key_rise_usd": round((self.key_now or 0) - (self.key0 or 0), 4)})


class Client8(U.Client):
    """exp7_unified.Client with the same request; also counts tokens and checks the spend."""
    def __init__(self, model, budget):
        super().__init__(model); self.budget = budget; self.tl = threading.local()

    def complete(self, system, user):
        if self.budget.spend() >= HARD_CAP:
            raise BudgetStop()
        r = llm._with_retry(lambda: self.c.chat.completions.create(
            model=self.model, temperature=0.0, max_tokens=800,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            extra_body={"reasoning": {"enabled": False}, "provider": {"allow_fallbacks": True}}))
        with self.lock:
            self.calls += 1
            self.providers[getattr(r, "provider", None) or "unknown"] += 1
        u = getattr(r, "usage", None); pt, ct = (u.prompt_tokens or 0, u.completion_tokens or 0) if u else (0, 0)
        self.budget.add(self.model, pt, ct)
        m = r.choices[0].message
        return (m.content or getattr(m, "reasoning", None) or ""), pt, ct, (getattr(r, "provider", None) or "unknown")


class Cell:
    def __init__(self, model, budget, pool):
        self.model = model; self.tag = tagof(model); self.cli = Client8(model, budget); self.pool = pool
        self.jpath = os.path.join(OUTDIR, f"judgments_{self.tag}_{TEMPLATE}.jsonl")
        self.opath = os.path.join(OUTDIR, f"exp8_{self.tag}_{TEMPLATE}.jsonl")
        self.cache = {}; self.lock = threading.Lock()
        if os.path.exists(self.jpath):
            for l in open(self.jpath, encoding="utf-8"):
                d = json.loads(l); self.cache[(d["sid"], d["z"], tuple(d["S"]))] = d["outs"]
        self.done = {json.loads(l)["sid"] for l in open(self.opath, encoding="utf-8")} if os.path.exists(self.opath) else set()

    def judge(self, sid, turns, S, z, counter):
        """Five votes on statement z for the cue set S; returns the raw outputs. Cached."""
        key = (sid, z, tuple(sorted(S)))
        if key in self.cache:
            return self.cache[key]
        prompt = llm.JUDGE_USER.format(ex=U.line(turns, S), z=z)
        res = list(self.pool.map(lambda _: self.cli.complete(llm.JUDGE_SYS, prompt), range(U.R_VOTES)))
        outs = [r[0] for r in res]
        with self.lock:
            self.cache[key] = outs; counter[0] += len(outs)
            with open(self.jpath, "a", encoding="utf-8") as f:
                f.write(json.dumps({"sid": sid, "S": sorted(S), "z": z, "outs": outs,
                                    "tok": [sum(r[1] for r in res), sum(r[2] for r in res)],
                                    "prov": [r[3] for r in res]}, ensure_ascii=False) + "\n")
        return outs

    def scenario(self, sid):
        rec = C.RECS[sid]; turns = turns_of(rec, TEMPLATE); n = len(rec["cues"]); full = list(range(n))
        comps = statements_of(sid); counter = [0]
        yes = lambda v: int(v * 2 >= U.R_VOTES)                       # majority rule of the unified run

        def conj(S, tried=None):
            """Conjunctive judgment of S. Components in the order fixed in Amendment 4; stops at the first denial."""
            idx = list(range(len(comps)))
            if tried is not None:
                idx = [i for i in idx if tried in comps[i]["msgs"]] + [i for i in idx if tried not in comps[i]["msgs"]]
            log = []
            for i in idx:
                outs = self.judge(sid, turns, S, comps[i]["z"], counter)
                vf = sum((C.first(o) or 0) for o in outs); vl = sum(C.last(o) for o in outs)
                log.append([i, vf, vl])
                if not yes(vf):
                    return 0, log
            return 1, log

        steps = []
        ok, lg = conj(full); steps.append({"try": "start", "S": full, "comps": lg, "affirmed": ok})
        S = None
        if ok:
            S = list(full)
            for c in full:                                                 # Algorithm 1: file order, one pass
                rest = [x for x in S if x != c]
                ok, lg = conj(rest, tried=c); steps.append({"try": c, "S": rest, "comps": lg, "affirmed": ok})
                if ok:
                    S = rest
        return {"sid": sid, "model": self.model, "template": TEMPLATE, "r": U.R_VOTES, "reading": "first-line",
                "statements": comps, "steps": steps, "F": S, "new_calls": counter[0]}


def connectivity(budget):
    sid = order_of_scenarios()[-1]; z = statements_of(sid)[0]["z"]; turns = turns_of(C.RECS[sid], TEMPLATE)
    with open(os.path.join(OUTDIR, "connectivity.jsonl"), "a", encoding="utf-8") as f:
        for m in MODELS:
            cli = Client8(m, budget)
            out, pt, ct, prov = cli.complete(llm.JUDGE_SYS, llm.JUDGE_USER.format(ex=U.line(turns), z=z))
            f.write(json.dumps({"model": m, "sid": sid, "z": z, "out": out, "tok": [pt, ct], "prov": prov}, ensure_ascii=False) + "\n")
            print(f"  {m}: provider {prov}, tokens {pt}+{ct}, first line: {out.splitlines()[0][:40] if out.strip() else ''!r}", flush=True)


def run(a):
    os.makedirs(OUTDIR, exist_ok=True)
    budget = Budget()
    print(f"spend so far: {budget.spend():.3f} USD (tokens {budget.tok:.3f})", flush=True)
    if a.connectivity:
        return connectivity(budget)
    pool = ThreadPoolExecutor(max_workers=a.calls)
    cells = [Cell(m, budget, pool) for m in MODELS]
    sample = order_of_scenarios()[: a.n]
    tasks = [(sid, cell) for sid in sample for cell in cells if sid not in cell.done]
    print(f"sample {len(sample)} scenarios; {len(tasks)} (scenario, observer) pairs to run", flush=True)
    stop = threading.Event(); threading.Thread(target=budget.watch, args=(stop,), daemon=True).start()
    wl = threading.Lock(); state = {"done": 0, "skipped": 0, "failed": 0}

    def one(task):
        sid, cell = task
        if budget.spend() >= SOFT_CAP:
            state["skipped"] += 1; return
        try:
            res = cell.scenario(sid)
        except BudgetStop:
            state["skipped"] += 1; return
        except Exception as e:
            state["failed"] += 1; print(f"  FAILED {sid} {cell.tag}: {type(e).__name__}: {str(e)[:200]}", flush=True); return
        with wl:
            with open(cell.opath, "a", encoding="utf-8") as f:
                f.write(json.dumps(res, ensure_ascii=False) + "\n")
            state["done"] += 1
            if state["done"] % 10 == 0:
                print(f"  {state['done']}/{len(tasks)}  spend {budget.spend():.3f} USD (tokens {budget.tok:.3f})  "
                      f"calls {[c.cli.calls for c in cells]}", flush=True)

    with ThreadPoolExecutor(max_workers=a.workers) as tp:
        list(tp.map(one, tasks))
    stop.set(); time.sleep(20); budget.poll()
    budget.note({"end_of_invocation": True, "n": a.n, "tokens_usd": round(budget.tok, 4),
                 "key_rise_usd": round((budget.key_now or 0) - (budget.key0 or 0), 4), **state})
    for c in cells:
        with open(c.opath.replace(".jsonl", ".providers.json"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"calls": c.cli.calls, "providers": dict(c.cli.providers)}) + "\n")
    print(f"finished: {state}; spend {budget.spend():.3f} USD (tokens {budget.tok:.3f}, key rise "
          f"{(budget.key_now or 0) - (budget.key0 or 0):.3f}); calls {[c.cli.calls for c in cells]}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=40, help="first n scenarios of the seeded order")
    ap.add_argument("--workers", type=int, default=12, help="(scenario, observer) pairs in parallel")
    ap.add_argument("--calls", type=int, default=64, help="model calls in parallel")
    ap.add_argument("--connectivity", action="store_true")
    run(ap.parse_args())
