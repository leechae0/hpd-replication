# -*- coding: utf-8 -*-
r"""exp7_round15.py: counts for the eleventh pass (2026-12-23). No model calls; reads the stored logs of the main run and of
the validation rerun through exp7_coverage.py and exp7_coverage_size.py, and the logs of experiment 8 (results/exp8).
Writes results/exp7/reanalysis_round15.txt. The routes table (tab_routes.tex) has been written by exp7_round16.py since the twelfth pass.

  1. Three routes to a cue set over the 696 cases (six cells x 116 dialogues): naming, removal from the full dialogue,
     removal from the named set (and the combined start): sets, sufficient, validated, validated and complete,
     validated, complete and 1-minimal, calls per dialogue on a common base. Main-run logs, last-token reading.
  2. The planned test of 1-minimality (plan's base) and the same test on the base of the percentages in the text.
  3. The two starting sets of removal: direction of the difference.
  4. Validation and the decision boundary: sets that lose the secret under an edit, by the vote of the unchanged control.
  5. Bookkeeping: 694 against 696 named sets, 352 against 351, dialogues with a sufficient named set and no returned set,
     incomplete sets that passed all edits by run and reading, p of the planned edit comparison.
  6. Experiment 8: paired shares, dialogues without a per-component set, one-cue sets, calls.
Order: exp7_tables.py, exp7_round9.py, exp7_round10.py, exp7_round11.py, exp7_round12.py, exp7_round13.py, exp7_round14.py,
exp7_round15.py, exp7_round16.py, exp8_report.py, fill_tables.py.

    HPD_LANG=en python exp7_round15.py
"""
import json, os, random
from exp7_coverage import (L, CELLS, OBS, SHORT, cn, maj, control, single_ok, struct_ok, validated, one_min, edit_fail,
                           edit_fail_first, REP, EDITS, first, last, ymaj, mcnemar, fisher, D, RES)
from exp7_coverage_size import inc

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "reanalysis_round15.txt")
TAB = os.path.join(HERE, "..", "manuscript", "latex", "tables", "tab_routes.tex")
_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
pc = lambda k, n: f"{100 * k / n:.0f}%"
def holm(ps):
    o = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0.0] * len(ps); m = 0.0
    for r, i in enumerate(o):
        m = max(m, min(1.0, (len(ps) - r) * ps[i])); adj[i] = m
    return adj
comp = lambda sid, s, t=2: not inc(sid, s["S"], t)

# ================================================================ 1. three routes
P("exp7_round15 (eleventh pass). Main-run logs, last-token reading, unless a line names the validation rerun.")
P("\n== 1. Three routes to a cue set, 696 cases (six cells x 116 dialogues). R = named set, F = returned set (removal from the full dialogue),")
P("   RF = removal started from the named set (run when the named set was affirmed at the start), RF/F = RF where it exists, otherwise F.")
P("   sufficient = unchanged control passed; validated = all five checks; complete = primary criterion (strict in brackets);")
P("   calls per dialogue over all 116 dialogues of a cell: search and the five checks and two order conditions of the set, without the 1-minimality test:")
P("   R: 1 + 5 x (|S| + 6); F: 5 x (removal judgments + |S| + 6); RF: 1 + 5 x (removal judgments from the named set + |S| + 6); RF/F: RF, plus F where RF gave no set.")
KEYS = ("sets", "suf", "val", "vc", "vcs", "vc1", "vcs1", "min", "calls")
def route_rows(c):
    out = {k: dict.fromkeys(KEYS, 0) for k in ("R", "F", "RF", "RF/F")}
    for sid, r in L[c].items():
        R, F, RF = r["sets"]["R"], r["sets"]["F"], r["sets"]["RF"]
        cost = {"R": 1 + 5 * (len(R["S"]) + 6) if R else 1,
                "F": 5 * (len(r["F_log"]) + (len(F["S"]) + 6 if F else 0)),
                "RF": 1 + 5 * (len(r.get("RF_log") or {}) + (len(RF["S"]) + 6 if RF else 0))}
        cost["RF/F"] = cost["RF"] + (0 if RF else cost["F"])
        for k, s in (("R", R), ("F", F), ("RF", RF), ("RF/F", RF or F)):
            t = out[k]; t["calls"] += cost[k]
            if not s: continue
            v = validated(s)
            t["sets"] += 1; t["suf"] += control(s); t["val"] += v; t["min"] += one_min(s)
            t["vc"] += v and comp(sid, s); t["vcs"] += v and comp(sid, s, 3)
            t["vc1"] += v and comp(sid, s) and one_min(s); t["vcs1"] += v and comp(sid, s, 3) and one_min(s)
    return out
