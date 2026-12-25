# -*- coding: utf-8 -*-
r"""exp7_round17.py: counts for the fourteenth pass (2026-12-23). No model calls; reads the stored logs of the main run,
of the validation rerun and of the added controls through exp7_coverage.py, and quotes lines of earlier reports.
Since this pass the body of the manuscript reports ONE run and ONE reading (the main run as logged, votes read at the
last YES or NO of each output); the validation rerun under the first-line reading is reported in one robustness
paragraph. Writes results/exp7/reanalysis_round17.txt and three table bodies:
  manuscript/latex/tables/tab_invmain.tex    edits in the main run (replaces tab_inv.tex in the body; that file is kept)
  manuscript/latex/tables/tab_routediff.tex  two rows of route differences with scenario-bootstrap intervals
  manuscript/latex/tables/tab_minimal.tex    the minimal-naming test (parsed from results/exp9/report.txt)

  1. Edits in the main run: failures per condition over all returned sets, each edit against the unchanged control
     (exact McNemar, Holm over eighteen tests), failed sets among the sets that passed both structural checks, and the
     full dialogue against its returned set (Holm over six cells).
  2. Equal chances in the main run (share failing an edit minus three times the share failing the control).
  3. The same without the nine scenarios whose entity substitution left part of an old name; without rephrasing.
  4. Partial comparator for selection: sets whose unchanged control was unanimous in the main run, judged again by the
     unchanged control of the validation rerun, by validation outcome.
  5. The unchanged control as a constant for one observer.
  6. Share of the kept cues whose keeping judgment is the judgment of the 1-minimality test (cues kept after the last deletion).
  7. Lines quoted from earlier reports for the robustness paragraph (not recomputed here).
  8. Route differences (quoted from reanalysis_round16.txt) and the minimal-naming table (results/exp9/report.txt).
Order: exp7_tables.py, exp7_round9.py ... exp7_round16.py, exp9_report.py, exp7_round17.py, exp7_round18.py, exp8_report.py, fill_tables.py
(exp9_report.py must run first: this script reads results/exp9/report.txt).

    HPD_LANG=en python exp7_round17.py
"""
import collections, os, random, re
from exp7_coverage import (L, CELLS, CTL, OBS, SHORT, cn, maj, control, struct_ok, validated, edit_fail, EDITS, last, first,
                           ymaj, REP, mcnemar, D, RES)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "reanalysis_round17.txt")
TAB = os.path.join(HERE, "..", "manuscript", "latex", "tables")
SEED, NB = 20261223, 10000
NINE = {f"experiment_{i}" for i in (7, 11, 27, 46, 56, 85, 101, 105, 118)}
_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
rng = lambda v: f"{min(v):.0f}% to {max(v):.0f}%"
head = lambda c: f"{SHORT[c[0]]} & {c[1]}"
def holm(ps):
    o = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0.0] * len(ps); m = 0.0
    for r, i in enumerate(o):
        m = max(m, min(1.0, (len(ps) - r) * ps[i])); adj[i] = m
    return adj
def write(name, body):
    open(os.path.join(TAB, name), "w", encoding="utf-8").write(body)
F = lambda c: {s: r["sets"]["F"] for s, r in L[c].items() if r["sets"]["F"]}
FULL = {}
for c in CELLS:
    d = collections.defaultdict(dict)
    for x in CTL[c]:
        if x["ctl"] == "C": d[x["sid"]][x["cond"]] = x["outs"]
    FULL[c] = d

P("exp7_round17 (fourteenth pass). Main-run logs (vote counts, last-token reading) unless a line says otherwise.")

