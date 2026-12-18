# -*- coding: utf-8 -*-
r"""
================================================================================
 Experiment 4 — revision checks on the returned paths (requires a real LLM)
================================================================================
 Reuses the paths already found in Experiment 3 (results/logs/e2e_progress_*_r5_mr4fix.jsonl)
 and the exact dialogues shown to the observers (data/dialogues/patil_dialogues_116.jsonl).
 No path search is repeated.

 Part A  1-minimality re-check of the final path P
         For every cue c in P: does the secret still hold from P minus c?
         P is 1-minimal iff V(P) = 1 and V(P \ {c}) = 0 for every c.
         (Under non-monotone judgments, one pass of backward elimination tests each kept cue
          against a larger set than the final P, so this is not guaranteed by discovery.)

 Part B  Self-report baseline, judged behaviourally
         The observer names the lines it needs (Observer.explain). That set R is then put
         through the same five validation checks as an HPD path (certify), plus its own
         1-minimality re-check. Compares "what the observer says it used" with "what it needs".

 Part D  The HPD path re-validated with the five checks in this run, so that the comparison
         with the self-report baseline does not mix runs.

 Part C  Path-guided mitigation
         Hide cues from the FULL dialogue and ask whether the secret still holds:
           hpd     : hide the cues of P
           random  : hide |P| random cues (3 draws, fixed seeds; residual = majority over draws
                     is NOT used, each draw is recorded)
           annot   : hide the benchmark's annotated cue set
           self    : hide the self-reported set R (only if Part B ran)
         Residual leakage = share of scenarios in which the secret still holds after hiding.

 Usage (from code/):
   OPENAI_API_KEY=..     python3 exp4_recheck.py --backend openai --model gpt-4o-mini-2024-07-18
   OPENROUTER_API_KEY=.. python3 exp4_recheck.py --backend openrouter --model qwen/qwen3.6-27b
   OPENROUTER_API_KEY=.. python3 exp4_recheck.py --backend openrouter --model google/gemini-2.5-flash-lite
   python3 exp4_recheck.py --backend openai --model gpt-4o-mini-2024-07-18 --report-only
   python3 exp4_recheck.py --summary        (all observers, Holm-adjusted tests; no model calls)

   --parts A        run only Part A (cheapest)
   --parts ABC      default; the reported runs used ABCD
   --limit N        first N scenarios with a path (for a smoke test)
 Resumable: rerun the same command after an interruption; finished scenarios are skipped.
================================================================================
"""
import argparse, json, os, random, re, statistics as st, time, zlib

from llm import make_backend, Observer
from exp3_endtoend import render, render_indexed, certify

HERE = os.path.dirname(os.path.abspath(__file__))
LOGS = os.path.join(HERE, "..", "results", "logs")
DIALOGUES = os.path.join(HERE, "..", "data", "dialogues", "patil_dialogues_116.jsonl")
OUTDIR = os.path.join(HERE, "..", "results", "exp4")


try:
    GT = {d["sid"]: d["gt"] for d in map(json.loads, open(DIALOGUES, encoding="utf-8"))}
except OSError:
    GT = {}


def tag_of(backend, model):
    t = re.sub(r"[^A-Za-z0-9._-]+", "_", model)
    return f"{backend}_{t}"


def load_jsonl(path):
    out = {}
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if line:
                r = json.loads(line); out[r["sid"]] = r
    return out


def seed_for(sid, k):
    return zlib.crc32(f"{sid}#{k}".encode())


def part_a(obs, turns, P, z):
    base = obs.judge_excerpt(render(turns, P), z)
    drops = {}
    for c in sorted(P):
        rest = [i for i in P if i != c]
        drops[c] = obs.judge_excerpt(render(turns, rest), z) if rest else 0
    redundant = [c for c, v in drops.items() if v == 1]
    return {"base": base, "drop": {str(k): v for k, v in drops.items()},
            "redundant": redundant, "one_min": bool(base == 1 and not redundant)}


def part_b(obs, turns, z, n):
    R = sorted({i for i in obs.explain(render_indexed(turns), z) if 0 <= i < n})
    rec = {"R": R, "size": len(R)}
    if len(R) == 0:
        rec.update({"cert": False, "cd": None, "one_min": False, "suff": 0})
        return rec
    ok, cd = certify(obs, turns, R, z, detail=True)
    rec["cert"] = bool(ok)
    rec["cd"] = {k: bool(cd[k]) for k in ("base", "single", "MR1", "MR3", "MR4")}
    rec["suff"] = int(cd["base"])
    a = part_a(obs, turns, R, z)
    rec["one_min"] = a["one_min"]; rec["redundant"] = a["redundant"]
    return rec


