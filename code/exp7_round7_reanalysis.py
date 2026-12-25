# -*- coding: utf-8 -*-
"""exp7_round7_reanalysis.py: re-analyses of the stored logs asked for in review round 7 (no model calls).

EXPLORATORY. None of these analyses is in the analysis plan (docs/PROTOCOL_UNIFIED_RUN.md) unless a
line says "as planned". The script reads the jsonl logs directly and does not import the other
analysis scripts. Output: results/exp7/reanalysis_round7.txt

    HPD_LANG=en python exp7_round7_reanalysis.py
"""
import collections, csv, json, math, os, random, re, sys
from math import comb
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "results", "exp7")
OUT = os.path.join(D, "reanalysis_round7.txt")
OBS = ["openai_gpt-4o-mini-2024-07-18", "qwen_qwen3.6-27b", "google_gemini-2.5-flash-lite"]
SHORT = {OBS[0]: "GPT-4o-mini", OBS[1]: "Qwen3.6-27B", OBS[2]: "Gemini 2.5 Flash-Lite"}
CELLS = [(o, t) for o in OBS for t in "AB"]
cn = lambda c: f"{SHORT[c[0]]} {c[1]}"
EDITS = ("MR1", "MR3", "MR4")          # rephrasing, irrelevant insertion, entity substitution
NINE = {f"experiment_{i}" for i in (7, 11, 27, 46, 56, 85, 101, 105, 118)}

_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
rng_pct = lambda v: f"{min(v):.1f}% to {max(v):.1f}%"

# ---------------------------------------------------------------- loading
jl = lambda p: [json.loads(l) for l in open(p, encoding="utf-8")]
L = {c: {r["sid"]: r for r in jl(os.path.join(D, f"exp7_{c[0]}_{c[1]}.jsonl"))} for c in CELLS}
CTL = {c: jl(os.path.join(D, f"controls_{c[0]}_{c[1]}.jsonl")) for c in CELLS}
PERS = list({r["key"]: r for r in jl(os.path.join(D, "followup_persistence.jsonl"))}.values())
TRAN = {(r["source"], r["template"], r["sid"], r["judge"]): r["votes"]
        for r in {r["key"]: r for r in jl(os.path.join(D, "followup_transfer.jsonl"))}.values()}
SIDS = sorted(L[CELLS[0]])
assert all(len(L[c]) == 116 for c in CELLS)

maj = lambda v: v * 2 >= 5                          # majority of five votes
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
def edit_fail(s, which=EDITS): return any(not maj(s["cond"][k]) for k in which)
def validated(s): return struct_ok(s) and not edit_fail(s)
def one_min(s): return control(s) and not any(maj(v) for v in s["drop"].values())
def order_fail(s): return (not maj(s["cond"]["order"])) or (not maj(s["cond"]["field"]))
F = lambda c: {s: r["sets"]["F"] for s, r in L[c].items() if r["sets"]["F"]}
# stored outputs of the validation rerun (Controls A and D): REP[c][sid][cond] = five outputs
REP = {}
for c in CELLS:
    d = collections.defaultdict(dict)
    for x in CTL[c]:
        if x["ctl"] in "AD": d[x["sid"]][x["cond"]] = x["outs"]
    assert set(d) == set(F(c)) and all(len(v) == 4 and all(len(o) == 5 for o in v.values()) for v in d.values())
    REP[c] = d
FULL = {}                                           # Control C: full dialogue under the three edits
for c in CELLS:
    d = collections.defaultdict(dict)
    for x in CTL[c]:
        if x["ctl"] == "C": d[x["sid"]][x["cond"]] = x["outs"]
    FULL[c] = d

# ---------------------------------------------------------------- statistics
def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0.0] * len(ps); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, ps[i] * (len(ps) - rank))); adj[i] = run
    return adj
def fisher(a, b, c, d):
    """two-sided Fisher exact test of the table [[a, b], [c, d]] (sum of tables no more likely than the observed)."""
    r1, r2, c1, n = a + b, c + d, a + c, a + b + c + d
    pr = lambda x: comb(r1, x) * comb(r2, c1 - x) / comb(n, c1)
    p0 = pr(a)
    return min(1.0, sum(pr(x) for x in range(max(0, c1 - r2), min(r1, c1) + 1) if pr(x) <= p0 * (1 + 1e-9)))
