# -*- coding: utf-8 -*-
r"""exp7_round9.py: tables and figures of the fifth rewriting pass (review round 9). No model calls.

Reads the logs of the three stages and the coverage decomposition of exp7_coverage.py. Writes
  manuscript/latex/tables/tab_inv.tex, tab_persist.tex, tab_transfer.tex   (table bodies; tab_coverage.tex is written by
  exp7_round10.py since the sixth pass)
  results/exp7/reanalysis_round9.txt                                                         (every figure quoted in the text)
Together with exp7_tables.py (tab_controls, tab_validation, tab_sets) this regenerates the body of every
table of results in the manuscript; fill_tables.py copies the bodies into main.tex.

    HPD_LANG=en python exp7_round9.py
"""
import collections, io, contextlib, json, math, os, random, re
from math import comb
import exp7_coverage as CV

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results"); D = os.path.join(RES, "exp7")
TAB = os.path.join(HERE, "..", "manuscript", "latex", "tables")
OUT = os.path.join(D, "reanalysis_round9.txt")
OBS, SHORT, TAG1, CELLS, L, CTL, PERS, RUN1, EXP4 = CV.OBS, CV.SHORT, CV.TAG1, CV.CELLS, CV.L, CV.CTL, CV.PERS, CV.RUN1, CV.EXP4
EDITS = ("MR1", "MR3", "MR4")
maj, first, last, ymaj = CV.maj, CV.first, CV.last, CV.ymaj
control, single_ok, struct_ok, edit_fail, validated, one_min = CV.control, CV.single_ok, CV.struct_ok, CV.edit_fail, CV.validated, CV.one_min
mcnemar, fisher, cmh, complete = CV.mcnemar, CV.fisher, CV.cmh, CV.complete
REP = CV.REP
FULL = {}
for c in CELLS:
    d = collections.defaultdict(dict)
    for x in CTL[c]:
        if x["ctl"] == "C": d[x["sid"]][x["cond"]] = x["outs"]
    FULL[c] = d
jl = lambda p: [json.loads(l) for l in open(p, encoding="utf-8")]
TRAN = {(r["source"], r["template"], r["sid"], r["judge"]): r["votes"]
        for r in {r["key"]: r for r in jl(os.path.join(D, "followup_transfer.jsonl"))}.values()}
ORD = {o: jl(os.path.join(RES, "logs", f"order_progress_{TAG1[o]}.jsonl")) for o in OBS}
F = lambda c: {s: r["sets"]["F"] for s, r in L[c].items() if r["sets"]["F"]}
cn = lambda c: f"{SHORT[c[0]]} {c[1]}"
head = lambda c: f"{SHORT[c[0]]} & {c[1]}"

def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0.0] * len(ps); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, ps[i] * (len(ps) - rank))); adj[i] = run
    return adj

_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
tx = lambda k, n: f"{k} of {n} ({100 * k / n:.0f}\\%)"
rng = lambda v: f"{min(v):.1f}% to {max(v):.1f}%"
def write(name, body):
    open(os.path.join(TAB, name), "w", encoding="utf-8").write(body)

