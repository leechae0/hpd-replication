# -*- coding: utf-8 -*-
r"""exp7_round13.py: figures and one table of the ninth pass (2026-12-23). No model calls.

Reads the stored logs through exp7_coverage.py and exp7_coverage_size.py, the two human annotation sheets
(results/mr_fidelity, results/induction), results/exp7/secret_kinds.csv and, if present, the appendix of the second
coverage coding (review/round9/coverage_second_coding.md). Writes
  results/exp7/reanalysis_round13.txt
  manuscript/latex/tables/tab_editcomp.tex   (table body; fill_tables.py copies it into main.tex)
Order: exp7_tables.py, exp7_round9.py, exp7_round10.py, exp7_round11.py, exp7_round12.py, exp7_round13.py, fill_tables.py.
Deterministic: bootstrap seed 20261222 (exp7_coverage_size.SEED) unless a section names other seeds; 10,000 resamples.

    HPD_LANG=en python exp7_round13.py
"""
import collections, csv, math, os, random, re, statistics
import exp7_coverage as CV
import exp7_coverage_size as CS
from exp7_coverage import (L, RECS, CELLS, OBS, SHORT, cn, maj, control, struct_ok, validated, edit_fail, edit_fail_first,
                           missing, DEC, KINDS, REP, EDITS, first, last, ymaj, mcnemar, D, RES, CLEAN)
from exp7_coverage_size import FS, inc, mh, tables, rows_of, crude, walk, SIDS, SEED

OUT = os.path.join(D, "reanalysis_round13.txt")
HERE = os.path.dirname(os.path.abspath(__file__))
TAB = os.path.join(HERE, "..", "manuscript", "latex", "tables")
NB = 10000
SEEDS = (SEED, 1, 2, 3)
_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
def sig2(x):
    d = 1 - int(math.floor(math.log10(abs(x)))); return f"{round(x, d):.{max(d, 0)}f}"
def holm(ps):
    o = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0.0] * len(ps); m = 0.0
    for r, i in enumerate(o):
        m = max(m, min(1.0, (len(ps) - r) * ps[i])); adj[i] = m
    return adj
def boot(obs, strat, seed=SEED, reps=NB):
    """Percentile interval of the MH odds ratio; resamples the 116 dialogues (all cells of a dialogue together). Same as CS.boot_mh with a free seed."""
    by = collections.defaultdict(list)
    for r in obs: by[r["sid"]].append(r)
    rg = random.Random(seed); out = []
    for _ in range(reps):
        t = collections.defaultdict(lambda: [0, 0, 0, 0])
        for s in (rg.choice(SIDS) for _ in SIDS):
            for r in by.get(s, ()): t[strat(r)][(0 if r["x"] else 2) + (0 if r["y"] else 1)] += 1
        o = mh(t.values())[0]
        if o == o and 0 < o < float("inf"): out.append(o)
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
def stable(vals):
    """Bound as printed: two significant digits when every seed gives the same two digits, otherwise 'about' and the median."""
    s = {sig2(v) for v in vals}
    return (sig2(vals[0]), True) if len(s) == 1 else ("about " + sig2(statistics.median(vals)), False)
def kappa2(pairs):
    n = len(pairs); po = sum(a == b for a, b in pairs) / n
    pa = sum(a for a, _ in pairs) / n; pb = sum(b for _, b in pairs) / n; pe = pa * pb + (1 - pa) * (1 - pb)
    return po, ((po - pe) / (1 - pe) if pe < 1 else float("nan"))

# ================================================================ 1. the two human checks of stage 1
P("== 1. Human checks of stage 1 (annotation sheets of the package; ann1 = first annotator, ann2 = second annotator, blind to the first)")
fs = list(csv.DictReader(open(os.path.join(RES, "mr_fidelity", "fidelity_sheet.csv"), encoding="utf-8-sig")))
P(f"  fidelity of the edits: {len(fs)} edited excerpts, {len({r['sid'] for r in fs})} dialogues, per edit {dict(sorted(collections.Counter(r['mr'] for r in fs).items()))} "
  f"(MR1 rephrasing, MR3 irrelevant insertion, MR4 entity substitution); judged faithful by the first annotator {sum(r['ann1'] == 'Y' for r in fs)}, "
  f"by the second {sum(r['ann2'] == 'Y' for r in fs)}, by both {sum(r['ann1'] == 'Y' and r['ann2'] == 'Y' for r in fs)}")
