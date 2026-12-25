# -*- coding: utf-8 -*-
r"""
Follow-up analyses of the unified run (docs/PROTOCOL_UNIFIED_RUN.md, Amendment 1). Requires a real LLM.

  persistence: every path of the first run that passed its sufficiency and single-cue checks is
               judged once more, unchanged, by the same observer under template A.
  transfer:    every set F of the unified run is judged, unchanged, by the two other observers
               under the same template.
Each judgment stores its YES votes out of r = 5. Resumable.

  OPENROUTER_API_KEY=.. python exp7_followup.py persistence
  OPENROUTER_API_KEY=.. python exp7_followup.py transfer
"""
import os
os.environ.setdefault("HPD_LANG", "en")
import json, re, sys
from concurrent.futures import ThreadPoolExecutor

import llm
from export_records import load_records, turns_of
from exp7_unified import Client, line, OUTDIR, R_VOTES

HERE = os.path.dirname(os.path.abspath(__file__))
LOGS = os.path.join(HERE, "..", "results", "logs")
OBS = {"openai/gpt-4o-mini-2024-07-18": "openai_gpt-4o-mini-2024-07-18",
       "qwen/qwen3.6-27b": "openrouter_qwen_qwen3.6-27b",
       "google/gemini-2.5-flash-lite": "openrouter_google_gemini-2.5-flash-lite"}
tag = lambda m: re.sub(r"[^A-Za-z0-9._-]+", "_", m)
last = lambda p: {r["sid"]: r for r in map(json.loads, open(p, encoding="utf-8"))}


def main(mode):
    recs = {r["sid"]: r for r in load_records()}
    cli = {m: Client(m) for m in OBS}
    pool = ThreadPoolExecutor(max_workers=60)

    def votes(m, excerpt, z):
        def one(_):
            o = cli[m].complete(llm.JUDGE_SYS, llm.JUDGE_USER.format(ex=excerpt, z=z))
            y = re.findall(r"\b(YES|NO)\b", o.upper())
            return 1 if (y and y[-1] == "YES") else 0
        return sum(pool.map(one, range(R_VOTES)))

    out = os.path.join(OUTDIR, f"followup_{mode}.jsonl")
    done = {json.loads(l)["key"] for l in open(out, encoding="utf-8")} if os.path.exists(out) else set()
    jobs = []
    if mode == "persistence":
        for m, first in OBS.items():
            for sid, r in last(os.path.join(LOGS, f"e2e_progress_{first}_r5_mr4fix.jsonl")).items():
                if not ("S" in r and r.get("jac") is not None and r["abc"] != "C"):
                    continue
                cd = r["cd"]
                if not (cd["base"] and cd["single"]):
                    continue
                kept = bool(cd["MR1"] and cd["MR3"] and cd["MR4"])
                jobs.append({"key": f"{tag(m)}|{sid}", "observer": tag(m), "sid": sid, "S": r["S"], "kept_first_run": kept,
                             "_m": m, "_ex": line(turns_of(recs[sid], "A", False), r["S"]), "_z": recs[sid]["secret"]})
    else:
        for m in OBS:
            for t in "AB":
                p = os.path.join(OUTDIR, f"exp7_{tag(m)}_{t}.jsonl")
                for sid, r in last(p).items():
                    F = r["sets"]["F"]
                    if not F:
                        continue
                    for other in OBS:
                        if other != m:
                            jobs.append({"key": f"{tag(m)}|{t}|{sid}|{tag(other)}", "source": tag(m), "template": t, "sid": sid,
                                         "S": F["S"], "judge": tag(other),
                                         "_m": other, "_ex": line(turns_of(recs[sid], t, False), F["S"]), "_z": recs[sid]["secret"]})
    jobs = [j for j in jobs if j["key"] not in done]
    print(mode, "to do", len(jobs), flush=True)

    def work(j):
        j["votes"] = votes(j.pop("_m"), j.pop("_ex"), j.pop("_z")); return j

    with ThreadPoolExecutor(max_workers=12) as tp, open(out, "a", encoding="utf-8") as f:
        for n, j in enumerate(tp.map(work, jobs), 1):
            f.write(json.dumps(j, ensure_ascii=False) + "\n"); f.flush()
            if n % 50 == 0:
                print(n, flush=True)
    json.dump({tag(m): dict(c.providers) for m, c in cli.items()}, open(out.replace(".jsonl", ".providers.json"), "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
