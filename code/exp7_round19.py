# -*- coding: utf-8 -*-
"""exp7_round19.py: figures for the revision after review round 18 (2026-12-23). No model calls; reads the stored logs.
Writes results/exp7/reanalysis_round19.txt.

  1. Share of failed sets under both readings of the vote (rule of Amendment 3: both ranges are given and the abstract uses
     the first-line reading when they differ by more than 3 points in a cell). Base: returned sets that passed both
     structural checks in the main run.
  2. Edit failures of the main run that occur again in the validation rerun, per observer (last-token reading).
  3. Transfer restricted to dialogues whose secret the receiver affirms from the full dialogue.
  4. Dialogues without a returned set whose named set the observer affirms.
Run after exp7_round18.py:   HPD_LANG=en python exp7_round19.py
"""
import collections, json, os
os.environ.setdefault("HPD_LANG", "en")
from exp7_coverage import L, CELLS, SHORT, cn, maj, control, struct_ok, one_min, D
import exp7_controls_report as K
import exp7_report as R
_b = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _b.append(s)
pc = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)"
MRS = ("MR1", "MR3", "MR4")
P("exp7_round19 (after review round 18). Stored logs only.")
O = {}
for c in CELLS:
    d = collections.defaultdict(dict)
    for x in K.C[c]:
        if x["ctl"] in "AD": d[x["sid"]][x["cond"]] = x["outs"]
    O[c] = d
P("\n== 1. Failed sets, by run and reading")
G = collections.defaultdict(list); diff = []
for c in CELLS:
    base = [s for s, r in L[c].items() if r["sets"]["F"] and struct_ok(r["sets"]["F"])]
    m = sum(any(not maj(L[c][s]["sets"]["F"]["cond"][k]) for k in MRS) for s in base)
    v = {n: sum(any(not K.yes(O[c][s][k], f) for k in MRS) for s in base) for n, f in (("last", K.last), ("first", K.first))}
    for k, x in (("main", m), ("last", v["last"]), ("first", v["first"])): G[k].append(100 * x / len(base))
    diff.append(100 * (v["first"] - v["last"]) / len(base))
    P(f"  {cn(c)}: main run {pc(m, len(base))}; rerun, last token {pc(v['last'], len(base))}; rerun, first line {pc(v['first'], len(base))}; first minus last {diff[-1]:+.1f} points")
for k in ("main", "last", "first"): P(f"  range, {k}: {min(G[k]):.0f}% to {max(G[k]):.0f}%")
P(f"  cells in which the readings differ by more than 3 points: {sum(abs(x) > 3 for x in diff)} of 6")
P("\n== 2. Failed sets of the main run in the rerun, last-token reading; the count under the first-line reading, printed in Section 4.3, follows")
tot = [0, 0, 0]
for o in dict.fromkeys(c[0] for c in CELLS):
    n = same = clean = f1 = 0
    for c in [c for c in CELLS if c[0] == o]:
        for s, r in L[c].items():
            F = r["sets"]["F"]
            if not (F and struct_ok(F)): continue
            bad = [k for k in MRS if not maj(F["cond"][k])]
            if not bad: continue
            n += 1; hit = any(not K.yes(O[c][s][k], K.last) for k in bad); same += hit
            f1 += any(not K.yes(O[c][s][k], K.first) for k in bad)
            clean += hit and K.yes(O[c][s]["control"], K.last)
    P(f"  {SHORT[o]}: failed the same edit again {pc(same, n)}; and passed the control of the rerun {pc(clean, n)}; first-line reading {pc(f1, n)}")
    tot[0] += n; tot[1] += same; tot[2] += f1
P(f"  all observers: last token {pc(tot[1], tot[0])}; first line {pc(tot[2], tot[0])}")
P("\n== 3. Transfer, dialogues that the receiver affirms in full (sets that passed both structural checks)")
T = [json.loads(l) for l in open(os.path.join(D, "followup_transfer.jsonl"), encoding="utf-8")]
key = lambda o: next(c[0] for c in CELLS if c[0].replace("/", "_") == o.replace("/", "_"))
v = []
for c in CELLS:
    for j in sorted({t["judge"] for t in T if key(t["source"]) == c[0]}):
        X = [t for t in T if key(t["source"]) == c[0] and t["template"] == c[1] and t["judge"] == j]
        X = [t for t in X if L[c][t["sid"]]["sets"]["F"] and struct_ok(L[c][t["sid"]]["sets"]["F"]) and maj(L[(key(j), c[1])][t["sid"]]["s0"]["true"])]
        k = sum(maj(t["votes"]) for t in X); v.append(100 * k / len(X)); P(f"  {cn(c)} to {SHORT[key(j)]}: {pc(k, len(X))}")
P(f"  range {min(v):.0f}% to {max(v):.0f}%")
P("\n== 4. No returned set, but the named set is affirmed (unchanged control of the main run)")
a = b = 0
for c in CELLS:
    N = [r for r in L[c].values() if not r["sets"]["F"]]; k = sum(bool(r["sets"]["R"]) and control(r["sets"]["R"]) for r in N)
    a += k; b += len(N); P(f"  {cn(c)}: {pc(k, len(N))}")
P(f"  all cells: {pc(a, b)}")
P("\n== 5. After review round 20: bases of two printed shares")
x5 = []; y5 = []
for c in CELLS:
    F = [r for r in L[c].values() if r["sets"]["F"]]; k = sum(bool(r["sets"]["R"]) and one_min(r["sets"]["R"]) for r in F)
    S = [r["sets"]["F"] for r in F if struct_ok(r["sets"]["F"])]; w = sum(any(not maj(q["cond"][m]) for m in MRS + ("order", "field")) for q in S)
    x5.append(100 * k / len(F)); y5.append(100 * w / len(S))
    P(f"  {cn(c)}: named sets 1-minimal over the dialogues with a returned set {pc(k, len(F))}; returned sets that failed an edit or an order condition, of those that passed both structural checks {pc(w, len(S))}")
P(f"  ranges: {min(x5):.0f}% to {max(x5):.0f}%; {min(y5):.0f}% to {max(y5):.0f}%")
open(os.path.join(D, "reanalysis_round19.txt"), "w", encoding="utf-8").write("\n".join(_b) + "\n")