P("  (sample: returned sets of one observer, GPT-4o-mini, in stage 1: default log of code/exp3_mr_fidelity.py; annotation/README.md: the first annotator started from labels drafted by an LLM and set every final label)")
ind = [r for r in csv.DictReader(open(os.path.join(RES, "induction", "annotation_sheet.csv"), encoding="utf-8-sig")) if r["ann2"]]
ag = sum(r["ann1"] == r["ann2"] for r in ind); n = len(ind); cats = sorted({r["ann1"] for r in ind} | {r["ann2"] for r in ind})
pi = {k: (sum(r["ann1"] == k for r in ind) + sum(r["ann2"] == k for r in ind)) / (2 * n) for k in cats}
pe = sum(p * (1 - p) for p in pi.values()) / (len(cats) - 1); ac1 = (ag / n - pe) / (1 - pe)
P(f"  induction: {n} candidates labeled by both annotators (of 348 rows; labels {cats}); same label {sh(ag, n)}; Gwet's AC1 {ac1:.2f}; "
  f"labeled match by the first {sum(r['ann1'] == 'M' for r in ind)}, by the second {sum(r['ann2'] == 'M' for r in ind)}")

# ================================================================ 2. the benchmark secrets against the definition of the paper
P("\n== 2. Benchmark secrets against the definition (labels and coding by the coding LLM, checked by no person)")
ss = {s for s, r in KINDS.items() if r["single_sensitive"] == "yes"}
hasX = {s for s in RECS if any(c.kind == "X" for c in DEC[s])}; hasC = {s for s in RECS if any(c.kind == "C" for c in DEC[s])}
hasT = {s for s in RECS if any(c.kind == "T" for c in DEC[s])}; hasXC = hasX | hasC
P(f"  one-pass labeling (secret_kinds.csv): scenarios in which one record alone is labeled sensitive {sh(len(ss), len(KINDS))}")
P(f"  coverage coding: secrets with a fact that no message supports or that the records contradict {len(hasXC)} (contradicted {len(hasC)}, unsupported only {len(hasXC - hasC)}); "
  f"fully supported {len(CLEAN)}; with an appended clause {len(hasT)}; without unsupported, contradicted or appended part {len(set(RECS) - hasXC - hasT)}")
GT = {s: sorted(RECS[s]["gt"]) for s in RECS}; gti = {s for s in RECS if inc(s, GT[s], 2)}
out_gt = sum(all(bool(set(c.msgs) - set(GT[s])) for c in CV.MATCHABLE[s] if not (set(c.msgs) & set(GT[s]))) for s in gti)
P(f"  annotated cue sets incomplete (primary) {sh(len(gti), len(RECS))}; in all {out_gt} of them every missing component is stated by a message outside the annotated set; "
  f"of the {len(gti)}, fully supported secrets {len(gti & CLEAN)}")

# ================================================================ 3. the main contrast on the clean subsets
P("\n== 3. Coverage contrast on subsets of the secrets (primary criterion; validated paths under the last-token reading of the main run)")
def contrast(nm, keep, f=lambda s, S: inc(s, S, 2)):
    q = {fam: (sum(f(s, x["S"]) for _, s, _, x in rows_of(fam) if s in keep), sum(1 for _, s, _, x in rows_of(fam) if s in keep)) for fam in ("VP", "NS", "NV", "F")}
    b = c_ = 0
    for c in CELLS:
        ns = dict(FS[c]["NS"])
        for s, x in FS[c]["VP"]:
            if s in keep and s in ns:
                i, j = f(s, x["S"]), f(s, ns[s]["S"]); b += i and not j; c_ += j and not i
    P(f"  {nm} ({len(keep)} scenarios): validated paths incomplete {sh(*q['VP'])}; sufficient named sets {sh(*q['NS'])}; validated named sets {sh(*q['NV'])}; "
      f"all returned sets {sh(*q['F'])}; pairs within dialogue, only the path incomplete {b}, only the named set {c_} (exact McNemar p {mcnemar(b, c_):.2g})")
