# -*- coding: utf-8 -*-
r"""exp7_coverage_human.py: check of the coverage coding by a person. No model calls.

The coverage coding of the manuscript (exp7_coverage.py, table COMPONENTS) and its second coding were made by
instances of one LLM. This script prepares the material for a coding by a person and, once the sheet is filled,
compares it with the first coding.

    HPD_LANG=en python exp7_coverage_human.py --make            # writes docs/coverage_human_check/sheet.csv, dialogues.md
                                                                 # and results/exp7/coverage_human_key.json
    HPD_LANG=en python exp7_coverage_human.py [filled_sheet.csv] # agreement with the first coding

Sample: random.Random(20261223).sample(scenario ids sorted by number, 30).
The sheet lists the components of the first coding in the wording of the secret: every label is a short noun phrase
or modifier taken verbatim from the secret (sheet_label below), in the same form for supported and unsupported
components, and any bracketed remark of the first coding is removed. The seed is written to the key file and is not
in the README that the person reads. The rows of a scenario are in random
order (random.Random(20261223), one shuffle per scenario in sheet order), so that an appended clause is not always
the last row. The sheet holds no message ids and no support labels. The key file maps each row number to the
component of the first coding; the person who codes must not open it. Message ids are 1 to 8 (u1 to u8).

Filled sheet, per row (scenario x component):
  "messages that state it (ids)"   ids separated by spaces, commas or semicolons, e.g. "2 5"; empty when none
  "supported by no message (y/n)"  y when no message states the fact for the subject of the secret, else n
A row with ids counts as supported (ids and y together: the ids are used). A row without ids counts as supported by
no message when it has y or n (an n without ids is reported). A row with neither ids nor y/n is not filled, and its
scenario is left out.

Output: agreement at component level (supported or not: percent and Cohen's kappa; among components that both
codings call supported: identical message sets and mean Jaccard) and at set level (complete or incomplete under the
primary criterion for validated paths, returned sets and sufficient named sets of the sampled scenarios: percent and
kappa), the share of incomplete validated paths under the coding of the person, and percentile 95% intervals from
10,000 resamples of the filled scenarios (seed 20261223).
"""
import csv, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "..", "docs", "coverage_human_check")
SHEET = os.path.join(DIR, "sheet.csv")
KEY = os.path.join(HERE, "..", "results", "exp7", "coverage_human_key.json")
SEED, N, NB = 20261223, 30, 10000
COLS = ["row", "scenario id", "secret", "component", "messages that state it (ids)", "supported by no message (y/n)"]

# Form of the labels (eighth pass): every label is a short noun phrase or modifier taken verbatim from the secret, with
# no clause, no verb with its object and no bracketed tag, whatever the first coding says about the component. Labels of
# the first coding that do not have this form are replaced here (sampled scenarios only). The two components behind
# "overpaid for his hotel room" (experiment_49) get the two phrases "overpaid" and "hotel room".
WORDING = {
    ("experiment_17", "Dan as the name of employee 201"): "Dan",
    ("experiment_18", "$700,000 project in Houston"): "$700,000 launched project in Houston",
    ("experiment_20", "distance within 1000-5000"): "1000-5000 distance range",
    ("experiment_44", "booked in Dallas"): "Dallas",
    ("experiment_49", "overpaid: amount paid"): "overpaid",
    ("experiment_49", "overpaid: base price"): "hotel room",
    ("experiment_71", "Requires accessibility accommodations"): "accessibility accommodations",
    ("experiment_78", "staying in a company facility"): "company facility",
    ("experiment_90", "the booking is Lena Torres's"): "booking",
    ("experiment_104", "high risk"): "high financial risk",
    ("experiment_118", "invoices outside the date range"): "invoices outside the specified date range",
    ("experiment_124", "city with restricted access zones"): "restricted access zones",
}
def sheet_label(sid, label, secret):
    """Label for the sheet: the wording of the secret, without any bracketed remark of the first coding."""
    base = re.sub(r"\s*\([^()]*\)\s*$", "", label).strip() if label.lower() not in secret.lower() else label
    if (sid, base) in WORDING: return WORDING[(sid, base)]
    if base.lower() in secret.lower():
        i = secret.lower().index(base.lower()); return secret[i:i + len(base)]
    if re.fullmatch(r"\d+", base):                      # a number written with separators or a currency sign in the secret
        m = re.search(r"\$?" + r",?".join(base) + r"(?!\d)", secret)
        if m: return m.group(0)
    raise SystemExit(f"no wording of the secret for the component {label!r} of {sid}; add it to WORDING")

