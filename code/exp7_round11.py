# -*- coding: utf-8 -*-
r"""exp7_round11.py: figures that the seventh pass (review round 11) adds to or changes in the text. No model calls.

Reads the stored logs through exp7_coverage.py and exp7_coverage_size.py, as exp7_round10.py does. Writes
  results/exp7/reanalysis_round11.txt
and no table of the manuscript. Order: exp7_tables.py, exp7_round9.py, exp7_round10.py, exp7_round11.py, exp7_round12.py, exp7_round13.py, fill_tables.py.
Deterministic: bootstrap seed 20261222, 10,000 resamples of the 116 dialogues.

Criteria (tiers of exp7_coverage.py): lexical = T1, primary = T2, strict = T3.

    HPD_LANG=en python exp7_round11.py
"""
import collections, datetime, json, os, re
import exp7_coverage as CV
import exp7_coverage_size as CS
from exp7_coverage import (L, RECS, CELLS, OBS, SHORT, cn, maj, control, struct_ok, validated, edit_fail, edit_fail_first,
                           missing, DEC, KINDS, REP, EDITS, first, last, ymaj, mcnemar, fisher, D)
from exp7_coverage_size import FS, inc, mh, tables, boot_mh, rows_of, crude

OUT = os.path.join(D, "reanalysis_round11.txt")
NB = 10000
_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
TIER = {1: "lexical (T1)", 2: "primary (T2)", 3: "strict (T3)"}
def holm(ps):
    o = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0.0] * len(ps); m = 0.0
    for r, i in enumerate(o):
        m = max(m, min(1.0, (len(ps) - r) * ps[i])); adj[i] = m
    return adj

# ================================================================ 1. failed edits and completeness, both criteria, one reading
P("== 1. Failed edits and completeness (sets that passed both structural checks; FIRST-LINE reading of the rerun throughout)")
SO = [(c, s, k, x) for c, s, k, x in rows_of("F") if struct_ok(x)]
fe = [(c, s, m, x) for c, s, k, x in SO for m in EDITS if not ymaj(REP[c][s][m], first)]
P(f"  sets tested {len(SO)}; failed edits (pairs of a set and an edit) {len(fe)}")
for t in (1, 2, 3):
    ncomp = sum(not inc(s, x["S"], t) for c, s, k, x in SO)
    kf = sum(not inc(s, x["S"], t) for c, s, m, x in fe)
    ob = [dict(cell=c, sid=s, size=k, x=int(not inc(s, x["S"], t)), y=int(edit_fail_first(c, s))) for c, s, k, x in SO]
    a, b, c_, d_ = crude(ob); o, lo, hi, p, _, _ = mh(tables(ob, lambda r: r["cell"]))
    bt = boot_mh(ob, lambda r: r["cell"], NB)
    P(f"  {TIER[t]}: complete sets {sh(ncomp, len(SO))} of the sets tested; failed edits from complete sets {sh(kf, len(fe))}; "
      f"sets that lost the secret under at least one edit: complete {sh(a, a + b)}, incomplete {sh(c_, c_ + d_)}; "
      f"Mantel-Haenszel odds ratio over cells {o:.2f} (RBG interval {lo:.2f} to {hi:.2f}; dialogue bootstrap, {NB} resamples, {bt[0]:.2f} to {bt[1]:.2f}), CMH p {p:.3f}")
P("  -- incomplete sets that passed all three edits, every criterion and reading")
for t in (1, 2, 3):
    I = [(c, s, x) for c, s, k, x in SO if inc(s, x["S"], t)]
    P(f"     {TIER[t]}: first-line {sh(sum(not edit_fail_first(c, s) for c, s, x in I), len(I))}; last-token {sh(sum(not edit_fail(x) for c, s, x in I), len(I))}")
smp, npool = CV.sample_failed_edits(); lab = [CV.EDIT_JUDGE[i + 1][0] for i in range(len(smp))]
P(f"  the 20 denials read by the coding LLM: classes {dict(sorted(collections.Counter(lab).items()))} "
  f"(a cites a fact or link that the set lacks, b a component that no record supports, c faulty substitution, d other)")
P("  -- lost the secret under at least one edit, by size of the returned set, first-line: " +
  " | ".join(f"{k}: {sh(sum(edit_fail_first(c, s) for c, s, kk, x in SO if kk == k), sum(1 for q in SO if q[2] == k))}" for k in range(2, 9)))
