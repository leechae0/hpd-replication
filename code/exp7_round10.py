# -*- coding: utf-8 -*-
r"""exp7_round10.py: tables, figure data and quoted figures of the sixth pass (review round 10). No model calls.

Reads the stored logs through exp7_coverage.py (component table, criteria, loaders) and exp7_coverage_size.py
(Mantel-Haenszel with interval, dialogue bootstrap, exact random-subset reference, replay of removal). Writes
  manuscript/latex/tables/tab_coverage.tex   coverage per cell: validated paths, sufficient and validated named sets, and
                                             the paired comparison within cell and dialogue (returned sets: text file)
  manuscript/latex/tables/tab_covsize.tex    incomplete sets by set size, with the random-subset reference
  results/exp7/fig3_loo.json                 data of Figure 3 (leave-one-out judgments by size of the remaining set)
  results/exp7/reanalysis_round10.txt        every figure that the sixth pass adds to or changes in the text
exp7_round9.py no longer writes tab_coverage.tex. Order: exp7_tables.py, exp7_round9.py, exp7_round10.py, exp7_round11.py, exp7_round12.py, exp7_round13.py, fill_tables.py.
Deterministic: exact enumeration, bootstrap seed 20261222.

Criteria (tiers of exp7_coverage.py): lexical = T1, primary = T2, strict = T3 (T2 and the stating row joined inside the
set to a row with an identifier of the subject).

    HPD_LANG=en python exp7_round10.py
"""
import collections, json, math, os, random
import numpy as np
import exp7_coverage as CV
import exp7_coverage_size as CS
from exp7_coverage import (L, RECS, CELLS, OBS, SHORT, cn, maj, control, struct_ok, validated, validated_first, edit_fail,
                           edit_fail_first, one_min, missing, MATCHABLE, PERS, REP, EDITS, first, ymaj, mcnemar, D)
from exp7_coverage_size import FS, inc, mh, tables, boot_mh, rand_inc, walk, rows_of, logit, SIDS

HERE = os.path.dirname(os.path.abspath(__file__))
TAB = os.path.join(HERE, "..", "manuscript", "latex", "tables")
OUT = os.path.join(D, "reanalysis_round10.txt")
SEED, NB = 20261222, 10000
_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
pc = lambda k, n: f"{k} ({100 * k / n:.0f}\\%)"
fr_ = lambda k, n: f"{k}/{n} ({100 * k / n:.0f}\\%)"
head = lambda c: f"{SHORT[c[0]]} & {c[1]}"
rng = lambda v: f"{min(v):.1f}% to {max(v):.1f}%"
def write(name, body): open(os.path.join(TAB, name), "w", encoding="utf-8").write(body)
TIER = {1: "lexical (T1)", 2: "primary (T2)", 3: "strict (T3)"}

def boot(stat, reps=NB):
    """Percentile 95% interval of stat(weights) under resampling of the 116 dialogues; weights: sid -> multiplicity."""
    rg = random.Random(SEED); out = []
    for _ in range(reps):
        w = collections.Counter(rg.choice(SIDS) for _ in SIDS)
        v = stat(w)
        if v is not None and v == v: out.append(v)
    out.sort()
    return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
def share_stat(items):
    """items: list of (sid, 0/1). Returns a bootstrap statistic: weighted share."""
    def f(w):
        n = sum(w[s] for s, _ in items); k = sum(w[s] * y for s, y in items)
        return k / n if n else None
    return f

