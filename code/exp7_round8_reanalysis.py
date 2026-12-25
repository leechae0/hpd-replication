# -*- coding: utf-8 -*-
"""exp7_round8_reanalysis.py: re-analyses of the stored logs for the fourth rewriting pass (review round 8).
No model calls. Reads results/logs (stage 1), results/exp4 and results/exp5 (stage 2), results/exp6 (stopped
pilot) and results/exp7 (stage 3, the main run). Does not import the other analysis scripts, except
export_records.load_records for the annotated cue sets.

EXPLORATORY unless a line says otherwise. Output: results/exp7/reanalysis_round8.txt

    HPD_LANG=en python exp7_round8_reanalysis.py
"""
import collections, csv, json, math, os, random, re
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
D = os.path.join(RES, "exp7")
OUT = os.path.join(D, "reanalysis_round8.txt")
OBS = ["openai_gpt-4o-mini-2024-07-18", "qwen_qwen3.6-27b", "google_gemini-2.5-flash-lite"]
SHORT = {OBS[0]: "GPT-4o-mini", OBS[1]: "Qwen3.6-27B", OBS[2]: "Gemini 2.5 Flash-Lite"}
# file tags of the earlier results (stage 1 logs, exp4, exp6)
TAG1 = {OBS[0]: "openai_gpt-4o-mini-2024-07-18", OBS[1]: "openrouter_qwen_qwen3.6-27b", OBS[2]: "openrouter_google_gemini-2.5-flash-lite"}
TAG6 = {OBS[0]: "openrouter_openai_gpt-4o-mini-2024-07-18", OBS[1]: "openrouter_qwen_qwen3.6-27b", OBS[2]: "openrouter_google_gemini-2.5-flash-lite"}
CELLS = [(o, t) for o in OBS for t in "AB"]
cn = lambda c: f"{SHORT[c[0]]} {c[1]}"
EDITS = ("MR1", "MR3", "MR4")
NINE = {f"experiment_{i}" for i in (7, 11, 27, 46, 56, 85, 101, 105, 118)}

_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
rng = lambda v: f"{min(v):.1f}% to {max(v):.1f}%"

jl = lambda p: [json.loads(l) for l in open(p, encoding="utf-8")]
last_by_sid = lambda rows: {r["sid"]: r for r in rows}                    # later lines replace earlier ones
L = {c: {r["sid"]: r for r in jl(os.path.join(D, f"exp7_{c[0]}_{c[1]}.jsonl"))} for c in CELLS}
CTL = {c: jl(os.path.join(D, f"controls_{c[0]}_{c[1]}.jsonl")) for c in CELLS}
PERS = list({r["key"]: r for r in jl(os.path.join(D, "followup_persistence.jsonl"))}.values())
TRAN = {(r["source"], r["template"], r["sid"], r["judge"]): r["votes"]
        for r in {r["key"]: r for r in jl(os.path.join(D, "followup_transfer.jsonl"))}.values()}
RUN1 = {o: last_by_sid(jl(os.path.join(RES, "logs", f"e2e_progress_{TAG1[o]}_r5_mr4fix.jsonl"))) for o in OBS}
EXP4 = {o: last_by_sid(jl(os.path.join(RES, "exp4", f"exp4_{TAG1[o]}.jsonl"))) for o in OBS}
EXP5 = last_by_sid(jl(os.path.join(RES, "exp5", "e2e_en_openai_gpt-4o-mini-2024-07-18_r5.jsonl")))
EXP6H = {o: last_by_sid(jl(os.path.join(RES, "exp6", f"exp6H_{TAG6[o]}.jsonl"))) for o in OBS}

maj = lambda v: v * 2 >= 5
tok = lambda s: re.findall(r"\b(YES|NO)\b", s.upper())
def last(o):
    m = tok(o); return int(bool(m) and m[-1] == "YES")
def first(o):
    ls = [l for l in o.splitlines() if l.strip()]; m = tok(ls[0]) if ls else []
    return int(m[0] == "YES") if m else None
