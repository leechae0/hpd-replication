# -*- coding: utf-8 -*-
r"""exp7_tables.py: LaTeX table bodies for the manuscript from results/exp7 (no model calls).
Writes manuscript/latex/tables/tab_*.tex and prints the ranges quoted in the text."""
import json, os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import exp7_report as R
from export_records import load_records

OUT = os.path.join(R.HERE, "..", "manuscript", "latex", "tables"); os.makedirs(OUT, exist_ok=True)
NAME = {R.OBS[0]: "GPT-4o-mini", R.OBS[1]: "Qwen3.6-27B", R.OBS[2]: "Gemini 2.5 Flash-Lite"}
GT = {r["sid"]: r["gt"] for r in load_records()}
CELLS = [(o, t) for o in R.OBS for t in "AB"]
L = {c: R.load(*c) for c in CELLS}
C = {c: R.cell(L[c]) for c in CELLS}
for c in CELLS:                                   # exact means (one rounding only)
    for k in ("F", "R", "RF"):
        X = [r["sets"][k]["S"] for r in L[c].values() if r["sets"][k]]
        C[c][k]["size"] = sum(map(len, X)) / len(X)
    J = [len(r["RF_log"]) for r in L[c].values() if r["sets"]["RF"]]
    C[c]["rf_j"] = sum(J) / len(J)
pct = lambda k, n: f"{k} ({100 * k / n:.0f}\\%)" if n else "--"
rows = lambda body, name: open(os.path.join(OUT, name), "w").write(body)
head = lambda c: f"{NAME[c[0]]} & {c[1]}"

# Table: sanity checks and returned sets (Table 5 of the manuscript)
b = ""
for c in CELLS:
    x = C[c]; F = x["F_by_sid"]
    jac = sum(R.jacc(F[s], GT[s]) for s in F) / len(F)
    jall = sum(R.jacc(range(8), GT[s]) for s in F) / len(F)          # all eight cues against the annotation
    b += (f"{head(c)} & {x['s0_true'][0]} & {x['s0_swapped'][0]} & {x['s0_altered'][0]} & "
          f"{x['F']['defined']} & {x['F']['size']:.1f} & {jac:.2f} & {jall:.2f} \\\\\n")
    x["jac"] = jac
rows(b, "tab_controls.tex")

# Table: structural checks, order conditions and validated paths (Table 8). Third pass (round 7): a column with the
# validated paths under the first-line reading is added. It uses the stored outputs of the validation rerun
# (controls_*.jsonl, ctl A and D): both structural checks as logged in the main run, the three edits read on the first line.
import re as _re
def _first_yes(outs):
    def one(o):
        ls = [l for l in o.splitlines() if l.strip()]; m = _re.findall(r"\b(YES|NO)\b", ls[0].upper()) if ls else []
        return int(bool(m) and m[0] == "YES")
    return sum(map(one, outs)) * 2 >= 5
def first_line_validated(c):
    rep = {}
    for l in open(os.path.join(R.D, f"controls_{c[0]}_{c[1]}.jsonl"), encoding="utf-8"):
        x = json.loads(l)
        if x["ctl"] in "AD": rep.setdefault(x["sid"], {})[x["cond"]] = x["outs"]
    return sum(R.control(r["sets"]["F"]) and R.single_ok(r["sets"]["F"]) and all(_first_yes(rep[s][m]) for m in R.INV3)
               for s, r in L[c].items() if r["sets"]["F"])
def order_p(c, k):                                 # order condition against the unchanged control, exact McNemar
    X = [r["sets"]["F"] for r in L[c].values() if r["sets"]["F"]]
    return R.mcnemar(sum((not R.yes(x["cond"][k])) and R.control(x) for x in X),
                     sum(R.yes(x["cond"][k]) and not R.control(x) for x in X))
STAR = {k: dict(zip(CELLS, R.holm([order_p(c, k) for c in CELLS]))) for k in ("order", "field")}
b = ""
for c in CELLS:
    f = C[c]["F"]; n = f["defined"]
    X = [r["sets"]["F"] for r in L[c].values() if r["sets"]["F"]]
    vo = sum(R.validated(x) and (not R.yes(x["cond"]["order"]) or not R.yes(x["cond"]["field"])) for x in X)
    st = lambda k: "*" if STAR[k][c] < 0.05 else ""
    b += (f"{head(c)} & {n} & {n - f['control']} & {n - f['order']}{st('order')} & {n - f['field']}{st('field')} & "
          f"{pct(f['validated'], n)} & {first_line_validated(c)} & {vo} \\\\\n")
rows(b, "tab_validation.tex")

# Tenth pass: one table for sanity checks, and returned sets (Table 4 of the manuscript). It replaces
# tab_controls.tex and tab_validation.tex in the body; both files are still written for the replication guide.
b = ""
for c in CELLS:
    x = C[c]
    b += (f"{head(c)} & {x['s0_true'][0]} & {x['s0_swapped'][0]} & {x['s0_altered'][0]} & "
          f"{x['F']['defined']} & {x['F']['size']:.1f} & {x['jac']:.2f} \\\\\n")   # sixteenth pass: the column "Validated paths" left the table; the same values are in tab_bases.tex. Fourteenth pass: the column of the rerun under the first-line reading left the body (guide, M91)