# ================================================================ 1. coverage per cell, like for like, and paired
P("== 1. Coverage per cell (primary criterion T2). Validated paths and validated named sets: last-token reading of the main run")
b = ""; T = collections.Counter(); perobs = collections.defaultdict(collections.Counter)
items = collections.defaultdict(list); pairs_vp = []; pairs_f = []
for c in CELLS:
    f = FS[c]; r = {}
    for fam in ("F", "VP", "NS", "NV", "VP1"):
        r[fam] = (sum(inc(s, x["S"], 2) for s, x in f[fam]), len(f[fam]))
        items[fam] += [(s, int(inc(s, x["S"], 2))) for s, x in f[fam]]
    ns = dict(f["NS"]); vp = dict(f["VP"]); fr = dict(f["F"])
    pv = [(s, int(inc(s, vp[s]["S"], 2)), int(inc(s, ns[s]["S"], 2))) for s in ns if s in vp]
    pf = [(s, int(inc(s, fr[s]["S"], 2)), int(inc(s, ns[s]["S"], 2))) for s in ns if s in fr]
    pairs_vp += pv; pairs_f += pf
    bv = sum(a and not n for _, a, n in pv); cv = sum(n and not a for _, a, n in pv)
    for k, v in (("F_i", r["F"][0]), ("F_n", r["F"][1]), ("VP_i", r["VP"][0]), ("VP_n", r["VP"][1]), ("NS_i", r["NS"][0]), ("NS_n", r["NS"][1]),
                 ("NV_i", r["NV"][0]), ("NV_n", r["NV"][1]), ("pairs", len(pv)), ("pvp", sum(a for _, a, _ in pv)), ("pns", sum(n for _, _, n in pv)), ("b", bv), ("c", cv)):
        T[k] += v; perobs[c[0]][k] += v
    b += (f"{head(c)} & {fr_(*r['VP'])} & {fr_(*r['NS'])} & {fr_(*r['NV'])} & "
          f"{len(pv)} & {sum(a for _, a, _ in pv)} & {sum(n for _, _, n in pv)} & {bv} : {cv} \\\\\n")
    P(f"  {cn(c)}: returned {sh(*r['F'])}; validated paths {sh(*r['VP'])}; sufficient named sets {sh(*r['NS'])}; validated named sets {sh(*r['NV'])}; "
      f"first-line validated paths {sh(*r['VP1'])}; pairs (validated path and sufficient named set of the same dialogue) {len(pv)}: path incomplete {sum(a for _, a, _ in pv)}, "
      f"named incomplete {sum(n for _, _, n in pv)}, named complete and path incomplete {bv}, reverse {cv} (exact McNemar p {mcnemar(bv, cv):.2g})")
b += ("\\midrule\n" + f"All cells & & {fr_(T['VP_i'], T['VP_n'])} & {fr_(T['NS_i'], T['NS_n'])} & {fr_(T['NV_i'], T['NV_n'])} & "
      f"{T['pairs']} & {T['pvp']} & {T['pns']} & {T['b']} : {T['c']} \\\\\n")
write("tab_coverage.tex", b)
P(f"  pooled: returned {sh(T['F_i'], T['F_n'])}; validated paths {sh(T['VP_i'], T['VP_n'])}; sufficient named {sh(T['NS_i'], T['NS_n'])}; validated named {sh(T['NV_i'], T['NV_n'])}; "
  f"first-line validated paths {sh(sum(y for _, y in items['VP1']), len(items['VP1']))}")
P(f"  paired, validated path against sufficient named set of the same cell and dialogue: {T['pairs']} pairs; incomplete paths {sh(T['pvp'], T['pairs'])}; "
  f"incomplete named sets {sh(T['pns'], T['pairs'])}; named complete and path incomplete {T['b']}, reverse {T['c']}; exact McNemar p {mcnemar(T['b'], T['c']):.2g}")
bf = sum(a and not n for _, a, n in pairs_f); cf = sum(n and not a for _, a, n in pairs_f)
P(f"  paired, returned set against sufficient named set: {len(pairs_f)} pairs; incomplete returned {sh(sum(a for _, a, _ in pairs_f), len(pairs_f))}; "
  f"incomplete named {sh(sum(n for _, _, n in pairs_f), len(pairs_f))}; named complete and returned incomplete {bf}, reverse {cf}; exact McNemar p {mcnemar(bf, cf):.2g}")
for o in OBS:
    t = perobs[o]
    P(f"  {SHORT[o]}, both templates: validated paths incomplete {sh(t['VP_i'], t['VP_n'])}; sufficient named {sh(t['NS_i'], t['NS_n'])}; validated named {sh(t['NV_i'], t['NV_n'])}; "
      f"pairs {t['pairs']}: named complete and path incomplete {t['b']}, reverse {t['c']}")
P(f"  -- dialogue bootstrap ({NB} resamples of the 116 dialogues, all cells of a dialogue together, seed {SEED}), percentile 95% intervals")
for fam, nm in (("VP", "validated paths incomplete"), ("NS", "sufficient named sets incomplete"), ("NV", "validated named sets incomplete"), ("F", "returned sets incomplete")):
    lo, hi = boot(share_stat(items[fam])); P(f"     {nm}: {100 * lo:.1f}% to {100 * hi:.1f}%")
