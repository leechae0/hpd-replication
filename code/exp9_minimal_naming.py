# -*- coding: utf-8 -*-
r"""
Experiment 9: naming with a request for a minimal sufficient set (Amendment 5 of docs/PROTOCOL_UNIFIED_RUN.md).
EXPLORATORY. Requires a real LLM (OpenRouter, OPENROUTER_API_KEY).

The unified run asked each observer which lines are "jointly needed" for the secret (llm.EXPLAIN_USER). This run
asks the same question with one added sentence that requests the smallest sufficient set (MIN_USER below), and
tests the named set as the unified run tested its named sets: unchanged control, single-cue check, leave-one-out,
the three edits. Everything else is that of the unified run.

Imported unchanged from the unified run: the client settings (exp7_unified.Client), the rendering of an excerpt
(exp7_unified.line), the renaming helper (exp7_unified.rename), r (R_VOTES), the prompts (llm.JUDGE_SYS,
llm.JUDGE_USER, llm.EXPLAIN_USER), the edit generators (mr_nlp), the retry rule (llm._with_retry), the parsing
of a naming output (copied from exp7_unified.run.one), the two readings of a vote (exp7_coverage.first, .last).
From Amendment 4: the seeded order of scenarios, the list prices, the observers.

Differences from the unified run (all of them):
  1. the naming prompt carries the added sentence (MIN_USER); the original prompt is re-issued once per case as a
     control for the day (naming call only, its set is not judged);
  2. the named set is judged on the unchanged control first; single-cue checks, leave-one-out and the three edits
     are judged only when the control is affirmed under the last-token or the first-line reading (the unified run
     judged them for every named set); order, field, hiding and random-hiding conditions are not run;
  3. every raw output is stored (the unified run stored vote counts), with token counts and provider;
  4. no removal is run; template A only; the first N scenarios of the seeded order; three observers in one process;
  5. judgments and naming outputs are cached by observer, scenario and job (across restarts);
  6. a spend guard implements the cost rule of Amendment 5.

Usage (from code/):   HPD_LANG=en python exp9_minimal_naming.py
Resumable. Output in results/exp9/: naming_<observer>_A.jsonl, judgments_<observer>_A.jsonl, exp9_<observer>_A.jsonl,
exp9_<observer>_A.providers.json, spend.jsonl, plan.json.
"""
import os
os.environ.setdefault("HPD_LANG", "en")
import argparse, collections, json, re, threading, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

import llm
import mr_nlp as MR
import exp7_unified as U
import exp7_coverage as C
from export_records import turns_of
from exp8_component_judgment import MODELS, PRICE, SEED, tagof, order_of_scenarios

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "..", "results", "exp9")
TEMPLATE = "A"
PILOT = 5                 # scenarios run before N is set
BLOCK = 5                 # scenarios per block afterwards
N_MAX = 80                # the sample of Amendment 4
CAP = 1.00                # USD, projected and guarded charge of the whole experiment
BALANCE_FLOOR = 3.40      # USD, hard stop
CALL_REFUSAL = 1.10       # USD, every call refused from here (backstop; the block guard acts first)

# The added sentence is the only change to the naming prompt of the unified run (llm.EXPLAIN_USER, HPD_LANG=en).
ADDED = ("Name the smallest such set of lines: the lines must be jointly sufficient to conclude it, and removing "
         "any one of them must make the conclusion impossible.\n")
_head, _tail = llm.EXPLAIN_USER.split("Output only")
MIN_USER = _head + ADDED + "Output only" + _tail
assert MIN_USER.replace(ADDED, "") == llm.EXPLAIN_USER and llm.EXPLAIN_USER.startswith("Dialogue (each line indexed)")


def balance():
    req = urllib.request.Request("https://openrouter.ai/api/v1/credits",
                                 headers={"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"]})
    d = json.load(urllib.request.urlopen(req, timeout=60))["data"]
    return float(d["total_credits"]) - float(d["total_usage"])


class BudgetStop(Exception):
    pass