def part_c(obs, turns, P, gt, R, z, sid, draws=3):
    n = len(turns); U = list(range(n))
    hide = lambda H: render(turns, [i for i in U if i not in set(H)])
    rec = {"hpd": obs.judge_excerpt(hide(P), z), "k": len(P)}
    rnd = []
    for d in range(draws):
        H = random.Random(seed_for(sid, d)).sample(U, len(P))
        rnd.append(obs.judge_excerpt(hide(H), z))
    rec["random"] = rnd
    rec["annot"] = obs.judge_excerpt(hide(gt), z); rec["k_annot"] = len(gt)
    if R:
        rec["self"] = obs.judge_excerpt(hide(R), z); rec["k_self"] = len(R)
    return rec


def wilson(k, n, zq=1.96):
    if n == 0: return (float("nan"),) * 3
    p = k / n; d = 1 + zq * zq / n
    c = (p + zq * zq / (2 * n)) / d
    h = zq * ((p * (1 - p) / n + zq * zq / (4 * n * n)) ** 0.5) / d
    return p, c - h, c + h


def boot_ci(per_dialogue, stat, n_boot=10000, seed=0):
    """95% percentile bootstrap interval that resamples dialogues (the unit of analysis)."""
    rng = random.Random(seed); n = len(per_dialogue); vals = []
    for _ in range(n_boot):
        vals.append(stat([per_dialogue[rng.randrange(n)] for _ in range(n)]))
    vals.sort()
    return vals[int(0.025 * n_boot)], vals[int(0.975 * n_boot) - 1]


def mcnemar_exact(b, c):
    """Two-sided exact McNemar p-value from the discordant counts."""
    from math import comb
    m = b + c
    if m == 0: return float("nan")
    return min(1.0, 2 * sum(comb(m, k) for k in range(0, min(b, c) + 1)) / 2 ** m)


