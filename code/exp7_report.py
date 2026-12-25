# -*- coding: utf-8 -*-
r"""
exp7_report.py: the outcomes and tests of docs/PROTOCOL_UNIFIED_RUN.md, Section 6, from
results/exp7/*.jsonl. No model calls.   python exp7_report.py [--json out.json]
"""
import argparse, glob, json, os, random
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "results", "exp7")
LOGS = os.path.join(HERE, "..", "results", "logs")
OBS = ["openai_gpt-4o-mini-2024-07-18", "qwen_qwen3.6-27b", "google_gemini-2.5-flash-lite"]
FIRST = {"openai_gpt-4o-mini-2024-07-18": "openai_gpt-4o-mini-2024-07-18",
         "qwen_qwen3.6-27b": "openrouter_qwen_qwen3.6-27b",
         "google_gemini-2.5-flash-lite": "openrouter_google_gemini-2.5-flash-lite"}
INV3 = ("MR1", "MR3", "MR4"); INV5 = INV3 + ("order", "field")
yes = lambda v, r=5: v * 2 >= r


def load(o, t):
    p = os.path.join(D, f"exp7_{o}_{t}.jsonl")
    return {r["sid"]: r for r in map(json.loads, open(p, encoding="utf-8"))} if os.path.exists(p) else {}


def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0.0] * len(ps); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, ps[i] * (len(ps) - rank))); adj[i] = run
    return adj


def wilson(k, n, z=1.96):
    if not n: return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (round(c - h, 3), round(c + h, 3))


def boot_diff(a, b, B=10000, seed=0):
    rng = random.Random(seed); n = len(a); ds = []
    for _ in range(B):
        idx = [rng.randrange(n) for _ in range(n)]
        ds.append(sum(a[i] - b[i] for i in idx) / n)
    ds.sort(); return (round(ds[int(0.025 * B)], 3), round(ds[int(0.975 * B)], 3))


# ---- per-set predicates -------------------------------------------------------------------
def control(s): return bool(s) and yes(s["cond"]["control"])
def single_ok(s): return bool(s) and len(s["S"]) >= 2 and not any(yes(v) for v in s["single"].values())
def inv_fail(s, which=INV3): return any(not yes(s["cond"][k]) for k in which)
def validated(s): return control(s) and single_ok(s) and not inv_fail(s)
def one_min(s): return control(s) and not any(yes(v) for v in s["drop"].values())
def jacc(a, b): a, b = set(a), set(b); return len(a & b) / len(a | b) if a | b else 1.0