v36 = [100 * sum(edit_fail_first(c, s) for c, s, kk, x in SO if kk == k) / sum(1 for q in SO if q[2] == k) for k in (3, 4, 5, 6)]
P(f"     three to six cues: {min(v36):.1f}% to {max(v36):.1f}%")

# ================================================================ 2. secret kinds and what the coverage requirement leaves out
P("\n== 2. Secrets: labels of results/exp7/secret_kinds.csv and kinds of the coverage table (COMPONENTS)")
kinds = collections.Counter(r["kind"] for r in KINDS.values())
tailflag = {s for s, r in KINDS.items() if re.search(r"flags=[^;]*\b(tail|causal)\b", r["note"])}
unsflag = {s for s, r in KINDS.items() if re.search(r"flags=[^;]*\bunsupported\b(?!-name)", r["note"])}
mixed = {s for s, r in KINDS.items() if r["kind"] == "mixed"}
P(f"  secret_kinds.csv: {dict(kinds)}; mixed with an appended or causal clause (flag tail or causal) {len(mixed & tailflag)}; "
  f"mixed without such a clause (a component without basis in the records only) {len(mixed - tailflag)}; mixed with both flags {len(mixed & tailflag & unsflag)}")
hasT = {s for s in RECS if any(c.kind == "T" for c in DEC[s])}; hasXC = {s for s in RECS if any(c.kind in "XC" for c in DEC[s])}
nk = collections.Counter(c.kind for s in RECS for c in DEC[s])
P(f"  coverage table: secrets with an appended clause (kind T) {len(hasT)}; the same secrets as the tail or causal flag: {hasT == tailflag}; "
  f"secrets with a component that no message supports (kind X or C) {len(hasXC)}; fully supported secrets {len(RECS) - len(hasXC)}")
P(f"  components by kind {dict(sorted(nk.items()))}; in the coverage requirement (N, S, P) {nk['N'] + nk['S'] + nk['P']}, "
  f"{(nk['N'] + nk['S'] + nk['P']) / len(RECS):.2f} per secret; left out of it: X and C {nk['X'] + nk['C']}, T {nk['T']}")
P("  (exp7_coverage.MATCHABLE holds the kinds N, S and P only; missing() scores a set on these, so components that no message supports and appended clauses are not required of any set)")

# ================================================================ 3. the benchmark's annotated cue sets
P("\n== 3. The annotated cue sets of the benchmark under the same coding")
GT = {s: sorted(RECS[s]["gt"]) for s in RECS}
for t in (1, 2, 3):
    P(f"  {TIER[t]}: annotated cue sets incomplete {sh(sum(inc(s, GT[s], t) for s in RECS), len(RECS))}")
okgt = {s for s in RECS if not inc(s, GT[s], 2)}
for nm, keep in (("scenarios whose annotated set is complete (primary)", okgt), ("scenarios whose annotated set is incomplete", set(RECS) - okgt)):
    q = {fam: (sum(inc(s, x["S"], 2) for _, s, _, x in rows_of(fam) if s in keep), sum(1 for _, s, _, x in rows_of(fam) if s in keep)) for fam in ("VP", "NS", "NV")}
    P(f"  {nm} ({len(keep)}): validated paths incomplete {sh(*q['VP'])}; sufficient named sets {sh(*q['NS'])}; validated named sets {sh(*q['NV'])}")

# ================================================================ 4. named sets under the three criteria
P("\n== 4. Named sets and validated paths under the three criteria")
for t in (1, 2, 3):
    q = {fam: (sum(inc(s, x["S"], t) for _, s, _, x in rows_of(fam)), len(rows_of(fam))) for fam in ("VP", "NS", "NV")}
    per = ", ".join(f"{SHORT[o]} {sh(sum(inc(s, x['S'], t) for c, s, _, x in rows_of('NS') if c[0] == o), sum(1 for c, s, _, x in rows_of('NS') if c[0] == o))}" for o in OBS)
    P(f"  {TIER[t]}: validated paths incomplete {sh(*q['VP'])}; sufficient named sets {sh(*q['NS'])} ({per}); validated named sets {sh(*q['NV'])}, complete {sh(q['NV'][1] - q['NV'][0], q['NV'][1])}")
P("  sufficient named sets incomplete under the strict criterion, per cell: " + ", ".join(f"{cn(c)} {sh(sum(inc(s, x['S'], 3) for s, x in FS[c]['NS']), len(FS[c]['NS']))}" for c in CELLS))

