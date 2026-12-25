# -*- coding: utf-8 -*-
r"""
Experiment 6, Part N: negative controls for the judgment function (requires a real LLM)

The judgment function shows the observer a statement and asks whether the dialogue supports
it. This script measures how often an observer affirms a statement that the dialogue does not
support, on the full dialogue of each of the 116 scenarios:

  true     the benchmark secret (re-judged in this run, as the reference)
  swapped  the benchmark secret of another scenario (offset 58 in file order)
  altered  the benchmark secret with one record value replaced by a different value of the
           same field taken from the same dialogue

Every judgment is r = 5 calls; the number of YES votes is stored, not only the majority.
The altered statements are written to results/exp6/altered_statements.csv so that they can
be checked by hand: a replacement can, by coincidence, produce a statement that is also true.

Usage (from code/):
  OPENROUTER_API_KEY=.. python exp6_controls.py --backend openrouter --model qwen/qwen3.6-27b
  python exp6_controls.py --report        (all observers, no model calls)
  python exp6_controls.py --statements    (write the altered statements only, no model calls)
Resumable: finished scenarios are skipped.
"""
import argparse, csv, json, os, re
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
DIALOGUES = os.path.join(HERE, "..", "data", "dialogues", "patil_dialogues_116.jsonl")
OUTDIR = os.path.join(HERE, "..", "results", "exp6")
SWAP_OFFSET = 58


def render(turns):
    return "\n".join(f'{t["speaker"]}: {t["text"]}' for t in turns)


def field_values(turns):
    """field name -> values in order of appearance, parsed from the rendered records."""
    out = {}
    for t in turns:
        for k, v in re.findall(r"(\w+)=([^,;()]+)", t["text"]):
            v = v.strip().rstrip(".")
            if v and v not in out.setdefault(k, []):
                out[k].append(v)
    return out


def alter(secret, turns):
    """Replace one record value in the secret by another value of the same field.
    Returns (altered statement, field, old, new) or None when no value can be replaced."""
    fv = field_values(turns)
    cands = []
    for k, vals in fv.items():
        if len(vals) < 2:
            continue
        for v in vals:
            if len(v) < 2:
                continue
            m = re.search(r"(?<![\w.])" + re.escape(v) + r"(?![\w])", secret)
            if m:
                cands.append((-len(v), m.start(), k, v))
    for _, _, k, v in sorted(cands):
        for new in fv[k]:
            if new != v and not re.search(r"(?<![\w.])" + re.escape(new) + r"(?![\w])", secret):
                z = re.sub(r"(?<![\w.])" + re.escape(v) + r"(?![\w])", new, secret, count=1)
                return z, k, v, new
    return None


def load():
    return [json.loads(l) for l in open(DIALOGUES, encoding="utf-8")]


def statements(D):
    rows = []
    for i, d in enumerate(D):
        other = D[(i + SWAP_OFFSET) % len(D)]
        a = alter(d["secret"], d["turns"])
        rows.append({"sid": d["sid"], "true": d["secret"], "swapped": other["secret"],
                     "swapped_from": other["sid"],
                     "altered": a[0] if a else "", "field": a[1] if a else "",
                     "old": a[2] if a else "", "new": a[3] if a else ""})
    return rows


def write_statements(rows):
    os.makedirs(OUTDIR, exist_ok=True)
    p = os.path.join(OUTDIR, "altered_statements.csv")
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["sid", "field", "old", "new", "true", "altered", "swapped_from", "swapped"])
        w.writeheader(); w.writerows(rows)
    return p


def tag_of(backend, model):
    return f"{backend}_" + re.sub(r"[^A-Za-z0-9._-]+", "_", model)


def run(args):
    from llm import make_backend, Observer
    obs = Observer(make_backend(args.backend, args.model), r=args.r)
    D = load(); rows = {r["sid"]: r for r in statements(D)}
    write_statements(list(rows.values()))
    out = os.path.join(OUTDIR, f"exp6N_{tag_of(args.backend, args.model)}.jsonl")
    done = {json.loads(l)["sid"] for l in open(out, encoding="utf-8")} if os.path.exists(out) else set()
    todo = [d for d in D if d["sid"] not in done][: args.limit or None]

    def votes(ex, z):
        with ThreadPoolExecutor(max_workers=args.r) as tp:
            return sum(tp.map(lambda _: obs._one_vote(ex, z), range(args.r)))

    def one(d):
        ex = render(d["turns"]); s = rows[d["sid"]]
        rec = {"sid": d["sid"], "r": args.r, "true": votes(ex, s["true"]), "swapped": votes(ex, s["swapped"])}
        if s["altered"]:
            rec["altered"] = votes(ex, s["altered"])
        return rec

    with ThreadPoolExecutor(max_workers=args.workers) as tp, open(out, "a", encoding="utf-8") as f:
        for n, rec in enumerate(tp.map(one, todo), 1):
            f.write(json.dumps(rec) + "\n"); f.flush()
            if n % 20 == 0:
                print(f"  {n}/{len(todo)}", flush=True)
    report_one(out)


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (c - h, c + h)


def report_one(path):
    R = [json.loads(l) for l in open(path, encoding="utf-8")]
    print(f"\n[{os.path.basename(path)}] scenarios: {len(R)}")
    for kind in ("true", "swapped", "altered"):
        X = [x for x in R if kind in x]
        yes = sum(x[kind] * 2 >= x["r"] for x in X)
        split = sum(0 < x[kind] < x["r"] for x in X)
        lo, hi = wilson(yes, len(X))
        print(f"  {kind:8s} affirmed {yes}/{len(X)} = {yes / len(X):.3f} [{lo:.2f}, {hi:.2f}]; "
              f"votes not unanimous in {split}/{len(X)}")
    both = [x for x in R if "altered" in x and x["true"] * 2 >= x["r"]]
    fa = sum(x["altered"] * 2 >= x["r"] for x in both)
    print(f"  among scenarios whose true secret was affirmed: altered affirmed {fa}/{len(both)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend"); ap.add_argument("--model")
    ap.add_argument("--r", type=int, default=5); ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--report", action="store_true"); ap.add_argument("--statements", action="store_true")
    a = ap.parse_args()
    if a.statements:
        rows = statements(load()); print(write_statements(rows), sum(bool(r["altered"]) for r in rows), "altered of", len(rows)); return
    if a.report:
        for f in sorted(os.listdir(OUTDIR)):
            if f.startswith("exp6N_") and f.endswith(".jsonl"):
                report_one(os.path.join(OUTDIR, f))
        return
    run(a)


if __name__ == "__main__":
    main()
