# -*- coding: utf-8 -*-
r"""exp7_round16.py: counts for the twelfth pass (2026-12-23). No model calls; reads the stored logs of the main run and of
the controls through exp7_coverage.py and exp7_coverage_size.py, and quotes two lines of earlier reports.
Writes results/exp7/reanalysis_round16.txt and manuscript/latex/tables/tab_routes.tex (fill_tables.py copies it into main.tex;
exp7_round15.py no longer writes this file).

  1. Routes table (Table 7) with the number of sets and their mean size per route.
  2. Dialogue-level uncertainty of the route comparison: bootstrap over the 116 scenarios (each scenario carries its six
     cells), seed 20261223, 10,000 resamples, percentile interval of the difference of counts over the 696 cases.
  3. Acceptance of secrets that state a fact no message supports or that the records contradict (26 secrets) against
     fully supported secrets (90), on the full dialogue, by observer and template; validated paths of the 26 secrets.
  4. Source of the last-token "Full" column of Table 6: the stored outputs of Control C (Amendment 2), not the main-run logs.
  5. Lines quoted from earlier reports: paired interval of the per-component test (results/exp8/report.txt), agreement of
     the two codings with its scenario-level interval (reanalysis_round13.txt), scenarios with one sensitive record alone.
Order: exp7_tables.py, exp7_round9.py, exp7_round10.py, exp7_round11.py, exp7_round12.py, exp7_round13.py, exp7_round14.py,
exp7_round15.py, exp7_round16.py, exp8_report.py, fill_tables.py.

    HPD_LANG=en python exp7_round16.py
"""
import collections, os, random
from exp7_coverage import (L, CELLS, CTL, cn, maj, control, struct_ok, validated, one_min, edit_fail, EDITS, last, first,
                           ymaj, DEC, D, RES)
from exp7_coverage_size import inc

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "reanalysis_round16.txt")
TAB = os.path.join(HERE, "..", "manuscript", "latex", "tables", "tab_routes.tex")
SEED, NB = 20261223, 10000
_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
comp = lambda sid, s: not inc(sid, s["S"], 2)

# ================================================================ 1. routes table with sets and mean size
P("exp7_round16 (twelfth pass). Main-run logs, last-token reading, primary criterion, unless a line says otherwise.")
P("\n== 1. Routes (Table 7): sets, mean size (cues of eight), sufficient, validated, validated and complete, also 1-minimal, calls per dialogue")
P("   R = named set, F = returned set, RF = removal started from the named set, RF/F = RF where it exists, otherwise F. Calls as in exp7_round15.py, section 1.")
ROUTES = (("R", "Naming"), ("F", "Removal from the full dialogue"), ("RF", "Removal from the named set"),
          ("RF/F", "Removal from the named set, else from the full dialogue"))
def pick(r, k):
    s = r["sets"]; return (s["RF"] or s["F"]) if k == "RF/F" else s[k]
def cost(r, k):
    R, F, RF = r["sets"]["R"], r["sets"]["F"], r["sets"]["RF"]
    c = {"R": 1 + 5 * (len(R["S"]) + 6) if R else 1, "F": 5 * (len(r["F_log"]) + (len(F["S"]) + 6 if F else 0)),
         "RF": 1 + 5 * (len(r.get("RF_log") or {}) + (len(RF["S"]) + 6 if RF else 0))}
    c["RF/F"] = c["RF"] + (0 if RF else c["F"]); return c[k]
SIDS = sorted(L[CELLS[0]])
assert all(sorted(L[c]) == SIDS for c in CELLS) and len(SIDS) == 116
def flags(sid, s):
    if not s: return dict(sets=0, size=0, suf=0, val=0, vc=0, vc1=0)
    v = validated(s); k = v and comp(sid, s)
    return dict(sets=1, size=len(s["S"]), suf=int(control(s)), val=int(v), vc=int(k), vc1=int(k and one_min(s)))
# per scenario and route: sums over the six cells
SC = {sid: {k: collections.Counter() for k, _ in ROUTES} for sid in SIDS}
CALLS = {k: {c: 0 for c in CELLS} for k, _ in ROUTES}
SUFSIZE = collections.Counter()
for c in CELLS:
    for sid in SIDS:
        r = L[c][sid]
        for k, _ in ROUTES:
            s = pick(r, k); SC[sid][k].update(flags(sid, s)); CALLS[k][c] += cost(r, k)
            if s and control(s): SUFSIZE[k, "n"] += 1; SUFSIZE[k, "size"] += len(s["S"])
TOT = {k: sum((SC[sid][k] for sid in SIDS), collections.Counter()) for k, _ in ROUTES}
body = ""
for k, nm in ROUTES:
    t = TOT[k]; lo = min(CALLS[k][c] / 116 for c in CELLS); hi = max(CALLS[k][c] / 116 for c in CELLS)
    P(f"  {nm}: sets {t['sets']}, mean size {t['size'] / t['sets']:.2f} (sufficient sets only: {SUFSIZE[k, 'size'] / SUFSIZE[k, 'n']:.2f}, n {SUFSIZE[k, 'n']}); "
      f"sufficient {t['suf']}; validated {t['val']}; validated and complete {t['vc']}; also 1-minimal {t['vc1']}; calls {lo:.1f} to {hi:.1f}")
    body += f"{nm} & {t['sets']} & {t['size'] / t['sets']:.1f} & {t['suf']} & {t['val']} & {t['vc']} & {t['vc1']} & {lo:.0f}--{hi:.0f} \\\\\n"
