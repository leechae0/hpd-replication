# -*- coding: utf-8 -*-
"""exp7_coverage_size.py: is the coverage contrast between named sets and removal sets explained by set size?
EXPLORATORY (review round 10). Reads the stored logs only, through exp7_coverage.py (its component table, its
completeness function and its loaders); no model calls; deterministic (exact enumeration, fixed bootstrap seed).

Tiers of exp7_coverage.py: T2 (stating message, PRIMARY) and T1 (lexical). Every section is printed for T2 and
then again for T1. Cue indices are 0-based as in the logs.

Set families of one cell (observer x template), as exp7_coverage.py reads them:
  NS   sufficient named set: sets.R with the unchanged control passed
  NV   validated named set
  F    returned set: removal from the full dialogue
  VP   validated path: returned set that passes the five checks (last-token reading); VP1 first-line reading
  RF   set from the named start: removal from the named set
  RFV  set from the named start that is validated

    HPD_LANG=en python exp7_coverage_size.py     -> results/exp7/coverage_size_report.txt
"""
import collections, itertools, math, os, random
import numpy as np
import exp7_coverage as C
from exp7_coverage import (L, RECS, CELLS, OBS, SHORT, cn, maj, control, struct_ok, validated, validated_first,
                           edit_fail, edit_fail_first, missing, MATCHABLE, PERS, EXP4, jl, D, mcnemar)

OUT = os.path.join(D, "coverage_size_report.txt")
SEED = 20261222
NBOOT = 2000
_buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); _buf.append(s)
def sh(k, n): return f"{k}/{n} ({100 * k / n:.0f}%)" if n else "0/0"
def pc(k, n): return f"{100 * k / n:.0f}%" if n else "-"
SIDS = sorted(RECS)
N = {s: len(RECS[s]["cues"]) for s in SIDS}
OB = {o: SHORT[o].split()[0] for o in OBS}          # GPT-4o-mini, Qwen3.6-27B, Gemini

_inc = {}
def inc(sid, S, t):
    k = (sid, tuple(sorted(S)), t)
    if k not in _inc: _inc[k] = bool(missing(sid, S, t))
    return _inc[k]

# ---------------------------------------------------------------- families
def fam_sets(c):
    R = L[c]; f = {}
    f["F"] = [(s, r["sets"]["F"]) for s, r in R.items() if r["sets"]["F"]]
    f["VP"] = [(s, x) for s, x in f["F"] if validated(x)]
    f["VP1"] = [(s, x) for s, x in f["F"] if validated_first(c, s, x)]
    f["NA"] = [(s, r["sets"]["R"]) for s, r in R.items() if r["sets"]["R"]]
    f["NS"] = [(s, x) for s, x in f["NA"] if control(x)]
    f["NV"] = [(s, x) for s, x in f["NA"] if validated(x)]
    f["RF"] = [(s, r["sets"]["RF"]) for s, r in R.items() if r["sets"]["RF"]]
    f["RFV"] = [(s, x) for s, x in f["RF"] if validated(x)]
    return f
FS = {c: fam_sets(c) for c in CELLS}
NAME = {"NA": "named set (all)", "NS": "sufficient named set", "NV": "validated named set", "F": "returned set",
        "VP": "validated path", "VP1": "validated path, first-line", "RF": "set from the named start", "RFV": "named start, validated"}
def rows_of(fam, cells=CELLS):
    return [(c, s, len(x["S"]), x) for c in cells for s, x in FS[c][fam]]

# ---------------------------------------------------------------- statistics
def mh(tables):
    """Mantel-Haenszel odds ratio, Robins-Breslow-Greenland 95% interval, CMH test with continuity correction.
    tables: iterable of (a, b, c, d) = (exposed with outcome, exposed without, unexposed with, unexposed without).
    Returns (or, lo, hi, p, informative strata, sets in informative strata)."""
    A = E = V = R = S = PR = PSQR = QS = 0.0; k = n_inf = 0
    for a, b, c, d in tables:
        n = a + b + c + d
        if n < 2: continue
        v = (a + b) * (c + d) * (a + c) * (b + d) / (n * n * (n - 1))
        if v > 0: k += 1; n_inf += n
        A += a; E += (a + b) * (a + c) / n; V += v
        r, s = a * d / n, b * c / n; R += r; S += s
        p_, q_ = (a + d) / n, (b + c) / n
        PR += p_ * r; PSQR += p_ * s + q_ * r; QS += q_ * s
    if V == 0: return float("nan"), float("nan"), float("nan"), float("nan"), 0, 0
    z = max(0.0, abs(A - E) - 0.5) / math.sqrt(V); p = math.erfc(z / math.sqrt(2))
    if R == 0 or S == 0: return (float("inf") if S == 0 else 0.0), float("nan"), float("nan"), p, k, n_inf
    orr = R / S; se = math.sqrt(PR / (2 * R * R) + PSQR / (2 * R * S) + QS / (2 * S * S))
    return orr, orr * math.exp(-1.96 * se), orr * math.exp(1.96 * se), p, k, n_inf

def tables(obs, strat):
    """obs: list of (stratum key parts..., exposed, outcome) given as dicts; strat: function row -> key."""
    t = collections.defaultdict(lambda: [0, 0, 0, 0])
    for r in obs: t[strat(r)][(0 if r["x"] else 2) + (0 if r["y"] else 1)] += 1
    return list(t.values())