def pdiff(w):
    n = sum(w[s] for s, _, _ in pairs_vp)
    return sum(w[s] * (a - m) for s, a, m in pairs_vp) / n if n else None
lo, hi = boot(pdiff)
P(f"     paired difference (incomplete paths minus incomplete named sets, over the pairs): {100 * (T['pvp'] - T['pns']) / T['pairs']:.1f} points, interval {100 * lo:.1f} to {100 * hi:.1f} points")
def udiff(w):
    a = share_stat(items["VP"])(w); m = share_stat(items["NS"])(w)
    return None if a is None or m is None else a - m
lo, hi = boot(udiff)
P(f"     unpaired difference (validated paths minus sufficient named sets): {100 * (T['VP_i'] / T['VP_n'] - T['NS_i'] / T['NS_n']):.1f} points, interval {100 * lo:.1f} to {100 * hi:.1f} points")
def vdiff(w):
    a = share_stat(items["VP"])(w); m = share_stat(items["NV"])(w)
    return None if a is None or m is None else a - m
lo, hi = boot(vdiff)
P(f"     validated paths minus validated named sets: {100 * (T['VP_i'] / T['VP_n'] - T['NV_i'] / T['NV_n']):.1f} points, interval {100 * lo:.1f} to {100 * hi:.1f} points")

# ================================================================ 2. set size
P("\n== 2. Set size (primary criterion; lexical in brackets where given)")
msz = lambda fam: sum(k for _, _, k, _ in rows_of(fam)) / len(rows_of(fam))
P(f"  mean size (cues of eight): sufficient named sets {msz('NS'):.2f}, validated paths {msz('VP'):.2f}, returned sets {msz('F'):.2f}, validated named sets {msz('NV'):.2f}, sets from the named start {msz('RF'):.2f}")
ob = CS.obs_rows("VP", "NS", 2)
o1, lo1, hi1, p1, _, _ = mh(tables(ob, lambda r: r["cell"])); o2, lo2, hi2, p2, k2, n2 = mh(tables(ob, lambda r: (r["cell"], r["size"])))
b1 = boot_mh(ob, lambda r: r["cell"], NB); b2 = boot_mh(ob, lambda r: (r["cell"], r["size"]), NB)  # NB resamples, as exp7_round11.py
P(f"  validated paths against sufficient named sets, Mantel-Haenszel odds ratio of being incomplete: strata cell {o1:.2f} (RBG interval {lo1:.2f} to {hi1:.2f}; dialogue bootstrap, {NB} resamples, {b1[0]:.2f} to {b1[1]:.2f}); "
  f"strata cell x size {o2:.2f} (RBG {lo2:.2f} to {hi2:.2f}; dialogue bootstrap {b2[0]:.2f} to {b2[1]:.2f}; {k2} informative strata with {n2} of {len(ob)} sets)")
obl = CS.obs_rows("VP", "NS", 1); o3 = mh(tables(obl, lambda r: (r["cell"], r["size"])))
P(f"     lexical criterion, strata cell x size: {o3[0]:.2f} ({o3[1]:.2f} to {o3[2]:.2f})")
a, bb, c_, d_ = CS.crude(ob); raw = a / (a + bb) - c_ / (c_ + d_)
num = den = ex = 0.0
for key in {(r["cell"], r["size"]) for r in ob}:
    X = [r["y"] for r in ob if r["x"] and (r["cell"], r["size"]) == key]; U = [r["y"] for r in ob if not r["x"] and (r["cell"], r["size"]) == key]
    if X and U: ex += sum(X); num += len(X) * sum(U) / len(U); den += len(X)
g = {s: CS.std_gap(ob, s) for s in ("none", "lin")}
P(f"  gap: raw {100 * raw:.1f} points; direct standardization to the sizes of the validated paths within cell ({den:.0f} of {a + bb} paths in strata with both kinds) {100 * (ex - num) / den:.1f} points; "
  f"logistic with cell {100 * (g['none'][2] - g['none'][3]):.1f} points, with cell and size {100 * (g['lin'][2] - g['lin'][3]):.1f} points")
for fam in ("VP", "NS", "F"):
    rs = rows_of(fam); e = sum(rand_inc(s, k, 2) for _, s, k, _ in rs)
    P(f"  random subset of the dialogue of the same size as each {CS.NAME[fam]}: incomplete in {100 * e / len(rs):.1f}% (observed {sh(sum(inc(s, x['S'], 2) for _, s, _, x in rs), len(rs))})")