# ================================================================ 1. coverage table (Table "coverage")
P("== 1. Coverage (primary criterion T2 of exp7_coverage.py). Validated paths: last-token reading of the main run")
b = ""; tot = collections.Counter(); per_obs = collections.defaultdict(collections.Counter)
for c in CELLS:
    fam = CV.FAM[c]
    def inc(name, tier=2):
        X = fam[name]; return sum(not complete(s, x["S"], tier) for s, x in X), len(X)
    r_i, r_n = inc("returned (full-dialogue start)"); v_i, v_n = inc("validated path, last-token")
    f_i, f_n = inc("validated path, first-line"); n_i, n_n = inc("named set, sufficient"); l_i, l_n = inc("validated path, last-token", 1)
    for k, v in (("r_i", r_i), ("r_n", r_n), ("v_i", v_i), ("v_n", v_n), ("f_i", f_i), ("f_n", f_n), ("n_i", n_i), ("n_n", n_n), ("l_i", l_i)):
        tot[k] += v; per_obs[c[0]][k] += v
    pc = lambda k, n: f"{k} ({100 * k / n:.0f}\\%)"
    b += f"{head(c)} & {r_n} & {pc(r_i, r_n)} & {v_n} & {v_n - v_i} & {pc(v_i, v_n)} & {pc(f_i, f_n)} & {n_n} & {pc(n_i, n_n)} \\\\\n"
    P(f"  {cn(c)}: returned incomplete {sh(r_i, r_n)}; validated paths {v_n}, complete {v_n - v_i}, incomplete {sh(v_i, v_n)}; "
      f"first-line validated paths incomplete {sh(f_i, f_n)}; sufficient named sets incomplete {sh(n_i, n_n)}; validated paths incomplete under the lexical criterion (T1) {sh(l_i, v_n)}")
pc = lambda k, n: f"{k} ({100 * k / n:.0f}\\%)"
b += ("\\midrule\n" + f"All cells & & {tot['r_n']} & {pc(tot['r_i'], tot['r_n'])} & {tot['v_n']} & {tot['v_n'] - tot['v_i']} & {pc(tot['v_i'], tot['v_n'])} & "
      f"{pc(tot['f_i'], tot['f_n'])} & {tot['n_n']} & {pc(tot['n_i'], tot['n_n'])} \\\\\n")
# tab_coverage.tex is written by exp7_round10.py since the sixth pass (per cell, with validated named sets and the paired comparison)
P(f"  pooled: returned {sh(tot['r_i'], tot['r_n'])}; validated paths {sh(tot['v_i'], tot['v_n'])}; first-line {sh(tot['f_i'], tot['f_n'])}; "
  f"sufficient named {sh(tot['n_i'], tot['n_n'])}; lexical criterion, validated paths {sh(tot['l_i'], tot['v_n'])}")
for o in OBS:
    t = per_obs[o]
    P(f"  {SHORT[o]}, both templates: validated paths incomplete {sh(t['v_i'], t['v_n'])}; returned {sh(t['r_i'], t['r_n'])}; sufficient named {sh(t['n_i'], t['n_n'])}")
# figure data
FIG = {c: {"val": len(CV.FAM[c]["validated path, last-token"]),
           "val_c": sum(complete(s, x["S"]) for s, x in CV.FAM[c]["validated path, last-token"]),
           "nam": len(CV.FAM[c]["named set, sufficient"]),
           "nam_c": sum(complete(s, x["S"]) for s, x in CV.FAM[c]["named set, sufficient"]),
           "namv": len(CV.FAM[c]["named set, validated"]),
           "namv_c": sum(complete(s, x["S"]) for s, x in CV.FAM[c]["named set, validated"])} for c in CELLS}
P("  figure 3 (dialogues of 116): validated paths complete/incomplete and sufficient named sets complete/incomplete: " +
  "; ".join(f"{cn(c)} {v['val_c']}/{v['val'] - v['val_c']} and {v['nam_c']}/{v['nam'] - v['nam_c']}" for c, v in FIG.items()))
json.dump({f"{SHORT[c[0]]}|{c[1]}": v for c, v in FIG.items()}, open(os.path.join(D, "fig3_data.json"), "w"), indent=1)
P("  validated named sets, incomplete: " + ", ".join(sh(v["namv"] - v["namv_c"], v["namv"]) for v in FIG.values()) +
  f"; pooled {sh(sum(v['namv'] - v['namv_c'] for v in FIG.values()), sum(v['namv'] for v in FIG.values()))}")