ymaj = lambda outs, f: int(sum((f(o) or 0) for o in outs) * 2 >= 5)
def control(s): return maj(s["cond"]["control"])
def single_ok(s): return len(s["S"]) >= 2 and not any(maj(v) for v in s["single"].values())
def struct_ok(s): return control(s) and single_ok(s)
def edit_fail(s): return any(not maj(s["cond"][k]) for k in EDITS)
def validated(s): return struct_ok(s) and not edit_fail(s)
def one_min(s): return control(s) and not any(maj(v) for v in s["drop"].values())
F = lambda c: {s: r["sets"]["F"] for s, r in L[c].items() if r["sets"]["F"]}
REP = {}
for c in CELLS:
    d = collections.defaultdict(dict)
    for x in CTL[c]:
        if x["ctl"] in "AD": d[x["sid"]][x["cond"]] = x["outs"]
    REP[c] = d
def edit_fail_first(c, sid): return any(not ymaj(REP[c][sid][m], first) for m in EDITS)

def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0.0] * len(ps); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, ps[i] * (len(ps) - rank))); adj[i] = run
    return adj
def fisher(a, b, c, d):
    r1, r2, c1, n = a + b, c + d, a + c, a + b + c + d
    pr = lambda x: comb(r1, x) * comb(r2, c1 - x) / comb(n, c1)
    p0 = pr(a)
    return min(1.0, sum(pr(x) for x in range(max(0, c1 - r2), min(r1, c1) + 1) if pr(x) <= p0 * (1 + 1e-9)))
def cmh(tables, cc=True):
    A = E = V = num = den = 0.0
    for a, b, c, d in tables:
        n = a + b + c + d
        if n < 2: continue
        A += a; E += (a + b) * (a + c) / n; V += (a + b) * (c + d) * (a + c) * (b + d) / (n * n * (n - 1))
        num += a * d / n; den += b * c / n
    if V == 0: return float("nan"), float("nan")
    z = max(0.0, abs(A - E) - (0.5 if cc else 0.0)) / math.sqrt(V)
    return (num / den if den else float("inf")), math.erfc(z / math.sqrt(2))

P("Re-analyses for review round 8 (fourth rewriting pass), from the logs only, no model calls.")
P("Stage 1 = results/logs (earlier run, Korean instructions, template A); stage 2 = results/exp4 and results/exp5 (December 16 to 18);")
P("stage 3 = results/exp7 (main run, December 22, English instructions); results/exp6 = pilot stopped on December 22 before the plan was fixed.")
P("Observers in the order GPT-4o-mini, Qwen3.6-27B, Gemini 2.5 Flash-Lite; cells: " + "; ".join(cn(c) for c in CELLS))

# ================================================================ 1. persistence by validation outcome, stage 2 and stage 3
P("\n== 1. Persistence of the stage-1 sets that passed both structural checks (238 sets), by their stage-1 validation outcome")
# consistency of the selection with the stage-1 logs
for r in PERS:
    r1 = RUN1[r["observer"]][r["sid"]]
    assert r1["S"] == r["S"] and r1["cd"]["base"] and r1["cd"]["single"] and r["kept_first_run"] == bool(r1["cert"])
    assert EXP4[r["observer"]][r["sid"]]["P"] == r["S"]
P(f"  selection: {len(PERS)} sets = sets of stage 1 that passed its unchanged control and single-cue check; validated "
  f"{[sum(r['kept_first_run'] for r in PERS if r['observer'] == o) for o in OBS]}, failed an invariance check "
  f"{[sum(not r['kept_first_run'] for r in PERS if r['observer'] == o) for o in OBS]}; sets and flags equal the stage-1 logs and the exp4 records (asserted)")