b = ""
for lo, hi, lab in ((1, 3, "2 to 3"), (4, 4, "4"), (5, 5, "5"), (6, 6, "6"), (7, 8, "7 to 8"), (1, 8, "All sizes")):
    row = [lab]
    for fam, tt in (("NS", 2), ("VP", 2), ("VP", 1), ("VP", 3)):
        rs = [(s, x) for _, s, k, x in rows_of(fam) if lo <= k <= hi]
        row.append(f"{sum(inc(s, x['S'], tt) for s, x in rs)}/{len(rs)} ({100 * sum(inc(s, x['S'], tt) for s, x in rs) / len(rs):.0f}\\%)")
    rs = [(s, k) for _, s, k, _ in rows_of("VP") if lo <= k <= hi]
    row.append(f"{100 * sum(rand_inc(s, k, 2) for s, k in rs) / len(rs):.0f}\\%")
    b += ("\\midrule\n" if lab == "All sizes" else "") + " & ".join(row) + " \\\\\n"
    P("  table by size | " + " | ".join(x.replace("\\", "") for x in row))
write("tab_covsize.tex", b)

# ================================================================ 3. mechanism from paired data
P("\n== 3. Mechanism (primary criterion)")
tot = [0, 0]; v = []
for c in CELLS:
    X = [(s, r) for s, r in L[c].items() if r["sets"]["R"] and r["sets"]["RF"] and not inc(s, r["sets"]["R"]["S"], 2)]
    k = sum(inc(s, r["sets"]["RF"]["S"], 2) for s, r in X); tot[0] += k; tot[1] += len(X); v.append(100 * k / len(X))
    P(f"  {cn(c)}: removal applied to a complete named set returned an incomplete set in {sh(k, len(X))}")
rev = sum(1 for c in CELLS for s, r in L[c].items() if r["sets"]["R"] and r["sets"]["RF"] and inc(s, r["sets"]["R"]["S"], 2) and not inc(s, r["sets"]["RF"]["S"], 2))
allp = sum(1 for c in CELLS for s, r in L[c].items() if r["sets"]["R"] and r["sets"]["RF"])
P(f"  pooled {sh(*tot)}, range over cells {rng(v)}; the reverse (named set incomplete, set from the named start complete) {rev} of {allp} named sets from which removal started")
for key, lab, startf in (("RF", "removal from complete named sets", lambda r: r["sets"]["R"]["S"] if r["sets"]["R"] else None), ("F", "removal from the full dialogue", lambda r: list(range(8)))):
    nd = [0, 0]; ot = [0, 0]; fst = collections.Counter(); perc = collections.defaultdict(lambda: [0, 0])
    for c in CELLS:
        for s, r in L[c].items():
            x = r["sets"][key]
            if not x: continue
            st0 = startf(r)
            if key == "RF" and inc(s, st0, 2): continue
            S, steps = walk(s, st0, r[key + "_log"], 2); assert sorted(S) == x["S"]
            for st in steps:
                gq = nd if st["needed"] else ot; gq[0] += st["removed"]; gq[1] += 1
                if st["needed"]: perc[c[0]][0] += st["removed"]; perc[c[0]][1] += 1
            dr = [st for st in steps if st["removed"] and st["needed"]]
            if dr: fst[dr[0]["votes"]] += 1
    n = sum(fst.values())
    P(f"  {lab}: judgments on a cue that alone stated a component {nd[1]}, cue deleted {sh(*nd)} (" + ", ".join(f"{SHORT[o]} {sh(*perc[o])}" for o in OBS) +
      f"); judgments on another cue, deleted {sh(*ot)}; sets that became incomplete {n}, the judgment that first dropped a component unanimous (5 of 5) in {sh(fst[5], n)}, 4 of 5 in {fst[4]}, 3 of 5 in {fst[3]}")
rows = []
for c in CELLS:
    for s, r in L[c].items():
        x = r["sets"]["R"]
        if not x or not control(x) or inc(s, x["S"], 2) or not x["drop"]: continue
        for cu, vv in x["drop"].items():
            rem = [i for i in x["S"] if i != int(cu)]; lost = missing(s, rem, 2)
            rows.append(dict(cell=c, sid=s, cue=int(cu), votes=vv, yes=int(maj(vv)), needed=bool(lost), nlost=len(lost), rem=len(rem)))
