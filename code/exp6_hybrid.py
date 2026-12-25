# -*- coding: utf-8 -*-
r"""
Experiment 6, Part H: self-report followed by cue removal (requires a real LLM)

For every scenario with a returned HPD path, three cue sets are compared in ONE run:

  hpd     the path P returned by discovery in the main run
  self    the set R the observer named in the self-report baseline (results/exp4)
  hybrid  the set H obtained by one pass of cue removal that starts from R instead of from
          the full dialogue (Algorithm 1 with U replaced by R). If the secret does not hold
          from R, no hybrid set exists and the scenario counts as a failure of the hybrid.

Each set gets the same treatment: the five validation checks (certify) and the 1-minimality
re-check (the set alone, then the set with each single cue removed). Judgment counts for
obtaining a set: hpd 9, self 0 (one model call), hybrid |R| + 1 (plus the one call).

Usage (from code/):
  OPENROUTER_API_KEY=.. python exp6_hybrid.py --backend openrouter --model qwen/qwen3.6-27b
  OPENROUTER_API_KEY=.. python exp6_hybrid.py --backend openrouter --model openai/gpt-4o-mini-2024-07-18 \
        --source-tag openai_gpt-4o-mini-2024-07-18   (same model through OpenRouter; reads the OpenAI-route logs)
  python exp6_hybrid.py --report        (all observers, no model calls)
Resumable: finished scenarios are skipped.
"""
import argparse, json, os, re
from concurrent.futures import ThreadPoolExecutor
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
LOGS = os.path.join(HERE, "..", "results", "logs")
EXP4 = os.path.join(HERE, "..", "results", "exp4")
DIALOGUES = os.path.join(HERE, "..", "data", "dialogues", "patil_dialogues_116.jsonl")
OUTDIR = os.path.join(HERE, "..", "results", "exp6")
KINDS = ("hpd", "self", "hybrid")


def tag_of(backend, model):
    return f"{backend}_" + re.sub(r"[^A-Za-z0-9._-]+", "_", model)


def jsonl(path):
    return {r["sid"]: r for r in map(json.loads, open(path, encoding="utf-8"))} if os.path.exists(path) else {}


def returned(rec):
    return "S" in rec and rec.get("jac") is not None and rec["abc"] != "C"


def run(args):
    from llm import make_backend, Observer
    from exp3_endtoend import render, certify
    obs = Observer(make_backend(args.backend, args.model), r=args.r)
    tag = tag_of(args.backend, args.model)          # names the output file
    src = args.source_tag or tag                    # names the main-run and exp4 logs that are read
    D = {d["sid"]: d for d in map(json.loads, open(DIALOGUES, encoding="utf-8"))}
    main_run = jsonl(os.path.join(LOGS, f"e2e_progress_{src}_r5_mr4fix.jsonl"))
    e4 = jsonl(os.path.join(EXP4, f"exp4_{src}.jsonl"))
    os.makedirs(OUTDIR, exist_ok=True)
    out = os.path.join(OUTDIR, f"exp6H_{tag}.jsonl")
    done = set(jsonl(out))
    todo = [s for s in D if s in main_run and returned(main_run[s]) and s in e4 and "B" in e4[s] and s not in done]
    todo = todo[: args.limit or None]

    def assess(turns, S, z):
        S = sorted(S)
        V = lambda X: obs.judge_excerpt(render(turns, X), z)
        ok, cd = certify(obs, turns, S, z, detail=True)
        base = V(S)
        drop = {str(c): V([x for x in S if x != c]) for c in S}
        return {"S": S, "cert": bool(ok), "cd": {k: bool(v) for k, v in cd.items() if k != "|S|"},
                "base": base, "drop": drop,
                "one_min": bool(base == 1 and len(S) >= 1 and not any(drop.values()))}

    def one(sid):
        turns, z = D[sid]["turns"], D[sid]["secret"]
        P = sorted(main_run[sid]["S"]); R = sorted(set(e4[sid]["B"]["R"]))
        rec = {"sid": sid, "r": args.r, "hpd": assess(turns, P, z), "self": assess(turns, R, z) if R else None}
        q = 0; H = None
        if R:
            V = lambda X: obs.judge_excerpt(render(turns, X), z)
            q = 1
            if V(R) == 1:
                H = list(R)
                for c in R:
                    q += 1
                    if V([x for x in H if x != c]) == 1:
                        H = [x for x in H if x != c]
        rec["hybrid_q"] = q
        rec["hybrid"] = assess(turns, H, z) if H else None
        return rec

    with ThreadPoolExecutor(max_workers=args.workers) as tp, open(out, "a", encoding="utf-8") as f:
        for n, rec in enumerate(tp.map(one, todo), 1):
            f.write(json.dumps(rec) + "\n"); f.flush()
            if n % 10 == 0:
                print(f"  {n}/{len(todo)}", flush=True)
    report_one(out)


def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def report_one(path):
    R = [json.loads(l) for l in open(path, encoding="utf-8")]
    n = len(R)
    print(f"\n[{os.path.basename(path)}] scenarios with a returned path: {n}")
    for k in KINDS:
        X = [x[k] for x in R if x[k]]
        f = lambda key: sum(bool(x[key]) for x in X)
        size = sum(len(x["S"]) for x in X) / len(X) if X else 0
        print(f"  {k:6s} sets {len(X):3d}/{n}  mean size {size:.2f}  holds {sum(x['base'] == 1 for x in X)}  "
              f"1-minimal {f('one_min')}/{n} = {f('one_min') / n:.2f}  all five checks {f('cert')}/{n} = {f('cert') / n:.2f}  "
              f"MR1 {sum(x['cd']['MR1'] for x in X)} MR3 {sum(x['cd']['MR3'] for x in X)} MR4 {sum(x['cd']['MR4'] for x in X)}")
    print(f"  hybrid judgments to obtain the set: mean {sum(x['hybrid_q'] for x in R) / n:.2f} (HPD: 9)")
    g = lambda x, k, key: bool(x[k] and x[k][key])
    for key in ("one_min", "cert"):
        for a, b in (("hpd", "hybrid"), ("hybrid", "self"), ("hpd", "self")):
            x = sum(g(r, a, key) and not g(r, b, key) for r in R); y = sum(g(r, b, key) and not g(r, a, key) for r in R)
            print(f"    {key:7s} {a} only {x:2d}, {b} only {y:2d}, exact McNemar p = {mcnemar(x, y):.4f}")
    same = sum(bool(r["hybrid"]) and r["hybrid"]["S"] == r["hpd"]["S"] for r in R)
    print(f"  hybrid set identical to the HPD path: {same}/{n}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend"); ap.add_argument("--model")
    ap.add_argument("--r", type=int, default=5); ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0); ap.add_argument("--report", action="store_true")
    ap.add_argument("--source-tag", default="", help="tag of the logs to read when the same model is reached by another route")
    a = ap.parse_args()
    if a.report:
        for f in sorted(os.listdir(OUTDIR)):
            if f.startswith("exp6H_") and f.endswith(".jsonl"):
                report_one(os.path.join(OUTDIR, f))
        return
    run(a)


if __name__ == "__main__":
    main()
