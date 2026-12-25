# -*- coding: utf-8 -*-
r"""exp7_round12.py: figures and one table that the eighth pass (2026-12-23) adds to the text. No model calls.

Reads the stored logs through exp7_coverage.py and exp7_coverage_size.py, as exp7_round10.py and exp7_round11.py do. Writes
  results/exp7/reanalysis_round12.txt
(the table body tab_editcomp.tex is written by exp7_round13.py since the ninth pass).
Order: exp7_tables.py, exp7_round9.py, exp7_round10.py, exp7_round11.py, exp7_round12.py, exp7_round13.py, fill_tables.py.
Deterministic: bootstrap seed 20261222 (exp7_coverage_size.SEED), 10,000 resamples of the 116 dialogues.
Bootstrap bounds are printed in full here and with two significant digits (sig2) for the manuscript.

    HPD_LANG=en python exp7_round12.py
"""
import collections, math, os, re
import exp7_coverage as CV
import exp7_coverage_size as CS
from exp7_coverage import (L, RECS, CELLS, OBS, SHORT, cn, maj, struct_ok, edit_fail, edit_fail_first,
                           DEC, KINDS, REP, EDITS, first, last, ymaj, D)
from exp7_coverage_size import FS, inc, mh, tables, boot_mh, rows_of, crude

OUT = os.path.join(D, "reanalysis_round12.txt")
TAB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "manuscript", "latex", "tables")
NB = 10000
_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
def sig2(x):
    """x with two significant digits, as a string (4.04 -> 4.0, 18.5 -> 18, 0.364 -> 0.36, 1.04 -> 1.0)."""
    d = 1 - int(math.floor(math.log10(abs(x)))); return f"{round(x, d):.{max(d, 0)}f}"
TIER = {2: "primary", 3: "strict"}

# ================================================================ 1. edits and completeness, two criteria, two readings
P("== 1. Sets that lost the secret under at least one edit, by completeness (returned sets that passed both structural checks)")
P("   first-line: outputs of the validation rerun read at the first line; last-token: logs of the main run (the judgments that define the validated paths)")
SO = [(c, s, k, x) for c, s, k, x in rows_of("F") if struct_ok(x)]
body = ""
for t in (2, 3):
    for nm, lost in (("First-line", lambda c, s, x: edit_fail_first(c, s)), ("Last-token", lambda c, s, x: edit_fail(x))):
        ob = [dict(cell=c, sid=s, size=k, x=int(not inc(s, x["S"], t)), y=int(lost(c, s, x))) for c, s, k, x in SO]
        a, b, c_, d_ = crude(ob); o, lo, hi, p, _, _ = mh(tables(ob, lambda r: r["cell"])); bt = boot_mh(ob, lambda r: r["cell"], NB)
        I = [r for r in ob if not r["x"]]; npass = sum(not r["y"] for r in I)
        P(f"  {TIER[t]}, {nm.lower()}: complete {sh(a, a + b)}, incomplete {sh(c_, c_ + d_)}; Mantel-Haenszel odds ratio over cells {o:.2f} "
          f"(RBG {lo:.2f} to {hi:.2f}; dialogue bootstrap, {NB} resamples, {bt[0]:.3f} to {bt[1]:.3f}, two significant digits {sig2(bt[0])} to {sig2(bt[1])}; "
          f"interval includes 1: {bt[0] <= 1 <= bt[1]}), CMH p {p:.3f}; incomplete sets that passed all three edits {sh(npass, len(I))}")
        ps = "1.0" if p > 0.995 else (f"{p:.3f}" if p < 0.1 else f"{p:.2f}")
        body += (f"{TIER[t].capitalize()} & {nm} & {a}/{a + b} ({100 * a / (a + b):.0f}\\%) & {c_}/{c_ + d_} ({100 * c_ / (c_ + d_):.0f}\\%) & "
                 f"{o:.2f} ({sig2(bt[0])} to {sig2(bt[1])}) & {ps} & {npass}/{len(I)} ({100 * npass / len(I):.0f}\\%) \\\\\n")
P("  wrote tab_editcomp.tex")   # line kept so that the stored report is unchanged; since the ninth pass exp7_round13.py writes the table (six rows)

# ================================================================ 2. the 20 denials
smp, npool = CV.sample_failed_edits(); lab = [CV.EDIT_JUDGE[i + 1][0] for i in range(len(smp))]
comp = [not inc(s, L[c][s]["sets"]["F"]["S"], 2) for c, s, m in smp]
na = lab.count("a"); nai = sum(1 for l_, c_ in zip(lab, comp) if l_ == "a" and not c_)
P("\n== 2. The 20 stored denials read by the coding LLM (random draw of the failed edits, first-line reading)")
P(f"  drawn from {npool} failed edits; classed as citing a fact or link that the set lacks {na} of {len(smp)}; of these {na}, the set is incomplete under the primary "
  f"criterion (the criterion flags a missing component) in {nai}, and complete in {na - nai}")

# ================================================================ 3. set size, all sizes
P("\n== 3. Sets that lost the secret under at least one edit, by number of cues (first-line reading)")
bysz = {k: (sum(edit_fail_first(c, s) for c, s, kk, x in SO if kk == k), sum(1 for q in SO if q[2] == k)) for k in range(2, 9)}
P("  " + " | ".join(f"{k}: {sh(*bysz[k])}" for k in range(2, 9)))
v36 = [100 * bysz[k][0] / bysz[k][1] for k in (3, 4, 5, 6)]
P(f"  two cues {sh(*bysz[2])}; three to six cues {min(v36):.1f}% to {max(v36):.1f}%; seven cues {sh(*bysz[7])}; eight cues {sh(*bysz[8])}")