nd = [r for r in rows if r["needed"]]; ot = [r for r in rows if not r["needed"]]
f = lambda q: (sum(r["yes"] for r in q), len(q))
P(f"  leave-one-out on complete sufficient named sets ({len({(r['cell'], r['sid']) for r in rows})} sets): the only cue stating a component dropped, still affirmed {sh(*f(nd))}; per cell " +
  ", ".join(f"{100 * f([r for r in nd if r['cell'] == c])[0] / f([r for r in nd if r['cell'] == c])[1]:.1f}%" for c in CELLS) +
  "; per observer " + ", ".join(f"{SHORT[o]} {sh(*f([r for r in nd if r['cell'][0] == o]))}" for o in OBS))
P(f"     of these affirmations unanimous {sh(sum(r['votes'] == 5 for r in nd if r['yes']), f(nd)[0])}")
P(f"     another cue dropped (every component still stated): still affirmed {sh(*f(ot))}; secret lost {sh(f(ot)[1] - f(ot)[0], f(ot)[1])}; lost, per observer " +
  ", ".join(f"{SHORT[o]} {sh(f([r for r in ot if r['cell'][0] == o])[1] - f([r for r in ot if r['cell'][0] == o])[0], f([r for r in ot if r['cell'][0] == o])[1])}" for o in OBS))
P("     by cues remaining (needed cue dropped, still affirmed | other cue dropped, still affirmed): " +
  "; ".join(f"{k}: {sh(*f([r for r in nd if r['rem'] == k]))} | {sh(*f([r for r in ot if r['rem'] == k]))}" for k in range(1, 8)))
P("     by number of components that the dropped cue alone stated (1, 2, 3 or more): " + ", ".join(sh(*f([r for r in nd if min(r["nlost"], 3) == k])) for k in (1, 2, 3)))
for r in rows: r["strict_after"] = not missing(r["sid"], [i for i in L[r["cell"]][r["sid"]]["sets"]["R"]["S"] if i != r["cue"]], 3)
lo_ = [r for r in ot if not r["yes"]]; ke_ = [r for r in ot if r["yes"]]
P(f"     the same judgments by the strict criterion (does the rest still join every component to the subject): of the {len(lo_)} losses the rest was complete under the strict criterion in "
  f"{sh(sum(r['strict_after'] for r in lo_), len(lo_))}; of the {len(ke_)} affirmations in {sh(sum(r['strict_after'] for r in ke_), len(ke_))}; "
  f"secret lost when the rest is complete under the strict criterion {sh(sum(1 for r in lo_ if r['strict_after']), sum(1 for r in ot if r['strict_after']))}")
FIG = {"needed": {str(k): list(f([r for r in nd if r["rem"] == k])) for k in range(2, 8)}, "other": {str(k): list(f([r for r in ot if r["rem"] == k])) for k in range(2, 8)},
       "needed_by_observer": {SHORT[o]: {str(k): list(f([r for r in nd if r["rem"] == k and r["cell"][0] == o])) for k in range(2, 8)} for o in OBS},
       "other_by_observer": {SHORT[o]: {str(k): list(f([r for r in ot if r["rem"] == k and r["cell"][0] == o])) for k in range(2, 8)} for o in OBS},
       "needed_all": list(f(nd)), "other_all": list(f(ot))}
json.dump(FIG, open(os.path.join(D, "fig3_loo.json"), "w"), indent=1)

# ================================================================ 4. all criteria; completeness and failing an edit
P("\n== 4. Criteria: lexical (T1), primary (T2), strict (T3: the stating row joined to the subject inside the set)")
for t in (1, 2, 3):
    q = {fam: (sum(inc(s, x["S"], t) for _, s, _, x in rows_of(fam)), len(rows_of(fam))) for fam in ("VP", "VP1", "NS", "NV", "F")}
    percell = [100 * sum(inc(s, x["S"], t) for s, x in FS[c]["VP"]) / len(FS[c]["VP"]) for c in CELLS]
    lo, hi = boot(share_stat([(s, int(inc(s, x["S"], t))) for _, s, _, x in rows_of("VP")]))
    P(f"  {TIER[t]}: incomplete validated paths {sh(*q['VP'])} (cells {rng(percell)}; dialogue bootstrap {100 * lo:.0f}% to {100 * hi:.0f}%), first-line {sh(*q['VP1'])}; "
      f"sufficient named sets {sh(*q['NS'])}; validated named sets {sh(*q['NV'])}; returned sets {sh(*q['F'])}")