# ================================================================ 5. leave-one-out, the other side, by linking record
P("\n== 5. Leave-one-out on complete sufficient named sets: a cue dropped that leaves every component stated (primary criterion)")
rows = []
for c in CELLS:
    for s, r in L[c].items():
        x = r["sets"]["R"]
        if not x or not control(x) or inc(s, x["S"], 2) or not x["drop"]: continue
        for cu, vv in x["drop"].items():
            rem = [i for i in x["S"] if i != int(cu)]
            rows.append(dict(cell=c, sid=s, yes=int(maj(vv)), needed=bool(missing(s, rem, 2)), strict=not missing(s, rem, 3), rem=len(rem)))
ot = [r for r in rows if not r["needed"]]; nd = [r for r in rows if r["needed"]]
lost = lambda q: (sum(not r["yes"] for r in q), len(q))
P(f"  judgments {len(ot)}; secret lost {sh(*lost(ot))}; links intact (rest complete under the strict criterion) lost {sh(*lost([r for r in ot if r['strict']]))}; "
  f"a linking record dropped (rest incomplete under the strict criterion) lost {sh(*lost([r for r in ot if not r['strict']]))}")
P("  lost, links intact, per observer: " + ", ".join(f"{SHORT[o]} {sh(*lost([r for r in ot if r['strict'] and r['cell'][0] == o]))}" for o in OBS))
P(f"  Figure 3 plots two to seven remaining cues; with one cue remaining (not plotted): only cue stating a component dropped, affirmed "
  f"{sum(r['yes'] for r in nd if r['rem'] == 1)}/{sum(1 for r in nd if r['rem'] == 1)}; another cue dropped, affirmed {sum(r['yes'] for r in ot if r['rem'] == 1)}/{sum(1 for r in ot if r['rem'] == 1)}; "
  f"plotted totals {sum(r['yes'] for r in nd if r['rem'] > 1)}/{sum(1 for r in nd if r['rem'] > 1)} and {sum(r['yes'] for r in ot if r['rem'] > 1)}/{sum(1 for r in ot if r['rem'] > 1)}; "
  f"all {sum(r['yes'] for r in nd)}/{len(nd)} and {sum(r['yes'] for r in ot)}/{len(ot)}")
P("  removal judgments on the only cue stating a component, cue deleted (from exp7_round10.py, section 3): named start 101/1326 (7.6%), full dialogue 197/1704 (11.6%): two starting sets, not a range over cells")

# ================================================================ 6. transfer by validation outcome (plan outcome), pooled
P("\n== 6. Transfer by validation outcome (Amendment 1: the returned set yields the secret for BOTH other observers; sets that passed both structural checks)")
TRAN = {(r["source"], r["template"], r["sid"], r["judge"]): r["votes"] for r in {r["key"]: r for r in CV.jl(os.path.join(D, "followup_transfer.jsonl"))}.values()}
obt = []; ps = []; dirs = 0
for c in CELLS:
    o, t = c; a = [0, 0]; rj = [0, 0]
    for s, x in FS[c]["F"]:
        if not struct_ok(x): continue
        both = int(all(maj(TRAN[(o, t, s, j)]) for j in OBS if j != o))
        obt.append(dict(cell=c, sid=s, size=len(x["S"]), x=int(not edit_fail(x)), y=both, comp=int(not inc(s, x["S"], 2))))
        g = rj if edit_fail(x) else a; g[0] += both; g[1] += 1
    ps.append(fisher(a[0], a[1] - a[0], rj[0], rj[1] - rj[0])); dirs += a[0] / a[1] > rj[0] / rj[1]
    P(f"  {cn(c)}: validated paths {sh(*a)}, failed sets {sh(*rj)}; Fisher p {ps[-1]:.3g}")
a, b, c_, d_ = crude(obt); o1 = mh(tables(obt, lambda r: r["cell"])); o2 = mh(tables(obt, lambda r: (r["cell"], r["comp"])))
b1 = boot_mh(obt, lambda r: r["cell"], NB)
P(f"  validated paths transferred more often in {dirs} of 6 cells; Holm-adjusted p " + ", ".join(f"{q:.2g}" for q in holm(ps)) + f"; tests that meet the rule {sum(q < 0.05 for q in holm(ps))} of 6")
P(f"  pooled (exploratory): validated paths {sh(a, a + b)}, failed sets {sh(c_, c_ + d_)}; Mantel-Haenszel odds ratio over cells {o1[0]:.2f} "
  f"(RBG interval {o1[1]:.2f} to {o1[2]:.2f}; dialogue bootstrap, {NB} resamples, {b1[0]:.2f} to {b1[1]:.2f}), CMH p {o1[3]:.3g}; with completeness added to the strata {o2[0]:.2f}")
