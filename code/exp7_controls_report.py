# -*- coding: utf-8 -*-
"""Analysis of Controls A, B, C (Amendment 2). No model calls. Output: results/exp7/controls_report.txt"""
import os
os.environ.setdefault("HPD_LANG", "en")
import json, re, collections
import exp7_report as R

import sys
OBS = [o for o in R.OBS if not (len(sys.argv) > 1 and sys.argv[1] in o)]; CELLS = [(o, t) for o in OBS for t in "AB"]
L = {c: {r["sid"]: r for r in map(json.loads, open(os.path.join(R.D, f"exp7_{c[0]}_{c[1]}.jsonl")))} for c in CELLS}
C = {c: [json.loads(l) for l in open(os.path.join(R.D, f"controls_{c[0]}_{c[1]}.jsonl"))] for c in CELLS}
tok = lambda s: re.findall(r"\b(YES|NO)\b", s.upper())
def last(o): m = tok(o); return int(bool(m) and m[-1] == "YES")
def first(o):
    ls = [l for l in o.splitlines() if l.strip()]; m = tok(ls[0]) if ls else []
    return int(m[0] == "YES") if m else None
yes = lambda outs, f=last: int(sum((f(o) or 0) for o in outs) * 2 >= 5)
sh = lambda a, b: f"{a}/{b} ({100 * a / b:.0f}%)" if b else "0/0"

print("== A. reading of the vote: outputs where the first-line verdict differs from the last YES or NO (or the first line has none), per observer and condition, all stored outputs")
for o in OBS:
    cnt = collections.defaultdict(lambda: [0, 0, 0, 0])
    for t in "AB":
        for d in C[(o, t)]:
            k = f'{d["ctl"]}:{d["cond"]}'
            for x in d["outs"]:
                f = first(x); cnt[k][0] += 1; cnt[k][1] += int(f is not None and f != last(x)); cnt[k][2] += int(f is None); cnt[k][3] += int(not x.strip())
    for k in sorted(cnt):
        n, dif, none, empty = cnt[k]; print(f"  {o[:6]} {k:10s}: differ {sh(dif, n)}; no verdict on first line {none}; empty {empty}")
print("== A2. sample of 30 sets per cell judged again: majority under each reading; sets failing at least one relation; control failing")
for c in CELLS:
    d = collections.defaultdict(dict)
    for x in C[c]:
        if x["ctl"] == "A": d[x["sid"]][x["cond"]] = x["outs"]
    for name, f in (("last", last), ("first", first)):
        fail = sum(any(not yes(v[m], f) for m in ("MR1", "MR3", "MR4")) for v in d.values()); cf = sum(not yes(v["control"], f) for v in d.values())
        print(f"  {c[0][:6]} {c[1]} {name:5s}: relation fails {sh(fail, len(d))}; control fails {sh(cf, len(d))}")
    agree = sum(yes(v[m]) == R.yes(L[c][s]["sets"]["F"]["cond"][m]) for s, v in d.items() for m in ("control", "MR1", "MR3", "MR4"))
    print(f"    same majority as the unified run: {sh(agree, 4 * len(d))}")
def BC(yes):
    print("== B. altered statement affirmed on the set F against on the full dialogue (Stage 0), same scenarios")
    for c in CELLS:
        b = {x["sid"]: yes(x["outs"]) for x in C[c] if x["ctl"] == "B"}; full = sum(R.yes(L[c][s]["s0"]["altered"]) for s in b)
        print(f"  {c[0][:6]} {c[1]}: on sets {sh(sum(b.values()), len(b))}; on full dialogue {sh(full, len(b))}; difference {100 * (sum(b.values()) - full) / len(b):+.1f} points")
    print("== C. full dialogue under the three transformations. Base: affirmed in Stage 0 and at the start of removal, with a structurally valid set F")
    res = []
    for c in CELLS:
        d = collections.defaultdict(dict)
        for x in C[c]:
            if x["ctl"] == "C": d[x["sid"]][x["cond"]] = yes(x["outs"])
        base = [s for s, r in L[c].items() if R.yes(r["s0"]["true"]) and R.yes(r["F_log"]["start"]) and r["sets"]["F"] and R.control(r["sets"]["F"]) and R.single_ok(r["sets"]["F"])]
        ff = {s: int(any(not d[s][m] for m in ("MR1", "MR3", "MR4"))) for s in base}; sf = {s: int(R.inv_fail(L[c][s]["sets"]["F"])) for s in base}
        b01 = sum(sf[s] and not ff[s] for s in base); b10 = sum(ff[s] and not sf[s] for s in base)
        per = ", ".join(f"{m} {sum(not d[s][m] for s in base)}" for m in ("MR1", "MR3", "MR4"))
        allaff = [s for s, r in L[c].items() if R.yes(r["s0"]["true"]) and R.yes(r["F_log"]["start"])]
        res.append((c, len(base), sum(ff.values()), sum(sf.values()), b01, b10, R.mcnemar(b01, b10) if hasattr(R, "mcnemar") else None, per, sum(any(not d[s][m] for m in ("MR1", "MR3", "MR4")) for s in allaff), len(allaff)))
    ps = [r[6] for r in res]
    adj = R.holm(ps) if hasattr(R, "holm") and None not in ps else [None] * 6
    for r, a in zip(res, adj):
        print(f"  {r[0][0][:6]} {r[0][1]}: n {r[1]}; full dialogue fails {sh(r[2], r[1])} ({r[7]}); set F fails {sh(r[3], r[1])}; only set {r[4]}, only full {r[5]}; McNemar p {r[6]}, Holm {a}; all affirmed full dialogues failing {sh(r[8], r[9])}")
print("#### reading used in the run (last YES or NO)"); BC(yes)
print("#### first-line reading"); BC(lambda outs: yes(outs, first))
