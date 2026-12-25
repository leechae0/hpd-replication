# -*- coding: utf-8 -*-
"""exp7_reanalysis.py: re-analyses of the unified-run logs asked for in review round 2 (no model calls).
These are not in the protocol and are reported as post hoc."""
import io, contextlib, json, os, re
with contextlib.redirect_stdout(io.StringIO()):
    import exp7_report as R
from export_records import load_records, turns_of
CELLS = [(o, t) for o in R.OBS for t in "AB"]
L = {c: R.load(*c) for c in CELLS}
REC = {r["sid"]: r for r in load_records()}
sh = lambda k, n: f"{k}/{n} ({100 * k / n:.0f}%)" if n else "0/0"
F = lambda c: {s: r["sets"]["F"] for s, r in L[c].items() if r["sets"]["F"]}

print("== A. each condition against the unchanged control, all returned sets (b = condition fails & control passes, c = reverse)")
for k in ("MR1", "MR3", "MR4", "order", "field"):
    ps = []; rows = []
    for c in CELLS:
        X = list(F(c).values())
        b = sum((not R.yes(x["cond"][k])) and R.control(x) for x in X); cc = sum(R.yes(x["cond"][k]) and not R.control(x) for x in X)
        ps.append(R.mcnemar(b, cc)); rows.append((b, cc, sum(not R.yes(x["cond"][k]) for x in X), len(X)))
    adj = R.holm(ps)
    print(f"  {k}: " + "; ".join(f"{r[2]}/{r[3]} fail, {r[0]} vs {r[1]}, Holm {a:.2g}" for r, a in zip(rows, adj)))
print("== B. any of three relations fails, all returned sets, against 1-(1-c)^3 from the control rate c; and two or more fail")
for c in CELLS:
    X = list(F(c).values()); n = len(X); cf = sum(not R.control(x) for x in X) / n
    any3 = sum(R.inv_fail(x) for x in X); two = sum(sum(not R.yes(x["cond"][k]) for k in R.INV3) >= 2 for x in X)
    print(f"  {c[0][:6]} {c[1]}: any of three {sh(any3, n)}; expected from control alone {100 * (1 - (1 - cf) ** 3):.0f}%; two or more {sh(two, n)}; control {sh(n - sum(map(R.control, X)), n)}")
print("== C. structurally valid sets failing insertion or entity substitution (rephrasing left out)")
for c in CELLS:
    X = [x for x in F(c).values() if R.control(x) and R.single_ok(x)]
    print(f"  {c[0][:6]} {c[1]}: {sh(sum(R.inv_fail(x, ('MR3', 'MR4')) for x in X), len(X))}; validated without rephrasing {sum(not R.inv_fail(x, ('MR3', 'MR4')) for x in X)}")
print("== D. transfer, structurally valid F sets, per receiver; conditioned on the receiver affirming the secret on the full dialogue")
T = {}
for r in {r["key"]: r for r in map(json.loads, open(os.path.join(R.D, "followup_transfer.jsonl")))}.values():
    T[(r["source"], r["template"], r["sid"], r["judge"])] = R.yes(r["votes"])
for (o, t) in CELLS:
    for j in R.OBS:
        if j == o: continue
        allv = []; cond = []
        for sid, x in F((o, t)).items():
            if not (R.control(x) and R.single_ok(x)): continue
            v = T[(o, t, sid, j)]; allv.append(v)
            if R.yes(L[(j, t)][sid]["s0"]["true"]): cond.append(v)
        print(f"  {o[:6]} {t} -> {j[:6]}: all {sh(sum(allv), len(allv))}; receiver affirms full dialogue {sh(sum(cond), len(cond))}")
print("   same-observer re-judgment (control) " + ", ".join(sh(sum(map(R.control, F(c).values())), len(F(c))) for c in CELLS))
print("== E. validated share among sufficient sets: named / removal from full")
for c in CELLS:
    out = []
    for k in ("R", "F"):
        X = [r["sets"][k] for r in L[c].values() if r["sets"][k] and R.control(r["sets"][k])]
        out.append(sh(sum(map(R.validated, X)), len(X)) + " 1-min " + sh(sum(map(R.one_min, X)), len(X)))
    print(f"  {c[0][:6]} {c[1]}: named {out[0]} | removal {out[1]}")
print("== G. returned set against the cues whose record values the secret quotes (Jaccard), and against the annotation")
def quoted(rec):
    z = rec["secret"].lower(); out = []
    for i, cue in enumerate(rec["cues"]):
        vals = {str(v).strip().lower() for row in cue["rows"] for v in (row.values() if isinstance(row, dict) else row)}
        if any(len(v) >= 3 and re.search(r"(?<![\w.])" + re.escape(v) + r"(?![\w])", z) for v in vals): out.append(i)
    return out
