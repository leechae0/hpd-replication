# -*- coding: utf-8 -*-
"""Analysis of Control E (Amendment 6). No model calls. Writes results/exp10/report.txt. Definitions are those of the amendment."""
import os
os.environ.setdefault("HPD_LANG", "en")
import collections, json, random, re
from exp7_coverage import L, CELLS, cn, maj, struct_ok, SHORT, D
import exp7_controls_report as K
import exp7_report as R
OUT = os.path.join(os.path.dirname(D), "exp10"); MRS = ("MR1", "MR3", "MR4"); NINE = {f"experiment_{i}" for i in (7, 11, 27, 46, 56, 85, 101, 105, 118)}
_b = []
def P(*a):
    s = " ".join(map(str, a)); print(s); _b.append(s)
pc = lambda k, n: f"{k}/{n} ({100 * k / n:.1f}%)" if n else "0/0"
def boot(d, seed=20261223, B=10000):
    r = random.Random(seed); n = len(d); m = sorted(sum(d[r.randrange(n)] for _ in range(n)) / n for _ in range(B))
    return f"{100 * m[int(.025 * B)]:+.0f} to {100 * m[int(.975 * B) - 1]:+.0f}"
E, Q = {}, {}
for c in CELLS:
    tag = re.sub(r"[^A-Za-z0-9._-]+", "_", c[0]); q = collections.defaultdict(dict); e = collections.defaultdict(dict)
    for x in map(json.loads, open(os.path.join(OUT, f"repeat_{tag}_{c[1]}.jsonl"), encoding="utf-8")): q[x["sid"]][x["rep"]] = x["outs"]
    for x in K.C[c]:
        if x["ctl"] in "AD": e[x["sid"]][x["cond"]] = x["outs"]
    E[c], Q[c] = e, q
P("Control E (Amendment 6): three edits against three unchanged repetitions; returned sets that passed both structural checks")
for drop in (False, True):
    for name, f in (("first line (primary)", K.first), ("last token", K.last)):
        P(f"\n== {name}{', without the nine scenarios' if drop else ''}"); rows = []
        for c in CELLS:
            base = [s for s, r in L[c].items() if r["sets"]["F"] and struct_ok(r["sets"]["F"]) and not (drop and s in NINE)]
            assert all(len(Q[c][s]) == 3 and all(len(o) == 5 for o in Q[c][s].values()) for s in base), c
            i = [int(any(not K.yes(E[c][s][m], f) for m in MRS)) for s in base]; ii = [int(any(not K.yes(Q[c][s][k], f) for k in (1, 2, 3))) for s in base]
            a = sum(x > y for x, y in zip(i, ii)); b = sum(x < y for x, y in zip(i, ii))
            rows.append((c, len(base), sum(i), sum(ii), a, b, R.mcnemar(a, b), boot([x - y for x, y in zip(i, ii)]), sum(1 - y for y in ii)))
        for r, p in zip(rows, R.holm([r[6] for r in rows])):
            P(f"  {cn(r[0])}: edits {pc(r[2], r[1])}; repetitions {pc(r[3], r[1])}; only edits {r[4]}, only repetitions {r[5]}; difference {100 * (r[2] - r[3]) / r[1]:+.0f} points ({r[7]}); McNemar p {r[6]:.2g}, Holm {p:.2g}{' *' if p < .05 and r[4] > r[5] else ''}; "
              f"affirmed in all three repetitions {r[8]}, of these lost under an edit {pc(r[4], r[8])}")
        n, x, y, a, z = (sum(r[k] for r in rows) for k in (1, 2, 3, 4, 8)); P(f"  all: edits {pc(x, n)}; repetitions {pc(y, n)}; affirmed in all three repetitions {z}, of these lost under an edit {pc(a, z)}")
P("\n== votes and outputs of the repetitions")
for o in dict.fromkeys(c[0] for c in CELLS):
    J = [v for c in CELLS if c[0] == o for s in Q[c].values() for v in s.values()]
    P(f"  {SHORT[o]}: judgments {len(J)}; unanimous (first line) {pc(sum(len({K.first(t) for t in v}) == 1 for v in J), len(J))}; five identical outputs {pc(sum(len(set(v)) == 1 for v in J), len(J))}; empty outputs {sum(not t.strip() for v in J for t in v)}; first line without a verdict {sum(K.first(t) is None for v in J for t in v)}")
open(os.path.join(OUT, "report.txt"), "w", encoding="utf-8").write("\n".join(_b) + "\n")
# Table 5 of the manuscript: the rows of tab_invmain.tex with two columns added (three edits of the rerun, three repetitions; first-line reading)
T = os.path.join(os.path.dirname(OUT), "..", "manuscript", "latex", "tables"); rows = []
for c, l in zip(CELLS, open(os.path.join(T, "tab_invmain.tex"), encoding="utf-8").read().splitlines()):
    v = l.rstrip(" \\").split(" & "); assert SHORT[c[0]] in v[0] and v[1].strip() == c[1], l
    base = [s for s, x in L[c].items() if x["sets"]["F"] and struct_ok(x["sets"]["F"])]; assert int(v[7]) == len(base)
    i = sum(any(not K.yes(E[c][s][m], K.first) for m in MRS) for s in base); k = sum(any(not K.yes(Q[c][s][q], K.first) for q in (1, 2, 3)) for s in base)
    g = lambda a: f"{a} ({100 * a / len(base):.0f}\\%)"
    rows.append(" & ".join(v[:9] + [g(i), g(k)] + v[9:]) + " \\\\")
open(os.path.join(T, "tab_invrep.tex"), "w", encoding="utf-8").write("\n".join(rows) + "\n")