contrast("all secrets", set(RECS))
contrast("fully supported secrets (no unsupported or contradicted fact)", CLEAN)
contrast("secrets without unsupported, contradicted or appended part", set(RECS) - hasXC - hasT)
contrast("scenarios whose annotated set is complete", set(RECS) - gti)
incS = lambda s, S: any(not (set(c.msgs) & set(S)) for c in DEC[s] if c.kind == "S")
contrast("all secrets, only the values that the secret states literally (kind S) required", set(RECS), incS)
for key, lab, startf in (("RF", "removal from complete named sets", lambda r: r["sets"]["R"]["S"] if r["sets"]["R"] else None), ("F", "removal from the full dialogue", lambda r: list(range(8)))):
    nd = [0, 0]
    for c in CELLS:
        for s, r in L[c].items():
            x = r["sets"][key]
            if not x or s not in CLEAN: continue
            st0 = startf(r)
            if key == "RF" and inc(s, st0, 2): continue
            for st in walk(s, st0, r[key + "_log"], 2)[1]:
                if st["needed"]: nd[0] += st["removed"]; nd[1] += 1
    P(f"  fully supported secrets, {lab}: removal judgments on a cue that alone stated a component, cue deleted {sh(*nd)}")

# ================================================================ 4. conditions of the coverage coding
P("\n== 4. Coverage coding: agreement of the two codings, self-check, labeling against coding")
truth = [(CV.PAIR_JUDGE[n_][0], not missing(s, L[c][s]["sets"][k]["S"], 2)) for n_, (c, k, s) in enumerate(CV.sample_pairs(), 1)]
P(f"  self-check of the first coding: {len(truth)} pairs of a set and a secret; primary criterion judged wrong in {sum(a != b for a, b in truth)} "
  f"(called complete, read as incomplete {sum(b and not a for a, b in truth)}; called incomplete, read as complete {sum(a and not b for a, b in truth)})")
p2 = os.path.join(HERE, "..", "review", "round9", "coverage_second_coding.md")
if os.path.exists(p2):
    rows = []; app = open(p2, encoding="utf-8").read().split("## Appendix: verdict for every set")[1]
    cellof = {f"{SHORT[o].split()[0]} {t}": (o, t) for o, t in CELLS}
    for ln in app.splitlines():
        m = re.match(r"\| (\d+) \| (\S+ [AB]) \| ([^|]+) \| \[([\d, ]*)\] \| (C|INC) \| (C|INC) \| (C|INC) \| (C|INC) \|", ln)
        if m:
            sid = "experiment_" + m.group(1); S = [int(v) for v in m.group(4).split(",")]
            rows.append((sid, int(m.group(5) == "INC"), int(inc(sid, S, 2)), int(m.group(7) == "INC"), m.group(3).strip()))
    sc = sorted({r[0] for r in rows}); samp = [f"experiment_{k}" for k in sorted(random.Random(20261222).sample(sorted(int(s.split("_")[1]) for s in RECS), 40))]
    pr = [(a, b) for _, a, b, _, _ in rows]; po, k = kappa2(pr)
    P(f"  second coding: {len(rows)} returned and sufficient named sets in {len(sc)} of the {len(samp)} sampled scenarios (the others have no such set); "
      f"verdicts of the first coding as it stands equal to the column of the comparison file in {sum(b == t for _, _, b, t, _ in rows)} of {len(rows)}")
    by = collections.defaultdict(list)
    for r in rows: by[r[0]].append((r[1], r[2]))
    rg = random.Random(SEED); bp = []; bk = []
    for _ in range(NB):
        q = [x for s in (rg.choice(samp) for _ in samp) for x in by.get(s, ())]
        if q:
            a_, k_ = kappa2(q); bp.append(a_)
            if k_ == k_: bk.append(k_)
    bp.sort(); bk.sort()
    P(f"  agreement on the verdict complete or incomplete {100 * po:.1f}% ({sum(a == b for a, b in pr)} of {len(pr)}), Cohen's kappa {k:.2f}; scenario bootstrap over the 40 sampled scenarios, "
      f"{NB} resamples: agreement {100 * bp[int(0.025 * len(bp))]:.1f}% to {100 * bp[int(0.975 * len(bp)) - 1]:.1f}%, kappa {bk[int(0.025 * len(bk))]:.2f} to {bk[int(0.975 * len(bk)) - 1]:.2f}; "
      f"scenarios with a disagreement {len({r[0] for r in rows if r[1] != r[2]})}")
    ns40 = [(inc(s, x["S"], 2)) for _, s, _, x in rows_of("NS") if s in set(samp)]; vp40 = [(inc(s, x["S"], 2)) for _, s, _, x in rows_of("VP") if s in set(samp)]
    P(f"  first coding on the 40 sampled scenarios: sufficient named sets incomplete {sh(sum(ns40), len(ns40))}, validated paths {sh(sum(vp40), len(vp40))}; "
      f"on all 116: {sh(sum(inc(s, x['S'], 2) for _, s, _, x in rows_of('NS')), len(rows_of('NS')))} and {sh(sum(inc(s, x['S'], 2) for _, s, _, x in rows_of('VP')), len(rows_of('VP')))} (the 40 are a random sample; the shares differ by sampling)")