PER = {c: route_rows(c) for c in CELLS}
TOT = {k: {x: sum(PER[c][k][x] for c in CELLS) for x in KEYS} for k in ("R", "F", "RF", "RF/F")}
NAME = {"R": "naming", "F": "removal from the full dialogue", "RF": "removal from the named set", "RF/F": "removal from the named set, else from the full dialogue"}
def line(nm, t, n):
    return (f"  {nm}: sets {t['sets']}; sufficient {t['suf']}; validated {t['val']}; validated and complete {t['vc']} (strict {t['vcs']}); "
            f"validated, complete and 1-minimal {t['vc1']} (strict {t['vcs1']}); 1-minimal {t['min']}; calls per dialogue {t['calls'] / n:.1f}")
for c in CELLS:
    P(f" {cn(c)}")
    for k in NAME: P("  " + line(NAME[k], PER[c][k], 116))
P(" All cells (696 cases)")
for k in NAME:
    P("  " + line(NAME[k], TOT[k], 696) + f"; calls range over cells {min(PER[c][k]['calls'] / 116 for c in CELLS):.1f} to {max(PER[c][k]['calls'] / 116 for c in CELLS):.1f}")
ov = dict(both=0, onlyR=0, onlyF=0, b1=0, oR1=0, oF1=0)
for c in CELLS:
    for sid, r in L[c].items():
        R, F = r["sets"]["R"], r["sets"]["F"]
        a = bool(R) and validated(R) and comp(sid, R); b = bool(F) and validated(F) and comp(sid, F)
        ov["both"] += a and b; ov["onlyR"] += a and not b; ov["onlyF"] += b and not a
        a1 = a and one_min(R); b1 = b and one_min(F)
        ov["b1"] += a1 and b1; ov["oR1"] += a1 and not b1; ov["oF1"] += b1 and not a1
P(f"  validated and complete: both routes {ov['both']}, only the named set {ov['onlyR']}, only the returned set {ov['onlyF']}; "
  f"with 1-minimal also required: both {ov['b1']}, only the named set {ov['oR1']}, only the returned set {ov['oF1']}")
P("  per cell, validated and complete, naming / removal / removal from the named set: " + "; ".join(f"{PER[c]['R']['vc']}/{PER[c]['F']['vc']}/{PER[c]['RF']['vc']}" for c in CELLS))
P("  per cell, validated, complete and 1-minimal: " + "; ".join(f"{PER[c]['R']['vc1']}/{PER[c]['F']['vc1']}/{PER[c]['RF']['vc1']}" for c in CELLS))
P(f"  cells in which naming gives more validated and complete sets than removal from the full dialogue: {sum(PER[c]['R']['vc'] > PER[c]['F']['vc'] for c in CELLS)} of 6; "
  f"cells in which removal from the full dialogue gives more sets that are also 1-minimal than naming: {sum(PER[c]['F']['vc1'] > PER[c]['R']['vc1'] for c in CELLS)} of 6; "
  f"cells in which removal from the named set gives at least as many such sets as either other route: {sum(PER[c]['RF']['vc1'] >= max(PER[c]['F']['vc1'], PER[c]['R']['vc1']) for c in CELLS)} of 6")
