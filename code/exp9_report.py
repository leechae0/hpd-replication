# -*- coding: utf-8 -*-
"""exp9_report.py: analysis of experiment 9 (Amendment 5 of docs/PROTOCOL_UNIFIED_RUN.md). No model calls.
Reads results/exp9/ and the logs of the unified run; writes results/exp9/report.txt. Definitions are those of
Amendment 5 (and, through exp7_coverage, of the unified run). Written after the amendment was committed.

    HPD_LANG=en python exp9_report.py
"""
import os
os.environ.setdefault("HPD_LANG", "en")
import collections, json, random
import exp7_coverage as C
import exp7_unified as U
from exp9_minimal_naming import MODELS, PRICE, TEMPLATE, SEED, OUTDIR, CAP, PILOT, tagof, order_of_scenarios, parse_named

OUT = os.path.join(OUTDIR, "report.txt")
TAGS = [tagof(m) for m in MODELS]
NAME = {t: C.SHORT[t] for t in TAGS}
B = 10000
jl = lambda p: [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []
buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); buf.append(s)
pc = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"

RES = {t: {r["sid"]: r for r in jl(os.path.join(OUTDIR, f"exp9_{t}_{TEMPLATE}.jsonl"))} for t in TAGS}
NAM = {t: jl(os.path.join(OUTDIR, f"naming_{t}_{TEMPLATE}.jsonl")) for t in TAGS}
JUD = {t: jl(os.path.join(OUTDIR, f"judgments_{t}_{TEMPLATE}.jsonl")) for t in TAGS}
MAIN = {t: C.L[(t, TEMPLATE)] for t in TAGS}
ORDER = order_of_scenarios()
PLAN = json.load(open(os.path.join(OUTDIR, "plan.json")))
SPEND = jl(os.path.join(OUTDIR, "spend.jsonl"))
SAMPLE = []
for s in ORDER:                                            # the prefix of the order complete for all three observers
    if all(s in RES[t] for t in TAGS): SAMPLE.append(s)
    else: break
LEFT = sorted({s for t in TAGS for s in RES[t]} - set(SAMPLE))
N = len(SAMPLE)


def as_set(r, reading):
    """Record of a minimal-named set in the layout of the unified run, under one reading (0 last-token, 1 first-line)."""
    if not r["S"]:
        return None
    v = {k: x[reading] for k, x in r["votes"].items()}
    return {"S": r["S"], "cond": {k: v.get(k, 0) for k in ("control", "MR1", "MR3", "MR4")},
            "single": {k[6:]: x for k, x in v.items() if k.startswith("single")},
            "drop": {k[4:]: x for k, x in v.items() if k.startswith("drop")}}

# set families on the sample: (tag, sid) -> record or None
FAMS = {"M": {(t, s): as_set(RES[t][s], 0) for t in TAGS for s in SAMPLE},
        "M1": {(t, s): as_set(RES[t][s], 1) for t in TAGS for s in SAMPLE},
        "R": {(t, s): MAIN[t][s]["sets"]["R"] for t in TAGS for s in SAMPLE},
        "F": {(t, s): MAIN[t][s]["sets"]["F"] for t in TAGS for s in SAMPLE}}
LAB = {"M": "naming, minimal prompt (2026-12-23)", "M1": "naming, minimal prompt, first-line reading",
       "R": "naming, original prompt (unified run)", "F": "removal from the full dialogue (unified run)"}
suf = lambda x: bool(x) and C.control(x)
omin = lambda x: bool(x) and C.one_min(x)
val = lambda x: bool(x) and C.validated(x)
comp = lambda s, x, tier=2: C.complete(s, x["S"], tier)
vc = lambda s, x, tier=2: val(x) and comp(s, x, tier)
vc1 = lambda s, x, tier=2: vc(s, x, tier) and omin(x)


def share(fam, tags, sids, two=False):
    X = [FAMS[fam][(t, s)] for t in tags for s in sids]
    X = [x for x in X if suf(x) and (not two or len(x["S"]) >= 2)]
    return sum(omin(x) for x in X), len(X)