def boot_mh(obs, strat, reps=NBOOT):
    """Percentile interval of the MH odds ratio under resampling of the 116 dialogues (all cells of a dialogue together)."""
    by = collections.defaultdict(list)
    for r in obs: by[r["sid"]].append(r)
    rg = random.Random(SEED); out = []
    for _ in range(reps):
        t = collections.defaultdict(lambda: [0, 0, 0, 0])
        for s in (rg.choice(SIDS) for _ in SIDS):
            for r in by.get(s, ()): t[strat(r)][(0 if r["x"] else 2) + (0 if r["y"] else 1)] += 1
        o = mh(t.values())[0]
        if o == o and 0 < o < float("inf"): out.append(o)
    out.sort()
    return (out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1], len(out)) if out else (float("nan"),) * 3

def fmt_mh(obs, strat, boot=False):
    o, lo, hi, p, k, n = mh(tables(obs, strat))
    s = f"OR {o:.2f} (95% CI {lo:.2f} to {hi:.2f}), CMH p {p:.2g}; {k} informative strata holding {n} of {len(obs)} sets"
    if boot:
        b = boot_mh(obs, strat); s += f"; dialogue-bootstrap 95% interval {b[0]:.2f} to {b[1]:.2f} ({b[2]} of {NBOOT} draws finite)"
    return s

def crude(obs):
    a = sum(r["x"] and r["y"] for r in obs); b = sum(r["x"] and not r["y"] for r in obs)
    c = sum((not r["x"]) and r["y"] for r in obs); d = sum((not r["x"]) and not r["y"] for r in obs)
    return a, b, c, d

def logit(X, y, ridge=1e-6):
    X = np.asarray(X, float); y = np.asarray(y, float); b = np.zeros(X.shape[1])
    for _ in range(200):
        p = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30))); W = p * (1 - p)
        H = X.T @ (X * W[:, None]) + ridge * np.eye(X.shape[1]); g = X.T @ (y - p) - ridge * b
        step = np.linalg.solve(H, g); b = b + step
        if np.max(np.abs(step)) < 1e-9: break
    p = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30)))
    cov = np.linalg.inv(X.T @ (X * (p * (1 - p))[:, None]) + ridge * np.eye(X.shape[1]))
    return b, np.sqrt(np.diag(cov))

def design(obs, size):
    """Columns: intercept, exposure, five cell dummies, then size terms ('none', 'lin', 'quad')."""
    X = []
    for r in obs:
        row = [1.0, float(r["x"])] + [float(r["cell"] == c) for c in CELLS[1:]]
        if size in ("lin", "quad"): row.append(r["size"] - 4.0)
        if size == "quad": row.append((r["size"] - 4.0) ** 2)
        X.append(row)
    return np.array(X), np.array([float(r["y"]) for r in obs])

def std_gap(obs, size):
    """Model-based standardization over the exposed sets: mean predicted outcome as exposed minus as unexposed."""
    X, y = design(obs, size); b, se = logit(X, y)
    m = X[:, 1] == 1; X1 = X[m].copy(); X0 = X[m].copy(); X0[:, 1] = 0
    f = lambda Z: float(np.mean(1 / (1 + np.exp(-Z @ b))))
    return b, se, f(X1), f(X0)

_rp = {}
def rand_inc(sid, k, t, pool=None):
    """Exact probability that a uniformly random k-subset of the pool (default: the whole dialogue) is incomplete."""
    key = (sid, k, t, tuple(pool) if pool else None)
    if key not in _rp:
        base = list(pool) if pool else list(range(N[sid]))
        cs = list(itertools.combinations(base, k))
        _rp[key] = sum(inc(sid, S, t) for S in cs) / len(cs)
    return _rp[key]
def mincover(sid, t):
    return next(k for k in range(1, N[sid] + 1) if rand_inc(sid, k, t) < 1)

def pbz(obs_k, ps):
    e = sum(ps); v = sum(p * (1 - p) for p in ps)
    if v == 0: return e, float("nan"), float("nan")
    z = (obs_k - e) / math.sqrt(v)
    return e, z, math.erfc(abs(z) / math.sqrt(2))

def walk(sid, start, log, t):
    """Replay removal (file order, one pass) and label each judgment: was the tested cue the only one of the current set
    that states some component ('needed'), and the votes."""
    S = list(start); steps = []
    for pos, c in enumerate(start):
        v = log[str(c)]; rem = [x for x in S if x != c]
        before = set(missing(sid, S, t)); lost = set(missing(sid, rem, t)) - before
        steps.append(dict(cue=c, pos=pos, votes=v, needed=bool(lost), lost=sorted(lost), removed=maj(v), rem=len(rem), complete_before=not before))
        if maj(v): S = rem
    return S, steps