P(f"  1-minimal among validated and complete sets: naming {sh(TOT['R']['vc1'], TOT['R']['vc'])}, removal {sh(TOT['F']['vc1'], TOT['F']['vc'])}, removal from the named set {sh(TOT['RF']['vc1'], TOT['RF']['vc'])}")
body = ""
for k, nm in (("R", "Naming"), ("F", "Removal from the full dialogue"), ("RF", "Removal from the named set"), ("RF/F", "Removal from the named set, else from the full dialogue")):
    t = TOT[k]
    lo = min(PER[c][k]['calls'] / 116 for c in CELLS); hi = max(PER[c][k]['calls'] / 116 for c in CELLS)
    body += f"{nm} & {t['suf']} & {t['val']} & {t['vc']} & {t['vc1']} & {lo:.0f} to {hi:.0f} \\\\\n"
# Since the twelfth pass exp7_round16.py writes tab_routes.tex (it adds the number of sets and their mean size).

# ================================================================ 2. minimality: two bases
P("\n== 2. 1-minimality, removal from the full dialogue against naming, exact McNemar per cell, Holm over the six cells")
P("   (a) plan's base (Claim 3a): dialogues with a returned set; a named set that is absent or not sufficient counts as not 1-minimal")
P("   (b) base of the percentages in the text: dialogues in which the returned set and the named set are both sufficient")
pa, pb, rows = [], [], []
for c in CELLS:
    A = [(r["sets"]["F"], r["sets"]["R"]) for r in L[c].values() if r["sets"]["F"]]
    b1 = sum(one_min(f) and not (bool(n) and one_min(n)) for f, n in A); c1 = sum((bool(n) and one_min(n)) and not one_min(f) for f, n in A)
    B = [(f, n) for f, n in A if n and control(f) and control(n)]
    b2 = sum(one_min(f) and not one_min(n) for f, n in B); c2 = sum(one_min(n) and not one_min(f) for f, n in B)
    pa.append(mcnemar(b1, c1)); pb.append(mcnemar(b2, c2))
    rows.append((c, len(A), b1, c1, len(B), sum(one_min(f) for f, _ in B), sum(one_min(n) for _, n in B), b2, c2))
ha, hb = holm(pa), holm(pb)
for (c, na, b1, c1, nb, f1, n1, b2, c2), p1, h1, p2, h2 in zip(rows, pa, ha, pb, hb):
    P(f"  {cn(c)}: (a) n {na}, only removal 1-minimal {b1}, only naming {c1}, p {p1:.2g}, Holm {h1:.2g} | (b) n {nb}, removal 1-minimal {sh(f1, nb)}, named {sh(n1, nb)}, "
      f"only removal {b2}, only naming {c2}, p {p2:.3g}, Holm {h2:.3g}")
P(f"  (a) significant at Holm-adjusted 0.05 in {sum(h < 0.05 for h in ha)} of 6 cells (largest adjusted p {max(ha):.2g}); (b) unadjusted p < 0.05 in {sum(p < 0.05 for p in pb)} of 6, "
  f"Holm-adjusted in {sum(h < 0.05 for h in hb)} of 6 (largest p {max(pb):.3g}, adjusted {max(hb):.3g})")
P("  ranges on base (b): removal " + f"{min(100 * r[5] / r[4] for r in rows):.0f}% to {max(100 * r[5] / r[4] for r in rows):.0f}%; named {min(100 * r[6] / r[4] for r in rows):.0f}% to {max(100 * r[6] / r[4] for r in rows):.0f}%")
red = [sum(any(maj(v) for v in r["sets"]["F"]["drop"].values()) for r in L[c].values() if r["sets"]["F"]) / sum(bool(r["sets"]["F"]) for r in L[c].values()) for c in CELLS]
P(f"  returned sets (all, per cell) that still hold a cue whose removal leaves the secret affirmed: {100 * min(red):.0f}% to {100 * max(red):.0f}%")