rows(b, "tab_setsval.tex")

# Table: named set, returned set, removal from the named set and combined start. Third pass (round 7): two columns for the
# combined start (removal from the named set when the named set is sufficient, otherwise from the full dialogue) are added.
# Fourth pass (round 8): one column with the 1-minimal sets of removal from the named set alone (RF) is added.
b = ""
for c in CELLS:
    x = C[c]
    pick = [r["sets"]["RF"] or r["sets"]["F"] for r in L[c].values()]
    b += (f"{head(c)} & {x['R']['control']} & {x['R']['one_min']} & {x['R']['validated']} & "
          f"{x['F']['control']} & {x['F']['one_min']} & {x['F']['validated']} & "
          f"{x['RF']['one_min']} & "
          f"{sum(bool(p) and R.one_min(p) for p in pick)} & {sum(bool(p) and R.validated(p) for p in pick)} \\\\\n")
rows(b, "tab_sets.tex")

rng = lambda v: f"{min(v):.0f}% to {max(v):.0f}%"
F = [C[c]["F"] for c in CELLS]; Rr = [C[c]["R"] for c in CELLS]; RF = [C[c]["RF"] for c in CELLS]
print("F returned", [f["defined"] for f in F], rng([100 * f["defined"] / 116 for f in F]))
print("size F", [f["size"] for f in F], "jaccard gt", [round(C[c]["jac"], 2) for c in CELLS])
print("struct ok share of F", rng([100 * f["struct_ok"] / f["defined"] for f in F]))
print("inv3 fail of struct ok", rng([100 * f["struct_ok_inv3_fail"] / f["struct_ok"] for f in F]))
print("inv5 fail of struct ok", rng([100 * f["struct_ok_inv5_fail"] / f["struct_ok"] for f in F]))
print("control fail of F", [f["defined"] - f["control"] for f in F], rng([100 * (f["defined"] - f["control"]) / f["defined"] for f in F]))
print("validated of F", rng([100 * f["validated"] / f["defined"] for f in F]), [f["validated"] for f in F])
print("1-min of defined: R", rng([100 * r["one_min"] / r["defined"] for r in Rr]), "F", rng([100 * f["one_min"] / f["defined"] for f in F]),
      "RF", rng([100 * r["one_min"] / r["defined"] for r in RF]))
print("R sufficient", rng([100 * r["control"] / r["defined"] for r in Rr]))
print("1-min per 116: F", [f["one_min"] for f in F], "RF", [r["one_min"] for r in RF], "R", [r["one_min"] for r in Rr])
print("validated per 116: F", [f["validated"] for f in F], "RF", [r["validated"] for r in RF], "R", [r["validated"] for r in Rr])
print("rand residual F", rng([100 * f["rand"] / f["rand_n"] for f in F]), "hide F", [f["hide"] for f in F])
# why F fails 1-minimality; redundancy
for c in CELLS:
    X = [r["sets"]["F"] for r in L[c].values() if r["sets"]["F"]]
    nc = sum(not R.control(x) for x in X); red = sum(any(R.yes(v) for v in x["drop"].values()) for x in X)
    both = sum((not R.control(x)) and any(R.yes(v) for v in x["drop"].values()) for x in X)
    one = sum(sum(R.yes(v) for v in x["drop"].values()) == 1 for x in X)
    print(c, "F not 1-min:", len(X) - sum(map(R.one_min, X)), "control lost", nc, "redundant cue", red, "both", both, "exactly one redundant", one)
# true-secret affirmation vs F defined
print("true affirmed", [C[c]["s0_true"][0] for c in CELLS])
print("RF judgments when a set is returned", [round(C[c]["rf_j"], 1) for c in CELLS])
print("three ways (named / returned / removal from named): sets", [(C[c]["R"]["defined"], C[c]["F"]["defined"], C[c]["RF"]["defined"]) for c in CELLS])
print("  mean size", [(round(C[c]["R"]["size"], 1), round(C[c]["F"]["size"], 1), round(C[c]["RF"]["size"], 1)) for c in CELLS])
print("  sufficient", [(C[c]["R"]["control"], C[c]["F"]["control"], C[c]["RF"]["control"]) for c in CELLS])
print("  1-minimal", [(C[c]["R"]["one_min"], C[c]["F"]["one_min"], C[c]["RF"]["one_min"]) for c in CELLS])
print("  validated", [(C[c]["R"]["validated"], C[c]["F"]["validated"], C[c]["RF"]["validated"]) for c in CELLS])
for c in CELLS:
    X = [r["sets"]["F"] for r in L[c].values() if r["sets"]["F"]]
    print(c, "order or field fails", sum(not R.yes(x["cond"]["order"]) or not R.yes(x["cond"]["field"]) for x in X))