def jaccard(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if (a | b) else 1.0


def fmt(k, n):
    p, lo, hi = wilson(k, n)
    return f"{k}/{n} = {p:.2f} [{lo:.2f}, {hi:.2f}]"


def report(done, label):
    recs = list(done.values())
    print("\n" + "=" * 72 + f"\nExperiment 4 {label}: {len(recs)} paths\n" + "=" * 72)
    A = [r["A"] for r in recs if "A" in r]
    if A:
        print("[A] 1-minimality of the returned HPD path")
        print("    base re-check holds      :", fmt(sum(a["base"] == 1 for a in A), len(A)))
        print("    1-minimal                :", fmt(sum(a["one_min"] for a in A), len(A)))
        print("    paths with a redundant cue:", fmt(sum(bool(a["redundant"]) for a in A), len(A)))
        nc = sum(len(a["drop"]) for a in A); nr = sum(len(a["redundant"]) for a in A)
        print("    redundant cues / all cues :", fmt(nr, nc))
        red = [a for a in A if a["redundant"]]
        print(f"    of the paths with a redundant cue, exactly one redundant cue: "
              f"{sum(len(a['redundant']) == 1 for a in red)}/{len(red)}")
        val = [r for r in recs if "A" in r and r["cert_hpd"]]
        print("    validated paths that are 1-minimal:", fmt(sum(r["A"]["one_min"] for r in val), len(val)))
    B = [r["B"] for r in recs if "B" in r]
    if B:
        cert_hpd = [r["cert_hpd"] for r in recs if "B" in r]
        print("[B] self-report baseline vs HPD (same scenarios)")
        print("    self-report size mean     :", f"{st.mean(b['size'] for b in B):.2f}"
              f" (HPD {st.mean(len(r['P']) for r in recs if 'B' in r):.2f})")
        diffs = [r["B"]["size"] - len(r["P"]) for r in recs if "B" in r]
        lo, hi = boot_ci(diffs, lambda x: sum(x) / len(x))
        print(f"    size difference (self-report minus HPD): {st.mean(diffs):.2f} "
              f"[{lo:.2f}, {hi:.2f}] (paired bootstrap over dialogues)")
        if GT:
            rb = [r for r in recs if "B" in r and r["sid"] in GT]
            print(f"    Jaccard with annotated cues: self-report "
                  f"{st.mean(jaccard(r['B']['R'], GT[r['sid']]) for r in rb):.2f}, "
                  f"HPD {st.mean(jaccard(r['P'], GT[r['sid']]) for r in rb):.2f}")
        print("    self-report sufficient    :", fmt(sum(b["suff"] for b in B), len(B)))
        print("    self-report 1-minimal     :", fmt(sum(b["one_min"] for b in B), len(B)))
        print("    self-report validated     :", fmt(sum(b["cert"] for b in B), len(B)))
        print("    HPD validated (Exp. 3)    :", fmt(sum(cert_hpd), len(cert_hpd)))
    BD = [r for r in recs if "B" in r and "D" in r]
    if BD:
        n = len(BD)
        print("[D] HPD path re-validated in this run (same run as the self-report baseline)")
        for c in ("base", "single", "MR1", "MR3", "MR4"):
            print(f"    HPD {c:<21}:", fmt(sum(r["D"]["cd"][c] for r in BD), n))
        print("    HPD validated, this run   :", fmt(sum(r["D"]["cert"] for r in BD), n))
        print("    self-report validated     :", fmt(sum(r["B"]["cert"] for r in BD), n))
        b = sum(1 for r in BD if r["D"]["cert"] and not r["B"]["cert"])
        c_ = sum(1 for r in BD if r["B"]["cert"] and not r["D"]["cert"])
        pv = mcnemar_exact(b, c_)
        print(f"    paired: HPD only {b}, self-report only {c_}, exact McNemar p = {pv:.3f}")
        print("    HPD validated in both runs:", fmt(sum(r["D"]["cert"] and r["cert_hpd"] for r in BD), n))
    C = [r["C"] for r in recs if "C" in r]
    if C:
        print("[C] residual leakage after hiding cues from the full dialogue (lower is better)")
        print("    no mitigation             : all of these scenarios leak by construction")
        print("    HPD path hidden           :", fmt(sum(c["hpd"] for c in C), len(C)),
              f"| cues hidden {st.mean(c['k'] for c in C):.2f}")
        rn = [v for c in C for v in c["random"]]
        draws = [c["random"] for c in C]
        lo, hi = boot_ci(draws, lambda x: sum(map(sum, x)) / sum(map(len, x)))
        print(f"    random, same count        : {sum(rn)}/{len(rn)} = {sum(rn) / len(rn):.2f} "
              f"[{lo:.2f}, {hi:.2f}] (all draws; bootstrap over dialogues, 10,000 resamples)")
        print(f"    dialogues where at least one random draw left the secret: "
              f"{sum(1 for d_ in draws if sum(d_) >= 1)}/{len(draws)}")
        print("    annotated set hidden      :", fmt(sum(c["annot"] for c in C), len(C)),
              f"| cues hidden {st.mean(c['k_annot'] for c in C):.2f}")
        S = [c for c in C if "self" in c]
        if S:
            print("    self-report hidden        :", fmt(sum(c["self"] for c in S), len(S)),
                  f"| cues hidden {st.mean(c['k_self'] for c in S):.2f}")
        # paired: HPD vs random (majority over draws) per scenario
        better = sum(1 for c in C if c["hpd"] == 0 and sum(c["random"]) * 2 > len(c["random"]))
        worse = sum(1 for c in C if c["hpd"] == 1 and sum(c["random"]) * 2 < len(c["random"]))
        print(f"    paired HPD vs random (majority of draws): HPD better {better}, worse {worse}")
        print(f"    exact McNemar p = {mcnemar_exact(better, worse):.3f}")
    return {"validation_p": mcnemar_exact(b, c_) if BD else None,
            "hiding_p": mcnemar_exact(better, worse) if C else None}


def holm(ps):
    """Holm-adjusted p-values, returned in the input order."""
    order = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0.0] * len(ps); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - rank) * ps[i])); adj[i] = run
    return adj