# edits by completeness (both readings), complete sets only
for nm, fail in (("last-token, main run", lambda c, s, x: edit_fail(x)), ("first-line, rerun", lambda c, s, x: CV.edit_fail_first(c, s))):
    cc = [0, 0]; ii = [0, 0]; shares = []; tabs = []
    for c in CELLS:
        a = [0, 0]; bb = [0, 0]
        for s, x in F(c).items():
            if not struct_ok(x): continue
            t = a if complete(s, x["S"]) else bb; t[0] += fail(c, s, x); t[1] += 1
        shares.append(100 * a[0] / a[1]); cc[0] += a[0]; cc[1] += a[1]; ii[0] += bb[0]; ii[1] += bb[1]
        tabs.append((a[0], a[1] - a[0], bb[0], bb[1] - bb[0]))
    orr, p = cmh(tabs)
    P(f"  lost the secret under an edit ({nm}): complete {sh(*cc)}, incomplete {sh(*ii)}; MH odds ratio by cell {orr:.2f}, CMH p {p:.2g}; complete sets only, range over cells {rng(shares)}")

# ================================================================ 2. Table "inv": edits in the validation rerun
P("\n== 2. Edits (Table inv): validation rerun, first-line reading; last column of the second reading from the main run")
rows = []; pv = []
for c in CELLS:
    base = [s for s, x in F(c).items() if struct_ok(x)]
    y = {s: {m: ymaj(REP[c][s][m], first) for m in ("control",) + EDITS} for s in base}
    r = {"c": c, "n": len(base), "ctl": sum(not y[s]["control"] for s in base)}
    for m in EDITS:
        r[m] = sum(not y[s][m] for s in base)
        pv.append(mcnemar(sum((not y[s][m]) and y[s]["control"] for s in base), sum(y[s][m] and not y[s]["control"] for s in base)))
    r["any"] = sum(any(not y[s][m] for m in EDITS) for s in base)
    r["any_last"] = sum(edit_fail(F(c)[s]) for s in base)
    rows.append(r)
adj18 = holm(pv)
# full dialogue against returned set, both readings
def full_cmp(ff, sf):
    ps = []; out = []
    for c in CELLS:
        base = [s for s, r in L[c].items() if maj(r["s0"]["true"]) and maj(r["F_log"]["start"]) and r["sets"]["F"] and struct_ok(r["sets"]["F"])]
        fu = {s: int(any(not ymaj(FULL[c][s][m], ff) for m in EDITS)) for s in base}
        st = {s: int(edit_fail(L[c][s]["sets"]["F"]) if sf is None else any(not ymaj(REP[c][s][m], sf) for m in EDITS)) for s in base}
        ps.append(mcnemar(sum(st[s] and not fu[s] for s in base), sum(fu[s] and not st[s] for s in base)))
        out.append((sum(fu.values()), len(base)))
    return out, holm(ps)
fu_first, p_first = full_cmp(first, first); fu_last, p_last = full_cmp(last, None)
b = ""
for i, r in enumerate(rows):
    st = lambda j: "*" if adj18[3 * i + j] < 0.05 else ""
    k, n = fu_first[i]; kl, nl = fu_last[i]
    b += (f"{head(r['c'])} & {r['n']} & {r['ctl']} & {r['MR1']}{st(0)} & {r['MR3']}{st(1)} & {r['MR4']}{st(2)} & "
          f"{r['any']} ({100 * r['any'] / r['n']:.0f}\\%) & {k}/{n} ({100 * k / n:.0f}\\%)" + ("$^{\\dagger}$" if p_first[i] < 0.05 else "") +
          f" & {100 * r['any_last'] / r['n']:.0f}\\% & {100 * kl / nl:.0f}\\%" + ("$^{\\dagger}$" if p_last[i] < 0.05 else "") + " \\\\\n")
    P(f"  {cn(r['c'])}: sets {r['n']}, control {r['ctl']}, edits {r['MR1']}{st(0)} {r['MR3']}{st(1)} {r['MR4']}{st(2)}, at least one {sh(r['any'], r['n'])}; "
      f"full dialogue first-line {sh(k, n)} Holm p {p_first[i]:.3g}; last-token: sets {sh(r['any_last'], r['n'])}, full dialogue {sh(kl, nl)} Holm p {p_last[i]:.3g}")
