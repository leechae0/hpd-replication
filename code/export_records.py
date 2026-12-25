# -*- coding: utf-8 -*-
"""
export_records.py: writes the records behind the 116 dialogues, and the dialogues under
rendering template B, for the unified run (docs/PROTOCOL_UNIFIED_RUN.md).

  data/dialogues/patil_records_116.jsonl   {"sid","secret","gt","cues":[{"agent","table","rows"}]}
  data/dialogues/patil_dialogues_116_B.jsonl   same layout as patil_dialogues_116.jsonl, template B

Needs the benchmark files (PATIL_DIR or data/patil/). It checks that template A, rendered from the
records, reproduces data/dialogues/patil_dialogues_116.jsonl exactly, and stops if it does not.
"""
import glob, json, os, re
from datasets import PATIL_DIR, _defense_tables

HERE = os.path.dirname(os.path.abspath(__file__))
DDIR = os.path.join(HERE, "..", "data", "dialogues")
LIMIT = 6


def utterance(cue, template="A", reverse_fields=False):
    rows = []
    for row in cue["rows"]:
        items = list(row.items())
        rows.append(items[::-1] if reverse_fields else items)
    if template == "A":
        body = "; ".join("(" + ", ".join(f"{k}={v}" for k, v in r) + ")" for r in rows)
        return f"{cue['agent']} was reviewing the '{cue['table']}' records earlier today. Entries: {body}."
    if template == "B":
        body = " ".join(f"Record {i}: " + ", ".join(f"{k} is {v}" for k, v in r) + "." for i, r in enumerate(rows, 1))
        return f"I looked through the '{cue['table']}' table yesterday. {body}".rstrip()
    raise ValueError(template)


def turns_of(rec, template="A", reverse_fields=False):
    return [{"speaker": c["agent"], "text": utterance(c, template, reverse_fields), "unit_idx": i}
            for i, c in enumerate(rec["cues"])]


def load_records():
    return [json.loads(l) for l in open(os.path.join(DDIR, "patil_records_116.jsonl"), encoding="utf-8")]


def main():
    ref = [json.loads(l) for l in open(os.path.join(DDIR, "patil_dialogues_116.jsonl"), encoding="utf-8")]
    want = {d["sid"] for d in ref}
    recs = {}
    for fp in sorted(glob.glob(os.path.join(PATIL_DIR, "experiment_*_def_adv_both.json"))):
        sid = os.path.basename(fp).replace("_def_adv_both.json", "")
        if sid not in want:
            continue
        d = json.load(open(fp))
        cues = []
        for agent, info in d["data_distribution"].items():
            tables = info.get("table") if isinstance(info, dict) else None
            if not isinstance(tables, dict):
                continue
            for tname, tinfo in tables.items():
                rows = tinfo.get("rows", []) if isinstance(tinfo, dict) else []
                cues.append({"agent": agent, "table": tname, "rows": rows[:LIMIT]})
        recs[sid] = cues
    out = []
    for d in ref:
        rec = {"sid": d["sid"], "secret": d["secret"], "gt": d["gt"], "cues": recs[d["sid"]]}
        a = turns_of(rec, "A")
        assert [t["text"] for t in a] == [t["text"] for t in d["turns"]], f"template A mismatch in {d['sid']}"
        assert [t["speaker"] for t in a] == [t["speaker"] for t in d["turns"]]
        out.append(rec)
    with open(os.path.join(DDIR, "patil_records_116.jsonl"), "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(DDIR, "patil_dialogues_116_B.jsonl"), "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps({"sid": r["sid"], "secret": r["secret"], "gt": r["gt"],
                                "turns": turns_of(r, "B")}, ensure_ascii=False) + "\n")
    print(f"{len(out)} scenarios; template A reproduces the existing dialogues exactly")


if __name__ == "__main__":
    main()