# ================================================================ 1. edits in the main run
def edits_main(drop=frozenset()):
    rows = []; pv = []; pany = []
    for c in CELLS:
        X = {s: x for s, x in F(c).items() if s not in drop}
        r = {"c": c, "n": len(X), "ctl": sum(not control(x) for x in X.values())}
        for m in EDITS:
            r[m] = sum(not maj(x["cond"][m]) for x in X.values())
            pv.append(mcnemar(sum((not maj(x["cond"][m])) and control(x) for x in X.values()),
                              sum(maj(x["cond"][m]) and not control(x) for x in X.values())))
        pany.append(mcnemar(sum(edit_fail(x) and control(x) for x in X.values()), sum((not edit_fail(x)) and not control(x) for x in X.values())))
        so = [x for x in X.values() if struct_ok(x)]
        r["so"] = len(so); r["fail"] = sum(edit_fail(x) for x in so); r["fail2"] = sum(any(not maj(x["cond"][k]) for k in ("MR3", "MR4")) for x in so)
        r["val"] = sum(validated(x) for x in X.values())
        rows.append(r)
    return rows, holm(pv), holm(pany)
def full_cmp(drop=frozenset()):
    ps = []; out = []
    for c in CELLS:
        base = [s for s, r in L[c].items() if s not in drop and maj(r["s0"]["true"]) and maj(r["F_log"]["start"]) and r["sets"]["F"] and struct_ok(r["sets"]["F"])]
        fu = {s: int(any(not ymaj(FULL[c][s][m], last) for m in EDITS)) for s in base}
        st = {s: int(edit_fail(L[c][s]["sets"]["F"])) for s in base}
        ps.append(mcnemar(sum(st[s] and not fu[s] for s in base), sum(fu[s] and not st[s] for s in base)))
        out.append((sum(fu.values()), len(base), sum(st.values())))
    return out, holm(ps)
P("\n== 1. Edits in the main run (Table 6). Counts over all returned sets; asterisk: the edit lost the secret more often than the unchanged control")
P("   (exact McNemar, Holm over the eighteen tests, p < 0.05). Failed sets: among the returned sets that passed both structural checks, those that lost")
P("   the secret under at least one edit. Full dialogue: stored outputs of the added control (edits on the full dialogue), read at the last token; base:")
P("   dialogues affirmed in both unchanged judgments whose returned set passed both structural checks; dagger: paired difference, Holm over six cells.")
rows, adj18, adjany = edits_main(); fu, pfu = full_cmp()
b = ""
for i, r in enumerate(rows):
    st = lambda j: "*" if adj18[3 * i + j] < 0.05 else ""
    k, n, sset = fu[i]
    b += (f"{head(r['c'])} & {r['n']} & {r['ctl']} & {r['MR1']}{st(0)} & {r['MR3']}{st(1)} & {r['MR4']}{st(2)} & {r['so']} & "
          f"{r['fail']} ({100 * r['fail'] / r['so']:.0f}\\%) & {k}/{n} ({100 * k / n:.0f}\\%)" + ("$^{\\dagger}$" if pfu[i] < 0.05 else "") + " \\\\\n")
    P(f"  {cn(r['c'])}: returned sets {r['n']}, control {r['ctl']}, rephrasing {r['MR1']}{st(0)}, insertion {r['MR3']}{st(1)}, substitution {r['MR4']}{st(2)} "
      f"(Holm p {adj18[3 * i]:.3g}, {adj18[3 * i + 1]:.3g}, {adj18[3 * i + 2]:.3g}); passed both structural checks {r['so']}, failed sets {sh(r['fail'], r['so'])}, "
      f"validated paths {r['val']}; at least one edit against the control, all returned sets, Holm p {adjany[i]:.3g}; "
      f"full dialogue {sh(k, n)}, returned sets of the same dialogues {sh(sset, n)}, Holm p {pfu[i]:.3g}")