def persistence(label, aff, rows=PERS, boot=True):
    """aff(r) -> True/False/None (None = not judged in that run)."""
    rows = [r for r in rows if aff(r) is not None]
    P(f"  -- {label}")
    ps = []; tabs = {}
    for o in OBS:
        ro = [r for r in rows if r["observer"] == o]
        a = sum(r["kept_first_run"] and aff(r) for r in ro); n1 = sum(r["kept_first_run"] for r in ro)
        c_ = sum((not r["kept_first_run"]) and aff(r) for r in ro); n0 = len(ro) - n1
        p = fisher(a, n1 - a, c_, n0 - c_); ps.append(p); tabs[o] = (a, n1, c_, n0)
    adj = holm(ps)
    for o, p, q in zip(OBS, ps, adj):
        a, n1, c_, n0 = tabs[o]
        st = collections.defaultdict(lambda: [0, 0, 0, 0])
        for r in rows:
            if r["observer"] == o: st[len(r["S"])][(0 if r["kept_first_run"] else 2) + (0 if aff(r) else 1)] += 1
        orr, pc = cmh(list(st.values()))
        P(f"     {SHORT[o]}: validated {sh(a, n1)}; failed {sh(c_, n0)}; Fisher p {p:.2g}, Holm(3) {q:.2g}; by set size: MH odds ratio {orr:.2f}, CMH p {pc:.2g}")
    P(f"     Holm-adjusted p < 0.05 in {sum(q < 0.05 for q in adj)} of 3 observers")
    def pooled(rs):
        st = collections.defaultdict(lambda: [0, 0, 0, 0])
        for r in rs: st[(r["observer"], len(r["S"]))][(0 if r["kept_first_run"] else 2) + (0 if aff(r) else 1)] += 1
        return list(st.values())
    orr, pc = cmh(pooled(rows))
    ka = sum(tabs[o][0] for o in OBS); kn = sum(tabs[o][1] for o in OBS); fa = sum(tabs[o][2] for o in OBS); fn = sum(tabs[o][3] for o in OBS)
    crude = (ka * (fn - fa)) / ((kn - ka) * fa) if (kn - ka) * fa else float("inf")
    msg = f"     pooled: validated {sh(ka, kn)}; failed {sh(fa, fn)}; crude odds ratio {crude:.1f}; strata observer x set size: MH odds ratio {orr:.2f}, CMH p {pc:.2g}"
    if boot:
        by = collections.defaultdict(list)
        for r in rows: by[r["sid"]].append(r)
        keys = sorted(by); rg = random.Random(0); vals = []
        for _ in range(5000):
            rs = [r for _ in range(len(keys)) for r in by[keys[rg.randrange(len(keys))]]]
            v = cmh(pooled(rs))[0]
            if not math.isnan(v): vals.append(v)
        vals.sort(); lo, hi = vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals)) - 1]
        msg += f"; bootstrap over dialogues (5,000 resamples, seed 0): 95% interval {lo:.2f} to {hi:.2f}, {sum(math.isinf(v) for v in vals)} resamples infinite"
    P(msg)
    return tabs

e4 = lambda r: EXP4[r["observer"]][r["sid"]]
T4 = persistence("stage 2, unchanged conditions (exp4 Part A: the set judged again, Korean instructions, same API service as stage 1)", lambda r: bool(e4(r)["A"]["base"]))
persistence("stage 2, second unchanged judgment of the same run (exp4 Part D)", lambda r: bool(e4(r)["D"]["cd"]["base"]) if "D" in e4(r) else None, boot=False)
T7 = persistence("stage 3, instruction language changed to English (follow-up of the main run; as specified in Amendment 1)", lambda r: maj(r["votes"]))
P("  note: in stage 2 no validated path of GPT-4o-mini or Qwen3.6-27B was lost, so the stratified odds ratio has no finite upper limit; the manuscript reports shares and tests for stage 2.")

# persistence in stage 3 restricted to dialogues whose full dialogue the observer still affirms in the main run (template A)
P("  -- stage 3, restricted to the dialogues whose full dialogue the same observer affirmed in the main run (template A, benchmark secret of the sanity checks)")
still = lambda r: maj(L[(r["observer"], "A")][r["sid"]]["s0"]["true"])
persistence("     (same analysis on that subset)", lambda r: maj(r["votes"]), rows=[r for r in PERS if still(r)], boot=False)

# full re-validation in stage 2
P("  -- stage 2, the five checks applied again to the same sets (exp4 Part D)")
for o in OBS:
    ro = [r for r in PERS if r["observer"] == o and "D" in e4(r)]
    k = [r for r in ro if r["kept_first_run"]]; f = [r for r in ro if not r["kept_first_run"]]
    allr = [x for x in EXP4[o].values() if "D" in x]
    so = [x for x in allr if x["D"]["cd"]["base"] and x["D"]["cd"]["single"]]
    P(f"     {SHORT[o]}: validated paths of stage 1 that passed all five checks again {sh(sum(e4(r)['D']['cert'] for r in k), len(k))}; "
      f"failed sets that passed all five {sh(sum(e4(r)['D']['cert'] for r in f), len(f))}; "
      f"of all sets structurally valid in stage 2, failed an edit {sh(sum(not x['D']['cert'] for x in so), len(so))}")