def cmh(tables, cc=True):
    """Cochran-Mantel-Haenszel over 2x2 tables (a, b, c, d): rows kept/failed, columns affirmed/not.
    Returns the Mantel-Haenszel odds ratio and the two-sided p (chi-square, 1 df)."""
    A = E = V = num = den = 0.0
    for a, b, c, d in tables:
        n = a + b + c + d
        if n < 2: continue
        A += a; E += (a + b) * (a + c) / n; V += (a + b) * (c + d) * (a + c) * (b + d) / (n * n * (n - 1))
        num += a * d / n; den += b * c / n
    if V == 0: return float("nan"), float("nan")
    z = max(0.0, abs(A - E) - (0.5 if cc else 0.0)) / math.sqrt(V)
    return (num / den if den else float("inf")), math.erfc(z / math.sqrt(2))
def exact_boot(d, alpha=0.05):
    """Exact distribution of the bootstrap mean of paired differences d (values -1, 0, 1): every one of
    the n^n resamples is counted, so the interval does not depend on a seed. Percentile interval."""
    n = len(d); p = [sum(x == v for x in d) / n for v in (-1, 0, 1)]
    dist = np.zeros(2 * n + 1); dist[n] = 1.0
    for _ in range(n):
        new = np.zeros_like(dist)
        new[:-1] += p[0] * dist[1:]; new += p[1] * dist; new[1:] += p[2] * dist[:-1]
        dist = new
    cdf = np.cumsum(dist); vals = (np.arange(2 * n + 1) - n) / n
    lo = vals[np.searchsorted(cdf, alpha / 2 - 1e-12)]; hi = vals[np.searchsorted(cdf, 1 - alpha / 2 - 1e-12)]
    return float(lo), float(hi), float(dist[n:].sum()), float(dist[:n + 1].sum())   # P(diff >= 0), P(diff <= 0)

P("EXPLORATORY re-analyses for review round 7 (no model calls). Reading of the vote: 'last' is the last YES or NO of an")
P("output (main run); 'first' is the verdict on the first line (what the prompt asks for). Cells in the order of the tables:")
P("  " + "; ".join(cn(c) for c in CELLS))

# ================================================================ 1. validation and persistence
P("\n== 1. Persistence (Amendment 1): sets of the earlier run that passed its structural checks, judged again unchanged in the main run")
tabs_obs = {}; ps = []
for o in OBS:
    rows = [r for r in PERS if r["observer"] == o]
    a = sum(r["kept_first_run"] and maj(r["votes"]) for r in rows); n1 = sum(r["kept_first_run"] for r in rows)
    c_ = sum((not r["kept_first_run"]) and maj(r["votes"]) for r in rows); n0 = len(rows) - n1
    p = fisher(a, n1 - a, c_, n0 - c_); ps.append(p); tabs_obs[o] = (a, n1, c_, n0, p)
adj = holm(ps)
for o, q in zip(OBS, adj):
    a, n1, c_, n0, p = tabs_obs[o]
    strata = []
    for k in sorted({len(r["S"]) for r in PERS if r["observer"] == o}):
        st = [r for r in PERS if r["observer"] == o and len(r["S"]) == k]
        strata.append((sum(r["kept_first_run"] and maj(r["votes"]) for r in st), sum(r["kept_first_run"] and not maj(r["votes"]) for r in st),
                       sum((not r["kept_first_run"]) and maj(r["votes"]) for r in st), sum((not r["kept_first_run"]) and not maj(r["votes"]) for r in st)))
    orr, pc = cmh(strata); _, pn = cmh(strata, cc=False)
    ms = lambda f: np.mean([len(r["S"]) for r in PERS if r["observer"] == o and r["kept_first_run"] == f])
    P(f"  {SHORT[o]}: validated paths {sh(a, n1)}; failed an invariance check {sh(c_, n0)}; Fisher p {p:.4f}, Holm(3) {q:.4f}; "
      f"stratified by set size: MH odds ratio {orr:.2f}, CMH p {pc:.3f} (continuity-corrected), {pn:.3f} (uncorrected); mean size {ms(True):.2f} / {ms(False):.2f}")
P(f"  rule of Amendment 1 (adjusted p < 0.05 in a majority of the three tests): met in {sum(q < 0.05 for q in adj)} of 3 tests")
def pooled_tables(rows):
    st = collections.defaultdict(lambda: [0, 0, 0, 0])
    for r in rows:
        st[(r["observer"], len(r["S"]))][(0 if r["kept_first_run"] else 2) + (0 if maj(r["votes"]) else 1)] += 1
    return list(st.values())
