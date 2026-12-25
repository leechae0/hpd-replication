# -*- coding: utf-8 -*-
r"""exp7_round14.py: counts for the tenth pass (2026-12-23). No model calls; reads the stored logs of the main run through
exp7_coverage.py and exp7_coverage_size.py. Writes results/exp7/reanalysis_round14.txt.

What each of the two outputs of the audit yields per dialogue (six cells x 116 dialogues = 696 cases), main-run logs,
last-token reading, primary coverage criterion (strict in brackets):
  1. validated and complete sets per output, and their overlap;
  2. removal as the fallback: the dialogues with a returned set whose named set is not sufficient;
  3. removal started from a sufficient named set.
Order: exp7_tables.py, exp7_round9.py, exp7_round10.py, exp7_round11.py, exp7_round12.py, exp7_round13.py, exp7_round14.py, fill_tables.py.

    HPD_LANG=en python exp7_round14.py
"""
import os
from exp7_coverage import L, CELLS, cn, control, validated, one_min, D
from exp7_coverage_size import inc

OUT = os.path.join(D, "reanalysis_round14.txt")
_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
rng = lambda v: f"{min(v):.0f}% to {max(v):.0f}%"
comp = lambda sid, s, t=2: not inc(sid, s["S"], t)

P("exp7_round14: what each output yields per dialogue (main-run logs, last-token reading; F = returned set, R = named set, RF = removal from the named set)")
T = dict(n=0, F=0, R=0, Rsuf=0, vF=0, vR=0, vFc=0, vRc=0, vFs=0, vRs=0, both=0, onlyF=0, onlyR=0, onlyFc=0, onlyRc=0, either=0, eitherc=0,
         fb=0, fbv=0, fbvc=0, fbvs=0, fbc=0, fb1=0, RFn=0, RFv=0, RFvc=0, RF1=0)
per = []
for c in CELLS:
    t = dict.fromkeys(T, 0)
    for sid, r in L[c].items():
        F, R, RF = r["sets"]["F"], r["sets"]["R"], r["sets"]["RF"]
        t["n"] += 1; t["F"] += bool(F); t["R"] += bool(R)
        rs = bool(R) and control(R); t["Rsuf"] += rs
        vF = bool(F) and validated(F); vR = rs and validated(R)
        t["vF"] += vF; t["vR"] += vR
        cF = vF and comp(sid, F); cR = vR and comp(sid, R)
        t["vFc"] += cF; t["vRc"] += cR
        t["vFs"] += vF and comp(sid, F, 3); t["vRs"] += vR and comp(sid, R, 3)
        t["both"] += vF and vR; t["onlyF"] += vF and not vR; t["onlyR"] += vR and not vF
        t["onlyFc"] += cF and not vR; t["onlyRc"] += cR and not vF
        t["either"] += vF or vR; t["eitherc"] += cF or cR
        if F and not rs:
            t["fb"] += 1; t["fbv"] += vF; t["fbvc"] += cF; t["fbvs"] += vF and comp(sid, F, 3); t["fbc"] += comp(sid, F); t["fb1"] += one_min(F)
        if RF:
            t["RFn"] += 1; v = validated(RF); t["RFv"] += v; t["RFvc"] += v and comp(sid, RF); t["RF1"] += one_min(RF)
    per.append(t)
    for k in T: T[k] += t[k]
def show(name, t):
    P(f"  {name}: cases {t['n']}; returned sets {t['F']}; sufficient named sets {t['Rsuf']}; validated paths {t['vF']} (complete {t['vFc']}, strict {t['vFs']}); "
      f"validated named sets {t['vR']} (complete {t['vRc']}, strict {t['vRs']})")
    P(f"      validated by both routes {t['both']}; only the path validated {t['onlyF']} (complete {t['onlyFc']}); only the named set validated {t['onlyR']} (complete {t['onlyRc']}); "
      f"a validated set by either route {sh(t['either'], t['n'])}, a complete validated set by either route {sh(t['eitherc'], t['n'])}")
    P(f"      fallback (returned set exists, named set not sufficient or absent): {sh(t['fb'], t['F'])} of the returned sets; of these validated {sh(t['fbv'], t['fb'])}, "
      f"validated and complete {sh(t['fbvc'], t['fb'])} (strict {sh(t['fbvs'], t['fb'])}), complete whether or not validated {sh(t['fbc'], t['fb'])}, 1-minimal {sh(t['fb1'], t['fb'])}")
    P(f"      removal from a sufficient named set: sets {t['RFn']}, validated {sh(t['RFv'], t['RFn'])}, validated and complete {sh(t['RFvc'], t['RFn'])}, 1-minimal {sh(t['RF1'], t['RFn'])}")
P("\n== 1 to 3. Per cell and pooled")
for c, t in zip(CELLS, per): show(cn(c), t)
show("All cells", T)
P("\n== Ranges over the six cells")
P("  fallback share of the returned sets:", rng([100 * t["fb"] / t["F"] for t in per]))
P("  fallback cases validated:", rng([100 * t["fbv"] / t["fb"] for t in per]), "; validated and complete:", rng([100 * t["fbvc"] / t["fb"] for t in per]))
P("  share validated: sufficient named sets", rng([100 * t["vR"] / t["Rsuf"] for t in per]), "; returned sets", rng([100 * t["vF"] / t["F"] for t in per]))
P(f"  pooled: validated named sets of the sufficient named sets {sh(T['vR'], T['Rsuf'])}; validated paths of the returned sets {sh(T['vF'], T['F'])}; "
  f"incomplete among validated paths with a non-sufficient named set {sh(T['fbv'] - T['fbvc'], T['fbv'])}")
open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