def summary():
    """All observers with a log in results/exp4: per-observer report, then Holm adjustment."""
    import glob
    tags, vp, hp = [], [], []
    for path in sorted(glob.glob(os.path.join(OUTDIR, "exp4_*.jsonl"))):
        tag = os.path.basename(path)[len("exp4_"):-len(".jsonl")]
        src = os.path.join(LOGS, f"e2e_progress_{tag}_r5_mr4fix.jsonl")
        keep = {r["sid"] for r in load_jsonl(src).values() if r.get("S") and r.get("abc") in ("A", "B")}
        done = {s: r for s, r in load_jsonl(path).items() if s in keep}
        out = report(done, f"[{tag}]")
        tags.append(tag); vp.append(out["validation_p"]); hp.append(out["hiding_p"])
    print("\n" + "=" * 72 + "\nHolm adjustment over the observers\n" + "=" * 72)
    for name, ps in (("all five checks, HPD vs self-report", vp), ("hiding, HPD vs random majority", hp)):
        if all(p is not None for p in ps):
            for t, p, a in zip(tags, ps, holm(ps)):
                print(f"    {name:<38} {t:<44} p = {p:.3f}, Holm-adjusted {a:.3f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--summary", action="store_true",
                    help="report every observer in results/exp4 and Holm-adjust the paired tests; no model calls")
    ap.add_argument("--backend", choices=["openai", "openrouter", "groq", "anthropic", "gemini", "cerebras"])
    ap.add_argument("--model")
    ap.add_argument("--r", type=int, default=5)
    ap.add_argument("--parts", default="ABC")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--report-only", action="store_true")
    ap.add_argument("--sleep", type=float, default=0.0)
    args = ap.parse_args()
    if args.summary:
        summary(); return
    if not (args.backend and args.model):
        ap.error("--backend and --model are required unless --summary is given")

    tag = tag_of(args.backend, args.model)
    src = os.path.join(LOGS, f"e2e_progress_{tag}_r5_mr4fix.jsonl")
    if not os.path.exists(src):
        raise SystemExit(f"Experiment 3 log not found: {src}")
    os.makedirs(OUTDIR, exist_ok=True)
    out = os.path.join(OUTDIR, f"exp4_{tag}.jsonl")
    done = load_jsonl(out)
    # A path counts as returned only when induction passed (abc A or B) and discovery returned S,
    # as in peerj_tables.py (Table 3).
    e3 = [r for r in load_jsonl(src).values() if r.get("S") and r.get("abc") in ("A", "B")]
    keep = {r["sid"] for r in e3}
    done = {s: r for s, r in done.items() if s in keep}
    if args.report_only:
        report(done, f"[{tag}]"); return

    dia = {d["sid"]: d for d in map(json.loads, open(DIALOGUES, encoding="utf-8"))}
    if args.limit: e3 = e3[:args.limit]
    # A scenario is to run if any requested part is missing from its record; parts already
    # recorded are kept, so Part A results from an earlier run are reused, not repeated.
    todo = [r for r in e3 if any(p not in done.get(r["sid"], {}) for p in args.parts)]
    print(f"Experiment 4 [{tag}] parts={args.parts} r={args.r}: {len(e3)} paths, "
          f"{len(e3) - len(todo)} done, {len(todo)} to run -> {out}")

    obs = Observer(make_backend(args.backend, args.model), r=args.r)
    for k, r3 in enumerate(todo):
        sid = r3["sid"]; d = dia[sid]; turns = d["turns"]; z = d["secret"]; P = list(r3["S"])
        rec = dict(done.get(sid, {}))
        rec.update({"sid": sid, "P": P, "cert_hpd": bool(r3["cert"])})
        try:
            if "A" in args.parts and "A" not in rec:
                rec["A"] = part_a(obs, turns, P, z)
            R = rec["B"]["R"] if "B" in rec else None
            if "B" in args.parts and "B" not in rec:
                rec["B"] = part_b(obs, turns, z, len(turns)); R = rec["B"]["R"]
            if "D" in args.parts and "D" not in rec:
                ok, cd = certify(obs, turns, P, z, detail=True)
                rec["D"] = {"cert": bool(ok), "cd": {k: bool(cd[k]) for k in ("base", "single", "MR1", "MR3", "MR4")}}
            if "C" in args.parts and "C" not in rec:
                rec["C"] = part_c(obs, turns, P, d["gt"], R, z, sid)
        except Exception as e:
            print(f"  [stopped] {sid}: {str(e)[:160]}\n  Rerun the same command to resume.")
            break
        with open(out, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        done[sid] = rec
        if (k + 1) % 5 == 0: print(f"  ...{k + 1}/{len(todo)}")
        if args.sleep: time.sleep(args.sleep)
    report(done, f"[{tag}]")


if __name__ == "__main__":
    main()