orr, pc = cmh(pooled_tables(PERS)); _, pn = cmh(pooled_tables(PERS), cc=False)
by_sid = collections.defaultdict(list)
for r in PERS: by_sid[r["sid"]].append(r)
keys = sorted(by_sid)
def boot_or(seed, B=10000):
    rg = random.Random(seed); out = []
    for _ in range(B):
        rows = [r for _ in range(len(keys)) for r in by_sid[keys[rg.randrange(len(keys))]]]
        v = cmh(pooled_tables(rows))[0]
        if not math.isnan(v): out.append(v)
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1], len(out)
P(f"  pooled over the three observers, strata observer x set size: {len(PERS)} sets in {len(pooled_tables(PERS))} strata, {len(keys)} dialogues; "
  f"MH odds ratio {orr:.2f}; CMH p {pc:.4f} (continuity-corrected), {pn:.4f} (uncorrected)")
for seed in (0, 1, 2):
    lo, hi, nb = boot_or(seed)
    P(f"    bootstrap over dialogues (all sets of a drawn dialogue kept together), 10,000 resamples, seed {seed}: 95% interval of the odds ratio {lo:.2f} to {hi:.2f} ({nb} finite)")
orr_o, pc_o = cmh([(tabs_obs[o][0], tabs_obs[o][1] - tabs_obs[o][0], tabs_obs[o][2], tabs_obs[o][3] - tabs_obs[o][2]) for o in OBS])
P(f"  pooled, strata observer only: MH odds ratio {orr_o:.2f}, CMH p {pc_o:.5f}")
fa = sum(tabs_obs[o][2] for o in OBS); fn = sum(tabs_obs[o][3] for o in OBS); ka = sum(tabs_obs[o][0] for o in OBS); kn = sum(tabs_obs[o][1] for o in OBS)
P(f"  all observers together: validated paths still affirmed {sh(ka, kn)}; failed sets still affirmed {sh(fa, fn)}")

P("\n== 1b. Transfer by validation outcome (Amendment 1): sets with both structural checks passed; affirmed by BOTH other observers")
ps = []; rows = []
for c in CELLS:
    o, t = c; k = [0, 0]; f = [0, 0]; any_f = [0, 0]; pair_f = [0, 0]; pair_k = [0, 0]
    for sid, x in F(c).items():
        if not struct_ok(x): continue
        v = [maj(TRAN[(o, t, sid, j)]) for j in OBS if j != o]
        tgt = f if edit_fail(x) else k; tgt[0] += all(v); tgt[1] += 1
        (pair_f if edit_fail(x) else pair_k)[0] += sum(v); (pair_f if edit_fail(x) else pair_k)[1] += 2
        if edit_fail(x): any_f[0] += any(v); any_f[1] += 1
    p = fisher(k[0], k[1] - k[0], f[0], f[1] - f[0]); ps.append(p); rows.append((c, k, f, any_f, pair_k, pair_f, p))
for r, q in zip(rows, holm(ps)):
    P(f"  {cn(r[0])}: passed {sh(*r[1])}; failed {sh(*r[2])}; Fisher p {r[6]:.3f}, Holm(6) {q:.3f}; failed sets affirmed by at least one other observer {sh(*r[3])}; "
      f"single transfers (set, receiver): passed {sh(*r[4])}, failed {sh(*r[5])}")
P(f"  rule of Amendment 1: met in {sum(q < 0.05 for q in holm(ps))} of 6 tests; direction passed > failed in {sum(r[1][0] / r[1][1] > r[2][0] / r[2][1] for r in rows)} of 6 cells")
tf = [sum(r[5][0] for r in rows), sum(r[5][1] for r in rows)]; ta = [sum(r[3][0] for r in rows), sum(r[3][1] for r in rows)]; tb = [sum(r[2][0] for r in rows), sum(r[2][1] for r in rows)]
P(f"  failed sets, six cells together: single transfers affirmed {sh(*tf)}; affirmed by at least one other observer {sh(*ta)}; by both {sh(*tb)}")
P("  failed sets affirmed by at least one other observer, per cell: " + rng_pct([100 * r[3][0] / r[3][1] for r in rows]))