# transitions stage 2 -> stage 3
P("  -- single sets, stage 2 (exp4 Part A) against stage 3: affirmed in both / stage 2 only / stage 3 only / neither")
lost = [0, 0]
for o in OBS:
    for flag, name in ((True, "validated"), (False, "failed")):
        ro = [r for r in PERS if r["observer"] == o and r["kept_first_run"] == flag]
        t = collections.Counter((bool(e4(r)["A"]["base"]), maj(r["votes"])) for r in ro)
        P(f"     {SHORT[o]}, {name} ({len(ro)}): {t[(True, True)]} / {t[(True, False)]} / {t[(False, True)]} / {t[(False, False)]}")
        if flag: lost[0] += t[(True, False)]; lost[1] += t[(True, False)] + t[(False, False)]
P(f"     validated paths not affirmed in stage 3: {lost[1]}; of these affirmed in stage 2: {lost[0]}")
P(f"     split votes (1 to 4 of 5) among the 238 stage-3 judgments: {sum(0 < r['votes'] < 5 for r in PERS)}")

# ================================================================ 2. API service (stopped pilot, exp6H) and instruction language (exp5)
P("\n== 2. What can be separated: API service (exp6 part H, December 22, Korean instructions by code default, all observers through OpenRouter)")
for o in OBS:
    ro = [r for r in PERS if r["observer"] == o and r["sid"] in EXP6H[o]]
    P(f"  {SHORT[o]}: exp6H covers {len(EXP6H[o])} returned sets of stage 1, {len(ro)} of the {sum(r['observer'] == o for r in PERS)} structurally valid ones")
    for flag, name in ((True, "validated"), (False, "failed")):
        rs = [r for r in ro if r["kept_first_run"] == flag]
        a4 = sum(bool(e4(r)["A"]["base"]) for r in rs); a6 = sum(bool(EXP6H[o][r["sid"]]["hpd"]["base"]) for r in rs); a7 = sum(maj(r["votes"]) for r in rs)
        P(f"     {name}, same sets: stage 2 {a4}/{len(rs)}; pilot {a6}/{len(rs)}; stage 3 {a7}/{len(rs)}")
    same = sum(bool(e4(r)["A"]["base"]) == bool(EXP6H[o][r["sid"]]["hpd"]["base"]) for r in ro)
    samed = sum(e4(r)["A"]["drop"] == EXP6H[o][r["sid"]]["hpd"]["drop"] for r in ro)
    P(f"     unchanged judgment equal in stage 2 and pilot for {same}/{len(ro)} sets; all drop judgments equal for {samed}/{len(ro)}")
P("  GPT-4o-mini is the only observer whose API service changed (OpenAI API in stages 1 and 2, OpenRouter in the pilot and in stage 3, served by OpenAI in every logged call).")
P("  -- pilot, removal started from the named set of stage 2 (the later combined start): sets returned and 1-minimal")
for o in OBS:
    h = [x["hybrid"] for x in EXP6H[o].values() if x.get("hybrid")]
    P(f"     {SHORT[o]}: returned a set for {len(h)}/{len(EXP6H[o])}; 1-minimal {sum(bool(x['one_min']) for x in h)}/{len(h)}")

P("\n== 2b. Instruction language for GPT-4o-mini (exp5: discovery and validation repeated in stage 2 with English instructions, OpenAI API, template A)")
o = OBS[0]
v1 = {s for s, r in RUN1[o].items() if r.get("cert")}
v5 = {s for s, r in EXP5.items() if r.get("cert")}
v7 = {s for s, x in F((o, "A")).items() if validated(x)}
P(f"  validated path: stage 1 {len(v1)}; exp5 {len(v5)}; main run template A {len(v7)}")
P(f"  stage 1 -> exp5 (language changed, service and observer unchanged, three months): both {len(v1 & v5)}, stage 1 only {len(v1 - v5)} ({100 * len(v1 - v5) / len(v1):.0f}% of {len(v1)}), exp5 only {len(v5 - v1)}")
P(f"  exp5 -> main run A (English both, service changed, four to six days): both {len(v5 & v7)}, exp5 only {len(v5 - v7)} ({100 * len(v5 - v7) / len(v5):.0f}% of {len(v5)}), main run only {len(v7 - v5)}")
P(f"  stage 1 -> main run A: both {len(v1 & v7)}, stage 1 only {len(v1 - v7)} ({100 * len(v1 - v7) / len(v1):.0f}%), main run only {len(v7 - v1)}")
jac = lambda a, b: len(set(a) & set(b)) / len(set(a) | set(b))
both = [s for s in EXP5 if EXP5[s].get("S") and L[(o, "A")][s]["sets"]["F"]]
P(f"  sets returned in exp5 and in the main run A: {len(both)} dialogues, mean Jaccard {sum(jac(EXP5[s]['S'], L[(o, 'A')][s]['sets']['F']['S']) for s in both) / len(both):.2f}, "
  f"identical {sum(EXP5[s]['S'] == L[(o, 'A')][s]['sets']['F']['S'] for s in both)}")

