# -*- coding: utf-8 -*-
"""exp7_round23.py: figures for the revision after review round 23 (2026-12-23). No model calls; reads the stored logs.
Writes results/exp7/reanalysis_round23.txt and manuscript/latex/tables/tab_routesall.tex (rows of tab_routes.tex and one route more).

  1. A fifth route: the named set where it is validated, otherwise removal from the full dialogue.
  2. Validated named sets against validated returned sets on the cases where both sets are sufficient (paired).
  3. What entity substitution changes: returned sets whose secret holds none of the replaced names, and the failures in each group.
  4. Main shares without the four scenarios whose secret concerns no person (experiment_23, 40, 70, 117).
  5. Share of cues that state a component of the secret (primary criterion), in the dialogue, the returned and the named sets.
  6. 1-minimal sets over the 116 dialogues of a cell, removal minus naming; transfer and edit-failure odds ratios with
     bootstrap intervals over the 116 scenarios.
Run after exp7_round22.py and before fill_tables.py:   HPD_LANG=en python exp7_round23.py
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
P("exp7_round23 (after review round 23). Stored logs, last-token reading, primary criterion.")
P("\n== 1. Naming if validated, else removal from the full dialogue (696 cases)")
def sets(r):
    q = r["sets"]; R, F, RF = q["R"], q["F"], q["RF"]; ok = bool(R) and validated(R)
    cR = 1 + 5 * (len(R["S"]) + 6) if R else 1; cF = 5 * (len(r["F_log"]) + (len(F["S"]) + 6 if F else 0))
    return {"N": R, "F": F, "S": RF or F, "V": R if ok else F}, cR + (0 if ok else cF)
def fl(s, z):
    if not z: return (0,) * 6
    v = validated(z); g = v and not inc(s, z["S"], 2)
    return (1, len(z["S"]), int(control(z)), int(v), int(g), int(g and one_min(z)))
T = {k: [0] * 6 for k in "NFSV"}; SC = {k: {s: [0] * 6 for s in SID} for k in "NFSV"}; calls = []
for c in CELLS:
    q = 0
    for s in SID:
        z, k = sets(L[c][s]); q += k
        for n in z:
            for i, x in enumerate(fl(s, z[n])): T[n][i] += x; SC[n][s][i] += x
    calls.append(q / 116)
t = T["V"]
P(f"  sets {t[0]}, mean size {t[1] / t[0]:.2f}, sufficient {t[2]}, validated {t[3]}, validated and complete {t[4]}, also 1-minimal {t[5]}; calls per dialogue {min(calls):.1f} to {max(calls):.1f}")
NM = {"N": "naming", "F": "removal from the full dialogue", "S": "removal from the named set, else from the full dialogue"}
for a in "NFS":
    for i, lab in ((3, "validated"), (4, "validated and complete"), (5, "validated, complete and 1-minimal")):
        P(f"  minus {NM[a]}, {lab}: {ci([SC['V'][s][i] - SC[a][s][i] for s in SID])}")
TB = os.path.join(D, "..", "..", "manuscript", "latex", "tables")
rows = open(os.path.join(TB, "tab_routes.tex"), encoding="utf-8").read().rstrip("\n")
rows += f"\nNaming where validated, else removal from the full dialogue & {t[0]} & {t[1] / t[0]:.1f} & {t[2]} & {t[3]} & {t[4]} & {t[5]} & {min(calls):.0f}--{max(calls):.0f} \\\\\n"
open(os.path.join(TB, "tab_routesall.tex"), "w", encoding="utf-8").write(rows)
u = [0] * 6
for c in CELLS:
    for s in SID:
        q = L[c][s]["sets"]; z = q["RF"] if q["RF"] and validated(q["RF"]) else (q["F"] if q["F"] and validated(q["F"]) else None)
        for i, x in enumerate(fl(s, z)): u[i] += x
P(f"  removal from the named set, else from the full dialogue where that set is not validated: validated {u[3]}, validated and complete {u[4]}, also 1-minimal {u[5]}")
P("\n== 2. Validated, cases where the named and the returned set are both sufficient")
tot = [0] * 5; d = {s: [0, 0] for s in SID}
for c in CELLS:
    n = a = b = x = y = 0
    for s in SID:
        R, F = L[c][s]["sets"]["R"], L[c][s]["sets"]["F"]
        if not (R and F and control(R) and control(F)): continue
        u, v = validated(R), validated(F); n += 1; a += u; b += v; x += u and not v; y += v and not u; d[s][0] += u - v; d[s][1] += 1
    P(f"  {cn(c)}: named {pc(a, n)}, returned {pc(b, n)}; only named {x}, only returned {y}; McNemar p {mcnemar_exact(x, y):.3g}")
    for i, k in enumerate((n, a, b, x, y)): tot[i] += k
bs = sorted(100 * sum(d[SID[k]][0] for k in w) / sum(d[SID[k]][1] for k in w) for w in draws)
P(f"  all: n {tot[0]}, named {pc(tot[1], tot[0])}, returned {pc(tot[2], tot[0])}; only named {tot[3]}, only returned {tot[4]}; difference {100 * (tot[1] - tot[2]) / tot[0]:.1f} points ({bs[249]:.1f} to {bs[9749]:.1f})")
P("\n== 3. Entity substitution on the returned sets")
g = {True: [0, 0], False: [0, 0]}; ga = {True: [0, 0], False: [0, 0]}; allr = [0, 0]
for c in CELLS:
    h = [0, 0]
    for s in SID:
        F = L[c][s]["sets"]["F"]
        if not F: continue
        z = RECS[s]["secret"]; _, mp, _ = MR.mr4_rename(line(turns_of(RECS[s], "A"), F["S"])); same = rename(z, mp) == z
        assert len(mp) == F["renamed"], (c, s, len(mp), F["renamed"])
        h[0] += same; h[1] += 1; ga[same][0] += not maj(F["cond"]["MR4"]); ga[same][1] += 1
        if struct_ok(F): g[same][0] += not maj(F["cond"]["MR4"]); g[same][1] += 1
    P(f"  {cn(c)}: secret unchanged by the edit for {pc(*h)} of the returned sets"); allr[0] += h[0]; allr[1] += h[1]
P(f"  all: {pc(*allr)}; lost the secret under substitution, all returned sets: secret unchanged {pc(*ga[True])}, secret changed {pc(*ga[False])}")
P(f"  same, returned sets that passed both structural checks: secret unchanged {pc(*g[True])}, secret changed {pc(*g[False])}")
P("\n== 4. Without the four scenarios whose secret concerns no person")
X = {"experiment_23", "experiment_40", "experiment_70", "experiment_117"}; A = [[], [], []]
for c in CELLS:
    Q = [(s, L[c][s]["sets"]) for s in SID if s not in X]
    F = [q["F"] for _, q in Q if q["F"]]; R = [q["R"] for _, q in Q if q["R"]]; S = [f for f in F if struct_ok(f)]
    A[0].append(100 * sum(map(one_min, F)) / len(F)); A[1].append(100 * sum(map(one_min, R)) / len(R))
    A[2].append(100 * sum(any(not maj(f["cond"][m]) for m in ("MR1", "MR3", "MR4")) for f in S) / len(S))
    if c == CELLS[-1]: P("  returned sets on these four, all cells:", sum(bool(L[k][s]["sets"]["F"]) for k in CELLS for s in X))
P("  returned 1-minimal %.0f%% to %.0f%%; named 1-minimal %.0f%% to %.0f%%; failed sets (main run) %.0f%% to %.0f%%" % tuple(f(a) for a in A for f in (min, max)))
P("\n== 5. Cues that state at least one component (primary criterion)")
ST = {s: {i for c in MATCHABLE[s] for i in c.msgs} for s in SID}
P(f"  all cues of the 116 dialogues: {pc(sum(len(ST[s]) for s in SID), sum(len(RECS[s]['cues']) for s in SID))}")
FAM = {"returned sets": lambda q: q["F"], "validated paths": lambda q: q["F"] if q["F"] and validated(q["F"]) else None,
       "1-minimal returned sets": lambda q: q["F"] if q["F"] and one_min(q["F"]) else None,
       "sufficient named sets": lambda q: q["R"] if q["R"] and control(q["R"]) else None,
       "sets from the named start, else full": lambda q: q["RF"] or q["F"]}
for n, f in FAM.items():
    a = b = base = 0; rg = []
    for c in CELLS:
        x = y = 0
        for s in SID:
            z = f(L[c][s]["sets"])
            if z: x += len(ST[s] & set(z["S"])); y += len(z["S"]); base += len(z["S"]) * len(ST[s]) / len(RECS[s]["cues"])
        a += x; b += y; rg.append(100 * x / y)
    P(f"  {n}: {pc(a, b)}, cells {min(rg):.0f}% to {max(rg):.0f}%; random cues of the same number from the same dialogues {100 * base / b:.1f}%")
P("\n== 6. Paired difference in 1-minimal sets over all 116 dialogues, and scenario bootstrap of two odds ratios")
for c in CELLS:
    e = []
    for s in SID:
        q = L[c][s]["sets"]; e.append(bool(q["F"] and one_min(q["F"])) - bool(q["R"] and one_min(q["R"])))
    b = sorted(sum(e[k] for k in w) for w in draws)
    P(f"  {cn(c)}: returned minus named {100 * sum(e) / 116:.0f} points ({100 * b[249] / 116:.0f} to {100 * b[9749] / 116:.0f})")
import json, collections
def mhor(T):
    a = b = 0.0
    for w, x, y, z in T:
        n = w + x + y + z
        if n: a += w * z / n; b += x * y / n
    return a / b if b else float("inf")
def boot(rows, reps=4000):
    by = collections.defaultdict(list); keys = sorted({k for _, k, _, _ in rows})
    for sid, k, x, y in rows: by[sid].append((k, (0 if y else 1) if x else (2 if y else 3)))
    def est(w):
        T = {k: [0] * 4 for k in keys}
        for i in w:
            for k, j in by.get(SID[i], ()): T[k][j] += 1
        return mhor(T.values())
    b = sorted(est(w) for w in draws[:reps]); return f"{est(range(len(SID))):.2f} ({b[int(.025 * reps)]:.2f} to {b[int(.975 * reps)]:.2f})"
R_ = []
for r in {x["key"]: x for x in map(json.loads, open(os.path.join(D, "followup_transfer.jsonl"), encoding="utf-8"))}.values():
    c = (r["source"], r["template"]); z = L[c][r["sid"]]["sets"]["F"]
    if z and struct_ok(z): R_.append((r["sid"], (c, r["judge"]), not inc(r["sid"], z["S"], 2), maj(r["votes"])))
P(f"  transfer, complete against incomplete sets, strata source cell by receiver, {len(R_)} judgments: {boot(R_)}")
for t, lab in ((2, "primary"), (3, "strict")):
    X_ = [(s, c, not inc(s, z["S"], t), any(not maj(z["cond"][m]) for m in ("MR1", "MR3", "MR4"))) for c in CELLS for s in SID for z in [L[c][s]["sets"]["F"]] if z and struct_ok(z)]
    P(f"  lost under an edit, complete against incomplete sets, strata cell, {lab} criterion: {boot(X_)}")
open(os.path.join(D, "reanalysis_round23.txt"), "w", encoding="utf-8").write("\n".join(_b) + "\n")