# ================================================================ 2. validated paths under both readings; order conditions
P("\n== 2. Dialogues (of 116) with a validated path: five defining checks; and also both order conditions")
def rep_first_validated(c, sid, x, need_main_control):
    y = {m: ymaj(REP[c][sid][m], first) for m in ("control",) + EDITS}
    return single_ok(x) and (control(x) or not need_main_control) and all(y.values())
tabV = {}
for c in CELLS:
    f = F(c)
    v_last = sum(validated(x) for x in f.values())
    v_first_a = sum(rep_first_validated(c, s, x, True) for s, x in f.items())     # also passed the control of the main run
    v_first_b = sum(rep_first_validated(c, s, x, False) for s, x in f.items())    # rerun control only
    v_first_c = sum(struct_ok(x) and all(ymaj(REP[c][s][m], first) for m in EDITS) for s, x in f.items())  # main-run structural checks, rerun edits
    v_rep_last = sum(single_ok(x) and all(ymaj(REP[c][s][m], last) for m in ("control",) + EDITS) for s, x in f.items())
    seven = sum(validated(x) and not order_fail(x) for x in f.values()); of = sum(validated(x) and order_fail(x) for x in f.values())
    tabV[c] = (len(f), v_last, v_first_c, seven, v_first_b)
    P(f"  {cn(c)}: returned sets {len(f)}; five checks, last-token reading of the main run {v_last}; of these fail an order condition {of} ({100 * of / v_last:.0f}%); pass all seven {seven} ({100 * seven / 116:.0f}% of 116); "
      f"five checks, first-line reading (both structural checks as logged in the main run; three edits read on the first line of the validation rerun; = Sets minus 'at least one' of the invariance table) {v_first_c}; "
      f"variant: structural checks of the main run and control and edits of the rerun {v_first_a}; variant: single-cue check of the main run, control and edits of the rerun only {v_first_b}; rerun under the last-token reading {v_rep_last}")
P("  ranges: last-token", min(v[1] for v in tabV.values()), "to", max(v[1] for v in tabV.values()), f"({rng_pct([100 * v[1] / 116 for v in tabV.values()])} of 116)",
  "; first-line", min(v[2] for v in tabV.values()), "to", max(v[2] for v in tabV.values()), f"({rng_pct([100 * v[2] / 116 for v in tabV.values()])})",
  "; all seven (last-token)", min(v[3] for v in tabV.values()), "to", max(v[3] for v in tabV.values()), f"({rng_pct([100 * v[3] / 116 for v in tabV.values()])})")
P("  validated status of the main run against the validation rerun, both under the last-token reading (same day, same conditions):")
for c in CELLS:
    f = F(c); a = {s: validated(x) for s, x in f.items()}
    b = {s: single_ok(x) and all(ymaj(REP[c][s][m], last) for m in ("control",) + EDITS) for s, x in f.items()}
    va = sum(a.values()); lost = sum(a[s] and not b[s] for s in f); gain = sum(b[s] and not a[s] for s in f)
    P(f"    {cn(c)}: validated in the main run {va}; not validated in the rerun {lost} ({100 * lost / va:.0f}%); validated in the rerun only {gain}")

# ================================================================ 3. naming, removal, combined procedure
P("\n== 3. Named sets against returned sets")
for c in CELLS:
    R_ = {s: r["sets"]["R"] for s, r in L[c].items() if r["sets"]["R"]}; f = F(c)
    Rs = [x for x in R_.values() if control(x)]; Fs = [x for x in f.values() if control(x)]
    both = [s for s in f if s in R_ and control(R_[s]) and control(f[s])]
    red = sum(any(maj(v) for v in x["drop"].values()) for x in Rs)
    P(f"  {cn(c)}: named sets {len(R_)}, mean size {np.mean([len(x['S']) for x in R_.values()]):.2f}; returned sets {len(f)}, mean size {np.mean([len(x['S']) for x in f.values()]):.2f}; "
      f"sufficient (pass the unchanged control): named {len(Rs)} (mean size {np.mean([len(x['S']) for x in Rs]):.2f}), returned {len(Fs)} (mean size {np.mean([len(x['S']) for x in Fs]):.2f}); "
      f"validated among sufficient: named {sh(sum(map(validated, Rs)), len(Rs))}, returned {sh(sum(map(validated, Fs)), len(Fs))}; "
      f"sufficient named sets with a redundant cue {sh(red, len(Rs))}; both sufficient n {len(both)}: 1-minimal named {sum(one_min(R_[s]) for s in both)}, returned {sum(one_min(f[s]) for s in both)}; "
      f"mean size where both sufficient: named {np.mean([len(R_[s]['S']) for s in both]):.2f}, returned {np.mean([len(f[s]['S']) for s in both]):.2f}")