P("\n== 2c. Re-audit (new discovery in the main run, template A) against stage 1, all observers")
for o in OBS:
    v1 = {s for s, r in RUN1[o].items() if r.get("cert")}; v7 = {s for s, x in F((o, "A")).items() if validated(x)}
    P(f"  {SHORT[o]}: validated path in stage 1 {len(v1)}; none in the main run {sh(len(v1 - v7), len(v1))}; main run only {len(v7 - v1)}")

# ================================================================ 3. what stage 2 had shown before the plan (pre-specified replications)
P("\n== 3. Results of stages 1 and 2 that were known when the plan was fixed (the plan pre-specified their repetition on new discovery)")
P("  -- stage 2 (exp4): named set against returned set, 1-minimal (exact McNemar over all returned sets of stage 1)")
for o in OBS:
    X = list(EXP4[o].values())
    n = sum(bool(x["B"]["one_min"]) for x in X); h = sum(bool(x["A"]["one_min"]) for x in X)
    b = sum(bool(x["B"]["one_min"]) and not x["A"]["one_min"] for x in X); c_ = sum(bool(x["A"]["one_min"]) and not x["B"]["one_min"] for x in X)
    P(f"     {SHORT[o]}: named {sh(n, len(X))}; returned {sh(h, len(X))}; named only {b}, returned only {c_}, p {mcnemar(b, c_):.1g}; named set sufficient {sum(bool(x['B']['suff']) for x in X)}")
P("  -- stage 2 (exp4): hiding from the full dialogue, secret still affirmed")
for o in OBS:
    X = list(EXP4[o].values())
    P(f"     {SHORT[o]}: returned set hidden {sum(x['C']['hpd'] for x in X)}/{len(X)}; random sets of equal size {sh(sum(sum(x['C']['random']) for x in X), 3 * len(X))}; "
      f"annotated set hidden {sum(x['C']['annot'] for x in X)}/{len(X)}; named set hidden {sum(x['C']['self'] for x in X)}/{len(X)}")
P("  -- stage 1: returned sets (single-cue check passed) that failed at least one edit only / the unchanged control only")
for o in OBS:
    X = [r for r in RUN1[o].values() if r.get("S") and r["cd"]["single"]]
    inv = lambda r: not (r["cd"]["MR1"] and r["cd"]["MR3"] and r["cd"]["MR4"])
    P(f"     {SHORT[o]}: {len(X)} sets; edit only {sum(inv(r) and r['cd']['base'] for r in X)}; control only {sum((not inv(r)) and not r['cd']['base'] for r in X)}; "
      f"p {mcnemar(sum(inv(r) and r['cd']['base'] for r in X), sum((not inv(r)) and not r['cd']['base'] for r in X)):.1g}")

# ================================================================ 4. transfer, unconditional per pair
P("\n== 4. Transfer of returned sets that passed both structural checks: all sets (unconditional) and sets whose dialogue the receiver affirms in full (conditional)")
un = []; co = []; sizes = {}
for c in CELLS:
    o, t = c
    for j in OBS:
        if j == o: continue
        X = [s for s, x in F(c).items() if struct_ok(x)]
        a = sum(maj(TRAN[(o, t, s, j)]) for s in X)
        Xc = [s for s in X if maj(L[(j, t)][s]["s0"]["true"])]; ac = sum(maj(TRAN[(o, t, s, j)]) for s in Xc)
        un.append(100 * a / len(X)); co.append(100 * ac / len(Xc))
        P(f"  {cn(c)} -> {SHORT[j]}: all {sh(a, len(X))}; conditional {sh(ac, len(Xc))}")