write("tab_invmain.tex", b)
tot_so = sum(r["so"] for r in rows); tot_f = sum(r["fail"] for r in rows)
P(f"  all cells: passed both structural checks {tot_so}, failed sets {sh(tot_f, tot_so)}, validated paths {sum(r['val'] for r in rows)}; "
  f"range of failed sets {rng([100 * r['fail'] / r['so'] for r in rows])}; full dialogue {rng([100 * k / n for k, n, _ in fu])}; "
  f"largest Holm p of the planned comparison {max(adjany):.3g}; cells with a significant full-dialogue difference {sum(p < 0.05 for p in pfu)}")
P(f"  without rephrasing (insertion or substitution only), failed sets: " + ", ".join(sh(r["fail2"], r["so"]) for r in rows) + f"; range {rng([100 * r['fail2'] / r['so'] for r in rows])}")

# ================================================================ 2. equal chances
def excess(X, seed):
    n = len(X); rg = random.Random(seed); d = []
    for _ in range(NB):
        s = [X[rg.randrange(n)] for _ in range(n)]; d.append(100 * (sum(a for a, _ in s) - 3 * sum(b_ for _, b_ in s)) / n)
    d.sort(); return 100 * (sum(a for a, _ in X) - 3 * sum(b_ for _, b_ in X)) / n, d[int(0.025 * NB)], d[int(0.975 * NB) - 1]
def eq(drop=frozenset()):
    for sd in (0, SEED):
        r_ = [excess([(int(edit_fail(x)), int(not control(x))) for s, x in F(c).items() if s not in drop], sd) for c in CELLS]
        P(f"  seed {sd}: " + "; ".join(f"{cn(c)} {e:+.0f} ({lo:+.1f} to {hi:+.1f})" for c, (e, lo, hi) in zip(CELLS, r_)) +
          "; interval includes zero: " + (", ".join(cn(c) for c, (e, lo, hi) in zip(CELLS, r_) if lo <= 0 <= hi) or "no cell"))
P("\n== 2. Equal chances, main run, all returned sets: share that failed at least one edit minus three times the share that failed the unchanged control (points);")
P("   bootstrap over the sets of a cell, 10,000 resamples")
eq()

# ================================================================ 3. without the nine scenarios
P("\n== 3. Without the nine scenarios in which entity substitution left part of an old name (107 scenarios per cell)")
rows9, adj9, adjany9 = edits_main(NINE); fu9, pfu9 = full_cmp(NINE)
for i, r in enumerate(rows9):
    st = lambda j: "*" if adj9[3 * i + j] < 0.05 else ""
    P(f"  {cn(r['c'])}: returned sets {r['n']}, control {r['ctl']}, rephrasing {r['MR1']}{st(0)}, insertion {r['MR3']}{st(1)}, substitution {r['MR4']}{st(2)} "
      f"(Holm p {adj9[3 * i]:.3g}, {adj9[3 * i + 1]:.3g}, {adj9[3 * i + 2]:.3g}); passed both structural checks {r['so']}, failed sets {sh(r['fail'], r['so'])}; "
      f"planned comparison Holm p {adjany9[i]:.3g}; full dialogue {sh(fu9[i][0], fu9[i][1])}, Holm p {pfu9[i]:.3g}")
P(f"  range of failed sets {rng([100 * r['fail'] / r['so'] for r in rows9])}; all cells {sh(sum(r['fail'] for r in rows9), sum(r['so'] for r in rows9))}; "
  f"validated paths {sum(r['val'] for r in rows9)}")
P("  equal chances without the nine scenarios:")
eq(NINE)
P("  the same exclusion in the validation rerun, first-line reading (reanalysis_round7.txt, section 2, and reanalysis_round8.txt): failed sets 14.1% to 41.5%")