# ================================================================ 3. starting set: direction
P("\n== 3. Starting set of removal: share of 1-minimal sets, removal from the named set minus removal from the full dialogue")
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    import exp7_report as RP
def bdiff(pairs):                                   # the bootstrap of the planned report (exp7_report.boot_diff, seed 0, 10,000 resamples)
    return RP.boot_diff([a for a, _ in pairs], [b for _, b in pairs])
neg = exc = 0; pos2 = 0
for c in CELLS:
    A = [(int(bool(r["sets"]["RF"]) and one_min(r["sets"]["RF"])), int(one_min(r["sets"]["F"]))) for r in L[c].values() if r["sets"]["F"]]
    d = sum(a - b for a, b in A) / len(A); lo, hi = bdiff(A)
    Bo = [(int(one_min(r["sets"]["RF"])), int(one_min(r["sets"]["F"]))) for r in L[c].values() if r["sets"]["F"] and r["sets"]["RF"]]
    d2 = sum(a - b for a, b in Bo) / len(Bo)
    neg += d < 0; exc += hi < 0; pos2 += d2 > 0
    P(f"  {cn(c)}: plan's base (dialogues with a returned set, n {len(A)}; no set from the named start counts as not 1-minimal) {d:+.3f} [{lo:+.3f}, {hi:+.3f}]; "
      f"dialogues where both starts returned a set (n {len(Bo)}) {d2:+.3f}")
P(f"  plan's base: the full dialogue is ahead in {neg} of 6 cells, with an interval that excludes zero in {exc}; where both starts returned a set the named start is ahead in {pos2} of 6")
P(f"  sets from the named start that are 1-minimal: {sh(TOT['RF']['min'], TOT['RF']['sets'])}; returned sets: {sh(TOT['F']['min'], TOT['F']['sets'])}; named sets that are sufficient: {sh(TOT['R']['min'], TOT['R']['suf'])}")

# ================================================================ 4. validation and the decision boundary
P("\n== 4. Returned sets that passed both structural checks: lost the secret under at least one edit, by the vote of the unchanged control")
P("   (the sufficiency check; main-run log: 5 of 5 = unanimous, 3 or 4 = split majority)")
for lab, fail in (("validation rerun, first-line reading (base of Table 6)", lambda c, s, x: edit_fail_first(c, s)),
                  ("main-run logs, last-token reading", lambda c, s, x: edit_fail(x))):
    u = [0, 0]; m = [0, 0]; tabs = []
    for c in CELLS:
        cu = [0, 0]; cm = [0, 0]
        for s, r in L[c].items():
            x = r["sets"]["F"]
            if not x or not struct_ok(x): continue
            g = cu if x["cond"]["control"] == 5 else cm
            g[0] += fail(c, s, x); g[1] += 1
        u[0] += cu[0]; u[1] += cu[1]; m[0] += cm[0]; m[1] += cm[1]; tabs.append((cu, cm))
    P(f"  {lab}: unanimous {sh(*u)}; 3 or 4 votes {sh(*m)}; Fisher p {fisher(m[0], m[1] - m[0], u[0], u[1] - u[0]):.2g}; "
      f"all sets {sh(u[0] + m[0], u[1] + m[1])}")
    P("     per cell, unanimous: " + "; ".join(f"{a[0]}/{a[1]} ({pc(a[0], a[1])})" for a, _ in tabs) + f" (range {min(100 * a[0] / a[1] for a, _ in tabs):.0f}% to {max(100 * a[0] / a[1] for a, _ in tabs):.0f}%)")
    P("     per cell, 3 or 4 votes: " + "; ".join(f"{b[0]}/{b[1]}" for _, b in tabs))
# unanimity of every judgment that built the set: start, each removal step, unchanged control
u = [0, 0]; m = [0, 0]
for c in CELLS:
    for s, r in L[c].items():
        x = r["sets"]["F"]
        if not x or not struct_ok(x): continue
        clean = x["cond"]["control"] == 5 and all(v in (0, 5) for v in r["F_log"].values())
        g = u if clean else m; g[0] += edit_fail_first(c, s); g[1] += 1