# ================================================================ 4. validation rerun under both readings (Amendment 3) and the columns of the edit table
P("\n== 4. Validation rerun, sets that passed both structural checks: unchanged control and at least one edit under both readings")
res = {}
for c in CELLS:
    base = [s for s, x in FS[c]["F"] if struct_ok(x)]
    for nm, f_ in (("last", last), ("first", first)):
        res[(c, nm)] = (sum(any(not ymaj(REP[c][s][m], f_) for m in EDITS) for s in base), sum(not ymaj(REP[c][s]["control"], f_) for s in base), len(base))
    res[(c, "main")] = sum(edit_fail(x) for s, x in FS[c]["F"] if struct_ok(x))
P("  unchanged control lost the secret, rerun, first-line: " + ", ".join(str(res[(c, "first")][1]) for c in CELLS) + "; last-token: " + ", ".join(str(res[(c, "last")][1]) for c in CELLS) +
  "; cells in which the two readings differ: " + (", ".join(cn(c) for c in CELLS if res[(c, "first")][1] != res[(c, "last")][1]) or "none"))
P("  at least one edit lost the secret, rerun, first-line: " + ", ".join(f"{100 * res[(c, 'first')][0] / res[(c, 'first')][2]:.0f}%" for c in CELLS) +
  "; rerun, last-token: " + ", ".join(f"{100 * res[(c, 'last')][0] / res[(c, 'last')][2]:.0f}%" for c in CELLS) +
  "; main run, last-token (logged votes): " + ", ".join(f"{100 * res[(c, 'main')] / res[(c, 'first')][2]:.0f}%" for c in CELLS))
d3 = [100 * abs(res[(c, "first")][0] - res[(c, "last")][0]) / res[(c, "first")][2] for c in CELLS]
d4 = [100 * abs(res[(c, "first")][0] - res[(c, "main")]) / res[(c, "first")][2] for c in CELLS]
P(f"  cells with more than three points between the readings: rerun outputs under both readings (the comparison of Amendment 3) {sum(x > 3 for x in d3)} of 6 "
  f"({', '.join(f'{x:.1f}' for x in d3)}); first-line rerun against the logs of the main run {sum(x > 3 for x in d4)} of 6 ({', '.join(f'{x:.1f}' for x in d4)})")
P(f"  range over cells, last-token: rerun {min(100 * res[(c, 'last')][0] / res[(c, 'last')][2] for c in CELLS):.0f}% to {max(100 * res[(c, 'last')][0] / res[(c, 'last')][2] for c in CELLS):.0f}%; "
  f"main run {min(100 * res[(c, 'main')] / res[(c, 'first')][2] for c in CELLS):.0f}% to {max(100 * res[(c, 'main')] / res[(c, 'first')][2] for c in CELLS):.0f}%")

# ================================================================ 5. secrets with a fact that no message supports: two outputs of the coding LLM
P("\n== 5. Secrets with a component without basis: one-pass labeling (secret_kinds.csv) against the coverage coding (COMPONENTS)")
tailflag = {s for s, r in KINDS.items() if re.search(r"flags=[^;]*\b(tail|causal)\b", r["note"])}
mixed = {s for s, r in KINDS.items() if r["kind"] == "mixed"}
unsflag = {s for s, r in KINDS.items() if re.search(r"flags=[^;]*\bunsupported\b(?!-name)", r["note"])}
lab_nb = (mixed - tailflag) | (mixed & tailflag & unsflag)
hasT = {s for s in RECS if any(c.kind == "T" for c in DEC[s])}; hasXC = {s for s in RECS if any(c.kind in "XC" for c in DEC[s])}
P(f"  labeling: mixed {len(mixed)}; with an appended clause {len(mixed & tailflag)}; a component without basis {len(lab_nb)} "
  f"({len(mixed - tailflag)} without an appended clause, {len(mixed & tailflag & unsflag)} with one)")
P(f"  coverage coding: secrets with an appended clause (kind T) {len(hasT)} (the same secrets as in the labeling: {hasT == (mixed & tailflag)}); "
  f"secrets with a component that no message supports or that the records contradict (kind X or C) {len(hasXC)}; fully supported {len(RECS) - len(hasXC)}")
P(f"  overlap: flagged by both {len(lab_nb & hasXC)}; by the labeling only {len(lab_nb - hasXC)}; by the coverage coding only {len(hasXC - lab_nb)} "
  f"(of these, labeled join {sum(KINDS[s]['kind'] == 'join' for s in hasXC - lab_nb)})")
P("  the coverage requirement uses the coverage coding (kinds N, S, P), so the manuscript gives its counts")

# ================================================================ 6. bootstrap intervals of odds ratios, two significant digits
P("\n== 6. Bootstrap intervals of odds ratios as printed in the manuscript (two significant digits; 10,000 resamples of dialogues)")
ob = CS.obs_rows("VP", "NS", 2)
for nm, key in (("cell", lambda r: r["cell"]), ("cell x size", lambda r: (r["cell"], r["size"]))):
    o = mh(tables(ob, key))[0]; bt = boot_mh(ob, key, NB)
    P(f"  validated paths against sufficient named sets, odds ratio of being incomplete, strata {nm}: {o:.2f}; bootstrap {bt[0]:.2f} to {bt[1]:.2f}; printed {sig2(bt[0])} to {sig2(bt[1])}")

open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