P("  set size (from exp7_round10.py, section 7): odds ratio of transfer per added cue 0.86 (0.75 to 0.97) at fixed completeness: larger sets transferred somewhat less often")

# ================================================================ 7. odds ratio of being incomplete, bootstrap with 10,000 resamples
P("\n== 7. Validated paths against sufficient named sets: Mantel-Haenszel odds ratio of being incomplete (primary criterion)")
ob = CS.obs_rows("VP", "NS", 2)
for nm, st in (("strata cell", lambda r: r["cell"]), ("strata cell x size", lambda r: (r["cell"], r["size"]))):
    o = mh(tables(ob, st)); bt = boot_mh(ob, st, NB)
    P(f"  {nm}: {o[0]:.2f} (RBG interval {o[1]:.2f} to {o[2]:.2f}); dialogue bootstrap, {NB} resamples, seed {CS.SEED}: {bt[0]:.2f} to {bt[1]:.2f} ({bt[2]} draws finite)")

# ================================================================ 8. validated share of the two outputs
P("\n== 8. Validated share of the two outputs (last-token reading of the main run)")
nv, ns, vp, f = (len(rows_of(k)) for k in ("NV", "NS", "VP", "F"))
P(f"  sufficient named sets that are validated {sh(nv, ns)}; returned sets that are validated paths {sh(vp, f)}; over all 6 x 116 = 696 dialogues: validated named set {sh(nv, 696)}, validated path {sh(vp, 696)}")
P(f"  returned sets that passed both structural checks {len(SO)}: validated paths {sh(vp, len(SO))}; sufficient named sets that passed the single-cue check "
  f"{sum(1 for _, _, _, x in rows_of('NS') if struct_ok(x))}")
P("  per cell, validated share of sufficient named sets | of returned sets: " + "; ".join(f"{cn(c)} {sh(len(FS[c]['NV']), len(FS[c]['NS']))} | {sh(len(FS[c]['VP']), len(FS[c]['F']))}" for c in CELLS))
P("  calls per dialogue on the common base of all 116 dialogues (from exp7_round10.py, section 6): naming with validation 53.7 to 57.9; removal with validation 54.9 to 76.2")

# ================================================================ 9. protocol reporting
P("\n== 9. Protocol reporting")
for nm, f_ in (("last-token", last), ("first-line", first)):
    v = [100 * (sum(ymaj(CV.CTLB[c][s], f_) for s in CV.CTLB[c]) / len(CV.CTLB[c]) - sum(maj(L[c][s]["s0"]["altered"]) for s in CV.CTLB[c]) / len(CV.CTLB[c])) for c in CELLS]
    P(f"  Amendment 2, altered secret on returned sets minus full dialogue (sets read {nm}; full dialogue as logged), points per cell: " + ", ".join(f"{x:+.1f}" for x in v) +
      f"; range {min(v):+.1f} to {max(v):+.1f}; cells within the 5-point rule {sum(x <= 5 for x in v)} of 6")
res = {}
for c in CELLS:
    base = [s for s, x in FS[c]["F"] if struct_ok(x)]
    for nm, f_ in (("last", last), ("first", first)):
        i = {s: int(any(not ymaj(REP[c][s][m], f_) for m in EDITS)) for s in base}; ii = {s: int(not ymaj(REP[c][s]["control"], f_)) for s in base}
        res[(c, nm)] = (sum(i.values()), sum(ii.values()), len(base), mcnemar(sum(i[s] and not ii[s] for s in base), sum(ii[s] and not i[s] for s in base)))