Q = {s: quoted(r) for s, r in REC.items()}
print("   mean size of the quoted-value set", round(sum(map(len, Q.values())) / len(Q), 2), "empty", sum(not q for q in Q.values()))
for c in CELLS:
    f = F(c); jq = sum(R.jacc(x["S"], Q[s]) for s, x in f.items()) / len(f); jg = sum(R.jacc(x["S"], REC[s]["gt"]) for s, x in f.items()) / len(f)
    eq = sum(set(x["S"]) == set(Q[s]) for s, x in f.items()); sub = sum(set(x["S"]) <= set(Q[s]) for s, x in f.items())
    print(f"  {c[0][:6]} {c[1]}: Jaccard with quoted-value cues {jq:.2f}, with annotation {jg:.2f}; identical {eq}/{len(f)}; subset {sub}/{len(f)}")
print("== H. dialogues with a validated F for exactly one of two: between observers (same template) and between templates (same observer)")
V = {c: {s: int(bool(x) and R.validated(x)) for s, x in ((s, r["sets"]["F"]) for s, r in L[c].items())} for c in CELLS}
for t in "AB":
    print("  template", t, [sum(V[(a, t)][s] != V[(b, t)][s] for s in V[(a, t)]) for i, a in enumerate(R.OBS) for b in R.OBS[i + 1:]])
print("  between templates", [sum(V[(o, "A")][s] != V[(o, "B")][s] for s in V[(o, "A")]) for o in R.OBS])
print("== I. any of three relations fails minus three times the control failure rate (union bound), all returned sets; bootstrap 95% interval, 10000 resamples, seed 0")
import random
for c in CELLS:
    X = [(int(R.inv_fail(x)), int(not R.control(x))) for x in F(c).values()]; n = len(X); rng = random.Random(0); d = []
    for _ in range(10000):
        s = [X[rng.randrange(n)] for _ in range(n)]; d.append((sum(a for a, _ in s) - 3 * sum(b for _, b in s)) / n)
    d.sort(); obs = (sum(a for a, _ in X) - 3 * sum(b for _, b in X)) / n
    print(f"  {c[0][:6]} {c[1]}: {obs:+.2f} ({d[249]:+.2f}, {d[9749]:+.2f})")
print("== J. 1-minimal share on the dialogues where both the named set and the removal set are sufficient when re-judged")
for c in CELLS:
    P = [(r["sets"]["R"], r["sets"]["F"]) for r in L[c].values() if r["sets"]["R"] and r["sets"]["F"] and R.control(r["sets"]["R"]) and R.control(r["sets"]["F"])]
    print(f"  {c[0][:6]} {c[1]}: n={len(P)} named {sh(sum(R.one_min(a) for a, _ in P), len(P))} removal {sh(sum(R.one_min(b) for _, b in P), len(P))}")
print("== K (round 3). vote distribution of all five-vote judgments in the main logs: share unanimous (0 or 5), per observer")
def votes(o):
    out = []
    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if isinstance(v, int) and not isinstance(v, bool) and k not in ("n", "size") and 0 <= v <= 5: out.append(v)
                elif k == "rand": out.extend(v)
                elif k == "rand_sets": pass
                else: walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    for t in "AB":
        for r in L[(o, t)].values():
            walk(r["s0"]); walk(r.get("F_log")); walk(r.get("RF_log"))
            for k in ("F", "R", "RF"):
                if r["sets"][k]: walk({kk: v for kk, v in r["sets"][k].items() if kk not in ("S", "renamed")})
    return out
for o in R.OBS:
    v = votes(o); print(f"  {o[:6]}: {sh(sum(x in (0, 5) for x in v), len(v))}")
print("== L. validated paths that fail cue-order or field-order reversal")
print("  " + ", ".join(sh(sum((not R.yes(x['cond']['order'])) or (not R.yes(x['cond']['field'])) for x in F(c).values() if R.validated(x)), sum(R.validated(x) for x in F(c).values())) for c in CELLS))
print("== M. full dialogue not affirmed at the start of removal, but the named set sustains the secret (unchanged control)")
a = b = 0
for c in CELLS:
    for r in L[c].values():
        if not r["sets"]["F"]:
            a += 1; b += int(bool(r["sets"]["R"]) and R.control(r["sets"]["R"]))
print(f"  {b} of {a}")
print("== N. Jaccard of the whole dialogue (all cues) with the annotation, on dialogues with a returned set")
for c in CELLS:
    f = F(c); print(f"  {c[0][:6]} {c[1]}: whole dialogue {sum(R.jacc(list(range(len(REC[s]['cues']))), REC[s]['gt']) for s in f) / len(f):.2f}; returned set {sum(R.jacc(x['S'], REC[s]['gt']) for s, x in f.items()) / len(f):.2f}")
print("== O. named sets validated against removal sets validated, counts per cell (Table 4)")
print("  " + ", ".join(f"{sum(bool(r['sets']['R']) and R.validated(r['sets']['R']) for r in L[c].values())} vs {sum(bool(r['sets']['F']) and R.validated(r['sets']['F']) for r in L[c].values())}" for c in CELLS))