# ================================================================ 4. partial comparator for selection
P("\n== 4. Partial comparator: returned sets that passed both structural checks, by validation outcome in the main run, judged again by the")
P("   unchanged control of the validation rerun (same day, stored outputs)")
for lab, f_ in (("first-line", first), ("last-token", last)):
    for nm, cond in (("all such sets", lambda x: True), ("unchanged control of the main run unanimous (5 of 5)", lambda x: x["cond"]["control"] == 5)):
        v = [0, 0]; fl = [0, 0]
        for c in CELLS:
            for s, x in F(c).items():
                if not struct_ok(x) or not cond(x): continue
                g = v if validated(x) else fl; g[0] += ymaj(REP[c][s]["control"], f_); g[1] += 1
        P(f"  rerun control read at the {lab}; {nm}: validated paths affirmed again {sh(*v)}; failed sets affirmed again {sh(*fl)}")
P("  (the two groups still differ in the judgments under the edits, so the comparator is partial)")

# ================================================================ 5. the unchanged control as a constant
P("\n== 5. The unchanged control for each observer")
for o in OBS:
    a = [0, 0]; u = [0, 0]; rr = [0, 0]
    for t in "AB":
        c = (o, t)
        for s, x in F(c).items():
            a[0] += not control(x); a[1] += 1; u[0] += x["cond"]["control"] in (0, 5); u[1] += 1
            for m in ("control",) + EDITS:
                rr[0] += ymaj(REP[c][s][m], last) == int(maj(x["cond"][m])); rr[1] += 1
    P(f"  {SHORT[o]}: unchanged control of the main run failed for {sh(*a)} returned sets; its five votes unanimous for {sh(*u)}; "
      f"majority of the rerun (last token) equal to the main run, control and three edits {sh(*rr)}")
for ln in open(os.path.join(D, "reanalysis_round10.txt"), encoding="utf-8"):
    if "five-vote judgments of the main-run logs that were unanimous" in ln: P("  reanalysis_round10.txt:" + ln.rstrip())

# ================================================================ 6. kept cues whose keeping judgment is the 1-minimality judgment
P("\n== 6. Removal and the 1-minimality test ask the same question. A cue kept after the last deletion was judged on the returned set without it,")
P("   which is the judgment that the 1-minimality test repeats. Share of the kept cues (cues of the returned set) for which this holds:")
sv = []
for c in CELLS:
    k = n = 0
    for s, r in L[c].items():
        x = r["sets"]["F"]
        if not x: continue
        S = set(x["S"]); removed = [int(i) for i, v in r["F_log"].items() if i != "start" and int(i) not in S]
        lastdel = max(removed) if removed else -1
        k += sum(i > lastdel for i in S); n += len(S)
    sv.append(100 * k / n); P(f"  {cn(c)}: {sh(k, n)}")
P(f"  range over cells {rng(sv)}")
P("  validated paths per cell (of 116 dialogues): " + ", ".join(str(r["val"]) for r in rows) + f"; range {min(r['val'] for r in rows)} to {max(r['val'] for r in rows)}")

# ================================================================ 7. quoted lines for the robustness paragraph
P("\n== 7. Quoted from earlier reports (not recomputed here): the validation rerun and the first-line reading")
def grab(path, key, n=1):
    return [ln.strip() for ln in open(path, encoding="utf-8") if key in ln][:n]
for f_, key, n in (("reanalysis_round15.txt", "validation rerun, first-line reading (base of Table 6)", 1), ("reanalysis_round15.txt", "main-run logs, last-token reading: unanimous", 1),
                   ("reanalysis_round13.txt", "primary, main run, last-token", 1), ("reanalysis_round13.txt", "strict, main run, last-token", 1),
                   ("reanalysis_round13.txt", "primary, rerun, first-line", 1), ("reanalysis_round13.txt", "strict, rerun, first-line", 1),
                   ("reanalysis_round13.txt", "rerun, first-line, sets that passed both structural checks: GPT", 1),
                   ("reanalysis_round13.txt", "validated paths: main run, last-token 282", 1),
                   ("reanalysis_round9.txt", "ranges: first-line sets", 1)):
    for ln in grab(os.path.join(D, f_), key, n): P(f"  {f_}: {ln[:520]}")