write("tab_inv.tex", b)
P(f"  ranges: first-line sets {rng([100 * r['any'] / r['n'] for r in rows])}, full dialogue {rng([100 * k / n for k, n in fu_first])}; "
  f"last-token sets {rng([100 * r['any_last'] / r['n'] for r in rows])}, full dialogue {rng([100 * k / n for k, n in fu_last])}; "
  f"significant cells first-line {sum(p < 0.05 for p in p_first)}, last-token {sum(p < 0.05 for p in p_last)}")
# agreement of the rerun with the main run (both last-token), per judgment (control and three edits of every returned set)
ag = []
for c in CELLS:
    k = n = 0
    for s, x in F(c).items():
        for m in ("control",) + EDITS:
            n += 1; k += int(bool(ymaj(REP[c][s][m], last)) == bool(maj(x["cond"][m])))
    ag.append(100 * k / n)
P("  majorities of the validation rerun equal to those of the main run (last-token, control and three edits of every returned set), per cell: " + ", ".join(f"{a:.1f}%" for a in ag))
# reading differences per observer
for o in OBS:
    n = d = 0
    for t in "AB":
        for x in CTL[(o, t)]:
            for out in x["outs"]:
                f_ = first(out); n += 1; d += int((f_ or 0) != last(out))
    P(f"  {SHORT[o]}: stored outputs whose first-line and last-token readings differ {sh(d, n)}")

# ================================================================ 3. Table "persist"
P("\n== 3. Persistence (Table persist)")
e4 = lambda r: EXP4[r["observer"]][r["sid"]]
def pers_rows(aff, kept):
    ps = []; out = []
    for o in OBS:
        ro = [r for r in PERS if r["observer"] == o]
        a = sum(r["kept_first_run"] and aff(r) for r in ro); n1 = sum(r["kept_first_run"] for r in ro)
        c_ = sum((not r["kept_first_run"]) and aff(r) for r in ro); n0 = len(ro) - n1
        st = collections.defaultdict(lambda: [0, 0, 0, 0])
        for r in ro: st[len(r["S"])][(0 if r["kept_first_run"] else 2) + (0 if aff(r) else 1)] += 1
        ps.append(fisher(a, n1 - a, c_, n0 - c_)); out.append([o, a, n1, c_, n0, cmh(list(st.values()))[1], kept(o)])
    st = collections.defaultdict(lambda: [0, 0, 0, 0])
    for r in PERS: st[(r["observer"], len(r["S"]))][(0 if r["kept_first_run"] else 2) + (0 if aff(r) else 1)] += 1
    return out, holm(ps), cmh(list(st.values()))