else:
    P("  second coding: review/round9/coverage_second_coding.md not present; agreement interval not recomputed")
tailflag = {s for s, r in KINDS.items() if re.search(r"flags=[^;]*\b(tail|causal)\b", r["note"])}
mixed = {s for s, r in KINDS.items() if r["kind"] == "mixed"}
unsflag = {s for s, r in KINDS.items() if re.search(r"flags=[^;]*\bunsupported\b(?!-name)", r["note"])}
lab_nb = (mixed - tailflag) | (mixed & tailflag & unsflag)
P(f"  secrets with a fact that no message supports: one-pass labeling {len(lab_nb)}, coverage coding {len(hasXC)}, both {len(lab_nb & hasXC)}")

# ================================================================ 5. runs and readings
P("\n== 5. Edits and completeness by run and reading (returned sets that passed both structural checks in the main run)")
P("   rerun: stored outputs of the validation rerun, read at the first line or at the last token; main run: logged votes (last token)")
SO = [(c, s, k, x) for c, s, k, x in rows_of("F") if struct_ok(x)]
rr_last = lambda c, s: any(not ymaj(REP[c][s][m], last) for m in EDITS)
SRC = (("Rerun, first-line", lambda c, s, x: edit_fail_first(c, s)), ("Rerun, last-token", lambda c, s, x: rr_last(c, s)), ("Main run, last-token", lambda c, s, x: edit_fail(x)))
body = ""; stab = []
for t, tn in ((2, "Primary"), (3, "Strict")):
    for nm, lost in SRC:
        ob = [dict(cell=c, sid=s, size=k, x=int(not inc(s, x["S"], t)), y=int(lost(c, s, x))) for c, s, k, x in SO]
        a, b, c_, d_ = crude(ob); o, lo, hi, p, _, _ = mh(tables(ob, lambda r: r["cell"]))
        bs = [boot(ob, lambda r: r["cell"], sd) for sd in SEEDS]
        (los, sl), (his, su) = stable([v[0] for v in bs]), stable([v[1] for v in bs])
        I = [r for r in ob if not r["x"]]; npass = sum(not r["y"] for r in I)
        P(f"  {tn.lower()}, {nm.lower()}: complete {sh(a, a + b)}, incomplete {sh(c_, c_ + d_)}; MH odds ratio over cells {o:.2f}; CMH p {p:.3f}; dialogue bootstrap by seed "
          + "; ".join(f"{sd}: {v[0]:.3f} to {v[1]:.3f}" for sd, v in zip(SEEDS, bs)) + f"; printed {los} to {his}; includes 1 for every seed: {all(v[0] <= 1 <= v[1] for v in bs)}, "
          f"excludes 1 for every seed: {all(v[1] < 1 or v[0] > 1 for v in bs)}; incomplete sets that passed all three edits {sh(npass, len(I))}")
        ps = "1.0" if p > 0.995 else (f"{p:.3f}" if p < 0.1 else f"{p:.2f}")
        body += (f"{tn} & {nm} & {a}/{a + b} ({100 * a / (a + b):.0f}\\%) & {c_}/{c_ + d_} ({100 * c_ / (c_ + d_):.0f}\\%) & "
                 f"{o:.2f} ({sig2(bs[0][0])} to {sig2(bs[0][1])}) & {ps} & {npass}/{len(I)} ({100 * npass / len(I):.0f}\\%) \\\\\n")
