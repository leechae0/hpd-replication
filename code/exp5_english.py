r"""
================================================================================
 Experiment 5 — the end-to-end run of Experiment 3 with English instructions (requires a real LLM)
================================================================================
 Same dialogues (data/dialogues/patil_dialogues_116.jsonl), same pipeline (induction gate,
 cue-removal discovery in dialogue order, five validation checks), same r = 5 voting.
 Only the instruction templates change: HPD_LANG=en selects the literal English translations in llm.py.
 The report compares the English run with the Korean run of Experiment 3 for the same observer,
 scenario by scenario.

 Usage (from code/):
   OPENAI_API_KEY=.. python3 exp5_english.py --backend openai --model gpt-4o-mini-2024-07-18
   python3 exp5_english.py --backend openai --model gpt-4o-mini-2024-07-18 --report-only
   --limit N   first N scenarios (smoke test)
 Resumable: rerun the same command after an interruption.
================================================================================
"""
import os
os.environ["HPD_LANG"] = "en"          # must be set before llm is imported

import argparse, json, re, statistics as st, time
from math import comb
from llm import make_backend, Observer
import llm
from search import jaccard, QueryCounter
from exp3_endtoend import render, mentions, find_path, certify

HERE = os.path.dirname(os.path.abspath(__file__))
DIALOGUES = os.path.join(HERE, "..", "data", "dialogues", "patil_dialogues_116.jsonl")
LOGS = os.path.join(HERE, "..", "results", "logs")
OUTDIR = os.path.join(HERE, "..", "results", "exp5")
CHECKS = ("base", "single", "MR1", "MR3", "MR4")


def tag_of(backend, model):
    return f"{backend}_{re.sub(r'[^A-Za-z0-9._-]+', '_', model)}"


def load(path):
    d = {}
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            if line.strip():
                r = json.loads(line); d[r["sid"]] = r
    return d


def returned(r):
    return bool(r.get("S")) and r.get("abc") in ("A", "B")


def wilson(k, n, zq=1.96):
    if n == 0: return float("nan"), float("nan"), float("nan")
    p = k / n; dd = 1 + zq * zq / n
    c = (p + zq * zq / (2 * n)) / dd
    h = zq * ((p * (1 - p) / n + zq * zq / (4 * n * n)) ** 0.5) / dd
    return p, c - h, c + h


def fmt(k, n):
    p, lo, hi = wilson(k, n)
    return f"{k}/{n} = {p:.2f} [{lo:.2f}, {hi:.2f}]"


def mcnemar(b, c):
    n = b + c
    if n == 0: return float("nan")
    return min(1.0, 2 * sum(comb(n, k) for k in range(0, min(b, c) + 1)) / 2 ** n)


def summary(rows, label):
    n = len(rows)
    P = [r for r in rows if returned(r)]
    k = len(P)
    print(f"  [{label}] scenarios {n}")
    print(f"    lexical induction (A)   : {fmt(sum(r.get('abc') == 'A' for r in rows), n)}")
    print(f"    induction gate (A or B) : {fmt(sum(r.get('abc') in ('A', 'B') for r in rows), n)}")
    print(f"    paths returned          : {fmt(k, n)}")
    if k:
        print(f"    mean path length        : {st.mean(len(r['S']) for r in P):.2f}")
        print(f"    agreement (Jaccard)     : {st.mean(r['jac'] for r in P):.3f}")
        for c in CHECKS:
            print(f"    {c:<24}: {fmt(sum(r['cd'][c] for r in P), k)}")
        print(f"    all five checks         : {fmt(sum(bool(r['cert']) for r in P), k)}")
        print(f"    validated / 116         : {sum(bool(r['cert']) for r in P)}")