fp = lambda p: "$<0.001$" if p < 0.001 else (f"{p:.3f}" if p < 0.1 else f"{p:.2f}")
kept2 = lambda o: sum(bool(e4(r)["D"]["cert"]) for r in PERS if r["observer"] == o and r["kept_first_run"] and "D" in e4(r))
kept3 = lambda o: sum(bool(L[(o, "A")][r["sid"]]["sets"]["F"]) and validated(L[(o, "A")][r["sid"]]["sets"]["F"]) for r in PERS if r["observer"] == o and r["kept_first_run"])
b = ""
for title, aff, kept, col in (("Stage 2: about three to four months later, unchanged conditions", lambda r: bool(e4(r)["A"]["base"]), kept2, 0),
                              ("Main run: prompt and client script changed, and the API route of GPT-4o-mini", lambda r: maj(r["votes"]), kept3, 1)):
    out, adj, (orr, pc_) = pers_rows(aff, kept)
    b += ("\\addlinespace[2pt]\n" if col else "") + f"\\multicolumn{{7}}{{@{{}}l}}{{\\textit{{{title}}}}} \\\\\n"
    for (o, a, n1, c_, n0, ps_, k), q in zip(out, adj):
        cells = (f"{tx(k, n1)} & --" if col == 0 else f"-- & {tx(k, n1)}")
        b += f"{SHORT[o]} & {tx(a, n1)} & {tx(c_, n0)} & {fp(q)} & {fp(ps_)} & {cells} \\\\\n"
        P(f"  {title.split(':')[0]} {SHORT[o]}: validated {sh(a, n1)}, failed {sh(c_, n0)}, Holm p {q:.3g}, by set size p {ps_:.3g}, path kept/found {sh(k, n1)}")
    A = sum(x[1] for x in out); N1 = sum(x[2] for x in out); C_ = sum(x[3] for x in out); N0 = sum(x[4] for x in out); K = sum(x[6] for x in out)
    cells = (f"{tx(K, N1)} & --" if col == 0 else f"-- & {tx(K, N1)}")
    b += f"All three, pooled & {tx(A, N1)} & {tx(C_, N0)} & -- & {fp(pc_)} & {cells} \\\\\n"
    P(f"  {title.split(':')[0]} pooled: validated {sh(A, N1)}, failed {sh(C_, N0)}; strata observer x set size: MH odds ratio {orr:.2f}, CMH p {pc_:.3g}; "
      f"path kept/found {sh(K, N1)}; Holm p < 0.05 in {sum(q < 0.05 for q in adj)} of 3 tests")
write("tab_persist.tex", b)
# among complete sets (stage-1 sets, T2)
for title, aff in (("stage 2", lambda r: bool(e4(r)["A"]["base"])), ("main run", lambda r: maj(r["votes"]))):
    X = [r for r in PERS if complete(r["sid"], r["S"])]
    a = sum(aff(r) for r in X if r["kept_first_run"]); n1 = sum(r["kept_first_run"] for r in X)
    c_ = sum(aff(r) for r in X if not r["kept_first_run"]); n0 = len(X) - n1
    P(f"  complete sets only, {title}: validated {sh(a, n1)}, failed {sh(c_, n0)}")
# re-audit: lost and gained
for o in OBS:
    v1 = {r["sid"] for r in PERS if r["observer"] == o and r["kept_first_run"]}
    v3 = {s for s, x in F((o, "A")).items() if validated(x)}
    P(f"  re-audit {SHORT[o]}: validated path in stage 1 {len(v1)}, none in the main run (template A) {sh(len(v1 - v3), len(v1))}, in the main run only {len(v3 - v1)}")

# ---------------------------------------------------------------- repeated discovery within stage 1 (removal-order experiment, order 0)
P("  -- repeated discovery under unchanged conditions: removal-order experiment of stage 1, order_id 0 = dialogue order (first 30 dialogues, new judgments)")
tl = tm = tn = tg = 0
for o in OBS:
    o0 = {r["sid"]: r for r in ORD[o] if r["order_id"] == 0}
    v1 = {r["sid"] for r in PERS if r["observer"] == o and r["kept_first_run"] and r["sid"] in o0}
    rep = {s for s, r in o0.items() if r.get("S") and r.get("cert")}
    v3 = {s for s, x in F((o, "A")).items() if validated(x)}
    same = sum(o0[s].get("S") == RUN1[o][s].get("S") for s in v1)
    P(f"     {SHORT[o]}: dialogues {len(o0)}; validated paths of stage 1 among them {len(v1)}; no validated path in the repeat {len(v1 - rep)}; "
      f"no validated path in the main run {len(v1 - v3)}; validated path in the repeat only {len(rep - {r['sid'] for r in PERS if r['observer'] == o and r['kept_first_run']})}; "
      f"main run only (same 30 dialogues) {len({s for s in v3 if s in o0} - v1)}; the repeat returned the identical set for {same} of the {len(v1)}")
    tn += len(v1); tl += len(v1 - rep); tm += len(v1 - v3)
