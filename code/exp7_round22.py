# -*- coding: utf-8 -*-
"""exp7_round22.py: figures for the revision after review round 22 (2026-12-23). No model calls; reads the stored logs.
Writes results/exp7/reanalysis_round22.txt.

  1. Overlap (Jaccard) of the returned sets of two observers on the same dialogue, and of one observer under the two templates.
  2. Wilson 95% intervals (Section 5 of the plan) of the main shares, per cell.
  3. The recommended route (removal from the named set, else from the full dialogue) against the two single routes: differences
     of counts over the 696 cases, bootstrap over the 116 scenarios (10,000 resamples).
Run after exp10_report.py:   HPD_LANG=en python exp7_round22.py
"""
import json, os, random
os.environ.setdefault("HPD_LANG", "en")
from exp7_coverage import L, CELLS, SHORT, cn, maj, struct_ok, validated, one_min, D
from exp7_coverage_size import inc
from exp7_controls_report import yes, first, C
MRS = ("MR1", "MR3", "MR4"); _b = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _b.append(s)
def wil(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n; m = p + z * z / (2 * n); h = z * ((p * (1 - p) + z * z / (4 * n)) / n) ** .5
    return f"{k}/{n} ({100 * p:.0f}%; {100 * (m - h) / d:.0f} to {100 * (m + h) / d:.0f})"
F = {c: {s: set(r["sets"]["F"]["S"]) for s, r in L[c].items() if r["sets"]["F"]} for c in CELLS}
jac = lambda a, b: len(a & b) / len(a | b)
def pair(c, d):
    k = F[c].keys() & F[d].keys(); v = [jac(F[c][s], F[d][s]) for s in k]
    return sum(v) / len(v), len(v), sum(x == 1 for x in v)
P("exp7_round22 (after review round 22). Stored logs only.")
P("\n== 1. Mean Jaccard similarity of returned sets, dialogues where both exist")
A, B = [], []
for t in "AB":
    X = [c for c in CELLS if c[1] == t]
    for i in range(3):
        for j in range(i + 1, 3):
            m, n, e = pair(X[i], X[j]); A.append(m); P(f"  {cn(X[i])} against {cn(X[j])}: {m:.2f} (n {n}, identical {e})")
for c in CELLS:
    if c[1] == "A":
        m, n, e = pair(c, (c[0], "B")); B.append(m); P(f"  {SHORT[c[0]]}, template A against B: {m:.2f} (n {n}, identical {e})")
P(f"  two observers {min(A):.2f} to {max(A):.2f}; one observer, two templates {min(B):.2f} to {max(B):.2f}")
P("\n== 2. Wilson 95% intervals per cell")
E = {c: {} for c in CELLS}
for c in CELLS:
    for x in C[c]:
        if x["ctl"] in "AD": E[c].setdefault(x["sid"], {})[x["cond"]] = x["outs"]
Q = {}
for c in CELLS:
    R = [r["sets"]["R"] for r in L[c].values() if r["sets"]["R"]]; S = [r["sets"]["F"] for r in L[c].values() if r["sets"]["F"]]
    ok = [s for s, r in L[c].items() if r["sets"]["F"] and struct_ok(r["sets"]["F"])]
    f1 = sum(any(not maj(L[c][s]["sets"]["F"]["cond"][m]) for m in MRS) for s in ok)
    f2 = sum(any(not yes(E[c][s][m], first) for m in MRS) for s in ok)
    P(f"  {cn(c)}: returned 1-minimal {wil(sum(map(one_min, S)), len(S))}; named 1-minimal {wil(sum(map(one_min, R)), len(R))}; "
      f"failed, main run {wil(f1, len(ok))}; failed, rerun (first line) {wil(f2, len(ok))}; validated {wil(sum(map(validated, S)), len(S))}")
P("\n== 3. Differences of counts over the 696 cases, with bootstrap intervals over scenarios")
def y(c, s, k):
    q = L[c][s]["sets"]; z = {"F": q["F"], "R": q["R"], "RF/F": q["RF"] or q["F"]}[k]
    if not z: return (0, 0, 0, 0)
    v = validated(z); g = v and not inc(s, z["S"], 2)
    return (int(v), int(g), int(g and one_min(z)), int(one_min(z)))
SID = sorted({s for c in CELLS for s in L[c]}); rng = random.Random(20261223)
draws = [[rng.randrange(len(SID)) for _ in SID] for _ in range(10000)]
for a, b, nm in (("RF/F", "F", "recommended route minus removal from the full dialogue"), ("RF/F", "R", "recommended route minus naming")):
    for i, lab in enumerate(("validated", "validated and complete", "validated, complete and 1-minimal", "1-minimal")):
        d = [sum(y(c, s, a)[i] - y(c, s, b)[i] for c in CELLS if s in L[c]) for s in SID]
        bs = sorted(sum(d[k] for k in w) for w in draws)
        P(f"  {nm}, {lab}: {sum(d):+d} ({bs[249]:+d} to {bs[9749]:+d})")
open(os.path.join(D, "reanalysis_round22.txt"), "w", encoding="utf-8").write("\n".join(_b) + "\n")