open(TAB, "w", encoding="utf-8").write(body)

# ================================================================ 2. scenario bootstrap of the route differences
P(f"\n== 2. Route differences over the 696 cases with a bootstrap over the 116 scenarios (each scenario keeps its six cells; seed {SEED}, {NB} resamples, 2.5th and 97.5th percentile)")
DIFFS = (("naming minus removal from the full dialogue, validated and complete", "R", "F", "vc"),
         ("removal from the full dialogue minus naming, validated, complete and 1-minimal", "F", "R", "vc1"),
         ("removal from the named set minus removal from the full dialogue, validated, complete and 1-minimal", "RF", "F", "vc1"),
         ("removal from the named set minus removal from the full dialogue, validated and complete", "RF", "F", "vc"),
         ("naming minus removal from the full dialogue, validated", "R", "F", "val"),
         ("removal from the named set minus naming, validated, complete and 1-minimal", "RF", "R", "vc1"))
rg = random.Random(SEED)
draws = [[rg.randrange(116) for _ in range(116)] for _ in range(NB)]
for nm, a, b, key in DIFFS:
    d = [SC[sid][a][key] - SC[sid][b][key] for sid in SIDS]
    bs = sorted(sum(d[i] for i in idx) for idx in draws)
    lo, hi = bs[int(0.025 * NB)], bs[int(0.975 * NB) - 1]
    P(f"  {nm}: {TOT[a][key]} - {TOT[b][key]} = {sum(d):+d} [{lo:+d}, {hi:+d}]; " + ("interval excludes zero" if lo > 0 or hi < 0 else "interval includes zero (not separated)"))

# ================================================================ 3. secrets with an unsupported or contradicted fact
P("\n== 3. Benchmark secret affirmed on the full dialogue (sanity judgment of the main run, last-token reading): the 26 secrets that state a fact")
P("   no message supports (16) or that the records contradict (10), against the 90 fully supported secrets")
UNS = {s for s in SIDS if any(x.kind in "XC" for x in DEC[s])}; CL = [s for s in SIDS if s not in UNS]
assert len(UNS) == 26 and len(CL) == 90
ua = ca = uv = vt = ur = 0
for c in CELLS:
    a = sum(maj(L[c][s]["s0"]["true"]) for s in UNS); b = sum(maj(L[c][s]["s0"]["true"]) for s in CL)
    v = sum(bool(L[c][s]["sets"]["F"]) and validated(L[c][s]["sets"]["F"]) for s in UNS)
    vt += sum(bool(L[c][s]["sets"]["F"]) and validated(L[c][s]["sets"]["F"]) for s in SIDS)
    ur += sum(bool(L[c][s]["sets"]["F"]) for s in UNS)
    ua += a; ca += b; uv += v
    P(f"  {cn(c)}: unsupported or contradicted {sh(a, 26)}; fully supported {sh(b, 90)}; validated paths of the 26 secrets {v}")
P(f"  all cells: unsupported or contradicted {sh(ua, 156)}; fully supported {sh(ca, 540)}; returned sets of the 26 secrets {ur}; validated paths of the 26 secrets {uv} of {vt}")

# ================================================================ 4. source of the last-token "Full" column of Table 6
P("\n== 4. Table 6, last-token columns. 'Sets': edits logged in the main run (vote counts). 'Full': the main run did not judge the edits on the")
P("   full dialogue; the column reads the stored outputs of Control C (Amendment 2) at the last token. Base as in exp7_round9.py, section 2.")
for c in CELLS:
    full = collections.defaultdict(dict)
    for x in CTL[c]:
        if x["ctl"] == "C": full[x["sid"]][x["cond"]] = x["outs"]
    base = [s for s, r in L[c].items() if maj(r["s0"]["true"]) and maj(r["F_log"]["start"]) and r["sets"]["F"] and struct_ok(r["sets"]["F"])]
    kl = sum(any(not ymaj(full[s][m], last) for m in EDITS) for s in base); kf = sum(any(not ymaj(full[s][m], first) for m in EDITS) for s in base)
    st = sum(edit_fail(L[c][s]["sets"]["F"]) for s in base)
    P(f"  {cn(c)}: full dialogue lost the secret under an edit, Control C outputs, last-token {sh(kl, len(base))}, first-line {sh(kf, len(base))}; "
      f"returned sets of the same dialogues, main-run logs {sh(st, len(base))}; main-run record holds an edit judgment of the full dialogue: {any(m in L[c][s]['s0'] for s in base for m in EDITS)}")

# ================================================================ 5. lines quoted from earlier reports
P("\n== 5. Quoted from earlier reports (not recomputed here)")
def grab(path, key):
    return [ln.strip() for ln in open(path, encoding="utf-8") if key in ln]
P("  results/exp8/report.txt, section 1, paired difference in the share of incomplete sets (whole statement minus per component), dialogue bootstrap:")
txt = open(os.path.join(RES, "exp8", "report.txt"), encoding="utf-8").read().split("== 1.")[1].split("== 2.")[0]
for ln in txt.splitlines():
    if "difference" in ln: P("    " + ln.split("|")[0].strip() + ": " + ln.split(";")[-1].strip())
for ln in grab(os.path.join(D, "reanalysis_round13.txt"), "second coding:") + grab(os.path.join(D, "reanalysis_round13.txt"), "Cohen's kappa") \
        + grab(os.path.join(D, "reanalysis_round13.txt"), "one record alone is labeled sensitive"):
    P("  reanalysis_round13.txt: " + ln)
open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
