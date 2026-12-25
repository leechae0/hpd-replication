# -*- coding: utf-8 -*-
"""exp7_round25.py: the routes of Table 8 under every coverage criterion (after review round 25). No model calls; stored logs.
Writes results/exp7/reanalysis_round25.txt. Criteria: record-value match (T0, uses no LLM coding), lexical (T1), primary (T2), strict (T3),
and none (validated, and validated and 1-minimal). Intervals: bootstrap over the 116 scenarios.
Run after exp7_round23.py:   HPD_LANG=en python exp7_round25.py
"""
import os, random
os.environ.setdefault("HPD_LANG", "en")
import mr_nlp as MR
from export_records import turns_of
from exp7_unified import line, rename
from exp7_coverage import L, CELLS, RECS, MATCHABLE, cn, maj, control, struct_ok, validated, one_min, D, mcnemar as mcnemar_exact
from exp7_coverage_size import inc
_b = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _b.append(s)
pc = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)"
SID = sorted(L[CELLS[0]]); rng = random.Random(20261223)
draws = [[rng.randrange(len(SID)) for _ in SID] for _ in range(10000)]
def ci(d):
    bs = sorted(sum(d[k] for k in w) for w in draws); return f"{sum(d):+d} ({bs[249]:+d} to {bs[9749]:+d})"
from exp7_coverage import missing
P("exp7_round25 (after review round 25). Stored logs, last-token reading; 696 cases.")
def sets(r):
    q = r["sets"]; R, F, RF = q["R"], q["F"], q["RF"]; ok = bool(R) and validated(R)
    cR = 1 + 5 * (len(R["S"]) + 6) if R else 1; cF = 5 * (len(r["F_log"]) + (len(F["S"]) + 6 if F else 0))
    return {"N": R, "F": F, "S": RF or F, "V": R if ok else F}, cR + (0 if ok else cF)
NM = {"N": "naming", "F": "removal alone", "S": "removal from the named set, else full", "V": "naming if validated, else removal"}
CR = {None: "no coverage criterion", 0: "record-value match, no LLM coding (T0)", 1: "lexical (T1)", 2: "primary (T2)", 3: "strict (T3)"}
Z = {(c, s): sets(L[c][s])[0] for c in CELLS for s in SID}
for t, lab in CR.items():
    P(f"\n== {lab}")
    for m, ml in ((0, "validated and complete"), (1, "validated, complete and 1-minimal")):
        SC = {n: {s: 0 for s in SID} for n in NM}; per = {n: {c: 0 for c in CELLS} for n in NM}
        for (c, s), z in Z.items():
            for n in NM:
                x = z[n]; g = bool(x) and validated(x) and (t is None or not missing(s, x["S"], t)) and (not m or one_min(x))
                SC[n][s] += g; per[n][c] += g
        P(f"  {ml}: " + "; ".join(f"{NM[n]} {pc(sum(SC[n].values()), 696)}" for n in NM))
        P("    per cell: " + "; ".join(f"{NM[n]} " + " ".join(str(per[n][c]) for c in CELLS) for n in NM))
        b = "S" if m else "V"
        P(f"    {NM[b]} minus: " + "; ".join(f"{NM[n]} {ci([SC[b][s] - SC[n][s] for s in SID])}" for n in NM if n != b))
P("\n== Table 8: validated and 1-minimal, whatever the coverage (column added to tab_routesall.tex)")
v1 = [sum(bool(f(L[c][s]["sets"], Z[c, s])) and validated(f(L[c][s]["sets"], Z[c, s])) and one_min(f(L[c][s]["sets"], Z[c, s])) for c in CELLS for s in SID)
      for f in (lambda q, z: z["N"], lambda q, z: z["F"], lambda q, z: q["RF"], lambda q, z: z["S"], lambda q, z: z["V"])]
P("  rows of Table 8:", v1)
TB = os.path.join(D, "..", "..", "manuscript", "latex", "tables", "tab_routesall.tex")
rows = [x.split(" & ") for x in open(TB, encoding="utf-8").read().strip().split("\n")]
for x, k in zip(rows, v1):
    if len(x) == 8: x.insert(5, str(k))
    assert len(x) == 9 and x[5] == str(k)
open(TB, "w", encoding="utf-8").write("\n".join(" & ".join(x) for x in rows) + "\n")
RD = os.path.join(os.path.dirname(TB), "tab_routediff.tex"); q = open(RD, encoding="utf-8").read()
open(RD, "w", encoding="utf-8").write(q.replace("multicolumn{5}", "multicolumn{6}"))
u = [0] * 4
for c in CELLS:
    for s in SID:
        q = L[c][s]["sets"]; z = q["RF"] if q["RF"] and validated(q["RF"]) else (q["F"] if q["F"] and validated(q["F"]) else None)
        if z: m = one_min(z); g = not missing(s, z["S"], 2); u = [u[0] + 1, u[1] + m, u[2] + g, u[3] + (m and g)]
P("  fourth row with a fallback also where its set is not validated: validated, 1-minimal, complete, both:", u)
P("\n== 1-minimal shares if a leave-one-out judgment with two YES votes of five counted as affirmed (bound for false denials)")
for n, k in (("returned", "F"), ("named", "R")):
    a = []; b = []
    for c in CELLS:
        x = [L[c][s]["sets"][k] for s in SID if L[c][s]["sets"][k]]
        a.append(100 * sum(map(one_min, x)) / len(x)); b.append(100 * sum(one_min(z) and all(v < 2 for v in z["drop"].values()) for z in x) / len(x))
    P(f"  {n}: as printed " + ", ".join(f"{v:.0f}%" for v in a) + "; bound " + ", ".join(f"{v:.0f}%" for v in b))
P("\n== Similarity of returned sets: one observer under two templates minus two observers under one template")
J = lambda a, b: len(set(a) & set(b)) / len(set(a) | set(b))
OB = sorted({c[0] for c in CELLS}); W = {}; B = {}
for s in SID:
    g = {c: L[c][s]["sets"]["F"]["S"] for c in CELLS if L[c][s]["sets"]["F"]}
    W[s] = [J(g[o, "A"], g[o, "B"]) for o in OB if (o, "A") in g and (o, "B") in g]
    B[s] = [J(g[a, t], g[b, t]) for t in "AB" for k, a in enumerate(OB) for b in OB[k + 1:] if (a, t) in g and (b, t) in g]
def df(ix):
    w = [x for k in ix for x in W[SID[k]]]; b = [x for k in ix for x in B[SID[k]]]; return sum(w) / len(w) - sum(b) / len(b)
bs = sorted(df(w) for w in draws); al = range(len(SID))
P(f"  mean within observer {sum(map(sum, W.values())) / sum(map(len, W.values())):.3f}, between observers {sum(map(sum, B.values())) / sum(map(len, B.values())):.3f}; difference {df(al):.3f} ({bs[249]:.3f} to {bs[9749]:.3f}), bootstrap over scenarios")
open(os.path.join(D, "reanalysis_round25.txt"), "w", encoding="utf-8").write("\n".join(_b) + "\n")