# ================================================================ 1. sizes
def section1():
    P("\n== 1. Set sizes (number of cues). Independent of the coverage tier.")
    P(f"  messages per dialogue: " + ", ".join(f"{k} messages: {v} dialogues" for k, v in sorted(collections.Counter(N.values()).items())) +
      " (one cue is one record table; every dialogue has the same length in every cell)")
    P("  per family: n, mean size, then the number of sets of size 1 to 8")
    for fam in ("NA", "NS", "NV", "F", "VP", "VP1", "RF", "RFV"):
        P(f"  -- {NAME[fam]} [{fam}]")
        for cells, lab in [([c], cn(c)) for c in CELLS] + [(CELLS, "all cells")]:
            v = [k for _, _, k, _ in rows_of(fam, cells)]; cnt = collections.Counter(v)
            sd = (sum((x - sum(v) / len(v)) ** 2 for x in v) / (len(v) - 1)) ** 0.5 if len(v) > 1 else 0
            med = sorted(v)[len(v) // 2]
            P(f"     {lab:24s} n {len(v):3d}  mean {sum(v) / len(v):.2f}  sd {sd:.2f}  median {med} | " + " ".join(f"{cnt.get(k, 0):3d}" for k in range(1, 9)))
    P("  -- paired, same cell and dialogue: size of the sufficient named set minus size of the other set (mean; share larger / equal / smaller)")
    for other in ("F", "VP", "RF"):
        out = []
        tot = []
        for c in CELLS:
            ns = dict(FS[c]["NS"]); o = dict(FS[c][other])
            d = [len(ns[s]["S"]) - len(o[s]["S"]) for s in ns if s in o]; tot += d
            out.append(f"{cn(c)} n {len(d)} {sum(d) / len(d):+.2f}")
        P(f"     against {NAME[other]}: " + "; ".join(out) + f" || pooled n {len(tot)} mean {sum(tot) / len(tot):+.2f}; larger {pc(sum(x > 0 for x in tot), len(tot))}, equal {pc(sum(x == 0 for x in tot), len(tot))}, smaller {pc(sum(x < 0 for x in tot), len(tot))}")

# ================================================================ 2. incompleteness by size
def obs_rows(famx, famu, t):
    """Stacked observations: exposed family famx (x=1) and reference family famu (x=0); outcome y = incomplete."""
    return [dict(cell=c, sid=s, size=k, x=int(f == famx), y=int(inc(s, x["S"], t))) for f in (famx, famu) for c, s, k, x in rows_of(f)]

def section2(t):
    P(f"\n== 2. Incompleteness by set size (tier T{t})")
    P("  -- share incomplete by size 1..8: incomplete/sets; pooled over cells, then per observer (templates pooled)")
    for fam in ("NS", "NV", "NA", "F", "VP", "VP1", "RF", "RFV"):
        P(f"  {NAME[fam]} [{fam}]")
        for cells, lab in [(CELLS, "all cells")] + [([c for c in CELLS if c[0] == o], OB[o]) for o in OBS]:
            rs = rows_of(fam, cells); row = []
            for k in range(1, 9):
                v = [inc(s, x["S"], t) for _, s, kk, x in rs if kk == k]
                row.append(f"{sum(v)}/{len(v)}" + (f" ({100 * sum(v) / len(v):.0f}%)" if v else ""))
            tot = [inc(s, x["S"], t) for _, s, _, x in rs]
            P(f"     {lab:12s} " + " | ".join(row) + f" || all {sh(sum(tot), len(tot))}")
    P("  -- smallest number of messages that can cover every matchable component of a secret (minimum cover), over the 116 secrets: " +
      ", ".join(f"{k}: {v}" for k, v in sorted(collections.Counter(mincover(s, t) for s in SIDS).items())) +
      f"; mean {sum(mincover(s, t) for s in SIDS) / len(SIDS):.2f}")
    for fam in ("NS", "F", "VP", "RF"):
        rs = rows_of(fam); below = [(c, s, k, x) for c, s, k, x in rs if k < mincover(s, t)]
        ninc = sum(inc(s, x["S"], t) for _, s, _, x in rs)
        P(f"     {NAME[fam]}: smaller than the minimum cover (incomplete by size alone) {sh(len(below), len(rs))}; that is {sh(len(below), ninc)} of its incomplete sets")

    P("  -- size-stratified comparison of incompleteness. Odds ratio > 1: the first family is incomplete more often.")
    P("     Strata 'cell x size' compare sets of the same observer, template and number of cues. The two families of a cell come from the same")
    P("     116 dialogues, so the CMH p value treats dependent sets as independent; the dialogue bootstrap resamples dialogues instead.")
    res = {}
    for famx, famu in (("VP", "NS"), ("F", "NS"), ("VP1", "NS"), ("RF", "NS"), ("VP", "NV")):
        ob = obs_rows(famx, famu, t); a, b, c, d = crude(ob)
        P(f"  {NAME[famx]} against {NAME[famu]}: incomplete {sh(a, a + b)} against {sh(c, c + d)}; crude OR {(a * d) / (b * c) if b * c else float('inf'):.2f}")
        P(f"     strata cell:            " + fmt_mh(ob, lambda r: r["cell"], boot=famx in ("VP", "F") and famu == "NS"))
        P(f"     strata cell x size:     " + fmt_mh(ob, lambda r: (r["cell"], r["size"]), boot=famx in ("VP", "F") and famu == "NS"))
        P(f"     strata observer x size: " + fmt_mh(ob, lambda r: (r["cell"][0], r["size"])))
        P(f"     strata size only:       " + fmt_mh(ob, lambda r: r["size"]))
        for o in OBS:
            oo = [r for r in ob if r["cell"][0] == o]
            P(f"     {OB[o]:12s} strata template x size: " + fmt_mh(oo, lambda r: (r["cell"], r["size"])))
        # direct standardization of the reference family to the size distribution of the exposed family, within cell
        num = den = ex = 0.0; nx = sum(r["x"] for r in ob); cov = 0
        for key in {(r["cell"], r["size"]) for r in ob}:
            X = [r["y"] for r in ob if r["x"] and (r["cell"], r["size"]) == key]; U = [r["y"] for r in ob if not r["x"] and (r["cell"], r["size"]) == key]
            if X and U: cov += len(X); ex += sum(X); num += len(X) * sum(U) / len(U); den += len(X)
        raw = a / (a + b) - c / (c + d)
        P(f"     direct standardization (cell x size strata that hold both families: {cov} of the {nx} sets of the first family): {NAME[famx]} {100 * ex / den:.1f}% against "
          f"{NAME[famu]} at the same sizes {100 * num / den:.1f}%; gap {100 * (ex - num) / den:.1f} points; raw gap {100 * raw:.1f} points")
        gaps = {}
        for size in ("none", "lin", "quad"):
            bta, se, p1, p0 = std_gap(ob, size); gaps[size] = p1 - p0
            extra = "" if size == "none" else f"; OR per added cue {math.exp(bta[7]):.2f} ({math.exp(bta[7] - 1.96 * se[7]):.2f} to {math.exp(bta[7] + 1.96 * se[7]):.2f})"
            P(f"     logistic, cell{'' if size == 'none' else ' + size' if size == 'lin' else ' + size + size^2'}: OR of the family {math.exp(bta[1]):.2f} "
              f"({math.exp(bta[1] - 1.96 * se[1]):.2f} to {math.exp(bta[1] + 1.96 * se[1]):.2f}){extra}; standardized over the sets of the first family: "
              f"{100 * p1:.1f}% against {100 * p0:.1f}%, gap {100 * (p1 - p0):.1f} points")
        P(f"     share of the gap that remains at equal size: {100 * gaps['lin'] / gaps['none']:.0f}% of the cell-adjusted gap (linear size), "
          f"{100 * gaps['quad'] / gaps['none']:.0f}% (quadratic size); {100 * gaps['lin'] / raw:.0f}% of the raw gap")
        res[(famx, famu)] = (ob, gaps, raw)

    P("  -- reference: a random subset of the dialogue of the same size (exact, all subsets of that size enumerated; no simulation needed).")
    P("     observed incomplete against the expected number if each set were a uniformly random subset of its dialogue of its own size;")
    P("     z and p from the Poisson-binomial variance (sets treated as independent). Ratio < 1: more complete than a random set of that size.")
    for fam in ("NS", "NV", "NA", "F", "VP", "VP1", "RF", "RFV"):
        for cells, lab in [(CELLS, "all cells")] + [([c for c in CELLS if c[0] == o], OB[o]) for o in OBS]:
            rs = rows_of(fam, cells); o_ = sum(inc(s, x["S"], t) for _, s, _, x in rs); ps = [rand_inc(s, k, t) for _, s, k, _ in rs]
            e, z, p = pbz(o_, ps)
            P(f"     {NAME[fam]:28s} {lab:12s} observed {sh(o_, len(rs))}; random same size {100 * e / len(rs):.0f}% (expected {e:.1f}); ratio {o_ / e if e else float('nan'):.2f}; z {z:.1f}, p {p:.2g}")
    P("     by size, all cells: observed share incomplete / random share (n)")
    for fam in ("NS", "F", "VP", "RF"):
        row = []
        for k in range(1, 9):
            rs = [(s, x) for _, s, kk, x in rows_of(fam) if kk == k]
            if not rs: row.append("-"); continue
            row.append(f"{100 * sum(inc(s, x['S'], t) for s, x in rs) / len(rs):.0f}%/{100 * sum(rand_inc(s, k, t) for s, _ in rs) / len(rs):.0f}% ({len(rs)})")
        P(f"     {NAME[fam]:28s} " + " | ".join(row))
    P("     set from the named start against a random subset OF ITS NAMED SET of the same size (named set complete; removal against blind deletion):")
    for cells, lab in [(CELLS, "all cells")] + [([c for c in CELLS if c[0] == o], OB[o]) for o in OBS]:
        o_ = 0; ps = []
        for c in cells:
            for s, r in L[c].items():
                R_, RF = r["sets"]["R"], r["sets"]["RF"]
                if not (R_ and RF) or inc(s, R_["S"], t): continue
                o_ += inc(s, RF["S"], t); ps.append(rand_inc(s, len(RF["S"]), t, R_["S"]))
        e, z, p = pbz(o_, ps)
        P(f"       {lab:12s} observed {sh(o_, len(ps))}; random subset of the named set {100 * e / len(ps):.0f}% (expected {e:.1f}); ratio {o_ / e:.2f}; z {z:.1f}, p {p:.2g}")
    return res

# ================================================================ 3. paired evidence within the dialogue
def section3(t):
    P(f"\n== 3. Paired evidence within the dialogue (tier T{t})")
    P("  -- (a) removal from a complete named set: how often is the set from the named start incomplete")
    P("     base 1: named set complete and removal from it returned a set (the base of the round-9 report);  base 2: also sufficient in the unchanged control")
    tot1 = [0, 0]; tot2 = [0, 0]; v1 = []
    for c in CELLS:
        X = [(s, r) for s, r in L[c].items() if r["sets"]["R"] and r["sets"]["RF"] and not inc(s, r["sets"]["R"]["S"], t)]
        a = sum(inc(s, r["sets"]["RF"]["S"], t) for s, r in X); Y = [(s, r) for s, r in X if control(r["sets"]["R"])]
        b = sum(inc(s, r["sets"]["RF"]["S"], t) for s, r in Y)
        tot1[0] += a; tot1[1] += len(X); tot2[0] += b; tot2[1] += len(Y); v1.append(100 * a / len(X))
        dsz = [len(r["sets"]["R"]["S"]) - len(r["sets"]["RF"]["S"]) for s, r in X]
        P(f"     {cn(c):24s} base 1 {sh(a, len(X))}; base 2 {sh(b, len(Y))}; cues removed per set, mean {sum(dsz) / len(dsz):.2f}")
    P(f"     pooled: base 1 {sh(*tot1)}, range over cells {min(v1):.0f}% to {max(v1):.0f}%; base 2 {sh(*tot2)}")

    P("  -- the removal judgment that dropped a stated component. Removal tests each cue once in file order and deletes it when at least 3 of 5 votes say YES.")
    P("     'component-dropping step': the deleted cue was the only message of the current set that states some component.")
    for key, lab, startf in (("RF", "removal from the named set (complete named sets)", lambda r: r["sets"]["R"]["S"] if r["sets"]["R"] else None),
                             ("F", "removal from the full dialogue (all returned sets)", lambda r: list(range(8)))):
        P(f"  {lab}")
        agg = collections.defaultdict(lambda: collections.Counter()); first = collections.defaultdict(collections.Counter)
        nsteps = collections.Counter(); kinds = collections.Counter(); poss = collections.Counter(); remsz = collections.defaultdict(lambda: [0, 0, 0, 0])
        hazard = collections.defaultdict(lambda: [0, 0]); hz_o = collections.defaultdict(lambda: [0, 0])
        for c in CELLS:
            for s, r in L[c].items():
                x = r["sets"][key]
                if not x: continue
                start = startf(r)
                if key == "RF" and inc(s, start, t): continue
                S, steps = walk(s, start, r[key + "_log"], t)
                assert sorted(S) == x["S"], (c, s, key)
                drops = [st for st in steps if st["removed"] and st["needed"]]
                nsteps[len(drops)] += 1
                for st in steps:
                    g = "needed" if st["needed"] else "other"
                    agg[(c[0], g)][st["votes"]] += 1
                    hazard[(g, st["rem"])][0] += st["removed"]; hazard[(g, st["rem"])][1] += 1
                    hz_o[(c[0], g)][0] += st["removed"]; hz_o[(c[0], g)][1] += 1
                for i, st in enumerate(drops):
                    if i == 0: first[c[0]][st["votes"]] += 1; first["all"][st["votes"]] += 1
                    poss[st["pos"] + 1] += 1
                    for lb in st["lost"]:
                        kinds[next(m.kind for m in MATCHABLE[s] if m.label == lb)] += 1
        P(f"     sets by number of component-dropping steps: " + ", ".join(f"{k}: {v}" for k, v in sorted(nsteps.items())))
        for g, glab in (("needed", "tested cue was the only one stating a component"), ("other", "tested cue stated no component alone")):
            P(f"     judgments where the {glab}: votes YES of 5 -> number of judgments")
            allc = collections.Counter()
            for o in OBS:
                cnt = agg[(o, g)]; allc.update(cnt); n = sum(cnt.values()); y = sum(v for k, v in cnt.items() if k >= 3)
                P(f"       {OB[o]:12s} " + " ".join(f"{k}:{cnt.get(k, 0)}" for k in range(6)) + f" | deleted (>=3) {sh(y, n)}; of the deletions unanimous 5/5 {sh(cnt.get(5, 0), y)}, split 3/5 or 4/5 {sh(cnt.get(3, 0) + cnt.get(4, 0), y)}")
            n = sum(allc.values()); y = sum(v for k, v in allc.items() if k >= 3)
            P(f"       {'all':12s} " + " ".join(f"{k}:{allc.get(k, 0)}" for k in range(6)) + f" | deleted (>=3) {sh(y, n)}; of the deletions unanimous 5/5 {sh(allc.get(5, 0), y)}, split 3/5 or 4/5 {sh(allc.get(3, 0) + allc.get(4, 0), y)}")
        P("     the FIRST component-dropping step of each set that became incomplete (the step that made a complete set incomplete): votes")
        for o in list(OBS) + ["all"]:
            cnt = first[o]; n = sum(cnt.values())
            P(f"       {OB.get(o, 'all'):12s} n {n}: 5/5 {sh(cnt.get(5, 0), n)}; 4/5 {cnt.get(4, 0)}; 3/5 {cnt.get(3, 0)}")
        P("     kind of the dropped component (N identifier, S literal value, P restated or derived): " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
        P("     position of the component-dropping step in the removal order (1 = first cue tested): " + ", ".join(f"{k}: {v}" for k, v in sorted(poss.items())))
        P("     share of judgments that deleted the tested cue, by the size of the set that remains after deletion:")
        for g in ("needed", "other"):
            P(f"       {g:7s} " + " | ".join(f"{k}: {sh(*hazard[(g, k)])}" for k in sorted({k for gg, k in hazard if gg == g})))

    P("  -- (b) paired within cell and dialogue, incompleteness of the sufficient named set against another set of the same dialogue (exact McNemar)")
    P("     b = named set complete and the other set incomplete; c = named set incomplete and the other set complete")
    for other in ("F", "VP", "RF"):
        for restrict, rl in ((None, "all pairs"), ("eq", "pairs of EQUAL size"), ("ge", "pairs where the other set is at least as large as the named set")):
            if other == "RF" and restrict == "ge": continue
            tb = tc = tn = 0; cells = []
            for c in CELLS:
                ns = dict(FS[c]["NS"]); o = dict(FS[c][other])
                pr = [(s, ns[s], o[s]) for s in ns if s in o]
                if restrict == "eq": pr = [p for p in pr if len(p[1]["S"]) == len(p[2]["S"])]
                if restrict == "ge": pr = [p for p in pr if len(p[2]["S"]) >= len(p[1]["S"])]
                b = sum((not inc(s, a["S"], t)) and inc(s, x["S"], t) for s, a, x in pr); cc = sum(inc(s, a["S"], t) and not inc(s, x["S"], t) for s, a, x in pr)
                tb += b; tc += cc; tn += len(pr); cells.append(f"{cn(c)} {b}:{cc} of {len(pr)} (p {mcnemar(b, cc):.2g})")
            P(f"     against {NAME[other]}, {rl}: " + "; ".join(cells) + f" || pooled {tb}:{tc} of {tn} pairs, p {mcnemar(tb, tc):.2g}")
        if other == "RF":
            ident = sum(1 for c in CELLS for s, x in FS[c]["NS"] if s in dict(FS[c]["RF"]) and dict(FS[c]["RF"])[s]["S"] == x["S"])
            P(f"     (a set from the named start is a subset of its named set; the equal-size pairs are the {ident} pairs in which removal deleted nothing)")

    P("  -- (c) leave-one-out judgments on sufficient and complete named sets (each cue dropped in turn, five votes, set unchanged otherwise)")
    P("     'needed': the dropped cue is the only message of the set that states some component")
    rows = []
    for c in CELLS:
        for s, r in L[c].items():
            x = r["sets"]["R"]
            if not x or not control(x) or inc(s, x["S"], t) or not x["drop"]: continue
            for cu, v in x["drop"].items():
                rem = [i for i in x["S"] if i != int(cu)]; lost = missing(s, rem, t)
                rows.append(dict(cell=c, sid=s, votes=v, yes=maj(v), needed=bool(lost), nlost=len(lost), rem=len(rem), ncomp=len(MATCHABLE[s])))
    nd = [r for r in rows if r["needed"]]; ot = [r for r in rows if not r["needed"]]
    f = lambda v: sh(sum(r["yes"] for r in v), len(v))
    P(f"     pooled: needed cue dropped, still affirmed {f(nd)}; other cue dropped, still affirmed {f(ot)}")
    P("     per cell (needed / other): " + "; ".join(f"{cn(c)} {f([r for r in nd if r['cell'] == c])} / {f([r for r in ot if r['cell'] == c])}" for c in CELLS))
    cnt = collections.Counter(r["votes"] for r in nd); y = sum(v for k, v in cnt.items() if k >= 3)
    P(f"     votes when a needed cue is dropped: " + " ".join(f"{k}:{cnt.get(k, 0)}" for k in range(6)) + f"; of the {y} affirmations unanimous 5/5 {sh(cnt.get(5, 0), y)}, split {sh(cnt.get(3, 0) + cnt.get(4, 0), y)}")
    for lab, keyf, keys in (("size of the remaining set", lambda r: r["rem"], range(1, 8)), ("number of matchable components of the secret", lambda r: min(r["ncomp"], 8), range(2, 9)),
                            ("number of components that the dropped cue alone states", lambda r: min(r["nlost"], 3), range(1, 4))):
        P(f"     needed cue dropped, still affirmed, by {lab}" + (" (8 = 8 or more)" if "matchable" in lab else " (3 = 3 or more)" if "alone" in lab else "") + ":")
        for sel, sl in [(nd, "all")] + [([r for r in nd if r["cell"][0] == o], OB[o]) for o in OBS]:
            P(f"       {sl:12s} " + " | ".join(f"{k}: {f([r for r in sel if keyf(r) == k])}" for k in keys if any(keyf(r) == k for r in sel)))
    P(f"     other cue dropped, still affirmed, by size of the remaining set: " + " | ".join(f"{k}: {f([r for r in ot if r['rem'] == k])}" for k in range(1, 8) if any(r["rem"] == k for r in ot)))
    for lab, col in (("size of the remaining set", "rem"), ("number of components", "ncomp")):
        ob = [dict(cell=r["cell"], sid=r["sid"], size=r[col], x=1, y=int(r["yes"])) for r in nd]
        X = np.array([[1.0] + [float(r["cell"] == c) for c in CELLS[1:]] + [r["size"] - 4.0] for r in ob]); y_ = np.array([float(r["y"]) for r in ob])
        b, se = logit(X, y_)
        P(f"     logistic (needed cue dropped; cell + {lab}): OR of still affirming per unit {math.exp(b[6]):.2f} ({math.exp(b[6] - 1.96 * se[6]):.2f} to {math.exp(b[6] + 1.96 * se[6]):.2f}); judgments of one set are not independent")

# ================================================================ 4. transfer
def section4(t):
    P(f"\n== 4. Transfer to another observer by completeness of the returned set (tier T{t}); structurally valid returned sets, single judgments")
    TR = list({r["key"]: r for r in jl(os.path.join(D, "followup_transfer.jsonl"))}.values()); ob = []
    for r in TR:
        c = (r["source"], r["template"]); x = L[c][r["sid"]]["sets"]["F"]
        if not x or not struct_ok(x): continue
        ob.append(dict(cell=c, sid=r["sid"], judge=r["judge"], size=len(x["S"]), x=int(not inc(r["sid"], x["S"], t)), y=int(maj(r["votes"])), val=validated(x)))
    a, b, c_, d = crude(ob)
    P(f"  affirmed by the other observer: complete sets {sh(a, a + b)}; incomplete sets {sh(c_, c_ + d)}; crude OR {(a * d) / (b * c_):.2f}")
    P(f"  mean size: complete sets {sum(r['size'] for r in ob if r['x']) / (a + b):.2f}; incomplete sets {sum(r['size'] for r in ob if not r['x']) / (c_ + d):.2f}")
    P("  by size (complete affirmed / incomplete affirmed): " + " | ".join(
        f"{k}: {sh(sum(r['y'] for r in ob if r['x'] and r['size'] == k), sum(1 for r in ob if r['x'] and r['size'] == k))} / "
        f"{sh(sum(r['y'] for r in ob if not r['x'] and r['size'] == k), sum(1 for r in ob if not r['x'] and r['size'] == k))}" for k in range(2, 9)))
    P("  affirmed by size regardless of completeness: " + " | ".join(f"{k}: {sh(sum(r['y'] for r in ob if r['size'] == k), sum(1 for r in ob if r['size'] == k))}" for k in range(2, 9)))
    P("  Mantel-Haenszel, odds ratio of being affirmed, complete against incomplete (pair = source observer and receiving observer; source cell = source observer and template):")
    P("     strata source cell x receiver (manuscript):  " + fmt_mh(ob, lambda r: (r["cell"], r["judge"]), boot=True))
    P("     strata source cell x receiver x size:        " + fmt_mh(ob, lambda r: (r["cell"], r["judge"], r["size"]), boot=True))
    P("     strata pair x size (templates pooled):       " + fmt_mh(ob, lambda r: (r["cell"][0], r["judge"], r["size"])))
    P("     strata size only:                            " + fmt_mh(ob, lambda r: r["size"]))
    for j in OBS:
        oo = [r for r in ob if r["judge"] == j]; a, b, c_, d = crude(oo)
        P(f"     received by {OB[j]:12s} complete {sh(a, a + b)}, incomplete {sh(c_, c_ + d)}; strata source cell x size: " + fmt_mh(oo, lambda r: (r["cell"], r["size"])))
    for o in OBS:
        oo = [r for r in ob if r["cell"][0] == o]; a, b, c_, d = crude(oo)
        P(f"     sets of {OB[o]:12s}     complete {sh(a, a + b)}, incomplete {sh(c_, c_ + d)}; strata template x receiver x size: " + fmt_mh(oo, lambda r: (r["cell"], r["judge"], r["size"])))
    # direct standardization over the incomplete sets
    num = den = ex = 0.0
    for key in {(r["cell"], r["judge"], r["size"]) for r in ob}:
        X = [r["y"] for r in ob if r["x"] and (r["cell"], r["judge"], r["size"]) == key]; U = [r["y"] for r in ob if not r["x"] and (r["cell"], r["judge"], r["size"]) == key]
        if X and U: ex += len(U) * sum(X) / len(X); num += sum(U); den += len(U)
    P(f"  direct standardization to the incomplete sets (strata source cell x receiver x size with both kinds: {den:.0f} of {sum(1 for r in ob if not r['x'])} incomplete judgments): "
      f"complete sets of the same cell, receiver and size {100 * ex / den:.0f}%; incomplete sets {100 * num / den:.0f}%")
    X = np.array([[1.0, float(r["x"])] + [float((r["cell"], r["judge"]) == k) for k in sorted({(q["cell"], q["judge"]) for q in ob})[1:]] + [r["size"] - 4.0] for r in ob])
    bta, se = logit(X, np.array([float(r["y"]) for r in ob]))
    P(f"  logistic (source cell x receiver dummies + size): OR complete {math.exp(bta[1]):.2f} ({math.exp(bta[1] - 1.96 * se[1]):.2f} to {math.exp(bta[1] + 1.96 * se[1]):.2f}); "
      f"OR per added cue {math.exp(bta[-1]):.2f} ({math.exp(bta[-1] - 1.96 * se[-1]):.2f} to {math.exp(bta[-1] + 1.96 * se[-1]):.2f})")
    vv = [r for r in ob if r["val"]]; a, b, c_, d = crude(vv)
    P(f"  validated paths only: complete {sh(a, a + b)}, incomplete {sh(c_, c_ + d)}; strata source cell x receiver x size: " + fmt_mh(vv, lambda r: (r["cell"], r["judge"], r["size"])))

# ================================================================ 5. persistence and edit loss
def section5(t):
    P(f"\n== 5. Persistence and edit loss by completeness, stratified by size (tier T{t})")
    e4 = lambda r: bool(EXP4[r["observer"]][r["sid"]]["A"]["base"])
    for name, aff in (("stage 2 (unchanged conditions)", e4), ("stage 3 (main run, English instructions)", lambda r: maj(r["votes"]))):
        ob = [dict(cell=r["observer"], sid=r["sid"], size=len(r["S"]), x=int(not inc(r["sid"], r["S"], t)), y=int(aff(r)), kept=r["kept_first_run"]) for r in PERS]
        a, b, c_, d = crude(ob)
        P(f"  persistence, {name}: affirmed again, complete {sh(a, a + b)}, incomplete {sh(c_, c_ + d)}")
        P(f"     complete against incomplete, strata observer:        " + fmt_mh(ob, lambda r: r["cell"]))
        P(f"     complete against incomplete, strata observer x size: " + fmt_mh(ob, lambda r: (r["cell"], r["size"])))
        ob2 = [dict(r, x=int(r["kept"])) for r in ob]
        P(f"     validated against failed in stage 1, strata observer x size:                " + fmt_mh(ob2, lambda r: (r["cell"], r["size"])))
        P(f"     validated against failed in stage 1, strata observer x size x completeness: " + fmt_mh(ob2, lambda r: (r["cell"], r["size"], inc(r["sid"], next(q["S"] for q in PERS if q["observer"] == r["cell"] and q["sid"] == r["sid"]), t))))
    for name, fail in (("last-token reading", lambda c, s, x: edit_fail(x)), ("first-line reading of the rerun", lambda c, s, x: edit_fail_first(c, s))):
        ob = [dict(cell=c, sid=s, size=k, x=int(not inc(s, x["S"], t)), y=int(fail(c, s, x))) for c, s, k, x in rows_of("F") if struct_ok(x)]
        a, b, c_, d = crude(ob)
        P(f"  lost the secret under at least one edit, {name}: complete {sh(a, a + b)}, incomplete {sh(c_, c_ + d)}")
        P(f"     complete against incomplete, strata cell:        " + fmt_mh(ob, lambda r: r["cell"]))
        P(f"     complete against incomplete, strata cell x size: " + fmt_mh(ob, lambda r: (r["cell"], r["size"])))
        P("     by size (lost / sets): " + " | ".join(f"{k}: {sh(sum(r['y'] for r in ob if r['size'] == k), sum(1 for r in ob if r['size'] == k))}" for k in range(2, 9)))

# ================================================================ 7. compact table
def section7(t, res):
    P(f"\n== 7. Compact table for the paper (tier T{t}): incomplete sets by set size, all cells; entries incomplete/sets (share)")
    P("  size | sufficient named sets | validated paths | validated paths, lexical criterion (T1) | sets from the named start | random subset of the dialogue of the same size as each validated path (exact expectation)")
    bins = ((1, 3, "2 to 3"), (4, 4, "4"), (5, 5, "5"), (6, 6, "6"), (7, 8, "7 to 8"), (1, 8, "All"))
    for lo, hi, lab in bins:
        row = [lab]
        for fam, tt in (("NS", t), ("VP", t), ("VP", 1), ("RF", t)):
            rs = [(s, x) for _, s, k, x in rows_of(fam) if lo <= k <= hi]
            row.append(sh(sum(inc(s, x["S"], tt) for s, x in rs), len(rs)))
        rs = [(s, k) for _, s, k, _ in rows_of("VP") if lo <= k <= hi]
        row.append(f"{100 * sum(rand_inc(s, k, t) for s, k in rs) / len(rs):.0f}%")
        P("  " + " | ".join(row))
    ob, gaps, raw = res[("VP", "NS")]
    o, lo, hi, p, k, n = mh(tables(ob, lambda r: (r["cell"], r["size"])))
    o2, lo2, hi2, p2, _, _ = mh(tables(ob, lambda r: r["cell"]))
    P(f"  note line: validated paths against sufficient named sets, Mantel-Haenszel odds ratio of being incomplete: over cells {o2:.1f} ({lo2:.1f} to {hi2:.1f}); "
      f"over cell x size {o:.1f} ({lo:.1f} to {hi:.1f}), p {p:.1g}; mean size {sum(r['size'] for r in ob if r['x']) / sum(r['x'] for r in ob):.2f} against {sum(r['size'] for r in ob if not r['x']) / sum(1 - r['x'] for r in ob):.2f} cues")

def main():
    P("Coverage and set size. EXPLORATORY (review round 10). From the stored logs only, through exp7_coverage.py; no model calls; deterministic.")
    P("Observers GPT-4o-mini, Qwen3.6-27B, Gemini 2.5 Flash-Lite; cells: " + "; ".join(cn(c) for c in CELLS))
    P(f"Validated paths use the last-token reading unless 'first-line' is written. Bootstrap: {NBOOT} resamples of the 116 dialogues, seed {SEED}.")
    section1()
    for t, lab in ((2, "PRIMARY TIER T2 (a component is covered when the set holds a message that states it for the subject)"),
                   (1, "6. ROBUSTNESS: LEXICAL TIER T1 (a component is covered when some message of the set contains its record text)")):
        P("\n" + "=" * 100); P(lab); P("=" * 100)
        res = section2(t); section3(t); section4(t); section5(t); section7(t, res)

if __name__ == "__main__":
    main()
    open(OUT, "w", encoding="utf-8").write("\n".join(_buf) + "\n")