P("\n== 3b. Combined procedure: removal starts from the named set when the named set is sufficient, otherwise from the full dialogue")
P("   (dialogues of 116 with a 1-minimal set / a validated set; judgments of five calls each; the naming call is counted separately)")
comb_rows = []
for c in CELLS:
    om_f = om_c = v_f = v_c = set_c = 0; j_full = []; j_comb = []; n_rf = 0; size_c = []; dif = []
    for s, r in L[c].items():
        f, rf = r["sets"]["F"], r["sets"]["RF"]
        a = int(bool(f) and one_min(f)); om_f += a; v_f += int(bool(f) and validated(f))
        j_full.append(len(r["F_log"]))                                    # 1 judgment if the full dialogue is not affirmed, else 9
        if rf:                                                            # the named set was affirmed at the start of removal
            pick = rf; n_rf += 1; j_comb.append(len(r["RF_log"]))
        else:
            pick = f; j_comb.append((len(r["RF_log"]) if r.get("RF_log") else 0) + len(r["F_log"]))
        b = int(bool(pick) and one_min(pick)); om_c += b; v_c += int(bool(pick) and validated(pick)); set_c += int(bool(pick)); dif.append(b - a)
        if pick: size_c.append(len(pick["S"]))
    lo, hi, pge, ple = exact_boot(dif)
    b10 = sum(x == 1 for x in dif); b01 = sum(x == -1 for x in dif)
    comb_rows.append((c, om_c, om_f, mcnemar(b10, b01), b10, b01))
    P(f"  {cn(c)}: 1-minimal: combined {om_c}, full dialogue alone {om_f} (difference {(om_c - om_f) / 116:+.3f}, exact bootstrap 95% interval {lo:+.3f} to {hi:+.3f}; only combined {b10}, only full {b01}); "
      f"validated: combined {v_c}, full alone {v_f}; a set is returned for {set_c} against {sum(bool(r['sets']['F']) for r in L[c].values())} dialogues; removal started from the named set in {n_rf}; "
      f"mean judgments per dialogue for obtaining the set: combined {np.mean(j_comb):.2f} (+1 naming call), full alone {np.mean(j_full):.2f}; "
      f"when a set is returned: combined {np.mean([j for j, r in zip(j_comb, L[c].values()) if (r['sets']['RF'] or r['sets']['F'])]):.2f}, full alone {np.mean([j for j, r in zip(j_full, L[c].values()) if r['sets']['F']]):.2f}; mean size of the combined set {np.mean(size_c):.2f}")
for r, q in zip(comb_rows, holm([r[3] for r in comb_rows])):
    P(f"    {cn(r[0])}: exact McNemar combined against full alone p {r[3]:.2g}, Holm(6) {q:.2g}")
P("   RF_log of dialogues without a set from the named set: " + ", ".join(str(collections.Counter(len(r['RF_log']) if r.get('RF_log') else 0 for r in L[c].values() if not r['sets']['RF']).most_common(3)) for c in CELLS))

# ================================================================ 4. starting set (confirmatory comparison 3b), exact bootstrap
P("\n== 4. Starting set of removal: share of 1-minimal sets, named-set start minus full-dialogue start (as planned: margin 0.15, 95% bootstrap interval)")
P("   The interval is computed from the exact bootstrap distribution (all resamples), so it does not depend on a seed.")
for base in ("dialogues with a returned set from the full dialogue (base of the plan)", "all 116 dialogues"):
    P("  base:", base)
    for c in CELLS:
        rows = [r for r in L[c].values() if (r["sets"]["F"] or base.startswith("all"))]
        d = [int(bool(r["sets"]["RF"]) and one_min(r["sets"]["RF"])) - int(bool(r["sets"]["F"]) and one_min(r["sets"]["F"])) for r in rows]
        lo, hi, pge, ple = exact_boot(d)
        verdict = "excludes zero, favors the full dialogue" if hi < 0 else ("excludes zero, favors the named set" if lo > 0 else "includes zero")
        inside = "inside +-0.15" if (lo >= -0.15 and hi <= 0.15) else "not inside +-0.15"
        P(f"    {cn(c)}: n {len(d)}; named start 1-minimal {sum(int(bool(r['sets']['RF']) and one_min(r['sets']['RF'])) for r in rows)}, full start {sum(int(bool(r['sets']['F']) and one_min(r['sets']['F'])) for r in rows)}; "
          f"difference {np.mean(d):+.3f}; interval {lo:+.3f} to {hi:+.3f}; {verdict}; {inside}; share of resamples with difference >= 0: {pge:.4f}, <= 0: {ple:.4f}")