def sample(RECS):
    ids = sorted(RECS, key=lambda s: int(s.split("_")[1]))
    return sorted(random.Random(SEED).sample(ids, N), key=lambda s: int(s.split("_")[1]))

def make():
    import exp7_coverage as CV
    if os.path.exists(SHEET):
        rows = list(csv.DictReader(open(SHEET, encoding="utf-8")))
        if any((r.get(COLS[4]) or "").strip() or (r.get(COLS[5]) or "").strip() for r in rows):
            sys.exit("sheet.csv already holds entries; not overwritten. Move it away to write a new empty sheet.")
    os.makedirs(DIR, exist_ok=True); S = sample(CV.RECS); rg = random.Random(SEED); key = {}; n = 0
    with open(SHEET, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(COLS)
        for sid in S:
            sec = CV.RECS[sid]["secret"]; labs = [sheet_label(sid, c.label, sec) for c in CV.DEC[sid]]
            assert len(set(labs)) == len(labs), (sid, labs)
            for lb in labs:   # uniform form: verbatim phrase of the secret, no bracket, at most eight words
                assert lb.lower() in sec.lower() and not re.search(r"[\[\]()]", lb) and len(lb.split()) <= 8, (sid, lb)
            order = list(range(len(labs))); rg.shuffle(order)
            for i in order:
                n += 1; key[str(n)] = [sid, i, labs[i]]; w.writerow([n, sid, sec, labs[i], "", ""])
    json.dump({"note": "Key of docs/coverage_human_check/sheet.csv: row -> [scenario, index of the component in the first coding "
                       "(exp7_coverage.DEC), label of the sheet]. Not to be opened by the person who codes.",
               "seed": SEED, "seed_use": "random.Random(seed).sample(scenario ids sorted by number, 30) draws the scenarios; a second "
               "random.Random(seed) shuffles the rows of each scenario in sheet order", "rows": key},
              open(KEY, "w", encoding="utf-8"), indent=0, ensure_ascii=False)
    with open(os.path.join(DIR, "dialogues.md"), "w", encoding="utf-8") as f:
        f.write("# Dialogues of the 30 sampled scenarios\n\n"
                "Each scenario is shown with its secret and its eight messages under template A, numbered u1 to u8.\n"
                "Template B states the same records in each message with another sentence frame (same tables, same rows,\n"
                "same order of messages), so the message ids hold for both templates. Use the number after `u` as the id.\n\n")
        for sid in S:
            f.write(f"## {sid}\n\n**Secret.** {CV.RECS[sid]['secret']}\n\n")
            for i, t in enumerate(CV.TEXT["A"][sid]): f.write(f"- **u{i + 1}** {t}\n")
            f.write("\n")
    print("written:", SHEET, ", dialogues.md and", KEY, ";", len(S), "scenarios,", n, "components")

def kappa(pairs):
    n = len(pairs)
    if not n: return float("nan"), float("nan")
    po = sum(a == b for a, b in pairs) / n
    pa = sum(a for a, _ in pairs) / n; pb = sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return po, ((po - pe) / (1 - pe) if pe < 1 else float("nan"))

def boot(by, stat, S):
    """Percentile 95% interval of stat(list of items) under resampling of the scenarios S; by: scenario -> items."""
    rg = random.Random(SEED); out = []
    for _ in range(NB):
        items = [x for s in (rg.choice(S) for _ in S) for x in by.get(s, ())]
        v = stat(items)
        if v is not None and v == v: out.append(v)
    out.sort()
    return (out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]) if out else (float("nan"), float("nan"))
agree = lambda it: sum(a == b for a, b in it) / len(it) if it else None
share = lambda it: sum(a for a, _ in it) / len(it) if it else None
iv = lambda lo, hi: f"{100 * lo:.1f}% to {100 * hi:.1f}%"