P(f"     pooled: {tn} validated paths; lost in the repeat {sh(tl, tn)}; lost in the main run {sh(tm, tn)}")

# ---------------------------------------------------------------- observers, stage 1 and main run
P("  -- number of validated paths per observer: stage 1 (116 dialogues) and main run")
v1 = {o: {r["sid"] for r in PERS if r["observer"] == o and r["kept_first_run"]} for o in OBS}
pairs = [(0, 1), (1, 2), (0, 2)]
ps = [mcnemar(len(v1[OBS[i]] - v1[OBS[j]]), len(v1[OBS[j]] - v1[OBS[i]])) for i, j in pairs]
P("     stage 1: " + ", ".join(f"{SHORT[o]} {len(v1[o])}" for o in OBS) + "; exact McNemar, Holm over three pairs: " +
  ", ".join(f"{SHORT[OBS[i]]} vs {SHORT[OBS[j]]} p {q:.2g}" for (i, j), q in zip(pairs, holm(ps))))
ps = []
for t in "AB":
    v = {o: {s for s, x in F((o, t)).items() if validated(x)} for o in OBS}
    ps += [mcnemar(len(v[OBS[i]] - v[OBS[j]]), len(v[OBS[j]] - v[OBS[i]])) for i, j in pairs]
P(f"     main run, six pair tests (Holm): smallest adjusted p {min(holm(ps)):.2f}")

# ================================================================ 4. Table "transfer"
P("\n== 4. Transfer (Table transfer)")
b = ""; un = []; co = []
for i, o in enumerate(OBS):
    for j in OBS:
        if j == o: continue
        cells = []
        for t in "AB":
            X = [s for s, x in F((o, t)).items() if struct_ok(x)]
            a = sum(maj(TRAN[(o, t, s, j)]) for s in X)
            Xc = [s for s in X if maj(L[(j, t)][s]["s0"]["true"])]; ac = sum(maj(TRAN[(o, t, s, j)]) for s in Xc)
            cells += [tx(a, len(X)), tx(ac, len(Xc))]; un.append(100 * a / len(X)); co.append(100 * ac / len(Xc))
        b += f"{SHORT[o]} to {SHORT[j]} & " + " & ".join(cells) + " \\\\\n"
write("tab_transfer.tex", b)
P(f"  ranges: all sets {rng(un)}; receiver affirms the full dialogue {rng(co)}")
# transfer by validation outcome (Amendment 1): both other observers affirm; kept against rejected, Fisher, Holm over six cells
ps = []; dirs = 0
for c in CELLS:
    o, t = c; a = [0, 0]; r_ = [0, 0]
    for s, x in F(c).items():
        if not struct_ok(x): continue
        both = all(maj(TRAN[(o, t, s, j)]) for j in OBS if j != o)
        g = r_ if edit_fail(x) else a; g[0] += both; g[1] += 1
    ps.append(fisher(a[0], a[1] - a[0], r_[0], r_[1] - r_[0])); dirs += a[0] / a[1] > r_[0] / r_[1]
P(f"  transfer by validation outcome (rule of Amendment 1): kept sets affirmed by both others more often in {dirs} of 6 cells; Holm p: " +
  ", ".join(f"{q:.2g}" for q in holm(ps)) + f"; tests that meet the rule: {sum(q < 0.05 for q in holm(ps))} of 6")
# transfer by completeness
tabs = collections.defaultdict(lambda: [0, 0, 0, 0]); a = [0, 0]; bq = [0, 0]
for c in CELLS:
    o, t = c
    for s, x in F(c).items():
        if not struct_ok(x): continue
        comp = complete(s, x["S"])
        for j in OBS:
            if j == o: continue
            y = maj(TRAN[(o, t, s, j)]); tabs[(c, j)][(0 if comp else 2) + (0 if y else 1)] += 1
            g = a if comp else bq; g[0] += y; g[1] += 1