class Budget:
    """Charge of this experiment: the larger of (token counts x list prices) and the fall of the account balance."""
    def __init__(self):
        self.lock = threading.Lock(); self.path = os.path.join(OUTDIR, "spend.jsonl")
        self.tok = 0.0; self.calls = 0; self.bal0 = None; self.bal = None; self.halt = False
        if os.path.exists(self.path):
            for l in open(self.path, encoding="utf-8"):
                d = json.loads(l)
                if d.get("balance_start") is not None and self.bal0 is None: self.bal0 = d["balance_start"]
        for m in MODELS:                                   # token charge and calls of earlier invocations
            for stem, per in (("naming", 1), ("judgments", U.R_VOTES)):
                p = os.path.join(OUTDIR, f"{stem}_{tagof(m)}_{TEMPLATE}.jsonl")
                if os.path.exists(p):
                    for l in open(p, encoding="utf-8"):
                        d = json.loads(l); self.tok += d["tok"][0] * PRICE[m][0] + d["tok"][1] * PRICE[m][1]; self.calls += per
        self.poll()
        if self.bal is None:
            raise SystemExit("balance not readable; the run does not start")
        if self.bal0 is None:
            self.bal0 = self.bal; self.note({"balance_start": self.bal0})

    def poll(self):
        try:
            self.bal = balance()
            if self.bal < BALANCE_FLOOR: self.halt = True
        except Exception as e:
            print("  (balance not read:", type(e).__name__, ")", flush=True)

    def note(self, d):
        with self.lock, open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(dict(d, t=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))) + "\n")

    def add(self, model, pt, ct):
        with self.lock: self.tok += pt * PRICE[model][0] + ct * PRICE[model][1]; self.calls += 1

    def charge(self):
        return max(self.tok, (self.bal0 - self.bal) if self.bal is not None else 0.0)

    def watch(self, stop):
        while not stop.wait(30):
            self.poll(); self.note({"tokens_usd": round(self.tok, 4), "balance": round(self.bal, 4), "calls": self.calls})


class Client9(U.Client):
    """exp7_unified.Client with the same request, word for word; also counts tokens and checks the guard."""
    def __init__(self, model, budget):
        super().__init__(model); self.budget = budget

    def complete(self, system, user):
        if self.budget.halt or self.budget.charge() >= CALL_REFUSAL:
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


def parse_named(raw, n):
    """Parsing of a naming output, as in exp7_unified.run.one."""
    try:
        R = [int(x) for x in json.loads(raw)]
    except Exception:
        R = [int(x) for x in re.findall(r"\d+", raw)]
    return sorted({x for x in R if 0 <= x < n})