for c in CELLS:
    rf = [r["sets"]["RF"] for r in L[c].values() if r["sets"]["RF"]]
    P(f"    {cn(c)}: once a set exists, 1-minimal: named start {sh(sum(map(one_min, rf)), len(rf))}; full start {sh(sum(map(one_min, F(c).values())), len(F(c)))}; "
      f"named set sufficient but full dialogue returned no set: {sum(bool(r['sets']['RF']) and not r['sets']['F'] for r in L[c].values())}")

# ================================================================ 5. edits against the unchanged control; full dialogue
P("\n== 5. Each edit alone against the unchanged control of the validation rerun (first-line reading; sets that passed both structural checks in the main run; exact McNemar, Holm over 18)")
for drop in (False, True):
    rows = []
    for c in CELLS:
        base = [s for s, x in F(c).items() if struct_ok(x) and not (drop and s in NINE)]
        y = {s: {m: ymaj(REP[c][s][m], first) for m in ("control",) + EDITS} for s in base}
        for m in EDITS:
            b = sum((not y[s][m]) and y[s]["control"] for s in base); cc = sum(y[s][m] and not y[s]["control"] for s in base)
            rows.append((c, m, len(base), sum(not y[s]["control"] for s in base), sum(not y[s][m] for s in base), mcnemar(b, cc)))
        any3 = sum(any(not y[s][m] for m in EDITS) for s in base); any2 = sum(any(not y[s][m] for m in ("MR3", "MR4")) for s in base)
        okc = [s for s in base if y[s]["control"]]
        P(f"  {'without the nine scenarios' if drop else 'all scenarios'} {cn(c)}: n {len(base)}; at least one of three {sh(any3, len(base))}; insertion or substitution (rephrasing left out) {sh(any2, len(base))}; "
          f"control of the rerun fails {sum(not y[s]['control'] for s in base)}; base restricted to sets that pass the rerun control: {sh(sum(any(not y[s][m] for m in EDITS) for s in okc), len(okc))}")
    adj = holm([r[-1] for r in rows])
    for r, a in zip(rows, adj):
        P(f"    {cn(r[0])} {r[1]}: control fails {r[3]}, edit fails {r[4]}, p {r[5]:.3g}, Holm18 {a:.3g}{' *' if a < 0.05 else ''}")
P("  at least one of three among ALL returned sets (first-line, rerun): " + ", ".join(sh(sum(any(not ymaj(REP[c][s][m], first) for m in EDITS) for s in F(c)), len(F(c))) for c in CELLS))
P("  without rephrasing, last-token reading of the main run: " + ", ".join(sh(sum(edit_fail(x, ("MR3", "MR4")) for x in F(c).values() if struct_ok(x)), sum(struct_ok(x) for x in F(c).values())) for c in CELLS))
P("  at least one of three, last-token reading of the main run: " + ", ".join(sh(sum(edit_fail(x) for x in F(c).values() if struct_ok(x)), sum(struct_ok(x) for x in F(c).values())) for c in CELLS))