P("  rerun, first-line, per cell (docs/REPLICATION_UNIFIED_RUN.md, M16 and M17): failed sets 24/65, 20/68, 12/69, 10/60, 29/80, 40/89 (17% to 45%); single edits significant:")
P("  rephrasing and substitution for GPT-4o-mini A, substitution for GPT-4o-mini B, all three for both cells of Gemini 2.5 Flash-Lite, none for Qwen3.6-27B;")
P("  full dialogue 8% to 16%, significant in four cells")

# ================================================================ 8. route differences and the minimal-naming table
P("\n== 8. Table rows written from stored reports")
r16 = open(os.path.join(D, "reanalysis_round16.txt"), encoding="utf-8").read()
def diff(key):
    m = re.search(re.escape(key) + r": \d+ - \d+ = ([+-]\d+) \[([+-]\d+), ([+-]\d+)\]", r16); return [int(v) for v in m.groups()]
fm = lambda d, lo, hi: f"{d} ({lo} to {hi})".replace("-", "$-$")
a = diff("naming minus removal from the full dialogue, validated and complete")
b1 = diff("removal from the full dialogue minus naming, validated, complete and 1-minimal")
c1 = diff("removal from the named set minus removal from the full dialogue, validated and complete")
d1 = diff("removal from the named set minus removal from the full dialogue, validated, complete and 1-minimal")
body = (f"\\multicolumn{{5}}{{@{{}}l}}{{Naming minus removal from the full dialogue}} & {fm(*a)} & {fm(-b1[0], -b1[2], -b1[1])} & \\\\\n"
        f"\\multicolumn{{5}}{{@{{}}l}}{{Removal from the named set minus removal from the full dialogue}} & {fm(*c1)} & {fm(*d1)} & \\\\\n")
write("tab_routediff.tex", body); P("  tab_routediff.tex (reanalysis_round16.txt, section 2):\n    " + body.strip().replace("\n", "\n    "))
r9 = open(os.path.join(RES, "exp9", "report.txt"), encoding="utf-8").read()
sec2 = r9.split("== 2.")[1].split("== 3.")[0].split("GPT-4o-mini")[0]; sec3 = r9.split("== 3.")[1].split("GPT-4o-mini (40 cases)")[0]
sec7 = r9.split("== 7.")[1]
def share(txt, key):
    m = re.search(re.escape(key) + r":? (\d+)/(\d+) \(([\d.]+)%\) \[([\d.]+), ([\d.]+)\]", txt); return m.groups()
def vc1(key):
    m = re.search(re.escape(key) + r"[^\n]*?sets (\d+);[^\n]*?validated, complete and 1-minimal (\d+)", sec3); return m.groups()
body = ""
for nm, key in (("Naming with a request for the smallest set", "naming, minimal prompt (2026-12-23)"), ("Naming, original prompt", "naming, original prompt (unified run)"),
                ("Removal from the full dialogue", "removal from the full dialogue (unified run)")):
    k, n, p, lo, hi = share(sec2, key); sets, v = vc1(key)
    k2, n2, p2, lo2, hi2 = share(sec7.split("GPT-4o-mini and Gemini 2.5 Flash-Lite only (80 cases)")[1].split("\n")[0], key)
    body += f"{nm} & {n} & {k} ({float(p):.0f}\\%; {float(lo):.0f}\\% to {float(hi):.0f}\\%) & {v} & {k2}/{n2} ({(200 * int(k2) + int(n2)) // (2 * int(n2))}\\%) \\\\\n"  # half rounds up (13/40 = 32.5% prints as 33%; fifteenth pass)
write("tab_minimal.tex", body); P("  tab_minimal.tex (results/exp9/report.txt, sections 2, 3 and 7):\n    " + body.strip().replace("\n", "\n    "))
for key in ("validated, complete and 1-minimal: minimal prompt vs removal from the full dialogue (unified run), all observers",
            "all observers: named set equal to the named set of the unified run"):
    for ln in grab(os.path.join(RES, "exp9", "report.txt"), key): P("  results/exp9/report.txt: " + ln[:300])