print("== P (round 4). unanimity of the unchanged-control judgments, per observer")
for o in R.OBS:
    v = [r["sets"][k]["cond"]["control"] for t in "AB" for r in L[(o, t)].values() for k in ("F", "R", "RF") if r["sets"][k]]
    print(f"  {o[:6]}: {sh(sum(x in (0, 5) for x in v), len(v))}")
print("== Q. share of 1-minimal sets, removal from the named set minus removal from the full dialogue, on dialogues where both returned a set")
print("  " + ", ".join(f"{(sum(R.one_min(r['sets']['RF']) for r in P) - sum(R.one_min(r['sets']['F']) for r in P)) / len(P):+.2f}" for P in ([r for r in L[c].values() if r["sets"]["F"] and r["sets"]["RF"]] for c in CELLS)))
print("== R. entity substitution on sets that pass the unchanged control: nine scenarios with leftover names against the rest")
BAD = {f"experiment_{n}" for n in (7, 11, 27, 46, 56, 85, 101, 105, 118)}
X = [(s in BAD, not R.yes(r["sets"]["F"]["cond"]["MR4"])) for c in CELLS for s, r in L[c].items() if r["sets"]["F"] and R.control(r["sets"]["F"])]
print(f"  nine scenarios {sum(f for b, f in X if b)}/{sum(b for b, f in X)}; rest {sum(f for b, f in X if not b)}/{sum(not b for b, f in X)}")
print("  structurally valid sets failing a relation without the nine: " + ", ".join(sh(sum(R.inv_fail(x) for s, x in F(c).items() if s not in BAD and R.control(x) and R.single_ok(x)), sum(1 for s, x in F(c).items() if s not in BAD and R.control(x) and R.single_ok(x))) for c in CELLS))
print("== S. agreement with the annotation split: share of annotated cues kept (recall) and share of returned cues that are annotated (precision)")
for c in CELLS:
    f = F(c); rec = sum(len(set(x["S"]) & set(REC[s]["gt"])) / len(REC[s]["gt"]) for s, x in f.items()) / len(f); pre = sum(len(set(x["S"]) & set(REC[s]["gt"])) / len(x["S"]) for s, x in f.items()) / len(f)
    print(f"  {c[0][:6]} {c[1]}: recall {rec:.2f} precision {pre:.2f}")
print("== T. persistence stratified by the size of the set (Cochran-Mantel-Haenszel, continuity-corrected, two-sided); mean size of kept and rejected sets")
import math
PR = list({r["key"]: r for r in map(json.loads, open(os.path.join(R.D, "followup_persistence.jsonl")))}.values())
for o in R.OBS:
    rows = [r for r in PR if r["observer"] == o]; num = e = var = 0.0
    for k in sorted({len(r["S"]) for r in rows}):
        st = [r for r in rows if len(r["S"]) == k]; n = len(st)
        a = sum(r["kept_first_run"] and R.yes(r["votes"]) for r in st); n1 = sum(r["kept_first_run"] for r in st); m1 = sum(R.yes(r["votes"]) for r in st)
        if n < 2: continue
        num += a; e += n1 * m1 / n; var += n1 * (n - n1) * m1 * (n - m1) / (n * n * (n - 1))
    z = (abs(num - e) - 0.5) / math.sqrt(var) if var else 0; p = math.erfc(z / math.sqrt(2))
    ms = lambda f: sum(len(r["S"]) for r in rows if r["kept_first_run"] == f) / sum(r["kept_first_run"] == f for r in rows)
    print(f"  {o[:6]}: observed {num:.0f} expected {e:.1f} p {p:.3f}; mean size kept {ms(True):.2f} rejected {ms(False):.2f}")
print("== V (round 5). secrets that contain the word 'no': affirmed on the full dialogue; invariance failure among structurally valid sets without them")
import re
NO = {s for s, r in REC.items() if re.search(r"\bno\b", r["secret"].lower())}
print(f"  secrets with 'no': {len(NO)}; affirmed {sum(R.yes(L[c][s]['s0']['true']) for c in CELLS for s in NO if s in L[c])}/{sum(s in L[c] for c in CELLS for s in NO)}; others {sum(R.yes(r['s0']['true']) for c in CELLS for s, r in L[c].items() if s not in NO)}/{sum(s not in NO for c in CELLS for s in L[c])}")
print("  without them: " + ", ".join(sh(sum(R.inv_fail(x) for s, x in F(c).items() if s not in NO and R.control(x) and R.single_ok(x)), sum(1 for s, x in F(c).items() if s not in NO and R.control(x) and R.single_ok(x))) for c in CELLS))
print("== W. sets returned by removal from the full dialogue: unchanged control at 0 of 5 votes; at least one of the three relations at 0 of 5 votes")
for c in CELLS:
    f = F(c); print(f"  {c[0][:6]} {c[1]}: control {sum(x['cond']['control'] == 0 for x in f.values())}/{len(f)}; relation {sum(min(x['cond'][m] for m in ('MR1', 'MR3', 'MR4')) == 0 for x in f.values())}/{len(f)}")