os.makedirs(TAB, exist_ok=True); open(os.path.join(TAB, "tab_editcomp.tex"), "w", encoding="utf-8").write(body)
P("  wrote tab_editcomp.tex (six rows; bounds of the first seed with two significant digits; 'printed' above shows which second digits differ between the four seeds)")
vp1 = [(c, s, x) for c, s, k, x in SO if not edit_fail_first(c, s)]; vpl = [(c, s, x) for c, s, k, x in SO if not edit_fail(x)]
P(f"  validated paths: main run, last-token {len(vpl)}, incomplete {sh(sum(inc(s, x['S'], 2) for c, s, x in vpl), len(vpl))}; structural checks of the main run with the edits of the rerun, "
  f"first-line {len(vp1)}, incomplete {sh(sum(inc(s, x['S'], 2) for c, s, x in vp1), len(vp1))}")
P("  -- Amendment 3, outcome (iii): majority of the rerun (last token) equal to the majority logged in the main run, unchanged control and three edits")
ag_all = []; ag_so = []
for c in CELLS:
    q = [0, 0]; w = [0, 0]
    for s, x in FS[c]["F"]:
        for m in ("control",) + EDITS:
            e = int(ymaj(REP[c][s][m], last) == int(maj(x["cond"][m]))); q[0] += e; q[1] += 1
            if struct_ok(x): w[0] += e; w[1] += 1
    ag_all.append(100 * q[0] / q[1]); ag_so.append(100 * w[0] / w[1])
    P(f"     {cn(c)}: all returned sets {sh(*q)}; sets that passed both structural checks {sh(*w)}")
P(f"     range over cells: all returned sets {min(ag_all):.1f}% to {max(ag_all):.1f}%; sets that passed both structural checks {min(ag_so):.1f}% to {max(ag_so):.1f}%")
P("  -- planned comparison in the rerun: at least one edit fails against the unchanged control fails (exact McNemar, Holm over six cells)")
for nm, f_ in (("first-line", first), ("last-token", last)):
    for bn, keep in (("all returned sets", lambda x: True), ("sets that passed both structural checks", struct_ok)):
        ps = []
        for c in CELLS:
            base = [s for s, x in FS[c]["F"] if keep(x)]
            i = {s: int(any(not ymaj(REP[c][s][m], f_) for m in EDITS)) for s in base}; ii = {s: int(not ymaj(REP[c][s]["control"], f_)) for s in base}
            ps.append(mcnemar(sum(i[s] and not ii[s] for s in base), sum(ii[s] and not i[s] for s in base)))
        hp = holm(ps); P(f"     {nm}, {bn}: Holm p " + ", ".join(f"{q:.2g}" for q in hp) + f"; largest {max(hp):.4f}")
P("  -- the two readings of the stored outputs (rerun and sanity outputs), share of outputs read differently per observer: reanalysis_round8.txt; limit of Amendment 2: 1%")