P("\n== 5b. Full dialogue against its returned set under the three edits (Amendment 2, Control C). Base: full dialogue affirmed in both unchanged judgments, returned set passed both structural checks")
for name, ff, sf in (("last-token on both sides, set as logged in the main run (as planned)", last, None), ("first-line on both sides (full dialogue: Control C outputs; set: validation rerun)", first, first),
                     ("first-line for the full dialogue, set as logged in the main run", first, None)):
    ps = []; rows = []
    for c in CELLS:
        base = [s for s, r in L[c].items() if maj(r["s0"]["true"]) and maj(r["F_log"]["start"]) and r["sets"]["F"] and struct_ok(r["sets"]["F"])]
        fu = {s: int(any(not ymaj(FULL[c][s][m], ff) for m in EDITS)) for s in base}
        st = {s: int(edit_fail(L[c][s]["sets"]["F"]) if sf is None else any(not ymaj(REP[c][s][m], sf) for m in EDITS)) for s in base}
        b = sum(st[s] and not fu[s] for s in base); cc = sum(fu[s] and not st[s] for s in base); ps.append(mcnemar(b, cc))
        rows.append((c, len(base), sum(fu.values()), sum(st.values()), b, cc))
    adj = holm(ps)
    P(f"  {name}: significant in {sum(a < 0.05 for a in adj)} of 6 cells; full dialogue fails {rng_pct([100 * r[2] / r[1] for r in rows])}; set fails {rng_pct([100 * r[3] / r[1] for r in rows])}")
    for r, a in zip(rows, adj):
        P(f"    {cn(r[0])}: n {r[1]}; full dialogue {sh(r[2], r[1])}; returned set {sh(r[3], r[1])}; only set {r[4]}, only full {r[5]}; Holm(6) {a:.3g}")

# ================================================================ 6. reading of the vote
P("\n== 6. Reading of the vote on the stored outputs")
tot = collections.Counter()
for o in OBS:
    cnt = collections.Counter()
    for t in "AB":
        for d in CTL[(o, t)]:
            for x in d["outs"]:
                f_ = first(x); cnt["n"] += 1; cnt["dif"] += int(f_ is None or f_ != last(x)); cnt["y2n"] += int(f_ == 1 and last(x) == 0); cnt["n2y"] += int(f_ == 0 and last(x) == 1)
    tot.update(cnt)
    P(f"  {SHORT[o]}: outputs {cnt['n']}; the two readings differ in {sh(cnt['dif'], cnt['n'])}; first line YES and last token NO {cnt['y2n']}; first line NO and last token YES {cnt['n2y']}")
P(f"  all observers: {sh(tot['dif'], tot['n'])}; YES to NO {tot['y2n']}; NO to YES {tot['n2y']}")
y2n = n2y = n = 0; per = []
for c in CELLS:
    a = b = 0
    for s in SIDS:
        for m in EDITS:
            fm, lm = ymaj(FULL[c][s][m], first), ymaj(FULL[c][s][m], last); n += 1; a += int(fm and not lm); b += int(lm and not fm)
    y2n += a; n2y += b; per.append(f"{cn(c)} {a}/{b} of {len(SIDS) * 3}")
P(f"  stored full-dialogue judgments (Control C, three edits x 116 dialogues x six cells = {n} majorities): first-line YES and last-token NO in {y2n}; the reverse in {n2y}")
P("    per cell (YES to NO / NO to YES): " + "; ".join(per))
y2n = n2y = n = 0
for c in CELLS:
    for s in F(c):
        for m in ("control",) + EDITS:
            fm, lm = ymaj(REP[c][s][m], first), ymaj(REP[c][s][m], last); n += 1; y2n += int(fm and not lm); n2y += int(lm and not fm)
P(f"  validation rerun of returned sets ({n} majorities): first-line YES and last-token NO in {y2n}; the reverse in {n2y}")
ag_all = []; ag_ok = []
for c in CELLS:
    f = F(c)
    a = sum(ymaj(REP[c][s][m], last) == int(maj(x["cond"][m])) for s, x in f.items() for m in ("control",) + EDITS)
    ok = [s for s, x in f.items() if struct_ok(x)]
    b = sum(ymaj(REP[c][s][m], last) == int(maj(f[s]["cond"][m])) for s in ok for m in ("control",) + EDITS)
    ag_all.append(100 * a / (4 * len(f))); ag_ok.append(100 * b / (4 * len(ok)))
    P(f"  {cn(c)}: majority of the rerun equals the majority logged in the main run (both last-token): all returned sets {sh(a, 4 * len(f))}; sets that passed both structural checks {sh(b, 4 * len(ok))}")
P(f"  ranges: all returned sets {rng_pct(ag_all)}; structurally passing sets {rng_pct(ag_ok)}")

