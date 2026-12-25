# -*- coding: utf-8 -*-
"""Analysis of Control D (Amendment 3): all sets F judged again with stored outputs (Controls A and D together).
No model calls. Output: results/exp7/controlD_report.txt. Definitions are those of Amendment 3."""
import os
os.environ.setdefault("HPD_LANG", "en")
import json, collections
import exp7_report as R
import exp7_controls_report as K  # reuses the two readings; prints the Amendment 2 report first
print("\n\n===== CONTROL D (Amendment 3) =====")
MRS = ("MR1", "MR3", "MR4"); res = {}
for c in K.CELLS:
    d = collections.defaultdict(dict)
    for x in K.C[c]:
        if x["ctl"] in "AD": d[x["sid"]][x["cond"]] = x["outs"]
    allF = [s for s, r in K.L[c].items() if r["sets"]["F"]]
    assert set(d) == set(allF) and all(len(v) == 4 for v in d.values()), c
    base = [s for s in allF if R.control(K.L[c][s]["sets"]["F"]) and R.single_ok(K.L[c][s]["sets"]["F"])]
    run = sum(R.inv_fail(K.L[c][s]["sets"]["F"]) for s in base)
    print(f"{c[0][:6]} {c[1]}: sets F {len(allF)}; structurally valid in the unified run {len(base)}; unified run: fail at least one transformation {K.sh(run, len(base))}")
    for name, f in (("last", K.last), ("first", K.first)):
        y = {s: {m: K.yes(d[s][m], f) for m in ("control",) + MRS} for s in base}
        i = {s: int(any(not y[s][m] for m in MRS)) for s in base}; ii = {s: int(not y[s]["control"]) for s in base}
        b10 = sum(i[s] and not ii[s] for s in base); b01 = sum(ii[s] and not i[s] for s in base); p = R.mcnemar(b10, b01)
        per = ", ".join(f"{m} {sum(not y[s][m] for s in base)} (p vs control {R.mcnemar(sum((not y[s][m]) and y[s]['control'] for s in base), sum(y[s][m] and not y[s]['control'] for s in base)):.3g})" for m in MRS)
        both = sum(i[s] and not ii[s] for s in base)
        print(f"   {name:5s}: (i) fail at least one {K.sh(sum(i.values()), len(base))}; (ii) control fails {K.sh(sum(ii.values()), len(base))}; only (i) {b10}, only (ii) {b01}, McNemar p {p:.3g}; per transformation: {per}")
        res[(c, name)] = (sum(i.values()), len(base), p)
    agree = sum(K.yes(d[s][m]) == R.yes(K.L[c][s]["sets"]["F"]["cond"][m]) for s in base for m in ("control",) + MRS)
    print(f"   (iii) same majority as the unified run (reading of the run): {K.sh(agree, 4 * len(base))}")
    emp = sum(not o.strip() for s in d for v in d[s].values() for o in v); print(f"   empty outputs {emp}")
for name in ("last", "first"):
    adj = R.holm([res[(c, name)][2] for c in K.CELLS]); print(f"Holm over six cells, {name}: " + ", ".join(f"{a:.3g}" for a in adj))
print("difference (i) first minus last, points: " + ", ".join(f"{100 * (res[(c, 'first')][0] - res[(c, 'last')][0]) / res[(c, 'first')][1]:+.1f}" for c in K.CELLS))
# ---- added 2026-12-22 (second rewriting pass): each check alone against the unchanged control of the repeat,
# first-line reading, sets that passed both structural checks in the unified run; Holm over the eighteen tests.
# Second line of each cell: the same without the nine scenarios in which entity substitution leaves part of a name.
NINE = {f"experiment_{i}" for i in (7, 11, 27, 46, 56, 85, 101, 105, 118)}
print("\n===== Each check alone against the unchanged control (first-line reading), Holm over 18 tests =====")
for drop in (False, True):
    rows = []
    for c in K.CELLS:
        d = collections.defaultdict(dict)
        for x in K.C[c]:
            if x["ctl"] in "AD": d[x["sid"]][x["cond"]] = x["outs"]
        base = [s for s, r in K.L[c].items() if r["sets"]["F"] and R.control(r["sets"]["F"]) and R.single_ok(r["sets"]["F"]) and not (drop and s in NINE)]
        y = {s: {m: K.yes(d[s][m], K.first) for m in ("control",) + MRS} for s in base}
        for m in MRS:
            b = sum((not y[s][m]) and y[s]["control"] for s in base); cc = sum(y[s][m] and not y[s]["control"] for s in base)
            rows.append((c, m, len(base), sum(not y[s]["control"] for s in base), sum(not y[s][m] for s in base), b, cc, R.mcnemar(b, cc)))
    adj = R.holm([r[-1] for r in rows])
    print("all scenarios" if not drop else "without the nine scenarios")
    for r, a in zip(rows, adj):
        print(f"  {r[0][0][:6]} {r[0][1]} {r[1]}: n {r[2]}, control fails {r[3]}, check fails {r[4]} (only check {r[5]}, only control {r[6]}), p {r[7]:.3g}, Holm18 {a:.3g}{' *' if a < 0.05 else ''}")