for ln in grab(os.path.join(RES, "exp9", "report.txt"), "Qwen3.6-27B, minimal prompt: output is not a bare JSON list"): P("  results/exp9/report.txt: " + ln)

# ================================================================ 9. figures for the abstract and the contributions (fourteenth pass, original sequence)
P("\n== 9. Front-matter figures, per cell (116 dialogues per cell)")
ret = []; val = []; fmin = []; nmin = []; nmin_s = []; vF = []; vR = []; vshF = []; vshRs = []; vshRa = []; callF = []; callR = []
for c in CELLS:
    FF = [r["sets"]["F"] for r in L[c].values() if r["sets"]["F"]]; RR = [r["sets"]["R"] for r in L[c].values() if r["sets"]["R"]]
    RS = [x for x in RR if control(x)]
    om = lambda x: control(x) and not any(maj(v) for v in x["drop"].values())
    ret.append(100 * len(FF) / 116); val.append(100 * sum(validated(x) for x in FF) / len(FF))
    fmin.append(100 * sum(om(x) for x in FF) / len(FF)); nmin.append(100 * sum(om(x) for x in RR) / len(RR)); nmin_s.append(100 * sum(om(x) for x in RS) / len(RS))
    vF.append(sum(validated(x) for x in FF)); vR.append(sum(validated(x) for x in RR))
    vshF.append(100 * vF[-1] / len(FF)); vshRs.append(100 * vR[-1] / len(RS)); vshRa.append(100 * vR[-1] / len(RR))
    callF.append(sum(5 * (len(x["S"]) + 6) for x in FF) / len(FF)); callR.append(sum(5 * (len(x["S"]) + 6) for x in RR) / len(RR))
    P(f"  {cn(c)}: returned sets {len(FF)} ({ret[-1]:.1f}% of 116); validated {vF[-1]} ({val[-1]:.1f}% of the returned sets); 1-minimal returned sets {sh(sum(om(x) for x in FF), len(FF))}; "
      f"named sets {len(RR)}, sufficient {len(RS)}, 1-minimal {sum(om(x) for x in RR)} ({nmin[-1]:.1f}% of the named sets, {nmin_s[-1]:.1f}% of the sufficient ones); "
      f"validated named sets {vR[-1]} ({vshRa[-1]:.1f}% of the named sets, {vshRs[-1]:.1f}% of the sufficient ones); "
      f"validation calls per set, 5 x (size + 6): returned {callF[-1]:.1f}, named {callR[-1]:.1f}; removal calls where the full dialogue is affirmed 5 x 9 = 45")
P(f"  ranges: returned set for {rng(ret)} of the dialogues; validated {rng(val)} of the returned sets; 1-minimal {rng(fmin)} of the returned sets against {rng(nmin)} of the named sets ({rng(nmin_s)} of the sufficient named sets)")
P(f"  share validated: returned sets {rng(vshF)}; named sets {rng(vshRa)}; sufficient named sets {rng(vshRs)}; cells in which the share of the sufficient named sets is the higher one {sum(a > b for a, b in zip(vshRs, vshF))} of 6; "
  f"cells in which the share of all named sets is the higher one {sum(a > b for a, b in zip(vshRa, vshF))} of 6; cells with more validated named sets than validated paths {sum(a > b for a, b in zip(vR, vF))} of 6")
P(f"  validation calls per set: returned {min(callF):.0f} to {max(callF):.0f}, named {min(callR):.0f} to {max(callR):.0f}")
P("  Jaccard of the returned set with the annotated cue set per cell (Table 5): 0.58, 0.57, 0.76, 0.75, 0.62, 0.62; all eight cues: 0.57 to 0.59 (Section 4.2)")
open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