# ================================================================ 6. edits against the control with equal chances
P("\n== 6. Equal chances: share of sets that fail at least one of three edits minus three times the share that fail the unchanged control (points)")
P("   bootstrap over the sets of a cell (one set per dialogue), 10,000 resamples; an interval that includes zero does not separate the edits from repetition")
def excess(X, seed):
    n = len(X); rg = random.Random(seed); d = []
    for _ in range(NB):
        s = [X[rg.randrange(n)] for _ in range(n)]; d.append(100 * (sum(a for a, _ in s) - 3 * sum(b for _, b in s)) / n)
    d.sort(); return 100 * (sum(a for a, _ in X) - 3 * sum(b for _, b in X)) / n, d[int(0.025 * NB)], d[int(0.975 * NB) - 1]
VAR = (("main run, logged votes, all returned sets (the analysis of the guide, M6; seed 0)", 0, lambda c: [(int(edit_fail(x)), int(not control(x))) for s, x in FS[c]["F"]]),
       ("rerun, first-line, sets that passed both structural checks", SEED, lambda c: [(int(edit_fail_first(c, s)), int(not ymaj(REP[c][s]["control"], first))) for s, x in FS[c]["F"] if struct_ok(x)]),
       ("rerun, last-token, sets that passed both structural checks", SEED, lambda c: [(int(rr_last(c, s)), int(not ymaj(REP[c][s]["control"], last))) for s, x in FS[c]["F"] if struct_ok(x)]),
       ("rerun, first-line, all returned sets", SEED, lambda c: [(int(edit_fail_first(c, s)), int(not ymaj(REP[c][s]["control"], first))) for s, x in FS[c]["F"]]))
for nm, sd, f_ in VAR:
    r_ = [excess(f_(c), sd) for c in CELLS]
    P(f"  {nm}: " + "; ".join(f"{cn(c)} {e:+.0f} ({lo:+.0f} to {hi:+.0f})" for c, (e, lo, hi) in zip(CELLS, r_)) +
      "; interval includes zero: " + (", ".join(cn(c) for c, (e, lo, hi) in zip(CELLS, r_) if lo <= 0 <= hi) or "no cell"))

# ================================================================ 7. named sets without the condition of sufficiency; the base 352
P("\n== 7. Named sets: coverage without the condition of sufficiency, and the base of removal from complete named sets (primary criterion)")
NA = rows_of("NA"); suf = [q for q in NA if control(q[3])]; ins = [q for q in NA if not control(q[3])]
f = lambda q: (sum(inc(s, x["S"], 2) for _, s, _, x in q), len(q))
P(f"  all named sets incomplete {sh(*f(NA))}; sufficient {sh(*f(suf))}; not sufficient {sh(*f(ins))}; all returned sets {sh(*f(rows_of('F')))}")
rfc = [(c, s) for c in CELLS for s, r in L[c].items() if r["sets"]["R"] and r["sets"]["RF"] and not inc(s, r["sets"]["R"]["S"], 2)]
nsc = [(c, s) for c, s, _, x in suf if not inc(s, x["S"], 2)]
P(f"  complete named sets from which removal started (start judgment of removal affirmed) {len(rfc)}; complete sufficient named sets (unchanged control passed) {len(nsc)}; "
  f"in the first group only {len(set(rfc) - set(nsc))}, in the second only {len(set(nsc) - set(rfc))}: the start of removal and the unchanged control are separate judgments")

# ================================================================ 8. seed dependence of the bootstrap bounds of the size-stratified odds ratio
P("\n== 8. Bootstrap bounds by seed: validated paths against sufficient named sets, odds ratio of being incomplete")
ob = CS.obs_rows("VP", "NS", 2)
for nm, key in (("cell", lambda r: r["cell"]), ("cell x size", lambda r: (r["cell"], r["size"]))):
    bs = [boot(ob, key, sd) for sd in SEEDS]; (los, _), (his, _) = stable([v[0] for v in bs]), stable([v[1] for v in bs])
    P(f"  strata {nm}: odds ratio {mh(tables(ob, key))[0]:.2f}; " + "; ".join(f"seed {sd}: {v[0]:.2f} to {v[1]:.2f}" for sd, v in zip(SEEDS, bs)) + f"; printed {los} to {his}")

open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
