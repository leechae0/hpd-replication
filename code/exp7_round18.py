# -*- coding: utf-8 -*-
r"""exp7_round18.py: counts for the fifteenth pass (2026-12-23). No model calls; reads the main-run logs through
exp7_coverage.py. The pass changed no number; it moved numbers from the prose to tables. This script writes
results/exp7/reanalysis_round18.txt and one table body:
  manuscript/latex/tables/tab_bases.tex  returned and named sets per cell on both bases (Table 6 of the manuscript)

  1. 1-minimal and validated sets per cell: returned sets as a share of the returned sets and of the 116 dialogues;
     named sets as a share of the named sets; validated named sets as a share of the sufficient named sets.
  2. Mean calls of the validation of one set (five checks and two order conditions: 5 x (size + 6)), per cell.
  3. Transfer between observers over the returned sets that passed both structural checks (base of the printed range).
Order: ... exp7_round16.py, exp9_report.py, exp7_round17.py, exp7_round18.py, exp8_report.py, fill_tables.py.

    HPD_LANG=en python exp7_round18.py
"""
import collections, json, os
from exp7_coverage import L, CELLS, SHORT, cn, maj, control, struct_ok, validated, one_min, D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "reanalysis_round18.txt")
TAB = os.path.join(HERE, "..", "manuscript", "latex", "tables")
_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
pc = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)"
rng = lambda v: f"{min(v):.0f}% to {max(v):.0f}%"
cell = lambda k, n: f"{k} ({100 * k / n:.0f}\\%)"

P("exp7_round18 (fifteenth pass). Main-run logs, last-token reading. No number of the manuscript changed in this pass.")
P("\n== 1. Returned and named sets per cell on both bases")
body = ""; R = collections.defaultdict(list)
for c in CELLS:
    n = len(L[c]); F = [r["sets"]["F"] for r in L[c].values() if r["sets"]["F"]]; N = [r["sets"]["R"] for r in L[c].values() if r["sets"]["R"]]
    f1 = sum(one_min(x) for x in F); n1 = sum(one_min(x) for x in N); fv = sum(validated(x) for x in F); nv = sum(validated(x) for x in N)
    ns = sum(control(x) for x in N)
    P(f"  {cn(c)}: dialogues {n}; returned sets {len(F)}, 1-minimal {pc(f1, len(F))} of the returned sets and {pc(f1, n)} of the dialogues, "
      f"validated {pc(fv, len(F))} and {pc(fv, n)}; named sets {len(N)}, 1-minimal {pc(n1, len(N))}, validated {pc(nv, len(N))}, "
      f"sufficient {ns}, validated among the sufficient {pc(nv, ns)}")
    for k, v in (("f1F", f1 / len(F)), ("f1D", f1 / n), ("n1", n1 / len(N)), ("fvF", fv / len(F)), ("fvD", fv / n), ("nv", nv / len(N)), ("nvS", nv / ns),
                 ("ret", len(F) / n)):
        R[k].append(100 * v)
    R["hi1"].append(f1 / n > n1 / len(N)); R["hiv"].append(nv / len(N) > fv / n)
    body += (f"{SHORT[c[0]]} & {c[1]} & {len(F)} & {cell(f1, len(F))} & {100 * f1 / n:.0f}\\% & {cell(n1, len(N))} & {cell(fv, len(F))} & {100 * fv / n:.0f}\\% & "
             f"{cell(nv, len(N))} & {cell(nv, ns)} \\\\\n")
open(os.path.join(TAB, "tab_bases.tex"), "w", encoding="utf-8").write(body)
P(f"  ranges: dialogues with a returned set {rng(R['ret'])}; 1-minimal: of the returned sets {rng(R['f1F'])}, returned sets per dialogue {rng(R['f1D'])}, "
  f"of the named sets {rng(R['n1'])} (removal higher per dialogue in {sum(R['hi1'])} of 6 cells)")
P(f"  validated: of the returned sets {rng(R['fvF'])}, returned sets per dialogue {rng(R['fvD'])}, of the named sets {rng(R['nv'])} "
  f"(naming higher per dialogue in {sum(R['hiv'])} of 6 cells), of the sufficient named sets {rng(R['nvS'])}")

P("\n== 2. Mean calls of the validation of one set, 5 x (size + 6): unchanged control, one judgment per cue, three edits, two order conditions")
a = []; b = []
for c in CELLS:
    F = [r["sets"]["F"] for r in L[c].values() if r["sets"]["F"]]; N = [r["sets"]["R"] for r in L[c].values() if r["sets"]["R"]]
    mf = sum(5 * (len(x["S"]) + 6) for x in F) / len(F); mn = sum(5 * (len(x["S"]) + 6) for x in N) / len(N); a.append(mf); b.append(mn)
    P(f"  {cn(c)}: returned sets {mf:.1f}, named sets {mn:.1f}")
P(f"  range: returned sets {min(a):.1f} to {max(a):.1f}, named sets {min(b):.1f} to {max(b):.1f}; removal from the full dialogue 45 calls (9 judgments of 5 votes);")
P(f"  removal plus validation of the returned set {45 + min(a):.0f} to {45 + max(a):.0f} calls for a dialogue with a returned set (1-minimality test not counted)")

P("\n== 3. Transfer: receiver affirms the secret from the returned set of the source cell (followup_transfer.jsonl)")
T = [json.loads(l) for l in open(os.path.join(D, "followup_transfer.jsonl"), encoding="utf-8")]
allv = []; sov = []
for c in CELLS:
    for j in sorted({t["judge"] for t in T if t["source"] == c[0]}):
        X = [t for t in T if t["source"] == c[0] and t["template"] == c[1] and t["judge"] == j and L[c][t["sid"]]["sets"]["F"]]
        so = [t for t in X if struct_ok(L[c][t["sid"]]["sets"]["F"])]
        ka = sum(maj(t["votes"]) for t in X); ks = sum(maj(t["votes"]) for t in so)
        allv.append(100 * ka / len(X)); sov.append(100 * ks / len(so))
        P(f"  {cn(c)} to {SHORT[j]}: all returned sets {pc(ka, len(X))}; sets that passed both structural checks {pc(ks, len(so))}")
P(f"  range over the 12 combinations of source cell and receiver: all returned sets {min(allv):.1f}% to {max(allv):.1f}%; "
  f"sets that passed both structural checks {min(sov):.1f}% to {max(sov):.1f}% (the printed 15% to 92%)")
open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