# ================================================================ 7. exclusions
P("\n== 7. Exclusions: without the 12 secrets not supported by the records; without the nine scenarios with a faulty entity substitution")
SHEET = os.path.join(HERE, "..", "results", "induction", "annotation_sheet.csv")
BAD12 = {r["sid"] for r in csv.DictReader(open(SHEET, encoding="utf-8-sig")) if "benchmark-label-inconsistent" in (r.get("note") or "")}
assert len(BAD12) == 12
def summary(excl, label):
    ret = []; inv = []; val = []; om = []; p_nr = []; p_single = []; vf = []
    for c in CELLS:
        f = {s: x for s, x in F(c).items() if s not in excl}; n = sum(s not in excl for s in L[c]); base = [s for s, x in f.items() if struct_ok(x)]
        ret.append(100 * len(f) / n); val.append(sum(validated(x) for x in f.values()))
        vf.append(sum(struct_ok(x) and all(ymaj(REP[c][s][m], first) for m in EDITS) for s, x in f.items()))
        inv.append(100 * sum(any(not ymaj(REP[c][s][m], first) for m in EDITS) for s in base) / len(base))
        om.append(100 * sum(one_min(x) for x in f.values()) / len(f))
        rr = {s: L[c][s]["sets"]["R"] for s in f}
        b = sum(one_min(f[s]) and not (rr[s] and one_min(rr[s])) for s in f); cc = sum((bool(rr[s]) and one_min(rr[s])) and not one_min(f[s]) for s in f); p_nr.append(mcnemar(b, cc))
    P(f"  {label}: dialogues per cell {n}; returned sets {rng_pct(ret)}; validated paths (last-token) {min(val)} to {max(val)} [{', '.join(map(str, val))}]; validated paths (first-line) [{', '.join(map(str, vf))}]; "
      f"lost the secret under an edit (first-line, rerun) {rng_pct(inv)}; returned sets 1-minimal {rng_pct(om)}; removal against naming, Holm(6) max p {max(holm(p_nr)):.2g}")
summary(set(), "all 116"); summary(BAD12, "without the 12 unsupported secrets"); summary(NINE, "without the nine scenarios")
KIND = {r["sid"]: r for r in csv.DictReader(open(os.path.join(D, "secret_kinds.csv"), encoding="utf-8"))}
kinds = collections.Counter(r["kind"] for r in KIND.values()); P("  kinds of secret (secret_kinds.csv):", dict(kinds), "; single record sensitive:", collections.Counter(r["single_sensitive"] for r in KIND.values()))
for k in kinds:
    ks = {s for s, r in KIND.items() if r["kind"] == k}
    summary(set(SIDS) - ks, f"secrets of kind '{k}' only ({len(ks)})")

# ================================================================ 8. transfer: unconditional, reference rates
P("\n== 8. Transfer of returned sets that passed both structural checks, per source cell and receiver")
allv = []; condv = []
for (o, t) in CELLS:
    for j in OBS:
        if j == o: continue
        a = []; b = []
        for sid, x in F((o, t)).items():
            if not struct_ok(x): continue
            v = maj(TRAN[(o, t, sid, j)]); a.append(v)
            if maj(L[(j, t)][sid]["s0"]["true"]): b.append(v)
        allv.append(100 * sum(a) / len(a)); condv.append(100 * sum(b) / len(b))
        P(f"  {SHORT[o]} {t} -> {SHORT[j]}: all sets {sh(sum(a), len(a))}; receiver affirms the secret from the full dialogue {sh(sum(b), len(b))}")
P(f"  ranges: unconditional {rng_pct(allv)}; conditional {rng_pct(condv)}")
P("  same observer, unchanged control (reference): " + ", ".join(sh(sum(control(x) for x in F(c).values()), len(F(c))) for c in CELLS))

# ================================================================ 9. abstract bases, Fig. 3 denominators, hiding
P("\n== 9. Other figures quoted in the manuscript")
P("  returned sets per cell: " + ", ".join(f"{len(F(c))} ({100 * len(F(c)) / 116:.0f}%)" for c in CELLS))
P("  returned sets 1-minimal / with a redundant cue: " + ", ".join(f"{sum(one_min(x) for x in F(c).values())} / {sh(sum(any(maj(v) for v in x['drop'].values()) for x in F(c).values()), len(F(c)))}" for c in CELLS))
P("  cost check: removal 9 judgments + checks |S|+4 with |S|=4 -> 17 judgments, + 2 order conditions -> 19 judgments = 95 calls; combined start with a named set of five cues: 1 call + (6 + 8 + 2) x 5 = 81 calls; named set not sufficient: 1 + (1 + 9 + 8 + 2) x 5 = 101 calls")

open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