P(f"  rerun, first-line, by whether the start, every removal judgment and the unchanged control were all unanimous (0 or 5 votes): all unanimous {sh(*u)}; some split {sh(*m)}")
P("  persistence (stage 1 sets judged again in stage 2): the logs of stage 1 and stage 2 store verdicts, not vote counts")
r1 = json.loads(open(os.path.join(RES, "logs", f"e2e_progress_{OBS[0]}_r5_mr4fix.jsonl"), encoding="utf-8").readline())
P(f"     (fields of a stage-1 record: cd = {r1['cd']}); the contrast of validated paths and failed sets within unanimously affirmed sets cannot be computed from the stored data")

# ================================================================ 5. bookkeeping
P("\n== 5. Bookkeeping")
nR = sum(bool(r["sets"]["R"]) for c in CELLS for r in L[c].values())
miss = [(cn(c), r["sid"], r.get("R_raw")) for c in CELLS for r in L[c].values() if not r["sets"]["R"]]
P(f"  named sets {nR} of 696; no named set: {miss}")
rs = lambda r: bool(r["sets"]["R"]) and control(r["sets"]["R"])
a = sum(rs(r) and comp(s, r["sets"]["R"]) for c in CELLS for s, r in L[c].items())
b = sum(bool(r["sets"]["RF"]) and comp(s, r["sets"]["R"]) for c in CELLS for s, r in L[c].items())
ab = sum(rs(r) and bool(r["sets"]["RF"]) and comp(s, r["sets"]["R"]) for c in CELLS for s, r in L[c].items())
binc = sum(bool(r["sets"]["RF"]) and comp(s, r["sets"]["R"]) and not comp(s, r["sets"]["RF"]) for c in CELLS for s, r in L[c].items())
P(f"  complete named sets: sufficient by the unchanged control {a}; affirmed at the start of removal from the named set {b}; both {ab} "
  f"(the start of removal and the unchanged control are separate judgments); of the {b}, removal returned an incomplete set in {binc}")
x1 = sum(rs(r) and not r["sets"]["F"] for c in CELLS for r in L[c].values())
x2 = sum(rs(r) and validated(r["sets"]["R"]) and not r["sets"]["F"] for c in CELLS for r in L[c].values())
x3 = sum(bool(r["sets"]["F"]) and not rs(r) for c in CELLS for r in L[c].values())
x4 = sum(bool(r["sets"]["F"]) and not rs(r) and validated(r["sets"]["F"]) for c in CELLS for r in L[c].values())
P(f"  cases with a sufficient named set and no returned set: {x1} (named set validated in {x2}); per cell " +
  ", ".join(str(sum(rs(r) and not r["sets"]["F"] for r in L[c].values())) for c in CELLS))
P(f"  cases with a returned set and no sufficient named set: {x3} (validated path in {x4}); check: 443 - {x3} + {x1} = {443 - x3 + x1} sufficient named sets")
inc_struct = [(c, s, r["sets"]["F"]) for c in CELLS for s, r in L[c].items() if r["sets"]["F"] and struct_ok(r["sets"]["F"]) and inc(s, r["sets"]["F"]["S"], 2)]
P(f"  incomplete returned sets that passed both structural checks: {len(inc_struct)}; of these passed all three edits: validation rerun, first-line reading "
  f"{sum(not edit_fail_first(c, s) for c, s, x in inc_struct)}; rerun, last-token {sum(not any(not ymaj(REP[c][s][m], last) for m in EDITS) for c, s, x in inc_struct)}; "
  f"main-run logs, last-token {sum(not edit_fail(x) for c, s, x in inc_struct)}")
# planned comparison of the edits with the unchanged control (Claim 2), exact McNemar per cell, Holm over six
def claim2(failE, failC, keep=lambda x: True):
    ps = []
    for c in CELLS:
        X = [(s, r["sets"]["F"]) for s, r in L[c].items() if r["sets"]["F"] and keep(r["sets"]["F"])]
        b_ = sum(failE(c, s, x) and not failC(c, s, x) for s, x in X); c_ = sum(failC(c, s, x) and not failE(c, s, x) for s, x in X)
        ps.append(mcnemar(b_, c_))
    return holm(ps)