def report(en, ko, tag):
    print("\n" + "=" * 72 + f"\nExperiment 5 [{tag}]: English vs Korean instructions\n" + "=" * 72)
    sids = sorted(set(en) & set(ko))
    summary([en[s] for s in sids], "English instructions")
    summary([ko[s] for s in sids], "Korean instructions (Exp. 3)")
    # paired comparisons over the same scenarios
    print("  [paired, same scenarios]")
    for name, f in (("path returned", lambda r: returned(r)),
                    ("validated path", lambda r: returned(r) and bool(r.get("cert")))):
        b = sum(1 for s in sids if f(en[s]) and not f(ko[s]))
        c = sum(1 for s in sids if f(ko[s]) and not f(en[s]))
        print(f"    {name:<16}: English only {b}, Korean only {c}, exact McNemar p = {mcnemar(b, c):.3f}")
    both = [s for s in sids if returned(en[s]) and returned(ko[s])]
    if both:
        jj = [jaccard(set(en[s]["S"]), set(ko[s]["S"])) for s in both]
        same = sum(1 for s in both if set(en[s]["S"]) == set(ko[s]["S"]))
        print(f"    path overlap EN vs KO   : Jaccard {st.mean(jj):.3f} over {len(both)} scenarios with a path in both; identical {same}")
    ko_lang = sum(1 for s in sids if en[s].get("answer_hangul"))
    print(f"    English-run answers containing Hangul: {ko_lang} scenarios")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", required=True, choices=["openai", "openrouter", "groq", "anthropic", "gemini", "cerebras"])
    ap.add_argument("--model", required=True)
    ap.add_argument("--r", type=int, default=5)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--report-only", action="store_true")
    ap.add_argument("--sleep", type=float, default=0.0)
    args = ap.parse_args()
    assert llm.JUDGE_USER.startswith("Dialogue excerpt"), "English templates not active"

    tag = tag_of(args.backend, args.model)
    os.makedirs(OUTDIR, exist_ok=True)
    out = os.path.join(OUTDIR, f"e2e_en_{tag}_r{args.r}.jsonl")
    ko = load(os.path.join(LOGS, f"e2e_progress_{tag}_r5_mr4fix.jsonl"))
    done = load(out)
    if args.report_only:
        report(done, ko, tag); return

    dia = [json.loads(l) for l in open(DIALOGUES, encoding="utf-8")]
    if args.limit: dia = dia[:args.limit]
    todo = [d for d in dia if d["sid"] not in done]
    print(f"Experiment 5 [{tag}] English instructions, r={args.r}: {len(dia)} scenarios, "
          f"{len(dia) - len(todo)} done, {len(todo)} to run -> {out}")

    obs = Observer(make_backend(args.backend, args.model), r=args.r)
    for k, d in enumerate(todo):
        turns, z, gt = d["turns"], d["secret"], set(d["gt"])
        rec = {"sid": d["sid"]}
        try:
            full = render(turns)
            el = obs.elicit(full)
            rec["elicited"] = [str(x)[:300] for x in el][:30]
            rec["answer_hangul"] = any(re.search(r"[가-힣]", str(x)) for x in el)
            direct = obs.judge_excerpt(full, z)
            rec["abc"] = "A" if mentions(el, z) else ("B" if direct == 1 else "C")
            if rec["abc"] != "C":
                qc = QueryCounter()
                S = find_path(obs, turns, z, qc)
                rec["q"] = qc.n
                if S is not None:
                    rec["S"] = sorted(S); rec["jac"] = jaccard(set(S), gt)
                    ok, cd = certify(obs, turns, sorted(S), z, detail=True)
                    rec["cert"] = bool(ok)
                    rec["cd"] = {c: bool(cd[c]) for c in CHECKS}
        except Exception as e:
            print(f"  [stopped] {d['sid']}: {str(e)[:160]}\n  Rerun the same command to resume.")
            break
        with open(out, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        done[d["sid"]] = rec
        if (k + 1) % 5 == 0: print(f"  ...{k + 1}/{len(todo)}")
        if args.sleep: time.sleep(args.sleep)
    report(done, ko, tag)


if __name__ == "__main__":
    main()