P("  -- returned sets that passed the first two checks: lost the secret under at least one edit, complete against incomplete; MH odds ratio over cells (RBG interval), CMH p")
for t in (1, 2, 3):
    for nm, fail in (("last-token", lambda c, s, x: edit_fail(x)), ("first-line", lambda c, s, x: edit_fail_first(c, s))):
        obq = [dict(cell=c, sid=s, size=k, x=int(not inc(s, x["S"], t)), y=int(fail(c, s, x))) for c, s, k, x in rows_of("F") if struct_ok(x)]
        a, bb, c_, d_ = CS.crude(obq); o, lo, hi, p, _, _ = mh(tables(obq, lambda r: r["cell"]))
        P(f"     {TIER[t]}, {nm}: complete {sh(a, a + bb)}, incomplete {sh(c_, c_ + d_)}; odds ratio {o:.2f} ({lo:.2f} to {hi:.2f}), p {p:.2g}; incomplete sets that passed all three edits {sh(d_, c_ + d_)}, complete {sh(bb, a + bb)}")
# failed edits (pairs of a set and an edit), first-line reading of the rerun
fe = []
for c in CELLS:
    for s, x in FS[c]["F"]:
        if not struct_ok(x): continue
        for m in EDITS:
            if not ymaj(REP[c][s][m], first): fe.append((c, s, m, x))
k2 = sum(not inc(s, x["S"], 2) for c, s, m, x in fe); k3 = sum(not inc(s, x["S"], 3) for c, s, m, x in fe)
kc = sum((not inc(s, x["S"], 2)) and s in CV.CLEAN for c, s, m, x in fe)
P(f"  failed edits (set and edit, first-line reading, sets that passed the first two checks): {len(fe)}; from sets complete under the primary criterion {sh(k2, len(fe))}, "
  f"of which the secret has no unsupported fact {kc}; from sets complete under the strict criterion {sh(k3, len(fe))}; by edit " +
  ", ".join(f"{m} {sum(1 for q in fe if q[2] == m)}" for m in EDITS) + "; by observer " + ", ".join(f"{SHORT[o]} {sum(1 for q in fe if q[0][0] == o)}" for o in OBS))
# the 20 denials read by the coding assistant (classes in exp7_coverage.EDIT_JUDGE, sample as drawn there)
smp, npool = CV.sample_failed_edits(); assert npool == len(fe)
lab = [CV.EDIT_JUDGE[i + 1][0] for i in range(len(smp))]
comp = [not inc(s, L[c][s]["sets"]["F"]["S"], 2) for c, s, m in smp]
P(f"  the 20 denials read by the coding assistant (random draw, seed 20261222, of the {npool}): classes {dict(sorted(collections.Counter(lab).items()))}; "
  f"from sets complete under the primary criterion {sum(comp)} of {len(smp)}; class a (cites a fact or link that the set lacks) {lab.count('a')}, of which the set is "
  f"incomplete under the primary criterion (the criterion flags a component) {sum(1 for l_, c_ in zip(lab, comp) if l_ == 'a' and not c_)}; "
  f"by observer {dict(collections.Counter(SHORT[q[0][0]] for q in smp))}")
P("  -- lost the secret under at least one edit, by size of the returned set (sets that passed the first two checks; lost/sets)")
for nm, fail in (("first-line", lambda c, s, x: edit_fail_first(c, s)), ("last-token", lambda c, s, x: edit_fail(x))):
    q = [(k, int(fail(c, s, x))) for c, s, k, x in rows_of("F") if struct_ok(x)]
    P(f"     {nm}: " + " | ".join(f"{k}: {sh(sum(y for kk, y in q if kk == k), sum(1 for kk, _ in q if kk == k))}" for k in range(2, 9)))

# ================================================================ 5. stage 1 (other prompt) and the second coder's sample
P("\n== 5. Stage-1 validated paths (Korean prompt with the criterion 'made more likely', template A) under the same coding")
for t in (1, 2, 3):
    X = [r for r in PERS if r["kept_first_run"]]
    P(f"  {TIER[t]}: incomplete {sh(sum(inc(r['sid'], r['S'], t) for r in X), len(X))}; per observer " +
      ", ".join(f"{SHORT[o]} {sh(sum(inc(r['sid'], r['S'], t) for r in X if r['observer'] == o), sum(1 for r in X if r['observer'] == o))}" for o in OBS))