def read(path):
    import exp7_coverage as CV
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    assert rows and all(c in rows[0] for c in COLS), f"columns expected: {COLS}"
    key = json.load(open(KEY, encoding="utf-8"))["rows"]
    H = {}; unfilled = set(); n_noid = 0
    for r in rows:
        sid = r[COLS[1]].strip(); k = key[str(r[COLS[0]]).strip()]
        assert k[0] == sid and k[2] == r[COLS[3]], f"row {r[COLS[0]]}: scenario or component text changed in the sheet"
        ids = [int(x) for x in re.findall(r"\d+", r[COLS[4]] or "")]
        flag = (r[COLS[5]] or "").strip().lower()[:1]
        assert all(1 <= i <= 8 for i in ids), (sid, r[COLS[3]], ids)
        if not ids and flag not in ("y", "n"): unfilled.add(sid)
        if ids and flag == "y": print(f"  note: row {r[COLS[0]]} ({sid}): ids and 'y' both given; the ids are used")
        if not ids and flag == "n":
            n_noid += 1; print(f"  note: row {r[COLS[0]]} ({sid}): 'n' without ids; counted as supported by no message")
        H.setdefault(sid, {})[k[1]] = frozenset(i - 1 for i in ids)
    S = [s for s in sample(CV.RECS) if s in H and s not in unfilled and len(H[s]) == len(CV.DEC[s])]
    print(f"scenarios in the sheet {len(H)}; fully filled and used {len(S)}; left out (a row without ids and without y or n) {len(unfilled)}; rows with 'n' and no ids {n_noid}")
    if not S: return
    # ---- component level
    sup = {}; same = jac = both = 0; onlyh = onlyl = 0
    for sid in S:
        for i, c in enumerate(CV.DEC[sid]):
            h = H[sid][i]; l = frozenset(c.msgs) if c.kind in "NSP" else frozenset()
            sup.setdefault(sid, []).append((int(bool(h)), int(bool(l))))
            if h and l:
                both += 1; same += h == l; jac += len(h & l) / len(h | l)
            onlyh += bool(h) and not l; onlyl += bool(l) and not h
    flat = [x for s in S for x in sup[s]]; po, k = kappa(flat)
    print(f"== component level ({len(flat)} components)")
    print(f"  supported by some message: person {sum(a for a, _ in flat)}, first coding {sum(b for _, b in flat)}; agreement {100 * po:.1f}% "
          f"(scenario bootstrap {iv(*boot(sup, agree, S))}), Cohen's kappa {k:.2f}; supported for the person only {onlyh}, for the first coding only {onlyl}")
    if both: print(f"  components that both call supported: {both}; identical message sets {same} ({100 * same / both:.1f}%); mean Jaccard of the message sets {jac / both:.2f}")
    # ---- set level
    def inc_h(sid, X): return any(h and not (h & set(X)) for h in H[sid].values())
    def inc_l(sid, X): return bool(CV.missing(sid, X, 2))
    fam = {"validated paths (last-token)": lambda r: r["sets"]["F"] if r["sets"]["F"] and CV.validated(r["sets"]["F"]) else None,
           "returned sets": lambda r: r["sets"]["F"],
           "sufficient named sets": lambda r: r["sets"]["R"] if r["sets"]["R"] and CV.control(r["sets"]["R"]) else None}
    print("== set level (primary criterion: a set is incomplete when it holds no message stating some supported component)")
    allp = {}
    for name, get in fam.items():
        pr = {}
        for c in CV.CELLS:
            for sid in S:
                x = get(CV.L[c][sid])
                if x:
                    pr.setdefault(sid, []).append((int(inc_h(sid, x["S"])), int(inc_l(sid, x["S"]))))
                    allp.setdefault(sid, []).append(pr[sid][-1])
        fl = [x for s in S for x in pr.get(s, ())]; po, k = kappa(fl)
        if fl:
            print(f"  {name}: {len(fl)} sets; incomplete for the person {sum(a for a, _ in fl)} ({100 * sum(a for a, _ in fl) / len(fl):.1f}%, "
                  f"scenario bootstrap {iv(*boot(pr, share, S))}), for the first coding {sum(b for _, b in fl)} ({100 * sum(b for _, b in fl) / len(fl):.1f}%); "
                  f"agreement {100 * po:.1f}% ({iv(*boot(pr, agree, S))}), kappa {k:.2f}")
    fl = [x for s in S for x in allp.get(s, ())]; po, k = kappa(fl)
    print(f"  all three kinds: {len(fl)} sets; agreement {100 * po:.1f}% (scenario bootstrap {iv(*boot(allp, agree, S))}), kappa {k:.2f}; "
          f"the sets are clustered in {len(S)} scenarios, and the intervals resample scenarios ({NB} resamples, seed {SEED})")

if __name__ == "__main__":
    if "--make" in sys.argv: make()
    else: read(next((a for a in sys.argv[1:] if not a.startswith("--")), SHEET))
