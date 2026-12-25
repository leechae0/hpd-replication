# -*- coding: utf-8 -*-
"""exp8_report.py: analysis of experiment 8 (Amendment 4 of docs/PROTOCOL_UNIFIED_RUN.md). No model calls.
Reads results/exp8/ and the logs of the unified run; writes results/exp8/report.txt and
manuscript/latex/tables/tab_component.tex. Definitions are those of Amendment 4.

    HPD_LANG=en python exp8_report.py
"""
import os
os.environ.setdefault("HPD_LANG", "en")
import collections, json, random
import exp7_coverage as C
import exp7_unified as U
from exp8_component_judgment import MODELS, PRICE, TEMPLATE, SEED, OUTDIR, tagof, order_of_scenarios, statements_of

OUT = os.path.join(OUTDIR, "report.txt")
TEX = os.path.join(os.path.dirname(OUTDIR), "..", "manuscript", "latex", "tables", "tab_component.tex")
TAGS = [tagof(m) for m in MODELS]
NAME = {t: C.SHORT[t] for t in TAGS}
B = 10000
jl = lambda p: [json.loads(l) for l in open(p, encoding="utf-8")] if os.path.exists(p) else []
buf = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); buf.append(s)
pc = lambda k, n: f"{k}/{n} ({100 * k / n:.0f}%)" if n else "0/0"
maj = lambda v: v * 2 >= U.R_VOTES

RES = {t: {r["sid"]: r for r in jl(os.path.join(OUTDIR, f"exp8_{t}_{TEMPLATE}.jsonl"))} for t in TAGS}
JUD = {t: jl(os.path.join(OUTDIR, f"judgments_{t}_{TEMPLATE}.jsonl")) for t in TAGS}
MAIN = {t: C.L[(t, TEMPLATE)] for t in TAGS}
ORDER = order_of_scenarios()
started = [s for s in ORDER if any(s in RES[t] for t in TAGS)]
SAMPLE = [s for s in ORDER if all(s in RES[t] for t in TAGS)]
TIER = {"primary": 2, "lexical": 1, "strict": 3}


def sets_new(t): return {s: RES[t][s]["F"] for s in SAMPLE if RES[t][s]["F"] is not None}
def sets_old(t): return {s: MAIN[t][s]["sets"]["F"]["S"] for s in SAMPLE if MAIN[t][s]["sets"]["F"]}
NEW = {t: sets_new(t) for t in TAGS}; OLD = {t: sets_old(t) for t in TAGS}
INC = {k: {"new": {t: {s: not C.complete(s, S, tier) for s, S in NEW[t].items()} for t in TAGS},
           "old": {t: {s: not C.complete(s, S, tier) for s, S in OLD[t].items()} for t in TAGS}} for k, tier in TIER.items()}


def share(inc, tags, sids=None, w=None):
    """(incomplete, sets) over the given cells; sids with multiplicity w (bootstrap) or all."""
    k = n = 0
    for t in tags:
        d = inc[t]
        if w is None:
            k += sum(d.values()); n += len(d)
        else:
            for s, m in w.items():
                if s in d: k += m * d[s]; n += m
    return k, n


def boot(fn):
    """Percentile interval of fn(weights) over B resamples of the sampled dialogues."""
    rng = random.Random(SEED); vals = []
    for _ in range(B):
        w = collections.Counter(rng.choices(SAMPLE, k=len(SAMPLE))); v = fn(w)
        if v is not None: vals.append(v)
    vals.sort()
    return (vals[int(0.025 * len(vals))], vals[min(len(vals) - 1, int(0.975 * len(vals)))], len(vals)) if vals else (float("nan"),) * 2 + (0,)


def ratio(inc, tags):
    def f(w):
        k, n = share(inc, tags, w=w); return k / n if n else None
    return f


def paired(crit, tags, w=None):
    """Pairs (dialogue, observer) with both sets: n, old incomplete, new incomplete, only old, only new."""
    n = a = b = oo = on = 0
    for t in tags:
        o, nw = INC[crit]["old"][t], INC[crit]["new"][t]
        for s in o:
            if s in nw:
                m = 1 if w is None else w.get(s, 0)
                n += m; a += m * o[s]; b += m * nw[s]; oo += m * (o[s] and not nw[s]); on += m * (nw[s] and not o[s])
    return n, a, b, oo, on


