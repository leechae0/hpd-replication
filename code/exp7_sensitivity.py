# -*- coding: utf-8 -*-
"""exp7_sensitivity.py: the two main comparisons of the unified run without the 12 scenarios whose
benchmark secret the induction audit marked as not supported by the records. No model calls."""
import csv, io, contextlib, os
with contextlib.redirect_stdout(io.StringIO()):
    import exp7_report as R
SHEET = os.path.join(R.HERE, "..", "results", "induction", "annotation_sheet.csv")
bad = {r["sid"] for r in csv.DictReader(open(SHEET, encoding="utf-8-sig")) if "benchmark-label-inconsistent" in (r.get("note") or "")}
print("excluded scenarios:", len(bad))
p2, p3 = [], []
for o in R.OBS:
    for t in "AB":
        L = {s: r for s, r in R.load(o, t).items() if s not in bad}; c = R.cell(L); f = c["F"]
        p2.append(c["c2"]["p"]); p3.append(c["c3a"]["F_vs_R_p"])
        print(f"{o} {t}: n {len(L)} F {f['defined']} structurally valid {f['struct_ok']} fail invariance {f['struct_ok_inv3_fail']} "
              f"({100 * f['struct_ok_inv3_fail'] / f['struct_ok']:.0f}%) control fail {f['defined'] - f['control']} "
              f"c2 {c['c2']['inv_only']}/{c['c2']['control_only']}; 1-min R {c['R']['one_min']}/{c['R']['defined']} "
              f"F {f['one_min']}/{f['defined']} F vs R {c['c3a']['F_vs_R']}")
print("Holm c2", [f"{x:.2g}" for x in R.holm(p2)]); print("Holm F vs R", [f"{x:.2g}" for x in R.holm(p3)])