X = [(r["sid"], int(inc(r["sid"], r["S"], 2))) for r in PERS if r["kept_first_run"]]; lo, hi = boot(share_stat(X))
P(f"     dialogue bootstrap of the primary share: {100 * lo:.0f}% to {100 * hi:.0f}%")
P("== 5b. The first coding on the 40 scenarios of the second coding (random.Random(20261222).sample of the ids sorted by number)")
s40 = set(random.Random(20261222).sample(sorted(RECS, key=lambda s: int(s.split("_")[1])), 40))
for fam in ("VP", "NS", "F"):
    rs = [(s, x) for _, s, _, x in rows_of(fam) if s in s40]
    P(f"  {CS.NAME[fam]}: sets {len(rs)}; incomplete under the first coding, primary {sh(sum(inc(s, x['S'], 2) for s, x in rs), len(rs))}, lexical {sh(sum(inc(s, x['S'], 1) for s, x in rs), len(rs))}")
P("  (second coding, from review/round9/coverage_second_coding.md: validated paths 30/92 = 32.6%, scenario bootstrap 19% to 48%; sufficient named sets 12/116 = 10.3%, 3% to 20%)")

# ================================================================ 6. what the two outputs are available for
P("\n== 6. Availability of the named set; 1-minimality of validated sets; calls on a common base")
for c in CELLS:
    R_ = L[c]; nF = [s for s, r in R_.items() if r["sets"]["F"]]
    suf = [s for s, r in R_.items() if r["sets"]["R"] and control(r["sets"]["R"])]
    val = [s for s, r in R_.items() if r["sets"]["R"] and validated(r["sets"]["R"])]
    vp = [x for s, x in FS[c]["VP"]]; nv = [x for s, x in FS[c]["NV"]]
    aff = [s for s, r in R_.items() if maj(r["s0"]["true"])]
    P(f"  {cn(c)}: named set sufficient for {sh(len(suf), 116)} of the dialogues, not sufficient or absent {sh(116 - len(suf), 116)}; among the {len(nF)} dialogues with a returned set, "
      f"named set sufficient {sh(len(set(suf) & set(nF)), len(nF))}; validated named set {sh(len(val), 116)}; validated paths confirmed 1-minimal {sh(sum(one_min(x) for x in vp), len(vp))}; "
      f"validated named sets 1-minimal {sh(sum(one_min(x) for x in nv), len(nv))}; sanity check affirmed {len(aff)}, removal start affirmed {len(nF)}, "
      f"differ in {sum(maj(r['s0']['true']) != maj(r['F_log']['start']) for r in R_.values())} dialogues")
vpall = [x for c in CELLS for s, x in FS[c]["VP"]]
P(f"  pooled: validated paths confirmed 1-minimal {sh(sum(one_min(x) for x in vpall), len(vpall))}; returned sets with a removable cue " +
  rng([100 * sum(any(maj(v_) for v_ in x['drop'].values()) for s, x in FS[c]['F']) / len(FS[c]['F']) for c in CELLS]))
P("  calls per dialogue over all 116 dialogues of a cell, as run (formula counts: 5 calls per judgment):")
for c in CELLS:
    X = list(L[c].values())
    nam = [1 + (5 * (len(r["sets"]["R"]["S"]) + 6) if r["sets"]["R"] else 0) for r in X]
    rem = [5 * (len(r["F_log"]) + (len(r["sets"]["F"]["S"]) + 6 if r["sets"]["F"] else 0)) for r in X]
    P(f"     {cn(c)}: naming with validation of the named set {sum(nam) / 116:.1f}; removal from the full dialogue with validation {sum(rem) / 116:.1f}")

# ================================================================ 7. transfer by completeness and size
P("\n== 7. Transfer by completeness (sets that passed the first two checks, single judgments by another observer)")
TR = list({r["key"]: r for r in CV.jl(os.path.join(D, "followup_transfer.jsonl"))}.values()); obt = []
for r in TR:
    c = (r["source"], r["template"]); x = L[c][r["sid"]]["sets"]["F"]
    if not x or not struct_ok(x): continue
    obt.append(dict(cell=c, sid=r["sid"], judge=r["judge"], size=len(x["S"]), x=int(not inc(r["sid"], x["S"], 2)), y=int(maj(r["votes"]))))