def cell(R):
    n = len(R); out = {"n": n}
    s0 = lambda k: [r["s0"][k] for r in R.values() if k in r["s0"]]
    for k in ("true", "swapped", "altered", "hide_annot"):
        v = s0(k); out[f"s0_{k}"] = (sum(map(yes, v)), len(v))
    out["altered_affirmed"] = sorted(r["sid"] for r in R.values() if yes(r["s0"].get("altered", 0)))
    get = lambda r, k: r["sets"][k]
    for k in ("F", "R", "RF"):
        X = [get(r, k) for r in R.values() if get(r, k)]
        out[k] = {"defined": len(X), "size": round(sum(len(x["S"]) for x in X) / len(X), 2) if X else None,
                  "control": sum(map(control, X)), "single": sum(map(single_ok, X)),
                  **{c: sum(yes(x["cond"][c]) for x in X) for c in INV5},
                  "validated": sum(map(validated, X)), "one_min": sum(map(one_min, X)),
                  "struct_ok": sum(control(x) and single_ok(x) for x in X),
                  "struct_ok_inv3_fail": sum(control(x) and single_ok(x) and inv_fail(x) for x in X),
                  "struct_ok_inv5_fail": sum(control(x) and single_ok(x) and inv_fail(x, INV5) for x in X),
                  "hide": sum(yes(x["hide"]) for x in X),
                  "rand": sum(yes(v) for x in X for v in x["rand"]), "rand_n": 3 * len(X)}
    out["judgments"] = {"F": 9, "RF": round(sum(len(r["RF_log"]) for r in R.values() if r["RF_log"]) /
                                           max(1, sum(bool(r["RF_log"]) for r in R.values())), 2)}
    WF = [r for r in R.values() if get(r, "F")]            # scenarios with a set F
    out["nF"] = len(WF)
    # Claim 2
    b = sum(inv_fail(get(r, "F")) and control(get(r, "F")) for r in WF)
    c = sum(not inv_fail(get(r, "F")) and not control(get(r, "F")) for r in WF)
    out["c2"] = {"inv_only": b, "control_only": c, "p": mcnemar(b, c),
                 "inv_fail": sum(inv_fail(get(r, "F")) for r in WF), "control_fail": sum(not control(get(r, "F")) for r in WF)}
    # Claim 3a, 3b
    om = {k: [int(bool(get(r, k)) and one_min(get(r, k))) for r in WF] for k in ("F", "R", "RF")}
    pair = lambda x, y: (sum(a and not b_ for a, b_ in zip(om[x], om[y])), sum(b_ and not a for a, b_ in zip(om[x], om[y])))
    out["c3a"] = {"one_min": {k: sum(v) for k, v in om.items()},
                  "RF_vs_R": pair("RF", "R"), "F_vs_R": pair("F", "R")}
    for k in ("RF_vs_R", "F_vs_R"):
        out["c3a"][k + "_p"] = mcnemar(*out["c3a"][k])
    d = (sum(om["RF"]) - sum(om["F"])) / max(1, len(WF))
    out["c3b"] = {"diff_RF_minus_F": round(d, 3), "ci": boot_diff(om["RF"], om["F"]) if WF else None,
                  "defined_of_all": {k: sum(bool(get(r, k)) for r in R.values()) for k in ("F", "R", "RF")}}
    out["validated_by_sid"] = {sid: int(bool(get(r, "F")) and validated(get(r, "F"))) for sid, r in R.items()}
    out["F_by_sid"] = {sid: get(r, "F")["S"] for sid, r in R.items() if get(r, "F")}
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--json", default=""); a = ap.parse_args()
    C = {(o, t): cell(load(o, t)) for o in OBS for t in "AB" if load(o, t)}
    keys = list(C)
    for name, f in (("c2", lambda c: c["c2"]["p"]), ("c3a_RF_vs_R", lambda c: c["c3a"]["RF_vs_R_p"]),
                    ("c3a_F_vs_R", lambda c: c["c3a"]["F_vs_R_p"])):
        for k, p in zip(keys, holm([f(C[k]) for k in keys])):
            C[k][name + "_holm"] = p
    for (o, t), c in C.items():
        print(f"\n== {o}  template {t}  (scenarios {c['n']}, with F {c['nF']})")
        print("  controls: " + ", ".join(f"{k} {c['s0_' + k][0]}/{c['s0_' + k][1]}" for k in ("true", "swapped", "altered", "hide_annot")))
        for k in ("F", "R", "RF"):
            s = c[k]
            print(f"  {k:2s} defined {s['defined']:3d} size {s['size']} control {s['control']} single {s['single']} "
                  f"MR1 {s['MR1']} MR3 {s['MR3']} MR4 {s['MR4']} order {s['order']} field {s['field']} "
                  f"validated {s['validated']} 1-min {s['one_min']} | hide {s['hide']} rand {s['rand']}/{s['rand_n']}")
        s = c["F"]
        print(f"  F: structurally valid {s['struct_ok']}, of which fail an invariance check {s['struct_ok_inv3_fail']} "
              f"(with order and field: {s['struct_ok_inv5_fail']})")
        x = c["c2"]; print(f"  claim 2: invariance only {x['inv_only']}, control only {x['control_only']}, p {x['p']:.2g}, Holm {c['c2_holm']:.2g}")
        x = c["c3a"]; print(f"  claim 3a: 1-minimal of {c['nF']}: F {x['one_min']['F']} R {x['one_min']['R']} RF {x['one_min']['RF']}; "
                            f"RF vs R {x['RF_vs_R']} Holm {c['c3a_RF_vs_R_holm']:.2g}; F vs R {x['F_vs_R']} Holm {c['c3a_F_vs_R_holm']:.2g}")
        x = c["c3b"]; print(f"  claim 3b: RF minus F {x['diff_RF_minus_F']} CI {x['ci']}; defined of {c['n']}: {x['defined_of_all']}; judgments {c['judgments']}")
    # Claim 3c and template
    print("\n== claim 3c: validated F by observer (116 scenarios), exact McNemar, Holm over the six tests")
    tests = []
    for t in "AB":
        for i in range(3):
            for j in range(i + 1, 3):
                a_, b_ = C.get((OBS[i], t)), C.get((OBS[j], t))
                if not a_ or not b_: continue
                sids = sorted(set(a_["validated_by_sid"]) & set(b_["validated_by_sid"]))
                x = sum(a_["validated_by_sid"][s] and not b_["validated_by_sid"][s] for s in sids)
                y = sum(b_["validated_by_sid"][s] and not a_["validated_by_sid"][s] for s in sids)
                tests.append((t, OBS[i], OBS[j], x, y, mcnemar(x, y), len(sids)))
    for tt, adj in zip(tests, holm([x[5] for x in tests])):
        print(f"  {tt[0]}  {tt[1]} vs {tt[2]}: {tt[3]} / {tt[4]} (n {tt[6]})  p {tt[5]:.2g}  Holm {adj:.2g}")
    for t in "AB":
        print(f"  validated F, template {t}: " + ", ".join(f"{o} {sum(C[(o, t)]['validated_by_sid'].values())}" for o in OBS if (o, t) in C))
    print("\n== template A against B, per observer")
    for o in OBS:
        if (o, "A") in C and (o, "B") in C:
            a_, b_ = C[(o, "A")], C[(o, "B")]
            sids = sorted(set(a_["validated_by_sid"]) & set(b_["validated_by_sid"]))
            x = sum(a_["validated_by_sid"][s] and not b_["validated_by_sid"][s] for s in sids)
            y = sum(b_["validated_by_sid"][s] and not a_["validated_by_sid"][s] for s in sids)
            both = sorted(set(a_["F_by_sid"]) & set(b_["F_by_sid"]))
            j = sum(jacc(a_["F_by_sid"][s], b_["F_by_sid"][s]) for s in both) / max(1, len(both))
            print(f"  {o}: validated A only {x}, B only {y}, p {mcnemar(x, y):.2g}; Jaccard of F (n {len(both)}) {j:.2f}")
    print("\n== agreement with the first run (template A)")
    for o in OBS:
        p = os.path.join(LOGS, f"e2e_progress_{FIRST[o]}_r5_mr4fix.jsonl")
        if (o, "A") not in C or not os.path.exists(p): continue
        first = {r["sid"]: r for r in map(json.loads, open(p, encoding="utf-8"))}
        first = {s: r for s, r in first.items() if "S" in r and r.get("jac") is not None and r["abc"] != "C"}
        c = C[(o, "A")]; both = sorted(set(first) & set(c["F_by_sid"]))
        j = sum(jacc(first[s]["S"], c["F_by_sid"][s]) for s in both) / max(1, len(both))
        tab = [[0, 0], [0, 0]]
        for s in c["validated_by_sid"]:
            tab[int(bool(first.get(s, {}).get("cert")))][c["validated_by_sid"][s]] += 1
        print(f"  {o}: path in first run {len(first)}, F now {len(c['F_by_sid'])}, both {len(both)}, Jaccard {j:.2f}; "
              f"validated first/now: both {tab[1][1]}, first only {tab[1][0]}, now only {tab[0][1]}, neither {tab[0][0]}")
    if a.json:
        json.dump({f"{o}|{t}": {k: v for k, v in c.items() if k not in ("validated_by_sid", "F_by_sid")} for (o, t), c in C.items()},
                  open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()


# ---- Amendment 1: persistence over time and transfer to other observers ------------------
def fisher(a, b, c, d):
    """Two-sided Fisher exact test for [[a, b], [c, d]]."""
    n1, n2, k = a + b, c + d, a + c
    pr = lambda x: comb(n1, x) * comb(n2, k - x) / comb(n1 + n2, k)
    p0 = pr(a)
    return min(1.0, sum(pr(x) for x in range(max(0, k - n2), min(n1, k) + 1) if pr(x) <= p0 * (1 + 1e-9)))


def followup():
    out = []
    p = os.path.join(D, "followup_persistence.jsonl")
    if os.path.exists(p):
        rows = list({r["key"]: r for r in map(json.loads, open(p, encoding="utf-8"))}.values())
        print("\n== persistence: first-run paths judged again, unchanged (kept = passed the three invariance checks then)")
        res = []
        for o in OBS:
            x = [r for r in rows if r["observer"] == o]
            k = [yes(r["votes"]) for r in x if r["kept_first_run"]]; j = [yes(r["votes"]) for r in x if not r["kept_first_run"]]
            res.append((o, sum(k), len(k), sum(j), len(j), fisher(sum(k), len(k) - sum(k), sum(j), len(j) - sum(j))))
        for r, adj in zip(res, holm([r[5] for r in res])):
            print(f"  {r[0]}: kept {r[1]}/{r[2]}, rejected {r[3]}/{r[4]}, p {r[5]:.2g}, Holm {adj:.2g}")
    p = os.path.join(D, "followup_transfer.jsonl")
    if os.path.exists(p):
        rows = list({r["key"]: r for r in map(json.loads, open(p, encoding="utf-8"))}.values())
        print("\n== transfer: set F judged by the two other observers (both must affirm); sets that pass control and single cue")
        res = []
        for o in OBS:
            for t in "AB":
                R = load(o, t); both = {}
                for r in rows:
                    if r["source"] == o and r["template"] == t:
                        both.setdefault(r["sid"], []).append(yes(r["votes"]))
                k = []; j = []; anyk = []; anyj = []
                for sid, v in both.items():
                    s = R[sid]["sets"]["F"]
                    if not (control(s) and single_ok(s)): continue
                    (j if inv_fail(s) else k).append(int(all(v))); (anyj if inv_fail(s) else anyk).append(sum(v))
                res.append((o, t, sum(k), len(k), sum(j), len(j), fisher(sum(k), len(k) - sum(k), sum(j), len(j) - sum(j)),
                            sum(anyk), 2 * len(anyk), sum(anyj), 2 * len(anyj)))
        for r, adj in zip(res, holm([r[6] for r in res])):
            print(f"  {r[0]} {r[1]}: kept {r[2]}/{r[3]}, rejected {r[4]}/{r[5]}, p {r[6]:.2g}, Holm {adj:.2g}; "
                  f"single judgments affirmed: kept {r[7]}/{r[8]}, rejected {r[9]}/{r[10]}")


followup()