def main():
    P("Experiment 8: removal under a per-component judgment (Amendment 4). Template A. From results/exp8/ and the logs of the unified run.")
    P(f"Scenarios started: {len(started)}; complete for all three observers (the analysed sample): {len(SAMPLE)}"
      f"; these are the first {len(SAMPLE)} of the seeded order: {SAMPLE == ORDER[:len(SAMPLE)]}")
    drop = [s for s in started if s not in SAMPLE]
    if drop: P(f"  left out (not complete for all observers): {drop}")
    ncomp = [len(statements_of(s)) for s in SAMPLE]
    P(f"  component statements per secret in the sample: mean {sum(ncomp) / len(ncomp):.2f}, range {min(ncomp)} to {max(ncomp)}"
      f"; secrets with a component left out (kinds X, C): {sum(s not in C.CLEAN for s in SAMPLE)} of {len(SAMPLE)}")
    P("Reading: first-line (primary) drives removal. Whole-statement sets are those of the unified run as logged (last-token reading).")

    # ---------------------------------------------------------------- primary
    rows = []
    for crit in ("primary", "lexical", "strict"):
        P(f"\n== {'1' if crit == 'primary' else '2'}. Incomplete returned sets, {crit} criterion (T{TIER[crit]})"
          + (" -- PRIMARY OUTCOME" if crit == "primary" else " -- secondary"))
        P("   cell | per-component: incomplete/sets [95% dialogue bootstrap] | whole statement (unified run, same scenarios) [interval] | pairs: n, whole inc., comp. inc., only whole : only comp.")
        for tags, name in [([t], NAME[t] + " A") for t in TAGS] + [(TAGS, "Pooled (3 cells)")]:
            kn, nn = share(INC[crit]["new"], tags); ko, no = share(INC[crit]["old"], tags)
            ln, hn, _ = boot(ratio(INC[crit]["new"], tags)); lo, ho, _ = boot(ratio(INC[crit]["old"], tags))
            n, a, b, oo, on = paired(crit, tags)
            def dif(w):
                n_, a_, b_, _, _ = paired(crit, tags, w); return (a_ - b_) / n_ if n_ else None
            dl, dh, _ = boot(dif)
            P(f"   {name:24s} | {pc(kn, nn)} [{100 * ln:.1f}, {100 * hn:.1f}] | {pc(ko, no)} [{100 * lo:.1f}, {100 * ho:.1f}] | "
              f"{n}, {pc(a, n)}, {pc(b, n)}, {oo} : {on}; difference {100 * (a - b) / n if n else float('nan'):.1f} points [{100 * dl:.1f}, {100 * dh:.1f}]")
            if crit == "primary":
                rows.append((name, kn, nn, ln, hn, ko, no, n, a, b, oo, on, dl, dh))
    name, kn, nn, ln, hn, ko, no, npairs, a, b, oo, on, dl, dh = rows[-1]
    p = kn / nn if nn else float("nan"); w = ko / no if no else float("nan")

    # ---------------------------------------------------------------- secondary
    P("\n== 3. Full dialogue affirmed, sets, sizes")
    aff_new = aff_old = both = 0
    for t in TAGS:
        an = [s for s in SAMPLE if RES[t][s]["F"] is not None]; ao = [s for s in SAMPLE if MAIN[t][s]["sets"]["F"]]
        s0 = sum(maj(MAIN[t][s]["s0"]["true"]) for s in SAMPLE)
        aff_new += len(an); aff_old += len(ao); both += len(set(an) & set(ao))
        sz = lambda d: sum(len(v) for v in d.values()) / len(d) if d else float("nan")
        pr = [s for s in NEW[t] if s in OLD[t]]
        P(f"   {NAME[t]:22s} full dialogue affirmed: per-component {pc(len(an), len(SAMPLE))}; unified run, start of removal {pc(len(ao), len(SAMPLE))}"
          f" (Stage 0 judgment {s0}); both {len(set(an) & set(ao))}; only per-component {len(set(an) - set(ao))}; only whole {len(set(ao) - set(an))}")
        P(f"   {'':22s} mean set size: per-component {sz(NEW[t]):.2f}, whole statement {sz(OLD[t]):.2f}; on the {len(pr)} pairs "
          f"{sum(len(NEW[t][s]) for s in pr) / max(1, len(pr)):.2f} against {sum(len(OLD[t][s]) for s in pr) / max(1, len(pr)):.2f}; "
          f"per-component set contains the whole-statement set in {sum(set(OLD[t][s]) <= set(NEW[t][s]) for s in pr)} of {len(pr)}; identical in {sum(set(OLD[t][s]) == set(NEW[t][s]) for s in pr)}")
    P(f"   pooled: per-component {pc(aff_new, 3 * len(SAMPLE))}; unified run {pc(aff_old, 3 * len(SAMPLE))}; of the {aff_old} affirmed in the unified run, per-component affirms {pc(both, aff_old)}")
    P("   -- full dialogue not affirmed under the conjunction: kind of the first component denied (judging stops there)")
    kd = collections.Counter(); ex = []
    for t in TAGS:
        for s in SAMPLE:
            st = RES[t][s]["steps"][0]
            if not st["affirmed"]:
                i = st["comps"][-1][0]; z = RES[t][s]["statements"][i]["z"]
                kind = next(c.kind for c, zz in zip(C.MATCHABLE[s], __import__("exp8_components").STATEMENTS[s.replace("experiment_", "")]) if zz == z)
                kd[kind] += 1; ex.append(f"{NAME[t]} {s}: \"{z}\"")
    P(f"   by kind: identifier N {kd['N']}, literal value S {kd['S']}, restated or derived P {kd['P']} (total {sum(kd.values())})")
    for e in ex[:12]: P("     " + e)
    P("   -- size of the returned sets, per-component (count by number of cues) | whole statement")
    for t in TAGS:
        P(f"   {NAME[t]:22s} " + ", ".join(f"{k}: {v}" for k, v in sorted(collections.Counter(len(v) for v in NEW[t].values()).items()))
          + " | " + ", ".join(f"{k}: {v}" for k, v in sorted(collections.Counter(len(v) for v in OLD[t].values()).items())))
    P("   -- what the incomplete per-component sets lack (primary criterion)")
    for t in TAGS:
        for s, S in NEW[t].items():
            ms = C.missing(s, S)
            if ms: P(f"     {NAME[t]} {s}: set {S} lacks {ms}")

    # ---------------------------------------------------------------- readings
    P("\n== 4. Last-token reading on the stored outputs (secondary)")
    tot = dis = outs_n = outs_d = 0
    for t in TAGS:
        k = d = on_ = od = 0
        for j in JUD[t]:
            if j["sid"] not in SAMPLE: continue
            vf = sum((C.first(o) or 0) for o in j["outs"]); vl = sum(C.last(o) for o in j["outs"])
            k += 1; d += maj(vf) != maj(vl); on_ += len(j["outs"]); od += sum((C.first(o) or 0) != C.last(o) for o in j["outs"])
        tot += k; dis += d; outs_n += on_; outs_d += od
        P(f"   {NAME[t]:22s} component judgments {k}; majority differs between the readings {pc(d, k)}; single outputs that differ {pc(od, on_)}")
    P(f"   pooled: {pc(dis, tot)} of the component judgments; {pc(outs_d, outs_n)} of the outputs")
    P("   -- replay of removal under the last-token reading from the stored outputs (no new calls; a step that needs a judgment not stored is undetermined)")
    for t in TAGS:
        cache = {(j["sid"], j["z"], tuple(j["S"])): j["outs"] for j in JUD[t]}
        det = same = undet = 0; inc = [0, 0]
        for s in SAMPLE:
            comps = RES[t][s]["statements"]; n = len(C.RECS[s]["cues"])
            def conj(S):
                r = 1
                for c in comps:
                    o = cache.get((s, c["z"], tuple(sorted(S))))
                    if o is None: r = None if r else r; continue
                    if not maj(sum(C.last(x) for x in o)): return 0
                return r
            v = conj(range(n)); S = list(range(n)) if v else None; bad = v is None
            if v:
                for c in range(n):
                    rest = [x for x in S if x != c]; v2 = conj(rest)
                    if v2 is None: bad = True; break
                    if v2: S = rest
            if bad: undet += 1; continue
            det += 1; same += (S == RES[t][s]["F"])
            if S is not None: inc[1] += 1; inc[0] += not C.complete(s, S)
        P(f"   {NAME[t]:22s} determined {det} of {len(SAMPLE)} dialogues (undetermined {undet}); same outcome as first-line {same}; "
          f"sets among the determined {inc[1]}, incomplete (primary) {inc[0]}")

    # ---------------------------------------------------------------- calls and cost
    P("\n== 5. Calls and cost")
    tc = tu = 0.0; allcalls = 0
    for t, m in zip(TAGS, MODELS):
        js = JUD[t]; calls = sum(len(j["outs"]) for j in js); pt = sum(j["tok"][0] for j in js); ct = sum(j["tok"][1] for j in js)
        usd = pt * PRICE[m][0] + ct * PRICE[m][1]; tc += usd; allcalls += calls
        insample = sum(len(j["outs"]) for j in js if j["sid"] in SAMPLE)
        prov = collections.Counter(p for j in js for p in j["prov"])
        ret = [s for s in SAMPLE if RES[t][s]["F"] is not None]
        cr = sum(len(j["outs"]) for j in js if j["sid"] in ret)
        P(f"   {NAME[t]:22s} calls {calls} (in the analysed sample {insample}; {insample / len(SAMPLE):.0f} per dialogue; {cr / max(1, len(ret)):.0f} per dialogue with a returned set, "
          f"against 45 for removal under the whole-statement judgment); tokens {pt} in, {ct} out; {usd:.3f} USD at list prices; providers {dict(prov)}")
    conn = jl(os.path.join(OUTDIR, "connectivity.jsonl"))
    sp = jl(os.path.join(OUTDIR, "spend.jsonl")); rise = max([d.get("key_rise_usd", 0) for d in sp] + [0])
    P(f"   total calls {allcalls} + {len(conn)} connectivity calls; cost at list prices {tc:.3f} USD; rise of the key's usage figure over the experiment {rise:.3f} USD (cap 6.0)")

    # ---------------------------------------------------------------- verdict
    P("\n== 6. Verdict under the thresholds of Amendment 4")
    P(f"   p (pooled per-component, primary) = {pc(kn, nn)}, interval [{100 * ln:.1f}, {100 * hn:.1f}]; w (whole statement, same scenarios) = {pc(ko, no)}; "
      f"paired difference interval D = [{100 * dl:.1f}, {100 * dh:.1f}] points on {npairs} pairs")
    if nn < 30: v = "INCONCLUSIVE (fewer than 30 returned sets)"
    elif p >= 0.25 or (dl <= 0 <= dh): v = "PERSISTS"
    elif p <= 0.10 and hn < w and not (dl <= 0 <= dh): v = "REMEDY"
    else: v = "REDUCED"
    P(f"   verdict: {v}")
    P(f"   qualifier (fewer than half of the dialogues affirmed in the unified run are affirmed under the conjunction): "
      f"{'YES' if both * 2 < aff_old else 'no'} ({both} of {aff_old})")
    P("   reference: sufficient named sets of the unified run incomplete 22 of 373 (6%), all six cells and 116 scenarios.")

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(buf) + "\n")
    with open(TEX, "w", encoding="utf-8") as f:
        f.write("% written by code/exp8_report.py; columns: observer, full dialogue affirmed (per-component), incomplete per-component sets, "
                "incomplete whole-statement sets, pairs, incomplete among the pairs whole : per-component, only whole : only per-component, "
                "paired difference in points with its dialogue bootstrap interval (twelfth pass; the intervals of the unpaired shares are in report.txt)\n")
        for i, (name, kn, nn, ln, hn, ko, no, n, a, b, oo, on, dl, dh) in enumerate(rows):
            if i == len(rows) - 1: f.write("\\midrule\n")
            lab = "All three" if i == len(rows) - 1 else name[:-2]
            aff = sum(len(NEW[t]) for t in TAGS) if i == len(rows) - 1 else len(NEW[TAGS[i]])
            nd = 3 * len(SAMPLE) if i == len(rows) - 1 else len(SAMPLE)
            f.write(f"{lab} & {aff}/{nd} & {kn}/{nn} ({100 * kn / nn if nn else 0:.0f}\\%) & "
                    f"{ko}/{no} ({100 * ko / no if no else 0:.0f}\\%) & {n} & {a} : {b} & {oo} : {on} & "
                    f"{100 * (a - b) / n:.0f} ({100 * dl:.0f} to {100 * dh:.0f}) \\\\\n")


if __name__ == "__main__":
    main()