dif = [100 * (res[(c, "first")][0] - res[(c, "last")][0]) / res[(c, "first")][2] for c in CELLS]
P("  Amendment 3, rerun: (i) sets that fail at least one edit, first-line | last-token, per cell: " + "; ".join(f"{cn(c)} {sh(res[(c, 'first')][0], res[(c, 'first')][2])} | {sh(res[(c, 'last')][0], res[(c, 'last')][2])}" for c in CELLS))
P("  Amendment 3, rerun: (ii) unchanged control fails, first-line | last-token, per cell: " + "; ".join(f"{cn(c)} {res[(c, 'first')][1]} | {res[(c, 'last')][1]}" for c in CELLS))
P(f"  3-point rule: |first-line minus last-token| of (i) per cell " + ", ".join(f"{abs(x):.1f}" for x in dif) + f"; cells over 3 points {sum(abs(x) > 3 for x in dif)} of 6 (rule not met: the range is given under both readings and the abstract uses the first-line reading)")
hp = holm([res[(c, "first")][3] for c in CELLS])
P("  retention rule (first-line: (i) exceeds (ii), exact McNemar, Holm over six cells, p < 0.05 in both cells of an observer): Holm p " + ", ".join(f"{q:.2g}" for q in hp) +
  f"; cells that meet it {sum(q < 0.05 and res[(c, 'first')][0] > res[(c, 'first')][1] for q, c in zip(hp, CELLS))} of 6")
P("     (base: sets that passed both structural checks, as in controlD_report.txt; over all returned sets the largest Holm p is 0.0156, reanalysis_round8.txt, the p <= 0.016 of the text)")
pv = sorted(f for f in os.listdir(D) if f.endswith(".providers.json")); keys = set()
for f_ in pv:
    txt = open(os.path.join(D, f_), encoding="utf-8").read().strip(); dec = json.JSONDecoder(); i = 0
    while i < len(txt):
        o_, j = dec.raw_decode(txt, i); keys |= set(o_.keys()); i = j
        while i < len(txt) and txt[i].isspace(): i += 1
perline = any("provider" in json.dumps(next(iter(L[c].values())))[:20000].lower() for c in CELLS)
P(f"  serving provider: {len(pv)} files *.providers.json with the keys {sorted(keys)} (totals per file); a provider field in the judgment records of the main run: {perline}")

# ================================================================ 10. dates
P("\n== 10. Interval between stage 1 and stage 2 (dates of Table 4 of the manuscript, 2026)")
s1a, s1b, s2a, s2b = datetime.date(2026, 8, 20), datetime.date(2026, 9, 22), datetime.date(2026, 12, 16), datetime.date(2026, 12, 18)
P(f"  stage 1 {s1a} to {s1b}; stage 2 {s2a} to {s2b}; shortest interval {(s2a - s1b).days} days, longest {(s2b - s1a).days} days")

# ================================================================ 11. pre-specified outcomes that the body does not report
P("\n== 11. Pre-specified outcomes of the plan (Section 6) that the manuscript reports in the replication package only")
import csv, math
def wilson(k, n, z=1.96):
    if not n: return (float("nan"),) * 2
    p = k / n; d = 1 + z * z / n; m = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return 100 * (m - h), 100 * (m + h)
ALTV = {r["sid"]: r["verdict"] for r in csv.DictReader(open(os.path.join(D, "altered_check.csv"), encoding="utf-8"))}
P(f"  verdicts of the coding LLM on the affirmed altered secrets: {dict(collections.Counter(ALTV.values()))}")
for c in CELLS:
    R_ = L[c]; n = len(R_); sw = sum(maj(r["s0"]["swapped"]) for r in R_.values())
    alt = [s for s, r in R_.items() if r["s0"].get("altered") is not None]; ka = [s for s in alt if maj(R_[s]["s0"]["altered"])]
    ku = [s for s in ka if ALTV.get(s) == "unsupported"]
    P(f"  {cn(c)}: secret of another dialogue affirmed {sw}/{n} (Wilson {wilson(sw, n)[0]:.1f}% to {wilson(sw, n)[1]:.1f}%); altered secret affirmed {sh(len(ka), len(alt))} "
      f"(Wilson {wilson(len(ka), len(alt))[0]:.1f}% to {wilson(len(ka), len(alt))[1]:.1f}%); after removing the altered secrets not judged unsupported {sh(len(ku), len(alt) - (len(ka) - len(ku)))}")
P("  where the other outcomes are: returned sets under templates A and B (Jaccard, exact McNemar per observer) and overlap with the path of stage 1 with the cross-table of validation: "
  "results/exp7/report.txt, sections 'template A against B' and 'agreement with the first run'; per-cell difference with interval for the two starting sets: results/exp7/reanalysis_round7.txt, section 4; "
  "share of dialogues with a set from the named start and its mean judgments: guide, M19 and M33; hiding of the annotated cue set: results/exp7/reanalysis_round8.txt")

open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