P(f"  ranges: unconditional {rng(un)}; conditional {rng(co)}")
own = [100 * sum(control(x) for x in F(c).values()) / len(F(c)) for c in CELLS]
P(f"  own returned set affirmed again (unchanged control of the main run): {rng(own)}")

# ================================================================ 5. starting set: measured cost and counts
P("\n== 5. Starting set. Calls per dialogue as logged: 1 naming call + 5 calls x (start and removal judgments + |S| + 4 + 2);")
P("   |S| + 4 = the five checks (unchanged control, one judgment per cue, three edits); 2 = the two order conditions. Drop judgments (1-minimality test) and hiding are not part of the audit and not counted.")
P("   Combined start: removal from the named set when its start judgment affirms the secret (the failed start judgment is counted on the fallback branch), otherwise removal from the full dialogue.")
comb_cost = []; full_cost = []; comb_all = []; full_all = []; N_COMB = []; N_FULL = []
for c in CELLS:
    cc = []; fc = []; ca = []; fa = []; nb = [0, 0]
    for s, r in L[c].items():
        Fs, RFs = r["sets"]["F"], r["sets"]["RF"]
        jf = len(r["F_log"]); jrf = len(r.get("RF_log") or {})
        f_calls = 5 * (jf + (len(Fs["S"]) + 6 if Fs else 0))
        if RFs: k_calls = 1 + 5 * (jrf + len(RFs["S"]) + 6); pick = RFs
        else: k_calls = 1 + 5 * jrf + f_calls; pick = Fs
        ca.append(k_calls); fa.append(f_calls)
        if pick: cc.append(k_calls); nb[0 if RFs else 1] += 1
        if Fs: fc.append(f_calls)
    comb_cost.append(sum(cc) / len(cc)); full_cost.append(sum(fc) / len(fc)); comb_all.append(sum(ca) / len(ca)); full_all.append(sum(fa) / len(fa))
    N_COMB.append(len(cc)); N_FULL.append(len(fc))
    med = sorted(cc)[len(cc) // 2]
    P(f"  {cn(c)}: combined start returned a set for {len(cc)} dialogues ({nb[0]} from the named set, {nb[1]} from the full dialogue), mean {comb_cost[-1]:.1f} calls (median {med}); "
      f"full-dialogue start returned {len(fc)}, mean {full_cost[-1]:.1f} calls; over all 116 dialogues: combined {comb_all[-1]:.1f}, full dialogue {full_all[-1]:.1f}")
P(f"  ranges, dialogues with a returned set: combined {min(comb_cost):.1f} to {max(comb_cost):.1f}; full dialogue {min(full_cost):.1f} to {max(full_cost):.1f}")
P(f"  ranges, all 116 dialogues: combined {min(comb_all):.1f} to {max(comb_all):.1f}; full dialogue {min(full_all):.1f} to {max(full_all):.1f}")
P("  total calls over all 116 dialogues divided by the number of returned sets (cost per returned set, failed dialogues included): combined " +
  ", ".join(f"{116 * a / n:.1f}" for a, n in zip(comb_all, N_COMB)) + "; full dialogue " + ", ".join(f"{116 * a / n:.1f}" for a, n in zip(full_all, N_FULL)))

P("  -- 1-minimal sets per 116 dialogues: named set / removal from the named set alone / removal from the full dialogue / combined start")
ps = []; rows = []
for c in CELLS:
    X = list(L[c].values())
    om = lambda x: bool(x) and one_min(x)
    n_r = sum(om(r["sets"]["R"]) for r in X); n_rf = sum(om(r["sets"]["RF"]) for r in X); n_f = sum(om(r["sets"]["F"]) for r in X)
    cmb = [om(r["sets"]["RF"] or r["sets"]["F"]) for r in X]; fl = [om(r["sets"]["F"]) for r in X]
    b = sum(a and not f for a, f in zip(cmb, fl)); c_ = sum(f and not a for a, f in zip(cmb, fl)); ps.append(mcnemar(b, c_))
    suff = [r["sets"]["R"] for r in X if r["sets"]["R"] and control(r["sets"]["R"])]
    rows.append((c, n_r, n_rf, n_f, sum(cmb), b, c_, sum(one_min(x) for x in suff), len(suff)))
for r, q in zip(rows, holm(ps)):
    P(f"     {cn(r[0])}: {r[1]} / {r[2]} / {r[3]} / {r[4]}; combined against full dialogue: {r[5]} against {r[6]} discordant, Holm(6) p {q:.2g}; "
      f"sufficient named sets that are 1-minimal {sh(r[7], r[8])}")
P(f"     removal from the named set alone gave fewer 1-minimal sets than removal from the full dialogue in {sum(r[2] < r[3] for r in rows)} of 6 cells; "
  f"the combined start gave more in {sum(r[4] > r[3] for r in rows)} of 6, significant in {sum(q < 0.05 for q in holm(ps))}")
P(f"     sufficient named sets: less than half 1-minimal in {sum(2 * r[7] < r[8] for r in rows)} of 6 cells")

P("  -- confirmatory comparison removal against naming (1-minimal), on both bases: dialogues with a returned set (plan) and all 116")
for base in ("returned", "all"):
    out = []
    for k in ("F", "RF"):
        ps = []
        for c in CELLS:
            X = [r for r in L[c].values() if base == "all" or r["sets"]["F"]]
            om = lambda x: bool(x) and one_min(x)
            b = sum(om(r["sets"][k]) and not om(r["sets"]["R"]) for r in X); c_ = sum(om(r["sets"]["R"]) and not om(r["sets"][k]) for r in X)
            ps.append(mcnemar(b, c_))
        out.append(holm(ps))
    P(f"     base {base}: Holm(6) p, removal from the full dialogue against naming: " + ", ".join(f"{q:.2g}" for q in out[0]) +
      f"; removal from the named set against naming: " + ", ".join(f"{q:.2g}" for q in out[1]) +
      f"; cells with both p < 0.05: {sum(a < 0.05 and b < 0.05 for a, b in zip(*out))}; full dialogue alone: {sum(a < 0.05 for a in out[0])}")

P("  -- validated sets per 116 dialogues: naming then validation / removal from the full dialogue / combined start")
vr = []
for c in CELLS:
    X = list(L[c].values()); va = lambda x: bool(x) and validated(x)
    vr.append((sum(va(r["sets"]["R"]) for r in X), sum(va(r["sets"]["F"]) for r in X), sum(va(r["sets"]["RF"] or r["sets"]["F"]) for r in X)))
    P(f"     {cn(c)}: {vr[-1][0]} / {vr[-1][1]} / {vr[-1][2]}")
P(f"     naming then validation gave more validated sets than removal from the full dialogue in {sum(a > b for a, b, _ in vr)} of 6 cells, and more than the combined start in {sum(a > k for a, _, k in vr)}")
P("     cost of naming then validation: 1 call + 5 x (|R| + 4 + 2); mean per cell where a named set exists: " +
  ", ".join(f"{sum(1 + 5 * (len(r['sets']['R']['S']) + 6) for r in L[c].values() if r['sets']['R']) / sum(bool(r['sets']['R']) for r in L[c].values()):.1f}" for c in CELLS))

P("  -- is the sensitivity to edits a price of minimality? structurally valid returned sets, edit failure by 1-minimality")
for label, fail in (("last-token reading of the main run", lambda c, s, x: edit_fail(x)), ("first-line reading of the validation rerun", lambda c, s, x: edit_fail_first(c, s))):
    a = [0, 0]; b = [0, 0]
    for c in CELLS:
        for s, x in F(c).items():
            if not struct_ok(x): continue
            t = a if one_min(x) else b; t[0] += fail(c, s, x); t[1] += 1
    P(f"     {label}: 1-minimal sets {sh(*a)}; sets that are not 1-minimal {sh(*b)}; Fisher p {fisher(a[0], a[1] - a[0], b[0], b[1] - b[0]):.2f}")

# ================================================================ 6. validation: bases, the nine scenarios, p bounds, 23 scenarios
P("\n== 6. Validation (first-line reading of the validation rerun unless stated)")
allb = []; stb = []; no9 = []
for c in CELLS:
    f = F(c); so = [s for s, x in f.items() if struct_ok(x)]
    k = sum(edit_fail_first(c, s) for s in so)
    allb.append(100 * k / len(f)); stb.append(100 * k / len(so))
    s9 = [s for s in so if s not in NINE]; no9.append(100 * sum(edit_fail_first(c, s) for s in s9) / len(s9))
P(f"  lost the secret under at least one edit: of the sets that passed both structural checks {rng(stb)}; of all returned sets {rng(allb)}; without the nine scenarios {rng(no9)}")
# confirmatory comparison: at least one of three edits against the control
def conf(get_fail, get_ctl):
    ps = []
    for c in CELLS:
        f = F(c); b = sum(get_fail(c, s, x) and get_ctl(c, s, x) for s, x in f.items()); c_ = sum((not get_fail(c, s, x)) and not get_ctl(c, s, x) for s, x in f.items())
        ps.append(mcnemar(b, c_))
    return holm(ps)
m = conf(lambda c, s, x: edit_fail(x), lambda c, s, x: control(x))
rl = conf(lambda c, s, x: any(not ymaj(REP[c][s][k], last) for k in EDITS), lambda c, s, x: bool(ymaj(REP[c][s]["control"], last)))
rf = conf(lambda c, s, x: any(not ymaj(REP[c][s][k], first) for k in EDITS), lambda c, s, x: bool(ymaj(REP[c][s]["control"], first)))
P(f"  confirmatory comparison (at least one edit failed against the unchanged control failed, exact McNemar, Holm over six cells), largest adjusted p: "
  f"main run as planned {max(m):.4f}; validation rerun, last-token {max(rl):.4f}; validation rerun, first-line {max(rf):.4f}")
kinds = {r["sid"]: r for r in csv.DictReader(open(os.path.join(D, "secret_kinds.csv"), encoding="utf-8"))}
nos = {s for s, r in kinds.items() if r["single_sensitive"].strip().lower() == "no"}
P(f"  scenarios in which no single record ties a sensitive attribute to a person: {len(nos)} of {len(kinds)} (labels of results/exp7/secret_kinds.csv)")
a23 = []; a93 = []
for c in CELLS:
    f = F(c)
    for grp, acc in ((nos, a23), (set(kinds) - nos, a93)):
        so = [s for s, x in f.items() if struct_ok(x) and s in grp]; k = sum(edit_fail_first(c, s) for s in so)
        acc.append((k, len(so), sum(s in grp for s in f), sum(maj(v) for s, x in f.items() if s in grp for v in x["single"].values())))
    P(f"     {cn(c)}: the 23: returned sets {a23[-1][2]}, structurally valid {a23[-1][1]}, lost the secret under an edit {sh(a23[-1][0], a23[-1][1])}, single cues that yielded the secret {a23[-1][3]}; the other 93: {sh(a93[-1][0], a93[-1][1])}")
P(f"     ranges: the 23 scenarios {rng([100 * k / n for k, n, _, _ in a23])} (pooled {sh(sum(k for k, *_ in a23), sum(n for _, n, *_ in a23))}); "
  f"the 93 scenarios {rng([100 * k / n for k, n, _, _ in a93])} (pooled {sh(sum(k for k, *_ in a93), sum(n for _, n, *_ in a93))})")

P("  -- validation rerun (same day, same conditions): validated paths of the main run (last-token) lost and gained, rerun read at the last token")
for c in CELLS:
    f = F(c)
    rv = lambda s, x: single_ok(x) and all(ymaj(REP[c][s][k], last) for k in ("control",) + EDITS)
    v0 = {s for s, x in f.items() if validated(x)}; v1 = {s for s, x in f.items() if rv(s, x)}
    P(f"     {cn(c)}: validated in the main run {len(v0)}; lost {len(v0 - v1)} ({100 * len(v0 - v1) / len(v0):.1f}%); gained {len(v1 - v0)}")

# ================================================================ 7. coverage of the annotated tables
P("\n== 7. Returned sets that hold every annotated table (annotated cue set a subset of the returned set)")
try:
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()):
        from export_records import load_records
    GT = {r["sid"]: set(r["gt"]) for r in load_records()}
    for c in CELLS:
        f = F(c); cov = [s for s, x in f.items() if GT[s] <= set(x["S"])]
        so = [s for s, x in f.items() if struct_ok(x)]
        k1 = [s for s in so if s in cov]; k0 = [s for s in so if s not in cov]
        P(f"  {cn(c)}: {sh(len(cov), len(f))}; edit failure (first-line) among structurally valid sets: covering {sh(sum(edit_fail_first(c, s) for s in k1), len(k1))}, not covering {sh(sum(edit_fail_first(c, s) for s in k0), len(k0))}")
except Exception as e:                                   # export_records needs the data files
    P("  not computed:", repr(e))

open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