h_plan = claim2(lambda c, s, x: edit_fail(x), lambda c, s, x: not control(x))
h_rer = claim2(lambda c, s, x: edit_fail_first(c, s), lambda c, s, x: not ymaj(REP[c][s]["control"], first))
h_rer2 = claim2(lambda c, s, x: edit_fail_first(c, s), lambda c, s, x: not ymaj(REP[c][s]["control"], first), struct_ok)
P(f"  edits against the unchanged control, at least one edit failed against control failed, all returned sets, Holm-adjusted p per cell: "
  f"planned analysis (main-run logs, last-token) largest {max(h_plan):.2g}; validation rerun, first-line, all returned sets largest {max(h_rer):.2g}; "
  f"rerun, first-line, sets that passed both structural checks largest {max(h_rer2):.2g}")

# ================================================================ 6. experiment 8
P("\n== 6. Experiment 8 (per-component judgment, template A, 80 dialogues), from results/exp8 and the main-run logs")
E8 = os.path.join(RES, "exp8"); tot = dict(pairs=0, wi=0, ci=0, whole=0, nocomp=0, one=0, sets=0, onlyc=0)
order = None
for o in OBS:
    recs = [json.loads(l) for l in open(os.path.join(E8, f"exp8_{o}_A.jsonl"), encoding="utf-8")]
    t = dict.fromkeys(tot, 0); ones = []
    for r in recs:
        W = L[(o, "A")][r["sid"]]["sets"]["F"]; Cs = r.get("F")
        if Cs is not None and not isinstance(Cs, list): Cs = Cs.get("S")
        t["whole"] += bool(W); t["sets"] += Cs is not None
        t["nocomp"] += bool(W) and Cs is None; t["onlyc"] += (not W) and Cs is not None
        if Cs is not None and len(Cs) == 1: t["one"] += 1; ones.append(r["sid"])
        if W and Cs is not None:
            t["pairs"] += 1; t["wi"] += inc(r["sid"], W["S"], 2); t["ci"] += inc(r["sid"], Cs, 2)
    for k in tot: tot[k] += t[k]
    P(f"  {SHORT[o]}: dialogues {len(recs)}; whole-statement sets {t['whole']}; per-component sets {t['sets']}; pairs {t['pairs']} (whole incomplete {t['wi']}, per-component incomplete {t['ci']}); "
      f"whole-statement set and no per-component set {t['nocomp']}; per-component set only {t['onlyc']}; per-component sets with one cue {t['one']} {ones}")
P(f"  pooled: whole-statement sets {tot['whole']}; per-component sets {tot['sets']}; pairs {tot['pairs']}: whole-statement incomplete {sh(tot['wi'], tot['pairs'])}, "
  f"per-component incomplete {sh(tot['ci'], tot['pairs'])}; whole-statement set and no per-component set {sh(tot['nocomp'], tot['whole'])}; one-cue per-component sets {tot['one']}")
import exp7_coverage as _cov
_sids = sorted({json.loads(l)["sid"] for o in OBS for l in open(os.path.join(E8, f"exp8_{o}_A.jsonl"), encoding="utf-8")})
_xc = [x for x in _sids if any(c.kind in "XC" for c in _cov.DEC[x])]; _t = [x for x in _sids if any(c.kind == "T" for c in _cov.DEC[x])]
P(f"  parts of the secret that the conjunction of component statements leaves out, over the {len(_sids)} sampled secrets: an unsupported or contradicted fact in {len(_xc)}, "
  f"an appended clause in {len(_t)}, either in {len(set(_xc) | set(_t))}")
P("  calls per dialogue with a returned set, share of full dialogues affirmed, strict and lexical shares: results/exp8/report.txt, sections 1 to 5")
open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