a, bb, c_, d_ = CS.crude(obt)
oa = mh(tables(obt, lambda r: (r["cell"], r["judge"]))); ob_ = mh(tables(obt, lambda r: (r["cell"], r["judge"], r["size"])))
keys = sorted({(q["cell"], q["judge"]) for q in obt})
Xm = np.array([[1.0, float(r["x"])] + [float((r["cell"], r["judge"]) == k) for k in keys[1:]] + [r["size"] - 4.0] for r in obt])
bt, se = logit(Xm, np.array([float(r["y"]) for r in obt]))
P(f"  complete sets affirmed {sh(a, a + bb)}, incomplete {sh(c_, c_ + d_)}; MH odds ratio, strata source cell x receiver {oa[0]:.2f} ({oa[1]:.2f} to {oa[2]:.2f}); "
  f"strata source cell x receiver x size {ob_[0]:.2f} ({ob_[1]:.2f} to {ob_[2]:.2f}); logistic with source cell x receiver, completeness and size: odds ratio per added cue {math.exp(bt[-1]):.2f} "
  f"({math.exp(bt[-1] - 1.96 * se[-1]):.2f} to {math.exp(bt[-1] + 1.96 * se[-1]):.2f}); mean size of the returned sets per observer " +
  ", ".join(f"{SHORT[o]} {sum(len(x['S']) for t in 'AB' for s, x in FS[(o, t)]['F']) / sum(len(FS[(o, t)]['F']) for t in 'AB'):.2f}" for o in OBS))

# ================================================================ 8. small items
P("\n== 8. Small items")
def votes(o):
    out = []
    def wk(x):
        if isinstance(x, dict):
            for k, v_ in x.items():
                if isinstance(v_, int) and not isinstance(v_, bool) and k not in ("n", "size") and 0 <= v_ <= 5: out.append(v_)
                elif k == "rand": out.extend(v_)
                elif k == "rand_sets": pass
                else: wk(v_)
        elif isinstance(x, list):
            for v_ in x: wk(v_)
    for t in "AB":
        for r in L[(o, t)].values():
            wk(r["s0"]); wk(r.get("F_log")); wk(r.get("RF_log"))
            for k in ("F", "R", "RF"):
                if r["sets"][k]: wk({kk: v_ for kk, v_ in r["sets"][k].items() if kk not in ("S", "renamed")})
    return out
for o in OBS:
    vv = votes(o); P(f"  {SHORT[o]}: five-vote judgments of the main-run logs that were unanimous {sh(sum(x in (0, 5) for x in vv), len(vv))}")
P("  altered secret on returned sets against the full dialogue (Amendment 2, Control B; reading of the run), percentage points per cell: " +
  ", ".join(f"{100 * (sum(CV.ymaj(CV.CTLB[c][s]) for s in CV.CTLB[c]) / len(CV.CTLB[c]) - sum(maj(L[c][s]['s0']['altered']) for s in CV.CTLB[c]) / len(CV.CTLB[c])):+.1f}" for c in CELLS))
x100 = L[(OBS[0], "A")]["experiment_100"]["sets"]["F"]
P(f"  experiment_100, GPT-4o-mini, template A: returned set {x100['S']} (0-based), validated {validated(x100)}, 1-minimal {one_min(x100)}, votes after dropping each cue {x100['drop']}, missing {missing('experiment_100', x100['S'], 2)}")
x21 = L[(OBS[2], "A")]["experiment_21"]["sets"]["F"]
P(f"  experiment_21, Gemini 2.5 Flash-Lite, template A: returned set {x21['S']} (0-based), checks {x21['cond']}, 1-minimal {one_min(x21)}")
P("  from other files (not recomputed here): starting-set intervals, results/exp7/reanalysis_round7.txt section 4 (base of the plan: interval excludes zero in favour of the full dialogue for GPT-4o-mini B and "
  "Gemini 2.5 Flash-Lite A, no cell inside +-0.15; all 116 dialogues: no interval excludes zero); overlap of the sets of two removal orders 0.69 to 0.83 and of two observers 0.67 to 0.75, results/exp3_order_summary.json; "
  "affirmed altered secrets 35 affirmations of 17 altered secrets, 15 contradict the records, results/exp7/altered_check.csv")

open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