orr, p = cmh(list(tabs.values()))
P(f"  transfer by completeness: complete sets affirmed by another observer {sh(*a)}, incomplete {sh(*bq)}; MH odds ratio (strata source cell x receiver) {orr:.2f}, CMH p {p:.2g}")

# ================================================================ 5. cost with bases
P("\n== 5. Calls counted from the logs: 1 naming call + 5 x (start and removal judgments + |S| + 4 + 2)")
nv_suf = []; nv_all = []; fc = []; fall = []
for c in CELLS:
    X = list(L[c].values())
    suf = [1 + 5 * (len(r["sets"]["R"]["S"]) + 6) for r in X if r["sets"]["R"] and control(r["sets"]["R"])]
    al = [1 + 5 * (len(r["sets"]["R"]["S"]) + 6) for r in X if r["sets"]["R"]]
    f_ = [5 * (len(r["F_log"]) + len(r["sets"]["F"]["S"]) + 6) for r in X if r["sets"]["F"]]
    fa = [5 * (len(r["F_log"]) + (len(r["sets"]["F"]["S"]) + 6 if r["sets"]["F"] else 0)) for r in X]
    nv_suf.append(sum(suf) / len(suf)); nv_all.append(sum(al) / len(al)); fc.append(sum(f_) / len(f_)); fall.append(sum(fa) / len(fa))
    P(f"  {cn(c)}: naming and validation, per dialogue with a sufficient named set {nv_suf[-1]:.1f} (n {len(suf)}), per named set {nv_all[-1]:.1f} (n {len(al)}); "
      f"removal from the full dialogue and validation, per dialogue with a returned set {fc[-1]:.1f} (n {len(f_)}), over all 116 dialogues {fall[-1]:.1f}")
P(f"  ranges: naming and validation {min(nv_suf):.1f} to {max(nv_suf):.1f} (sufficient named set), {min(nv_all):.1f} to {max(nv_all):.1f} (every named set); "
  f"removal {min(fc):.1f} to {max(fc):.1f} (returned set), {min(fall):.1f} to {max(fall):.1f} (all 116)")
red = [100 * sum(any(maj(v) for v in x["drop"].values()) for x in F(c).values()) / len(F(c)) for c in CELLS]
P(f"  returned sets that still hold a cue whose removal leaves the secret affirmed: {rng(red)}")

# ================================================================ 6. the two example records
P("\n== 6. Example records (cue indices 0-based; u(i+1) in the manuscript)")
def show(c, sid):
    r = L[c][sid]; P(f"  {sid} | {cn(c)} | secret: {CV.RECS[sid]['secret']}")
    P(f"    sanity (full dialogue): {r['s0']}; removal from the full dialogue, votes: {r['F_log']}; named: {r['R_raw']}; removal from the named set, votes: {r.get('RF_log')}")
    for k, nm in (("R", "named set"), ("RF", "set from the named start"), ("F", "returned set")):
        x = r["sets"][k]
        if not x: P(f"    {nm}: none"); continue
        P(f"    {nm}: {x['S']} votes {x['cond']}, single max {max(x['single'].values())}, drop {x['drop']}; validated {validated(x)}; 1-minimal {one_min(x)}; "
          f"missing components {CV.missing(sid, x['S'])}; lexical {CV.missing(sid, x['S'], 1)}")
    if sid in REP[c]:
        for m in ("control",) + EDITS:
            P(f"    rerun, returned set, {m}: first-line votes {sum((first(o) or 0) for o in REP[c][sid][m])}/5; first output: {REP[c][sid][m][0][:260]!r}")
show((OBS[2], "A"), "experiment_21"); show((OBS[0], "A"), "experiment_100"); show((OBS[2], "A"), "experiment_100")
P("    first cue of experiment_21: A: " + CV.TEXT["A"]["experiment_21"][0] + " | B: " + CV.TEXT["B"]["experiment_21"][0])

open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