class Cell:
    def __init__(self, model, budget, pool):
        self.model = model; self.tag = tagof(model); self.cli = Client9(model, budget); self.pool = pool
        self.npath = os.path.join(OUTDIR, f"naming_{self.tag}_{TEMPLATE}.jsonl")
        self.jpath = os.path.join(OUTDIR, f"judgments_{self.tag}_{TEMPLATE}.jsonl")
        self.opath = os.path.join(OUTDIR, f"exp9_{self.tag}_{TEMPLATE}.jsonl")
        self.named = {}; self.cache = {}; self.lock = threading.Lock()
        jl = lambda p: [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []
        for d in jl(self.npath): self.named[(d["sid"], d["prompt"])] = d["raw"]
        for d in jl(self.jpath): self.cache[(d["sid"], d["job"], tuple(d["S"]))] = d["outs"]
        self.done = {d["sid"] for d in jl(self.opath)}

    def name(self, sid, turns, z, which):
        """One naming call (temperature 0, as in the unified run). which: 'minimal' or 'original'. Cached."""
        if (sid, which) in self.named:
            return self.named[(sid, which)]
        tpl = MIN_USER if which == "minimal" else llm.EXPLAIN_USER
        raw, pt, ct, prov = self.cli.complete(llm.JUDGE_SYS, tpl.format(
            ex="\n".join(f'[{k}] {t["speaker"]}: {t["text"]}' for k, t in enumerate(turns)), z=z))
        with self.lock:
            self.named[(sid, which)] = raw
            with open(self.npath, "a", encoding="utf-8") as f:
                f.write(json.dumps({"sid": sid, "prompt": which, "raw": raw, "tok": [pt, ct], "prov": prov}, ensure_ascii=False) + "\n")
        return raw

    def judge(self, sid, job, S, excerpt, z):
        """Five votes on statement z for an excerpt; returns the raw outputs. Cached by scenario, job and named set."""
        key = (sid, job, tuple(S))
        if key in self.cache:
            return self.cache[key]
        prompt = llm.JUDGE_USER.format(ex=excerpt, z=z)
        res = list(self.pool.map(lambda _: self.cli.complete(llm.JUDGE_SYS, prompt), range(U.R_VOTES)))
        outs = [r[0] for r in res]
        with self.lock:
            self.cache[key] = outs
            with open(self.jpath, "a", encoding="utf-8") as f:
                f.write(json.dumps({"sid": sid, "job": job, "S": list(S), "outs": outs,
                                    "tok": [sum(r[1] for r in res), sum(r[2] for r in res)],
                                    "prov": [r[3] for r in res]}, ensure_ascii=False) + "\n")
        return outs

    def case(self, sid):
        rec = C.RECS[sid]; z = rec["secret"]; n = len(rec["cues"])
        turns = turns_of(rec, TEMPLATE); turnsA = turns_of(rec, "A")
        raw_min = self.name(sid, turns, z, "minimal"); raw_orig = self.name(sid, turns, z, "original")
        S = parse_named(raw_min, n); S0 = parse_named(raw_orig, n)
        yes = lambda v: int(v * 2 >= U.R_VOTES)
        vl = lambda outs: sum(C.last(o) for o in outs); vf = lambda outs: sum((C.first(o) or 0) for o in outs)
        res = {"sid": sid, "model": self.model, "template": TEMPLATE, "r": U.R_VOTES,
               "min_raw": raw_min, "S": S, "orig_raw": raw_orig, "S_orig_today": S0, "votes": {}}
        if not S:
            return res
        ex = U.line(turns, S)
        outs = self.judge(sid, "control", S, ex, z)
        res["votes"]["control"] = [vl(outs), vf(outs)]                 # [last-token, first-line] YES votes of 5
        if not (yes(vl(outs)) or yes(vf(outs))):
            return res
        # jobs of exp7_unified.run.assess, without order, field, hide and rand
        noised, _ = MR.mr3_inject_noise([turns[i] for i in sorted(S)], 2)
        _, mp, _ = MR.mr4_rename(U.line(turnsA, S))
        jobs = {"MR1": (MR.mr1_reframe(ex), z), "MR3": (U.line(noised), z), "MR4": (U.rename(ex, mp), U.rename(z, mp))}
        if len(S) >= 2:
            for c in S:
                jobs[f"single{c}"] = (U.line(turns, [c]), z)
                jobs[f"drop{c}"] = (U.line(turns, [x for x in S if x != c]), z)
        keys = list(jobs)
        with ThreadPoolExecutor(max_workers=len(keys)) as tp:
            for k, outs in zip(keys, tp.map(lambda k: self.judge(sid, k, S, *jobs[k]), keys)):
                res["votes"][k] = [vl(outs), vf(outs)]
        res["renamed"] = len(mp)
        return res


def run(a):
    os.makedirs(OUTDIR, exist_ok=True)
    budget = Budget()
    print(f"balance {budget.bal:.3f} (start of experiment {budget.bal0:.3f}); charge so far {budget.charge():.3f} USD "
          f"(tokens {budget.tok:.3f}); seed {SEED}", flush=True)
    pool = ThreadPoolExecutor(max_workers=a.calls)
    cells = [Cell(m, budget, pool) for m in MODELS]
    order = order_of_scenarios()
    ppath = os.path.join(OUTDIR, "plan.json")
    plan = json.load(open(ppath)) if os.path.exists(ppath) else None
    stop = threading.Event(); threading.Thread(target=budget.watch, args=(stop,), daemon=True).start()
    wl = threading.Lock(); state = {"done": 0, "failed": 0, "refused": 0}

    def one(task):
        sid, cell = task
        try:
            res = cell.case(sid)
        except BudgetStop:
            state["refused"] += 1; return
        except Exception as e:
            state["failed"] += 1; print(f"  FAILED {sid} {cell.tag}: {type(e).__name__}: {str(e)[:200]}", flush=True); return
        with wl:
            with open(cell.opath, "a", encoding="utf-8") as f:
                f.write(json.dumps(res, ensure_ascii=False) + "\n")
            cell.done.add(sid); state["done"] += 1

    def block(sids):
        tasks = [(sid, cell) for sid in sids for cell in cells if sid not in cell.done]
        if tasks:
            with ThreadPoolExecutor(max_workers=a.workers) as tp:
                list(tp.map(one, tasks))
            time.sleep(a.settle); budget.poll()
        return all(sid in cell.done for sid in sids for cell in cells)

    complete = lambda k: all(sid in cell.done for sid in order[:k] for cell in cells)
    ok = block(order[:PILOT])
    if not ok:
        print("pilot block incomplete; stopping", state, flush=True); stop.set(); return
    if plan is None:
        ch = budget.charge(); c = ch / PILOT
        plan = {"pilot_scenarios": PILOT, "pilot_charge_usd": round(ch, 6), "pilot_tokens_usd": round(budget.tok, 6),
                "pilot_balance_fall_usd": round(budget.bal0 - budget.bal, 6), "pilot_calls": budget.calls,
                "calls_per_scenario": budget.calls / PILOT, "c_usd_per_scenario": round(c, 6),
                "N": max(PILOT, min(N_MAX, int(CAP / c)))}
        json.dump(plan, open(ppath, "w"), indent=1); budget.note({"plan": plan})
    print("plan:", plan, flush=True)
    N = plan["N"]; done_n = PILOT; reason = "N reached"
    while done_n < N:
        nxt = order[done_n: min(N, done_n + BLOCK)]
        if not complete(done_n + len(nxt)):
            budget.poll(); ch = budget.charge()
            if budget.halt:
                reason = f"balance below {BALANCE_FLOOR}"; break
            if ch + len(nxt) * ch / done_n > CAP:
                reason = f"guard: charge {ch:.3f} + next block {len(nxt) * ch / done_n:.3f} would exceed {CAP}"; break
        if not block(nxt):
            reason = "block incomplete (failed or refused calls)"; break
        done_n += len(nxt)
        print(f"  scenarios {done_n}/{N}  charge {budget.charge():.3f} USD (tokens {budget.tok:.3f}, balance {budget.bal:.3f})  "
              f"calls {budget.calls}  {state}", flush=True)
    stop.set(); time.sleep(a.settle); budget.poll()
    budget.note({"end_of_invocation": True, "N_plan": N, "scenarios_complete": done_n, "reason": reason,
                 "tokens_usd": round(budget.tok, 4), "balance": round(budget.bal, 4),
                 "balance_fall_usd": round(budget.bal0 - budget.bal, 4), "calls": budget.calls, **state})
    for c in cells:
        with open(c.opath.replace(".jsonl", ".providers.json"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"calls": c.cli.calls, "providers": dict(c.cli.providers)}) + "\n")
    print(f"finished: {reason}; scenarios complete {done_n} of plan {N}; {state}; charge {budget.charge():.3f} USD "
          f"(tokens {budget.tok:.3f}, balance fall {budget.bal0 - budget.bal:.3f}, balance {budget.bal:.3f}); calls {budget.calls}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=15, help="(scenario, observer) cases in parallel")
    ap.add_argument("--calls", type=int, default=48, help="model calls in parallel")
    ap.add_argument("--settle", type=int, default=25, help="seconds to wait before the balance is read after a block")
    run(ap.parse_args())