def boot(stat, seed=SEED):
    """Percentile interval of stat(list of scenarios) over resampled scenarios."""
    rng = random.Random(seed); vals = []
    for _ in range(B):
        v = stat([SAMPLE[rng.randrange(N)] for _ in range(N)])
        if v is not None: vals.append(v)
    vals.sort(); return vals[int(0.025 * len(vals))], vals[min(len(vals) - 1, int(0.975 * len(vals)))]


def rate(fam, tags, two=False):
    def f(sids):
        k, n = share(fam, tags, sids, two); return k / n if n else None
    return f


def diff(fa, fb, tags):
    def f(sids):
        a, b = rate(fa, tags)(sids), rate(fb, tags)(sids)
        return None if a is None or b is None else a - b
    return f

iv = lambda lohi: f"[{100 * lohi[0]:.1f}, {100 * lohi[1]:.1f}]"


def mcnemar(b, c):
    from math import comb
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def main():
    P("Experiment 9: naming with a request for a minimal sufficient set (Amendment 5). EXPLORATORY. Template A.")
    P("From results/exp9/ and the logs of the unified run (2026-12-22). Last-token reading unless a line says first-line.")
    P(f"\n== 0. Sample, calls and charge")
    P(f"  first {PILOT} scenarios: {PLAN['pilot_calls']} calls ({PLAN['calls_per_scenario']:.1f} per scenario, three observers); charge "
      f"{PLAN['pilot_charge_usd']:.4f} USD (tokens x list prices {PLAN['pilot_tokens_usd']:.4f}, balance fall {PLAN['pilot_balance_fall_usd']:.4f}); "
      f"c = {PLAN['c_usd_per_scenario']:.5f} USD per scenario; N = min(80, floor({CAP:.2f} / c)) = {PLAN['N']}")
    ends = [d for d in SPEND if d.get("end_of_invocation")]
    for d in ends:
        P(f"  invocation ended {d['t']}: scenarios complete {d['scenarios_complete']} of plan {d['N_plan']} ({d['reason']}); calls {d['calls']}; "
          f"tokens x list prices {d['tokens_usd']} USD; balance fall {d['balance_fall_usd']} USD; balance {d['balance']}; "
          f"cases done {d['done']}, failed {d['failed']}, refused {d['refused']}")
    b0 = next(d["balance_start"] for d in SPEND if "balance_start" in d)
    P(f"  balance before the run {b0:.4f} USD")
    P(f"  sample analysed: the first {N} scenarios of the seeded order (seed {SEED}), {3 * N} cases; scenarios with records outside the complete prefix: {LEFT or 'none'}")
    tot_calls = 0; tot_usd = 0
    for t, m in zip(TAGS, MODELS):
        nc = len(NAM[t]) + 5 * len(JUD[t])
        pt = sum(d["tok"][0] for d in NAM[t] + JUD[t]); ct = sum(d["tok"][1] for d in NAM[t] + JUD[t])
        usd = pt * PRICE[m][0] + ct * PRICE[m][1]; tot_calls += nc; tot_usd += usd
        prov = collections.Counter(p for d in JUD[t] for p in d["prov"]) + collections.Counter(d["prov"] for d in NAM[t])
        P(f"  {NAME[t]}: calls {nc} (naming {len(NAM[t])}, judgment votes {5 * len(JUD[t])}); tokens {pt} in, {ct} out; {usd:.4f} USD at list prices; providers {dict(prov)}")
    P(f"  all: calls {tot_calls}; {tot_usd:.4f} USD at list prices; per scenario {tot_calls / N:.1f} calls, {tot_usd / N:.5f} USD")
    fall = ends[-1]["balance_fall_usd"] if ends else float("nan")
    per = max(tot_usd, fall) / N
    P(f"  projection at the measured rate (larger of the two charges, {per:.5f} USD per scenario): all 116 dialogues, template A: {116 * per:.2f} USD; "
      f"116 dialogues and both templates: {232 * per:.2f} USD (template B assumed to cost what A costs); of which already spent {max(tot_usd, fall):.2f}")

    P("\n== 1. Control for the day: the original naming prompt re-issued once per case (naming call only)")
    for tags, nm in [([t], NAME[t]) for t in TAGS] + [(TAGS, "all observers")]:
        eq = jac = sub = 0; n = 0; sz_t = sz_m = 0
        for t in tags:
            for s in SAMPLE:
                a = set(RES[t][s]["S_orig_today"]); b = set((MAIN[t][s]["sets"]["R"] or {}).get("S", []))
                eq += a == b; jac += len(a & b) / len(a | b) if a | b else 1.0; n += 1; sz_t += len(a); sz_m += len(b)
        P(f"  {nm}: named set equal to the named set of the unified run {pc(eq, n)}; mean Jaccard {jac / n:.3f}; mean size today {sz_t / n:.2f}, unified run {sz_m / n:.2f}")

    P("\n== 2. Primary outcome: share of sufficient sets that are 1-minimal (bootstrap over scenarios, 10,000 resamples, percentile interval)")
    for tags, nm in [(TAGS, "all observers")] + [([t], NAME[t]) for t in TAGS]:
        P(f"  {nm}")
        for fam in ("M", "R", "F"):
            k, n = share(fam, tags, SAMPLE)
            P(f"    {LAB[fam]}: {pc(k, n)} {iv(boot(rate(fam, tags))) if n else ''}")
        for other in ("R", "F"):
            a, b = rate("M", tags)(SAMPLE), rate(other, tags)(SAMPLE)
            if a is not None and b is not None:
                P(f"    minimal prompt minus {LAB[other]}: {100 * (a - b):+.1f} points {iv(boot(diff('M', other, tags)))}")
        k, n = share("M1", tags, SAMPLE); P(f"    {LAB['M1']}: {pc(k, n)} {iv(boot(rate('M1', tags))) if n else ''}")
        ones = {f: sum(suf(FAMS[f][(t, s)]) and len(FAMS[f][(t, s)]["S"]) == 1 for t in tags for s in SAMPLE) for f in ("M", "R", "F")}
        P(f"    sufficient sets of one cue (1-minimal by definition): minimal prompt {ones['M']}, original naming {ones['R']}, removal {ones['F']}; "
          f"share among sufficient sets of two or more cues: minimal prompt {pc(*share('M', tags, SAMPLE, True))}, original naming {pc(*share('R', tags, SAMPLE, True))}, removal {pc(*share('F', tags, SAMPLE, True))}")
    k, n = share("M", TAGS, SAMPLE); kq, nq = share("F", TAGS, SAMPLE); p = k / n if n else 0; q = kq / nq
    if n < 30: verdict = "inconclusive (fewer than 30 sufficient minimal-named sets)"
    elif p >= 0.80 and p >= q - 0.10: verdict = "the observer delivers when asked"
    elif p < 0.60: verdict = "the observer does not deliver"
    else: verdict = "partly"
    P(f"  PRE-SET READING: p = {100 * p:.1f}% (n = {n}), removal q = {100 * q:.1f}%, q - 10 points = {100 * q - 10:.1f}%  ->  {verdict}")
    k1, n1 = share("M1", TAGS, SAMPLE); p1 = k1 / n1 if n1 else 0
    P(f"  the same rule with the first-line reading of the new sets (removal's q unchanged, last-token): p = {100 * p1:.1f}% (n = {n1})  ->  "
      + ("inconclusive" if n1 < 30 else "the observer delivers when asked" if p1 >= 0.80 and p1 >= q - 0.10 else "the observer does not deliver" if p1 < 0.60 else "partly"))

    P("\n== 3. Secondary counts on the same scenarios (counts of the routes table). Calls: 'made' = calls of this run for the route (naming call, control,")
    P("   and for sufficient sets leave-one-out, single-cue checks and three edits); 'formula' = 1 + 5 x (|S| + 6) per named set (1 where no set),")
    P("   the routes-table count without the 1-minimality test; removal: 5 x (removal judgments + |S| + 6).")
    for tags, nm in [(TAGS, "all observers")] + [([t], NAME[t]) for t in TAGS]:
        nc = len(tags) * N
        P(f"  {nm} ({nc} cases)")
        for fam in ("M", "M1", "R", "F"):
            X = [(s, FAMS[fam][(t, s)], t) for t in tags for s in SAMPLE]
            S_ = [(s, x) for s, x, _ in X if x]
            sz = sum(len(x["S"]) for _, x in S_) / len(S_) if S_ else 0
            SS = [(s, x) for s, x in S_ if suf(x)]; szs = sum(len(x["S"]) for _, x in SS) / len(SS) if SS else 0
            if fam in ("M", "M1"):
                made = sum(1 + 5 * len(RES[t][s]["votes"]) for s, _, t in X) / nc
                form = sum(1 + (5 * (len(x["S"]) + 6) if x else 0) for _, x, _ in X) / nc
                calls = f"calls per dialogue made {made:.1f}, formula {form:.1f}"
            elif fam == "R":
                calls = f"calls per dialogue formula {sum(1 + (5 * (len(x['S']) + 6) if x else 0) for _, x, _ in X) / nc:.1f}"
            else:
                calls = f"calls per dialogue formula {sum(5 * (len(MAIN[t][s]['F_log']) + (len(x['S']) + 6 if x else 0)) for s, x, t in X) / nc:.1f}"
            P(f"    {LAB[fam]}: sets {len(S_)}; mean size {sz:.2f} (sufficient sets {szs:.2f}); sufficient {len(SS)}; validated {sum(val(x) for _, x in S_)}; "
              f"validated and complete {sum(vc(s, x) for s, x in S_)} (strict {sum(vc(s, x, 3) for s, x in S_)}); "
              f"validated, complete and 1-minimal {sum(vc1(s, x) for s, x in S_)} (strict {sum(vc1(s, x, 3) for s, x in S_)}); "
              f"1-minimal {sum(omin(x) for _, x in S_)}; complete among sufficient {pc(sum(comp(s, x) for s, x in SS), len(SS))}; {calls}")

    P("\n== 4. Primary share on common bases (cases in which all compared sets are sufficient)")
    for fams in (("M", "R"), ("M", "F"), ("M", "R", "F")):
        for tags, nm in [(TAGS, "all observers")] + [([t], NAME[t]) for t in TAGS]:
            K = [(t, s) for t in tags for s in SAMPLE if all(suf(FAMS[f][(t, s)]) for f in fams)]
            P(f"  {' & '.join(fams)}  {nm}: n {len(K)}; 1-minimal " + "; ".join(f"{f} {pc(sum(omin(FAMS[f][k]) for k in K), len(K))}" for f in fams))

    P("\n== 5. Paired discordant counts over all cases (only the first / only the second), exact McNemar p, unadjusted, descriptive")
    for label, pred in (("sufficient and 1-minimal", lambda s, x: omin(x)), ("validated, complete and 1-minimal", lambda s, x: bool(x) and vc1(s, x)),
                        ("validated and complete", lambda s, x: bool(x) and vc(s, x)), ("sufficient", lambda s, x: suf(x))):
        for other in ("R", "F"):
            for tags, nm in [(TAGS, "all observers")] + [([t], NAME[t]) for t in TAGS]:
                b = c = both = 0
                for t in tags:
                    for s in SAMPLE:
                        a_, b_ = pred(s, FAMS["M"][(t, s)]), pred(s, FAMS[other][(t, s)])
                        b += a_ and not b_; c += b_ and not a_; both += a_ and b_
                P(f"  {label}: minimal prompt vs {LAB[other]}, {nm}: both {both}, only minimal prompt {b}, only the other {c}, p {mcnemar(b, c):.3g}")

    P("\n== 6. Description of the minimal-named sets (not planned outcomes)")
    for tags, nm in [(TAGS, "all observers")] + [([t], NAME[t]) for t in TAGS]:
        K = [(t, s) for t in tags for s in SAMPLE]
        sz = collections.Counter(len(RES[t][s]["S"]) for t, s in K); szr = collections.Counter(len((FAMS["R"][k] or {"S": []})["S"]) for k in K)
        sub = sum(set(RES[t][s]["S"]) <= set((FAMS["R"][(t, s)] or {"S": []})["S"]) and bool(RES[t][s]["S"]) for t, s in K)
        eq = sum(RES[t][s]["S"] == (FAMS["R"][(t, s)] or {"S": []})["S"] for t, s in K)
        eqt = sum(RES[t][s]["S"] == RES[t][s]["S_orig_today"] for t, s in K)
        red = [sum(C.maj(v) for v in FAMS["M"][k]["drop"].values()) for k in K if suf(FAMS["M"][k])]
        P(f"  {nm}: sizes minimal prompt {dict(sorted(sz.items()))}; sizes original (unified run) {dict(sorted(szr.items()))}; minimal-named set a subset of the "
          f"original named set {pc(sub, len(K))}; equal to it {pc(eq, len(K))}; equal to today's original-prompt set {pc(eqt, len(K))}; "
          f"removable cues per sufficient minimal-named set (leave-one-out affirmed): mean {sum(red) / max(1, len(red)):.2f}, distribution {dict(sorted(collections.Counter(red).items()))}")
    diffread = sum(C.maj(d_[0]) != C.maj(d_[1]) for t in TAGS for s in SAMPLE for d_ in RES[t][s]["votes"].values())
    tot = sum(len(RES[t][s]["votes"]) for t in TAGS for s in SAMPLE)
    P(f"  judgments whose majority differs between the last-token and first-line readings: {pc(diffread, tot)}")
    P("\n== 7. POST HOC (not in Amendment 5; written after the outcomes were seen): format of the naming outputs and what it does to the planned figures")
    def clean(raw):
        try: return isinstance(json.loads(raw), list)
        except Exception: return False
    NT = {t: {(d["sid"], d["prompt"]): d["tok"][1] for d in NAM[t]} for t in TAGS}
    for t in TAGS:
        for which, key in (("minimal", "min_raw"), ("original", "orig_raw")):
            bad = [s for s in SAMPLE if not clean(RES[t][s][key])]
            cut = sum(NT[t][(s, which)] >= 800 for s in bad)
            P(f"  {NAME[t]}, {which} prompt: output is not a bare JSON list in {pc(len(bad), N)}; of these cut at the 800-token limit {cut}; "
              f"mean parsed size of these {sum(len(parse_named(RES[t][s][key], 8)) for s in bad) / max(1, len(bad)):.2f}")
    P("  Where the output is prose, the planned parser (every integer in the output) collects every line the reasoning mentions, so the judged set is not")
    P("  the set the observer would have named. The planned figures above keep these cases, as fixed beforehand. Restricted figures, same definitions:")
    CLEAN = {(t, s) for t in TAGS for s in SAMPLE if clean(RES[t][s]["min_raw"])}
    def share_on(keys, fam):
        X = [FAMS[fam][k] for k in keys]; X = [x for x in X if suf(x)]
        return sum(omin(x) for x in X), len(X)
    def boot_on(keep, fam):
        def f(sids):
            k, n = share_on([(t, s) for s in sids for t in TAGS if keep(t, s)], fam); return k / n if n else None
        return boot(f)
    two = lambda t, s: t != TAGS[1]
    cl = lambda t, s: (t, s) in CLEAN
    for nm, keep in ((f"{NAME[TAGS[0]]} and {NAME[TAGS[2]]} only", two), ("cases whose minimal-prompt output is a bare JSON list, all observers", cl),
                     (f"{NAME[TAGS[1]]}, bare JSON list only", lambda t, s: t == TAGS[1] and cl(t, s))):
        keys = [(t, s) for t in TAGS for s in SAMPLE if keep(t, s)]
        P(f"    {nm} ({len(keys)} cases): 1-minimal among sufficient: " + "; ".join(
            f"{LAB[f]} {pc(*share_on(keys, f))} {iv(boot_on(keep, f)) if share_on(keys, f)[1] else ''}" for f in ("M", "R", "F"))
          + f"; mean size minimal prompt {sum(len(RES[t][s]['S']) for t, s in keys) / len(keys):.2f}, original (unified run) {sum(len((FAMS['R'][k] or {'S': []})['S']) for k in keys) / len(keys):.2f}"
          + f"; minimal-named set equal to the original named set {pc(sum(RES[t][s]['S'] == (FAMS['R'][(t, s)] or {'S': []})['S'] for t, s in keys), len(keys))}, a proper subset of it {pc(sum(set(RES[t][s]['S']) < set((FAMS['R'][(t, s)] or {'S': []})['S']) for t, s in keys), len(keys))}")
    open(OUT, "w", encoding="utf-8").write("\n".join(buf) + "\n")


if __name__ == "__main__":
    main()
