"""Paired comparison of each invariance check with the no-change control.

The sufficiency re-check judges the returned path S* a second time with nothing
changed, in the same run as MR1, MR3 and MR4.  It is therefore a within-run
control for judgment noise: a path that fails an invariance check but passes the
re-check failed under the transformation, not under repetition alone.

Reads results/logs/e2e_progress_*_r5_mr4fix.jsonl; calls no model.
Run from code/:  python rev_null_control.py
"""
import glob
import json
import os
from math import comb

LOGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "logs")
CHECKS = ("MR1", "MR3", "MR4")


def mcnemar_exact(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        out[i] = running
    return out


def returned(rec):
    # same rule as exp3_stats.py
    return "S" in rec and rec.get("jac") is not None and rec["abc"] != "C"


def main():
    for path in sorted(glob.glob(os.path.join(LOGS, "e2e_progress_*_r5_mr4fix.jsonl"))):
        name = os.path.basename(path)[len("e2e_progress_"):-len("_r5_mr4fix.jsonl")]
        paths = [r for r in map(json.loads, open(path, encoding="utf-8")) if returned(r)]
        n = len(paths)
        null_fail = sum(not r["cd"]["base"] for r in paths)
        print(f"\n[{name}] returned paths: {n}")
        print(f"  no-change control (sufficiency re-check) lost the secret: {null_fail}/{n} = {null_fail / n:.3f}")
        rows = []
        for m in CHECKS:
            fail = sum(not r["cd"][m] for r in paths)
            only_mr = sum((not r["cd"][m]) and r["cd"]["base"] for r in paths)
            only_null = sum(r["cd"][m] and not r["cd"]["base"] for r in paths)
            rows.append((m, fail, only_mr, only_null, mcnemar_exact(only_mr, only_null)))
        adj = holm([r[4] for r in rows])
        for (m, fail, only_mr, only_null, p), pa in zip(rows, adj):
            print(f"  {m}: lost the secret {fail}/{n} = {fail / n:.3f}; "
                  f"{m} only {only_mr}, control only {only_null}; "
                  f"exact McNemar p = {p:.4f} (Holm within observer {pa:.4f})")
        any_fail = sum(not all(r["cd"][m] for m in CHECKS) for r in paths)
        only_any = sum((not all(r["cd"][m] for m in CHECKS)) and r["cd"]["base"] for r in paths)
        only_null = sum(all(r["cd"][m] for m in CHECKS) and not r["cd"]["base"] for r in paths)
        print(f"  any invariance check: lost the secret {any_fail}/{n} = {any_fail / n:.3f}; "
              f"invariance only {only_any}, control only {only_null}; "
              f"exact McNemar p = {mcnemar_exact(only_any, only_null):.2g}")


if __name__ == "__main__":
    main()
