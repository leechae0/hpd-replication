# Replication guide for the unified run and the analyses of the revised manuscript

## Numbering of the submitted manuscript (read this first)

The rest of this guide was written for the manuscript version of 23 December 2026 (25 pages, 12 tables,
3 figures, Sections 4.1 to 4.6, no supplement). The submitted manuscript presents the same results in a
shorter main text and a supplementary file. No number changed. The table below maps the numbering
used in this guide to the submitted manuscript.

| In this guide | In the submitted manuscript |
|---|---|
| Table 1 (worked example and prompts) | Table 1 |
| Table 2 (five checks; the two order conditions) | Table 2 (five checks); order results in Section 5.2 |
| Table 3 (stages of the study) | Table S1 (runs) |
| Table 4 (sanity checks and returned sets) | Table S2 (without the Jaccard and other-dialogue columns) |
| Table 5 (returned sets that lost the secret) | Table 3 (without the per-edit columns; these are in the text of Section 4.3) |
| Table 6 (returned and named sets on both bases) | Table 4 |
| Table 7 (minimal-naming test) | text of Section S2.3 |
| Table 8 (routes) | Table 5 |
| Table 9 (coverage) | Table 6 |
| Table 10 (per-component test) | text of Section S2.3 (called the per-fact test) |
| Table 11 (persistence) | text of Section S2.4; per-observer values only in this package |
| Table 12 (summary of findings) | Table S3 (shortened) |
| Figure 3 | Figure S1 |
| Section 4.1: checks of the coding, secrets, analysis, plan | Sections S1.1 to S1.3 |
| Section 4.2: sanity checks, altered secret | Section S2.1 |
| Section 4.3: full dialogue, decision boundary, fidelity of the edits | Section S2.2 |
| Section 4.4: minimal-naming test, per-component test, Figure 3 | Section S2.3 |
| Section 4.5 (persistence, composition, transfer) | Section 4.5 (composition) and Section S2.4 |
| Section 4.6 (two readings of the vote) | Section S2.2 |

Terms: the submitted manuscript says "setting" for cell, "basic checks" for structural checks, "first run",
"follow-up run" and "main run" for stages 1, 2 and 3, and "per-fact test" for the per-component test. It
reports the primary coverage criterion and the record-value criterion; the strict and lexical criteria,
the agreement with the annotated cue sets, and the pair counts of the per-component test are reported
only in this package.

Figure 1 of the submitted manuscript is drawn by `code/fig1_overview.py` in its current form (two lanes).
Paths under `manuscript/` (other than `manuscript/latex/tables/`) and under `review/` that this guide
mentions refer to working files of the authors that are not part of this package.

This file covers what the revised manuscript adds to the package: the unified run (three observers
crossed with two rendering templates, 116 scenarios per cell), its two follow-up analyses, and the
analyses made after the run. `README.md` describes the first run (August to September 2026); the
section numbers it cites (Section S1 and so on) belong to an earlier version of the manuscript,
which had a supplement. The revised manuscript has no supplement, and the material that used to be
there is in this package.

This guide describes the version after the twenty-second pass (M129 to M133, at the end of this
file; `manuscript/latex/main.tex` at commit `37e5d7c`; 25 pages, 12 tables, 3 figures,
53 references, Sections 4.1 to 4.6, abstract of 297 words). The version before this pass is
`manuscript/구판/main_2026-12-24_매력도고침전.tex` (`main.tex` at commit `04f94c4`). The versions before the three passes that precede it are
`manuscript/구판/main_2026-12-23_열아홉째고침전.tex` (commit `aea936f`), `main_2026-12-23_스무째고침전.tex` (commit `807910e`)
and `main_2026-12-23_스물한째고침전.tex` (commit `231ffac`). The body reports the main run as logged. The validation rerun under
the first-line reading gives the headline range of 17% to 45% in the abstract, contribution 3, the opening of Section 4.3 and the
Conclusions, and is otherwise in one column of Table 5, in Section 4.6 and in Table 12.
The three repetitions of Amendment 6 (0% to 9%) are read the same way. Table and figure numbers in the sections
"Files", "Table files", "Figures", "Stages of the study" and "Prompts" are those of this version. The table numbers have not changed since the sixteenth pass; Figure 2 is a new figure since the twenty-second (M129).
M98 maps them to the numbers of the fourteenth pass, and M104 gives the one change since: Tables 7 and 8 changed places.

All sections from "Controls added after the unified run" onward, M1 to M128 included, record what each earlier pass moved
out of the body and cite the numbering of the version of that pass (for example "frozen Section
4.7", "former Table 10"). M73 lists the numbering of the eleventh pass, M91 that of the fourteenth.
The PDF `review/final/manuscript_final.pdf` is the version of this guide (a copy of `manuscript/latex/main.pdf`); it was replaced in several passes, so an entry
up to M128 that cites it means the version of its own pass.

## Files

| File | Content |
|---|---|
| `docs/PROTOCOL_UNIFIED_RUN.md` | Analysis plan with definitions, comparisons and decision rules, committed before the run; Amendment 1 adds persistence and transfer |
| `code/exp7_unified.py` | The run: judgment controls, the three cue sets (removal from the full dialogue, named set, removal from the named set), validation, 1-minimality, hiding |
| `code/exp7_followup.py` | Persistence of first-run sets and transfer between observers |
| `code/exp7_report.py` | Aggregation fixed with the plan; writes `results/exp7/report.txt` and `report.json` |
| `code/exp7_tables.py`, `code/fill_tables.py` | Table bodies of the manuscript from the logs |
| `code/exp7_sensitivity.py` | Main comparisons without the 12 scenarios whose secret the records do not support |
| `code/exp7_reanalysis.py` | Analyses made after the run (single checks against the unchanged control, bound from three times the control rate, minimality on a common base, transfer by pair, vote distribution, order conditions on validated paths and others); writes `results/exp7/reanalysis_round2.txt` |
| `code/exp7_round7_reanalysis.py` | Exploratory re-analyses of the third rewriting pass, from the logs only (persistence at fixed set size, validated paths under both readings, combined start and its cost, starting-set intervals from the exact bootstrap distribution, single edits with and without the nine scenarios, full dialogue against returned set, reading of the vote, exclusions, transfer); writes `results/exp7/reanalysis_round7.txt` |
| `code/verify_exp7_independent.py` | Independent recount of the aggregates from the raw logs |
| `code/fig2_results.py`, `code/fig3_results.py` | Figures 2 and 3 (`manuscript/latex/figures/fig2_results.png`, `fig3_results.png`). Figure 2 counts from the logs and asserts its values against the bodies of Tables 5 and 6 in `manuscript/latex/tables/` (`tab_invrep.tex`, `tab_bases.tex`), so it runs after `exp10_report.py` and `exp7_round18.py`. The former Figure 2 (design of the main run: `code/fig2_design.py`, `fig2_evaluation.png`) left the manuscript in the twenty-second pass. Figure 3 reads `results/exp7/fig3_loo.json`, which `exp7_round10.py` writes. See "Figures" below for the font and the output format |
| `results/exp7/exp7_<observer>_<A or B>.jsonl` | One record per scenario and cell; every judgment stores its number of YES votes out of five |
| `results/exp7/followup_persistence.jsonl`, `followup_transfer.jsonl` | Follow-up judgments |
| `results/exp7/altered_check.csv` | Comparison of the affirmed altered statements with the scenario records |
| `code/exp7_round8_reanalysis.py` | Re-analyses of the fourth rewriting pass, from the logs of all three stages and the pilot, without model calls (persistence by validation outcome in stage 2 and in the main run, second validation of stage 2, service and language changes for GPT-4o-mini, re-audit, what stages 1 and 2 had shown before the plan, transfer per pair on both bases, measured cost of the combined start, 1-minimal sets by start, bases of the validation results, the 23 scenarios without a sensitive single record); writes `results/exp7/reanalysis_round8.txt` |
| `code/fig1_overview.py` | Figure 1: the audit as evaluated (discover, validate, check coverage, record), drawn with the worked example experiment_21 (`manuscript/latex/figures/fig1_overview.png`); three lanes, one per cue set. The sets, marks and verdicts are read from the main-run logs through `exp7_coverage.py`; only the message labels and the wording of the secret are typed |
| `code/exp7_coverage.py`, `results/exp7/coverage_report.txt` | Coverage analysis (fifth rewriting pass): hand decomposition of the 116 secrets into components (table `COMPONENTS`), the four criteria, and every coverage figure of the manuscript. See "Coverage analysis" below |
| `review/round9/coverage_analysis.md`, `review/round9/coverage_second_coding.md` | Report of the coverage analysis (self-check of 30 pairs, reading of 15 paths and 20 denials) and the independent second coding of 40 scenarios. `exp7_round13.py` reads the second coding. Both files must be in the public package; see "Review files that the package must ship" below |
| `code/exp7_round10.py`, `results/exp7/reanalysis_round10.txt` | Sixth pass: writes the two bodies of the coverage table (`tab_coverage.tex`: per cell with validated named sets and the paired comparison; `tab_covsize.tex`: by set size with the random-subset reference), the data of Figure 3 (`results/exp7/fig3_loo.json`), and every figure that the sixth pass adds or changes (M44 to M52). Imports `exp7_coverage.py` and `exp7_coverage_size.py` |
| `code/exp7_coverage_size.py`, `results/exp7/coverage_size_report.txt`, `review/round10/coverage_size.md` | Coverage against set size (review round 10): Mantel-Haenszel odds ratios with intervals, dialogue bootstrap, standardization, random-subset reference, replay of removal |
| `code/exp7_round11.py`, `results/exp7/reanalysis_round11.txt` | Seventh pass: failed edits by completeness under the three criteria (first-line reading), incomplete sets under the edits, annotated sets, named sets under the three criteria, leave-one-out split by linking records, transfer by validation outcome pooled, bootstrap intervals with 10,000 resamples, share of validated sets, protocol items (altered secret under both readings, rules of Amendment 3, provider logs), stage dates, pre-specified outcomes not in the body. No model calls; writes no table |
| `code/exp7_round12.py`, `results/exp7/reanalysis_round12.txt`, `manuscript/latex/tables/tab_editcomp.tex` | Eighth pass: sets that lost the secret under an edit by completeness (two criteria, two readings; this was Table 9 of the ninth-pass version and left the manuscript in the tenth pass, M69; the file `tab_editcomp.tex` has been written by `exp7_round13.py` since the ninth pass and is not copied into `main.tex`), the 20 denials, set size including eight cues, the validation rerun under both readings, the two counts of secrets with an unsupported fact, bootstrap bounds with two significant digits |
| `results/exp7/coverage_human_key.json` | Key of the human-check sheet (row number to scenario, component and label of the first coding). Written by `exp7_coverage_human.py --make`; the person who fills the sheet must not open it |
| `code/exp7_coverage_human.py`, `docs/coverage_human_check/` | Material for a check of the coverage coding by a person (30 scenarios, seed 20261223; empty sheet, dialogues, instructions) and the script that compares a filled sheet with the first coding. Not filled in |
| `code/exp7_round9.py`, `results/exp7/reanalysis_round9.txt` | Fifth rewriting pass: writes the bodies of the edits, persistence and transfer tables (`manuscript/latex/tables/tab_inv.tex`, `tab_persist.tex`, `tab_transfer.tex`; the coverage table moved to `exp7_round10.py` in the sixth pass), the data of the former Figure 3 (`results/exp7/fig3_data.json`), and every figure quoted in the text of that pass (repeated discovery in stage 1, calls with their bases, example records, agreement of the rerun, observers in stage 1) |
| `results/logs/e2e_progress_<observer>_r5_mr4fix.jsonl` | Stage 1 (August 20 to September 22, 2026): discovery and validation, Korean instructions, template A |
| `results/exp4/exp4_<observer>.jsonl`, `code/exp4_recheck.py` | Stage 2 (December 16 to 18, 2026): every returned set of stage 1 judged again (Part A), naming and 1-minimality (Part B), hiding (Part C), the five checks again (Part D); complete for the three observers. Each scenario has up to three appended records; the last is used. Printed report: `results/logs/exp4_report.txt` |
| `results/exp5/e2e_en_openai_gpt-4o-mini-2024-07-18_r5.jsonl`, `code/exp5_english.py` | Stage 2: the stage-1 pipeline repeated for GPT-4o-mini with English instructions, 116 scenarios, complete |
| `results/exp6/`, `code/exp6_controls.py`, `code/exp6_hybrid.py` | Pilot of the main run, December 22, stopped before the plan was fixed. Part N (judgment controls) is complete for the three observers. Part H (each returned set of stage 1 judged and validated again, its named set treated the same way, removal started from the named set) covers 86 of 86 sets for Gemini 2.5 Flash-Lite, 84 of 88 for Qwen3.6-27B and 61 for GPT-4o-mini. It contains no hiding. The final manuscript uses no result of the pilot; Section 4.1 only says that partial counts of it were known when the plan was written (the fourth-pass version used one figure, 38 of 38 validated paths and 17 of 18 failed sets of GPT-4o-mini affirmed through OpenRouter, kept in M31 and M41); see "Stages of the study" below |
| `code/exp7_round13.py`, `results/exp7/reanalysis_round13.txt` | Ninth pass: human checks of stage 1, secrets against the definition, coverage contrast on subsets of the secrets, agreement of the two codings, edits by run and reading, equal chances, named sets without the condition of sufficiency. Reads `review/round9/coverage_second_coding.md`; without that file it prints a notice and does not recompute the agreement of the two codings (95.8% of 259 sets, Cohen's kappa 0.89, Section 4.1) |
| `code/exp7_round14.py`, `results/exp7/reanalysis_round14.txt` | Tenth pass: validated and complete sets per route and their overlap, removal where the named set is not sufficient (103 cases, 42 validated paths), removal started from a sufficient named set, share of sufficient named sets and of returned sets that are validated (83% of 373, 64% of 443) |
| `code/exp7_round16.py`, `results/exp7/reanalysis_round16.txt`, `manuscript/latex/tables/tab_routes.tex` | Twelfth pass: the first four rows of the routes table (Table 8; since the twentieth pass they reach the manuscript through `tab_routesall.tex`) with the number of sets and their mean size, the scenario bootstrap of the route differences, acceptance of the 26 secrets with an unsupported or contradicted fact, the source of the "Full dialogue" column of Table 5, and quoted lines (paired interval of the per-component test, agreement of the two codings). No model calls. See M81 to M84 |
| `code/exp7_round15.py`, `results/exp7/reanalysis_round15.txt` | Eleventh pass: counts of the routes (the table body itself has been written by `exp7_round16.py` since the twelfth pass), the two bases of the minimality test, direction of the starting-set difference, edits by vote of the unchanged control, bookkeeping counts (694, 351 and 352, 33, 102), paired per-component shares and the parts the conjunction leaves out |
| `code/exp7_round17.py`, `results/exp7/reanalysis_round17.txt`, `manuscript/latex/tables/tab_invmain.tex`, `tab_routediff.tex`, `tab_minimal.tex` | Fourteenth pass: the edits in the main run (`tab_invmain.tex`; since the eighteenth pass the input of `exp10_report.py` and not itself in the manuscript), the two difference rows that closed Table 8 until the twenty-second pass (`tab_routediff.tex`, no longer in the manuscript; numbers in M132), and the minimal-naming test (Table 7). No model calls. Reads `results/exp9/report.txt`, `results/exp7/reanalysis_round10.txt` and `reanalysis_round16.txt`, so it runs after `exp7_round16.py` and `exp9_report.py`. See M91 |
| `code/exp7_round18.py`, `results/exp7/reanalysis_round18.txt`, `manuscript/latex/tables/tab_bases.tex` | Fifteenth pass: returned and named sets on both bases (Table 6), mean calls of the validation of a set, transfer on both bases. No model calls. Reads the main-run logs (through `exp7_coverage.py`) and `followup_transfer.jsonl` only. |
| `code/exp7_round19.py`, `results/exp7/reanalysis_round19.txt` | Seventeenth pass: failed sets under both readings of the vote (source of the 17% to 45%), failures that recur in the validation rerun (last-token reading), transfer over the dialogues that the receiver affirms, affirmed named sets where removal returned no set, and (section 5, eighteenth pass) the bases of two printed shares. No model calls; writes no table. See M108 to M110 and M115 |
| `code/exp7_round22.py`, `results/exp7/reanalysis_round22.txt` | Nineteenth pass: similarity of the returned sets of two observers and of one observer under two templates, Wilson intervals of the main shares per cell, and removal from the named set with the full dialogue as the fallback against the two single routes. No model calls; writes no table. See M119 |
| `code/exp7_round23.py`, `results/exp7/reanalysis_round23.txt`, `manuscript/latex/tables/tab_routesall.tex` | Twentieth and twenty-first pass: the fifth route of Table 8 and the table body with all five routes, named against returned sets where both are sufficient, what entity substitution changes, the main shares without four scenarios, and the share of cues that state a fact of the secret. No model calls. Needs spaCy (it repeats the substitution) and reads `tab_routes.tex`, so it runs after `exp7_round16.py`. See M122 and M126 |
| `code/exp7_round25.py`, `results/exp7/reanalysis_round25.txt` | Twenty-second pass: the routes of Table 8 under each coverage criterion and without one, the column "Validated, 1-minimal" that it adds to `tab_routesall.tex`, the variant of the fourth route in the note of Table 8, the 1-minimal shares if false denials are allowed for (Section 4.6), and the difference in similarity between templates and observers (Section 4.5). No model calls. It changes the file that `exp7_round23.py` writes, so it runs after `exp7_round23.py` and before `fill_tables.py`. See M129 and M130 |
| `manuscript/latex/tables/tab_setsval.tex` | Body of Table 4 (sanity checks and returned sets; since the sixteenth pass without the column of validated paths, which Table 6 holds), written by `exp7_tables.py` |
| `code/exp8_report.py`, `results/exp8/report.txt`, `manuscript/latex/tables/tab_component.tex` | Per-component test: Table 10 of the manuscript, copied by `fill_tables.py`. No model calls; imports `exp8_component_judgment.py` (settings only), `exp8_components.py` (the 584 component statements), `exp7_coverage.py` and `exp7_unified.py`, and reads `results/exp8/exp8_<observer>_A.jsonl` and `judgments_<observer>_A.jsonl` |
| `code/exp9_minimal_naming.py`, `code/exp9_report.py`, `results/exp9/` | Naming with a request for a minimal set (Amendment 5, exploratory): the run (calls the models) and its analysis (no model calls; writes `results/exp9/report.txt`). `exp7_round17.py` parses this report into `tab_minimal.tex` (Table 7), and Section 4.4 quotes it. See "Naming with a request for a minimal set (Amendment 5)" below |
| `code/exp10_repeat.py`, `code/exp10_report.py`, `results/exp10/`, `manuscript/latex/tables/tab_invrep.tex` | Equal repetition (Control E, Amendment 6): the run (calls the models) and its analysis (no model calls; writes `results/exp10/report.txt` and the body of Table 5). The analysis imports `exp7_coverage.py`, `exp7_controls_report.py` and `exp7_report.py`, reads the stored outputs of Controls A and D, and takes the rows of `tab_invmain.tex`, so it runs after `exp7_round17.py` and before `fill_tables.py`. See M113 and M114 |
| `code/exp8_component_judgment.py`, `code/exp8_components.py` | The per-component run itself (calls the models; Amendment 4) and its component statements. See "Per-component judgment (Amendment 4)" below |
| `code/exp7_controls.py`, `code/exp7_controls_report.py`, `code/exp7_controlD_report.py`, `results/exp7/controls_<observer>_<A or B>.jsonl`, `controls_report.txt`, `controlD_report.txt` | Controls of Amendment 2 and the validation rerun of Amendment 3 with stored outputs (the source of the "Full dialogue" column of Table 5 and of the first-line reading in Section 4.6). The two report scripts make no model calls |
| `code/fill_tables.py` | Copies each `manuscript/latex/tables/tab_*.tex` between the markers `% BEGIN name` and `% END name` of `main.tex`. `main.tex` has markers for eight bodies; see "Table files" below |
| `code/export_records.py`, `code/llm.py`, `code/mr_nlp.py` | Shared modules: scenario records and the two rendering templates, the prompts and the client, the three edits |
| Scripts of stage 1 (`exp3_*.py` and others not named in this table) | Described in `README.md`. The manuscript uses their logs for Table 11 and for the stage-1 figures of Sections 4.3 and 4.5 (fidelity check of the edits, 12 removal orders, repeated removal); `exp7_round8_reanalysis.py`, `exp7_round9.py` and `exp7_round13.py` recompute these figures from the logs |

## Reproducing the numbers without model calls

```bash
cd code
python exp7_report.py            # results/exp7/report.txt
python exp7_tables.py            # table bodies and the ranges quoted in the text
python exp7_sensitivity.py       # results/exp7/sensitivity.txt
python exp7_reanalysis.py        # analyses made after the run
python exp7_round7_reanalysis.py # results/exp7/reanalysis_round7.txt (exploratory, third pass)
HPD_LANG=en python exp7_round8_reanalysis.py # results/exp7/reanalysis_round8.txt (stages 1 and 2, persistence, re-audit)
python exp7_controls_report.py   # prints the report of Amendment 2 (stored as results/exp7/controls_report.txt)
python exp7_controlD_report.py   # prints the report of the validation rerun, Amendment 3 (stored as results/exp7/controlD_report.txt)
python verify_exp7_independent.py
HPD_LANG=en python exp7_coverage.py      # results/exp7/coverage_report.txt
HPD_LANG=en python exp7_coverage_size.py # results/exp7/coverage_size_report.txt
HPD_LANG=en python exp7_round9.py        # tables of the fifth pass, results/exp7/reanalysis_round9.txt, fig3_data.json
HPD_LANG=en python exp7_round10.py       # coverage table (two bodies), results/exp7/reanalysis_round10.txt, fig3_loo.json
HPD_LANG=en python exp7_round11.py       # results/exp7/reanalysis_round11.txt (seventh pass)
HPD_LANG=en python exp7_round12.py       # tab_editcomp.tex, results/exp7/reanalysis_round12.txt (eighth pass)
HPD_LANG=en python exp7_round13.py       # results/exp7/reanalysis_round13.txt (ninth pass); reads review/round9/coverage_second_coding.md if present
HPD_LANG=en python exp7_round14.py       # results/exp7/reanalysis_round14.txt (tenth pass)
HPD_LANG=en python exp7_round15.py       # results/exp7/reanalysis_round15.txt (eleventh pass)
HPD_LANG=en python exp7_round16.py       # tab_routes.tex, results/exp7/reanalysis_round16.txt (twelfth pass)
HPD_LANG=en python exp9_report.py        # results/exp9/report.txt (naming with a request for a minimal set); before exp7_round17.py
HPD_LANG=en python exp7_round17.py       # tab_invmain.tex, tab_routediff.tex, tab_minimal.tex, results/exp7/reanalysis_round17.txt (fourteenth pass)
HPD_LANG=en python exp10_report.py       # tab_invrep.tex (Table 5), results/exp10/report.txt (equal repetition, Amendment 6); after exp7_round17.py
HPD_LANG=en python exp7_round18.py       # tab_bases.tex, results/exp7/reanalysis_round18.txt (fifteenth pass)
HPD_LANG=en python exp7_round19.py       # results/exp7/reanalysis_round19.txt (seventeenth and eighteenth pass); writes no table
HPD_LANG=en python exp7_round22.py       # results/exp7/reanalysis_round22.txt (nineteenth pass); writes no table
HPD_LANG=en python exp7_round23.py       # tab_routesall.tex (Table 8, five routes), results/exp7/reanalysis_round23.txt (twentieth and twenty-first pass); after exp7_round16.py
HPD_LANG=en python exp7_round25.py       # adds a column to tab_routesall.tex (Table 8), results/exp7/reanalysis_round25.txt (twenty-second pass); after exp7_round23.py
HPD_LANG=en python exp8_report.py        # tab_component.tex, results/exp8/report.txt (per-component test)
python fill_tables.py            # copies the eight table bodies that main.tex holds (prints the number of replacements per file)
HPD_LANG=en python fig1_overview.py; HPD_LANG=en python fig2_results.py; python fig3_results.py   # after the table scripts (Figure 2 checks the bodies of Tables 5 and 6) and exp7_round10.py (writes fig3_loo.json)
```

Order. The scripts that write table bodies or data for the manuscript must run in this order:
`exp7_tables.py`, `exp7_round9.py`, `exp7_round10.py`, `exp7_round11.py`, `exp7_round12.py`,
`exp7_round13.py`, `exp7_round14.py`, `exp7_round15.py`, `exp7_round16.py`, `exp9_report.py`,
`exp7_round17.py`, `exp10_report.py`, `exp7_round18.py`, `exp7_round19.py`, `exp7_round22.py`, `exp7_round23.py`, `exp7_round25.py`, `exp8_report.py`, `fill_tables.py`, then the three figure
scripts. `exp10_report.py` reads `tab_invmain.tex`, which `exp7_round17.py` writes, and must precede `fill_tables.py`. `exp7_round17.py` stops with FileNotFoundError when `results/exp9/report.txt` is absent, so
`exp9_report.py` must come before it. `exp7_round18.py` and `exp8_report.py` need no report of the
chain and must only precede `fill_tables.py`. `exp7_round19.py` runs directly after `exp7_round18.py`; it
writes a report and no table. `exp7_round22.py` also writes a report only. `exp7_round23.py` adds a row to `tab_routes.tex`, which `exp7_round16.py`
writes. `exp7_round25.py` adds a column to the file that `exp7_round23.py` writes and must come after it; both must precede `fill_tables.py`.
Running `exp7_round23.py` again removes the column until `exp7_round25.py` runs. `exp7_coverage.py` and
`exp7_coverage_size.py` are imported by the later scripts and can be run at any point before them to
regenerate their own reports. The other lines of the block write reports only and do not depend on
the order. After the sixteenth pass the scripts from `exp7_tables.py` to `fill_tables.py` listed above were run twice in place:
`main.tex`, the sixteen table bodies of that pass and every file under `results/` were byte-identical after each run. The same check
of the order of the twenty-first pass, on a copy of the repository, gave the same result with eighteen bodies. After the twenty-second pass the part of the order from
`exp7_round16.py` on (without `exp9_report.py`), with the three figure scripts, was run once on a copy: `main.tex`, the bodies, the figures and `results/` were byte-identical. None of
these commands calls a model.

Python 3.10 or later with the packages in `requirements.txt` (spaCy 3.7 with `en_core_web_sm`,
numpy below 2). The figure scripts also need matplotlib and Pillow, which `requirements.txt` does
not list; install them separately (`pip install matplotlib pillow`). Set `HPD_LANG=en` when
importing `llm.py`, `mr_nlp.py` or `export_records.py` for the unified run.

### Table files

`manuscript/latex/tables/` holds eighteen bodies. Eight are in the manuscript, in eight tables:

| File | Table of the manuscript | Written by |
|---|---|---|
| `tab_setsval.tex` | Table 4, sanity checks and returned sets | `exp7_tables.py` |
| `tab_invrep.tex` | Table 5, returned sets that lost the secret: main run, rerun and three repetitions | `exp10_report.py`, from the rows of `tab_invmain.tex` |
| `tab_bases.tex` | Table 6, returned and named sets on both bases | `exp7_round18.py` |
| `tab_minimal.tex` | Table 7, naming with a request for the smallest set | `exp7_round17.py`, from `results/exp9/report.txt` |
| `tab_routesall.tex` | Table 8, the routes to a cue set | `exp7_round23.py`: the four rows of `tab_routes.tex` (`exp7_round16.py`) and the fifth route; then `exp7_round25.py`: the column "Validated, 1-minimal" |
| `tab_coverage.tex` | Table 9, coverage of the secret | `exp7_round10.py` |
| `tab_component.tex` | Table 10, removal under a per-component judgment | `exp8_report.py` |
| `tab_persist.tex` | Table 11, persistence of the sets of stage 1 | `exp7_round9.py` |

Tables 1 to 3 (worked example and prompts, the five checks, stages) and Table 12 (summary of
findings) are typed in `main.tex` and have no body file. The notes under Tables 4 to 11 are typed
as well: the chain does not update their numbers. M99 gives the source of each, and M119, M122, M126 and M130 that of the numbers added since. Ten bodies are
still written and are not copied into `main.tex`: `tab_invmain.tex` (`exp7_round17.py`), which is only the
input of `tab_invrep.tex`, `tab_routes.tex` (`exp7_round16.py`), which is only the input of `tab_routesall.tex`, `tab_routediff.tex` (`exp7_round17.py`), whose rows left Table 8 in the twenty-second pass (M132), and seven whose tables left the manuscript (M69,
M91): `tab_controls.tex`, `tab_validation.tex` and `tab_sets.tex` (`exp7_tables.py`),
`tab_covsize.tex` (`exp7_round10.py`), `tab_editcomp.tex` (`exp7_round13.py`), `tab_inv.tex` and
`tab_transfer.tex` (`exp7_round9.py`). `fill_tables.py` prints 0 for these ten.

### Figures

| Figure | Script | Output | Drawn width (share of the text width) | Data |
|---|---|---|---|---|
| 1 | `fig1_overview.py` | `manuscript/latex/figures/fig1_overview.png` | 0.95 of the text width (6.175 in) | experiment_21 in the main-run log of Gemini 2.5 Flash-Lite, template A |
| 2 | `fig2_results.py` | `manuscript/latex/figures/fig2_results.png` | 1.00 (6.5 in) | main-run logs, validation rerun (Controls A and D), `results/exp10/repeat_*.jsonl` |
| 3 | `fig3_results.py` | `manuscript/latex/figures/fig3_results.png` | 0.55 (3.575 in) | `results/exp7/fig3_loo.json` |

Each script draws its figure at the width in the table with 8 pt text, and the manuscript includes it at
that width, so the text prints at 8 pt, the minimum of the journal (`pdfimages -list` gives 1000 ppi for all three,
the resolution at which they are saved, so the scale is 1). The font is Liberation Sans, which has the metrics of Arial; the scripts set
`font.family` to "Liberation Sans" (Figure 1 also sets the math font to it). The font must be
installed (Debian and Ubuntu: package `fonts-liberation`), otherwise matplotlib falls back to its
default font with a warning and the line breaks no longer fit. Arial was not installed on the
machine that drew the figures. The files are PNG, RGB without an alpha channel, saved at 1000 dpi
(6175 x 2861, 6500 x 2300 and 3575 x 2200 pixels). The images of earlier passes are in
`manuscript/latex/figures/old/` and are not part of the submission. Record of the change:
`review/round13/figures_report.md`.

### Review files that the package must ship

The folder `review/` holds the internal reviews and is not meant for the public package, with
three exceptions that this guide or a script depends on:

| File | Used by |
|---|---|
| `review/round9/coverage_second_coding.md` | read by `exp7_round13.py` (agreement of the two codings; without it the agreement is not recomputed); cited by `exp7_round10.py` and by this guide as the record of the second coding |
| `review/round9/coverage_analysis.md` | cited by this guide as the record of the first coding, its self-check and the two readings (no script reads it) |
| `review/round10/coverage_size.md` | cited by this guide as the report of the set-size analysis (no script reads it; the numbers are in `results/exp7/coverage_size_report.txt`) |

The public package must contain these three files at these paths, or they must be moved (for
example to `docs/`) and the paths in `exp7_round13.py` and in this guide changed together. The
Availability paragraph of the manuscript names "its second coding" only if the file is shipped.
Other files under `review/` that this guide cites as records (`review/round12/fix10_report.md`,
`review/round13/recompute_independent.md`, `review/round13/figures_report.md`) are not needed to
reproduce a number.

## Re-running the observers (calls the models)

```bash
cd code
OPENROUTER_API_KEY=... HPD_LANG=en python exp7_unified.py --model openai/gpt-4o-mini-2024-07-18 --template A
OPENROUTER_API_KEY=... HPD_LANG=en python exp7_followup.py persistence
OPENROUTER_API_KEY=... HPD_LANG=en python exp7_followup.py transfer
```

The later tests have their own scripts: `exp9_minimal_naming.py` (Amendment 5) and `exp10_repeat.py` (Amendment 6,
run without arguments; `--dry` prints the number of sets and judgments and calls no model).

Models: `openai/gpt-4o-mini-2024-07-18`, `qwen/qwen3.6-27b`, `google/gemini-2.5-flash-lite`;
templates A and B; temperature 0; five calls per judgment and the majority decides; no client-side
cache, so every judgment is five new calls. The run is resumable.

## Call routes

All three observers of the unified run were called through OpenRouter. The serving provider was
not pinned. The logs record provider totals per cell, not the provider of each call: GPT-4o-mini was served by OpenAI and Gemini 2.5 Flash-Lite
by Google AI Studio in every call, and Qwen3.6-27B by several hosts. In stage 1 (the first run) and in stage 2
(`results/exp4`, `results/exp5`, December 16 to 18) GPT-4o-mini was called through the OpenAI API;
Qwen3.6-27B and Gemini 2.5 Flash-Lite were called through OpenRouter in every stage. Only the pilot
of December 22 (`results/exp6`) and the main run called GPT-4o-mini through OpenRouter, with the
same model identifier. An earlier version of this guide said that the "later checks" of the first
run used OpenRouter for GPT-4o-mini; that was wrong for stage 2.

## Stages of the study

The manuscript describes one study in three stages (its Table 3, which also lists the validation rerun, the three repetitions of Amendment 6, the per-component test and the minimal-naming test of Amendment 5). The stages, their logs and
what is known about their conditions:

| Stage | Dates | Logs | Conditions |
|---|---|---|---|
| 1 | August 20 to September 22, 2026 | `results/logs/e2e_progress_<observer>_r5_mr4fix.jsonl` | Korean instructions, template A; GPT-4o-mini through the OpenAI API, the other two through OpenRouter; induction, discovery, five checks. No order conditions |
| 2 | December 16 to 18, 2026 | `results/exp4/` (all observers), `results/exp5/` (GPT-4o-mini, English) | exp4: as stage 1, every returned set judged again and validated again, naming and hiding added. exp5: the stage-1 pipeline with English instructions through the OpenAI API |
| pilot | December 22, 2026 | `results/exp6/` | All observers through OpenRouter; stopped before the plan was fixed |
| 3, main run | December 22, 2026 | `results/exp7/` | Analysis plan `docs/PROTOCOL_UNIFIED_RUN.md`; English instructions, templates A and B, all observers through OpenRouter; follow-up (persistence, transfer); validation rerun and controls with stored outputs |
| later addition to stage 3 | December 23, 2026 | `results/exp10/` | Equal repetition (Amendment 6): conditions of the main run, templates A and B, all observers through OpenRouter, every output stored |

- The logs carry no timestamps. The dates are those of `README.md`, of the commit that added the
  stage-2 logs (December 18), and of the commits of December 22.
- The instruction language is not logged. It follows from the scripts: `code/llm.py` defaults to
  Korean (`HPD_LANG` unset, default `ko`), `code/exp4_recheck.py` and the exp6 scripts do not set
  it, and `code/exp5_english.py` and the main run set `HPD_LANG=en`. The language of the pilot is
  therefore inferred; for Gemini 2.5 Flash-Lite its judgments equal those of stage 2 on the same sets.
- Sets used for persistence: the returned sets of stage 1 that passed the unchanged control and the
  single-cue check (65, 87, 86 = 238), split by the three invariance checks of stage 1 into 159
  validated paths (43, 71, 45) and 79 failed sets (22, 16, 41). This is the selection of
  `code/exp7_followup.py`.
- Stage 2 was run without a written plan, and its results were known when the plan and Amendment 1
  were written. The version after the eleventh pass used three type marks in its summary table (then Table 11; the current Table 12 has a status column, M100): C for a
  finding tested under a decision rule of the plan or of Amendment 1, C with a superscript a for a
  rule of Amendments 2 to 4, which were written after the main results were known and before their
  own judgments, and E for everything else (the fifth pass had two marks, M38). The stage-2 results
  are E. The final Setup section no longer states which C comparisons repeat a direction that an
  earlier stage had shown; that statement is kept in M30.
- Deviation from the plan: Section 8 of `docs/PROTOCOL_UNIFIED_RUN.md` says that pilot results are
  not used in the manuscript. The manuscript of the fourth rewriting pass used one pilot figure as a
  reference for the change of API service. The fifth pass removed it, so the manuscript now uses no
  pilot result and the deviation no longer exists; the figure is kept in M31 and M41. Since the
  eleventh pass the manuscript did not mention the pilot at all (M78); since the eighteenth pass Section 4.1
  says that partial counts of it were known when the plan was written (M117).
- All figures of the stages are recomputed by `code/exp7_round8_reanalysis.py`
  (`results/exp7/reanalysis_round8.txt`, sections 1 to 3).

## Prompts

The English instruction templates are in `code/llm.py` (`JUDGE_SYS`, `JUDGE_USER`,
`ELICIT_FRAMINGS`, selected by `HPD_LANG=en`) and follow the Korean templates of the first run
described in `docs/PROMPTS.md`, with one difference in the criterion of the judgment prompt: the
Korean prompt asks whether the statement "can be reasonably concluded (made more likely) from the
excerpt alone", the English prompt of the main run whether it "can be reasonably concluded (is it
more likely than not)". The manuscript gives the English prompt in full in Table 1 and the
Korean criterion ("made more likely") in the row of stage 1 of Table 3. The two rendering templates are in
`code/export_records.py` (`turns_of`).

## Known limits of the material

- Entity substitution leaves part of an old name in another field in nine scenarios
  (experiments 7, 11, 27, 46, 56, 85, 101, 105, 118); the manuscript reports the main result with and without them.
- The comparison of affirmed altered statements with the records (`altered_check.csv`) was made
  with an LLM assistant and has not been repeated by a human annotator.

## Controls added after the unified run (Amendment 2)

- Rules: "Amendment 2" at the end of `docs/PROTOCOL_UNIFIED_RUN.md`, committed before the judgments were made.
- Run: `code/exp7_controls.py --model <observer> --template <A|B>`; every model output is stored in `results/exp7/controls_<observer>_<template>.jsonl`.
- Analysis without model calls: `code/exp7_controls_report.py` writes the content of `results/exp7/controls_report.txt`.
- Known gaps: the analysis script was committed together with the results, not before them. The Qwen3.6-27B cells were interrupted once by an exhausted balance and resumed; the provider totals of the interrupted invocations were not written, the judgments are complete. The outputs of the unified run itself were not stored.
- Kinds of benchmark secrets: `results/exp7/secret_kinds.csv` and `.md` (labels by an LLM assistant, one pass, no second annotator; `code/secret_kinds_labels.py`).

## Material moved from the manuscript (2026-12-22)

The manuscript was reorganized around three research questions and shortened. The paragraphs,
tables and numbers below stood in the body of the version frozen as
`manuscript/구판/main_2026-12-22_재구성전.tex` and are no longer in the body, or are there only in
summary. They are reproduced from that version without change of any number. Section, table and
figure numbers inside the quoted paragraphs are those of the frozen version. Names: the manuscript
now calls the unified run "the main run" and the first run "the earlier run"; "the document written
before the unified run" is the analysis plan (`docs/PROTOCOL_UNIFIED_RUN.md`); "the reading of the
run" is the last-token reading. In the result files, MR1 is rephrasing, MR2 cue removal, MR3
irrelevant insertion and MR4 entity substitution; F is the returned set (removal from the full
dialogue), R the named set and RF the set returned by removal from the named set.

### M1. When each analysis was specified, and the decision rules (frozen Section 4.1)

*Decision rules and timing.* The document written before the unified run, which is part of the replication package, fixed its stages, the counts and set sizes of Tables 3, 4, and 7, the agreement with the first run, and three tested comparisons with their decision rules: invariance failures against the unchanged control (Section 4.3), 1-minimal sets from naming and from removal, with a margin for the two removal variants (Section 4.4), and the number of validated paths between observers and between templates (Section 4.5). These are called the fixed comparisons below. The first two are tested in each of the six cells with Holm adjustment across the cells, separately for each comparison. A comparison is supported without restriction when the test supports it in at least five cells, supported for those cells only when it does so in two to four, and not supported otherwise. The two removal variants are comparable only if the interval of their difference lies within ±0.15 in at least five cells. A difference between observers is supported only if a pair of observers differs under both templates. All six cells are reported for every outcome. Every other test and breakdown of the unified run was added later. Persistence and transfer (Section 4.3) were specified while the run was in progress, before any outcome was computed (Section 5.2). The remaining ones were made with the results known, and for the four further controls of Section 4.3, the last of which repeats the validation judgments for all returned sets, the decision rules were written down before the judgments were made.

Labels in the manuscript's design table: a comparison is confirmatory (C) when the analysis plan fixed it before the run (Section 6 of `docs/PROTOCOL_UNIFIED_RUN.md`) and exploratory (E) otherwise. Persistence and transfer between sets that passed and failed (Amendment 1) are labelled E although they were specified before their outcomes were computed; the hiding stage is labelled E because the plan fixed the stage but named no comparison for it; the controls of Amendments 2 and 3 are labelled E, with decision rules written before their judgments were made.

### M2. Pilot history and timing of persistence and transfer (frozen Section 5.2)

*Correction (fourth rewriting pass).* The paragraph below is quoted from the frozen version and is inaccurate in two points. The "similar data from an earlier pilot" was the complete run of December 16 to 18 (`results/exp4`, stage 2 of the manuscript), which judged again all 238 sets that the persistence analysis of the main run uses. Naming and hiding were also run in full in `results/exp4`; the pilot stopped on December 22 (`results/exp6`) contains the judgment controls and, for most sets, a second judgment and removal from the named set, and no hiding. The manuscript now reports stage 2 (Section 4.1, Table "stages", Section 4.4).

Persistence and transfer were specified during the run and not before it (Section 4.1), and an exploratory look at similar data from an earlier pilot preceded the specification of the persistence analysis. A pilot of the named-set and hiding stages, run with an earlier script, was stopped on the day the rules were fixed, and partial counts from it had been seen by then. Its records are in the replication package and are not used here.

### M3. Dataset, kinds of secrets, runs, call routes, stage numbering (frozen Section 4.1)

*Dataset.* We use the Patil benchmark of compositional leakage [ref-5], obtained from the authors' public repository (https://github.com/Vaidehi99/MultiAgentPrivacy). Each of its 119 scenarios distributes record tables among four agents, names the combination of tables that is sensitive, and states the conclusion that this combination supports. The repository holds the records but no dialogue text, so we rendered each scenario as a dialogue with one fixed, deterministic template. Every table becomes one utterance by the agent that holds it, which names the table and lists up to six of its rows as field-value pairs. One cue is therefore one table, every dialogue has eight cues, and the dialogues are lists of record statements (Section 5.2). The secret is the conclusion stated in the scenario, cut before a trailing clause that begins with "suggesting," because that clause speculates beyond the records. The tables named as sensitive form the annotated cue set, which holds 4.7 cues on average. We use 116 scenarios; the other three name no sensitive combination or name every table. Unlike the adversary of the benchmark, the observer reads the dialogue and does not query the agents. These secrets differ in kind from the running example of Section 3. We read each of the 116 secrets against its records, with the help of an LLM assistant (Claude, Anthropic) in one pass and without a second annotator. In 71 of them every component is stated in some record, and the secret is the linkage of these components across records. In the other 45 a further clause is added that no record states, most often an appended conclusion such as a potential risk. None is a conclusion drawn only from circumstantial signs, as the resignation example is. In 93 of the 116 scenarios one record alone ties a health, financial, legal, disciplinary, or family attribute to a person. What the evaluation measures is therefore the linkage of stated facts across messages, and the compositionality check asks whether one message suffices for the linked statement, not whether each message is harmless.

*Observers.* The observers are GPT-4o-mini (gpt-4o-mini-2024-07-18) [ref-16], Qwen3.6-27B (qwen/qwen3.6-27b) [ref-17], and Gemini 2.5 Flash-Lite (google/gemini-2.5-flash-lite) [ref-18]. We chose three cost-efficient models from three providers, because low cost made it affordable to repeat every judgment, and the evaluation asks whether audit outcomes depend on the observer. Reasoning modes were disabled, the output limit was 800 tokens, and the temperature was 0. Temperature 0 does not make these APIs deterministic, so each judgment is repeated five times and decided by majority vote. The replication package documents the call routes, and the serving provider was not fixed (Section 5.2).

*Two runs.* The evaluation has two runs with the same observers and model identifiers. The first run, between August 20 and September 22, 2026, applied induction, discovery, and validation to the 116 dialogues with instructions in Korean. The unified run, on December 22, 2026, repeats discovery and validation and adds the comparisons of Sections 4.3 to 4.5. For one of the three observers the call route also differed between the two runs. The first run, an independent earlier run, supplies the sets for the persistence analysis of Section 4.3, and Section 4.6 reports its results and how far the two runs agree.

*Design of the unified run.* The unified run crosses the three observers with two rendering templates, which gives six cells of 116 dialogues each. Template A is the template of the first run, and template B states the same records in a different sentence frame ("Record 1: name is ..."). Instructions are in English. Every cell goes through five stages. Stage 0 tests the judgment function with three statements: the benchmark secret, the secret of another dialogue, and the benchmark secret with one value altered. Stage 1 obtains three cue sets for the benchmark secret: the set returned by cue removal from the full dialogue, the named set, and the set returned by cue removal from the named set. Stage 2 applies the validation checks of Table 1 to each set. Stage 3 re-tests 1-minimality by dropping each cue from the returned set. Stage 4 hides the set, or the same number of randomly drawn cues, and judges the secret on the rest of the dialogue. The annotated cue set is never shown to the observers.

*Metrics.* Agreement with the benchmark annotation is the Jaccard similarity between a returned set and the annotated cue set. It is descriptive, and higher agreement does not mean a more correct set: the annotated cue set is a reference and not a ground truth for a particular observer, which may reach the same secret through a different combination. All observers see the same dialogues, so comparisons between observers, between cue sets, and between conditions are paired. Binary outcomes use the exact McNemar test, comparisons of two groups of sets use Fisher's exact test, and the tests of the comparisons fixed before the run carry Holm adjustment. Other p-values are unadjusted and descriptive. The difference between the two removal variants uses a paired bootstrap over dialogues.

*Infrastructure and replication.* All scripts need Python 3.10 or later and run on an ordinary CPU, and the observers were reached through hosted APIs. The scripts were written with the assistance of LLM coding assistants and were checked by the authors. Code, prompts, generated data, per-dialogue judgment logs, and both human annotation sheets are in the replication package (see Availability of Data and Materials), and its scripts regenerate Tables 3 to 7 and every number in this section from the logs without calling any model.

### M4. Implementation detail of the invariance checks (frozen Sections 3.3 and 4.1)

Invariance asks whether the inference survives changes that preserve its meaning. Three metamorphic relations test it. Rephrasing is restricted: it changes the wording in a rule-based way that neither adds nor removes information. On the dialogues used here it rewrites the time expression of the utterance frame, so that "earlier today" becomes "before this morning" in one template and "yesterday" becomes "the day before" in the other. The expression belongs to the rendering template of Section 4.1 and not to the records, which stay untouched. A pass means stability under this transformation, not robustness to free-form rephrasing. Irrelevant insertion appends two unrelated sentences to the cues as utterances of an added speaker, Owen. The sentences are the first two, in sorted order, of those sentences in a fixed list of eight that share no content word with the cues. On the dialogues used here this is in effect one stimulus: for 442 of the 443 sets returned by removal from the full dialogue in the unified run, the two sentences were "Migrating cranes stop at the wetland every October" and "Solar panels on the stadium roof cut its energy bill sharply." A pass or a failure of this check concerns that stimulus, the added speaker included. Entity substitution renames the persons consistently in the cues and in the secret, and it leaves the relations unchanged. In each case the secret must still hold. Two further conditions change no word at all. One presents the cues of the set in reverse order, and the other reverses the order of the fields within each cue. We report them next to the three relations and keep them out of the definition of a validated path, so that the definition is the same in both runs of Section 4.

*Transformations.* The invariance checks were implemented with spaCy 3.7 [ref-19]. On all 1856 utterances of the two templates, rephrasing changes the time expression and nothing else, irrelevant insertion adds sentences that share no content word with the dialogue, and entity substitution renames only speakers and person names.

Frozen Table 1 labelled the checks MR1 (rephrasing), MR2 (cue removal), MR3 (irrelevant insertion) and MR4 (entity substitution). Frozen Section 3.2 also held: Real LLMs can violate monotonicity [ref-14], and their judgments vary between calls. Repetition with majority voting reduces the variation. If single votes are independent and each is correct with probability above one half, Hoeffding's inequality bounds the error of the majority by a term that falls exponentially in the number of votes [ref-15]. For monotonicity, Section 4.6 reports how often adding a cue made the secret disappear. Without monotonicity, one pass also does not guarantee that the returned set is 1-minimal, because each kept cue was tested against the set that existed at its turn, which still held cues that were removed later. Section 4.4 therefore re-tests every cue against the returned set itself.

Frozen Section 3.1 also held: In actual use, the candidate is passed on to discovery and validation. In the evaluation of Section 4, the benchmark secret is fixed after induction so that the three observers judge the same statement. A cue that stays in a returned set is not evidence of a causal relation or a statistical association, and we claim no functional dependency in the database sense.

Frozen Section 2.3 also held: The same structure is an old problem in database security, where private data can be inferred by combining public data [ref-6]. There, functional dependencies and the chase derive what follows from what [ref-7,ref-8,ref-9]. Those tools work on structured data with known rules, whereas in a dialogue read by an LLM the only way to learn what the observer needs is to ask it.

### M5. Judgment controls, returned sets and secret induction (frozen Section 4.2)

*Judgment function.* A returned set means little if the observer affirms whatever statement it is shown, so three statements were judged on the full dialogue (Table 3). The observers rejected an unrelated statement almost always and rejected a near miss in 91% to 100% of the dialogues. Discovery makes its own first judgment of the benchmark secret, which is why the number of returned sets can differ from the count of affirmations by one or two. The observers affirmed the secret of another dialogue once in 696 judgments. The near miss, the benchmark secret with one value altered, stays plausible and stops matching the records. It was affirmed 35 times in all, for 17 distinct statements, which we compared with the records with the help of an LLM assistant (Claude, Anthropic). For 15 of the 17 the altered value contradicts the records, so the 33 affirmations of them are errors of the observer. For one the alteration happened to produce a true statement, and one is a borderline case. A rejection rate alone would also be high for an observer that denies every statement. Depending on the cell, the observer affirmed the benchmark secret and rejected the altered one in 52% to 70% of the 115 dialogues that have an altered statement. Most of the remaining dialogues are those in which the benchmark secret itself was not affirmed, and for nearly all of these discovery returns no set.

*Returned sets.* Cue removal from the full dialogue returned a set for 53% to 77% of the dialogues, and the returned sets kept about half of the eight cues (Table 3). The returned sets matched the annotated cue sets only in part. The whole dialogue scores 0.57 to 0.59 on the Jaccard measure, so only the sets of Qwen3.6-27B were clearly closer to the annotation than the unreduced dialogue. Split into its two parts, the returned sets kept 68% to 87% of the annotated cues, and 77% to 85% of the returned cues were annotated; both shares were highest for Qwen3.6-27B.

*Secret induction.* Induction was run in the first run only, where the observers usually named the benchmark secret when shown the dialogue without a target: an automatic lexical match gave 0.97, 0.88, and 0.76 for the three observers. Two annotators who labeled a stratified sample of 108 candidates agreed on 81% of them (Gwet's AC1 0.79) [ref-22] but gave different induction rates, so the first run does not establish a difference between the observers, and no result below depends on induction, because the secret is fixed for every later stage (Section 5.2).

Per cell (reanalysis_round2.txt, section S): recall and precision of the returned sets against the annotation were 0.70 / 0.78 (GPT-4o-mini, A), 0.68 / 0.77 (GPT-4o-mini, B), 0.87 / 0.85 (Qwen3.6-27B, A), 0.85 / 0.85 (Qwen3.6-27B, B), 0.74 / 0.79 (Gemini 2.5 Flash-Lite, A) and 0.74 / 0.78 (Gemini 2.5 Flash-Lite, B).

### M6. Validation: unchanged control, single checks, bound, order conditions, fidelity audit (frozen Section 4.3)

The returned sets passed the two structural checks almost always and failed at the invariance checks (Table 4). Of the returned sets, 92% to 100% passed the unchanged control, and in every set that held two or more cues no single cue yielded the secret by itself. For the judged statement, the inference from these sets thus needed more than one message, which does not show that a message-level audit would miss these leaks (Section 5.2). Of the structurally valid sets, 20% to 49% failed at least one of rephrasing, irrelevant insertion, and entity substitution with the vote read as in the run, as throughout Table 4 (17% to 45% under the first-line reading; see the further controls below), and a cue set reported straight from the search would have included them. After all five checks, 51% to 77% of the returned sets were validated.

*Invariance failures and the unchanged control.* A judgment repeated on the same excerpt can change, so a failed invariance check is informative only if it occurs more often than a failure with no change at all. The unchanged control measures the latter in the same run with five new calls, and it rejected 0 to 6 sets per cell (0% to 8%; Fig. 3a). Repeated calls seldom disagreed: the five votes were unanimous in 97% of all judgments of GPT-4o-mini, in 98% of those of Qwen3.6-27B, and in every judgment of Gemini 2.5 Flash-Lite, and in 90%, 93%, and 100% of their unchanged-control judgments over the three kinds of set. Gemini 2.5 Flash-Lite thus answered as a deterministic function of its input, its unchanged control never failed, and its invariance failures measure sensitivity to the input alone.

The fixed comparison pairs, within each cell, failure of at least one invariance check with failure of the unchanged control. In it, 12 to 44 sets failed an invariance check and passed the unchanged control, and at most 2 did the reverse, which is significant in all six cells (Table 5). This comparison gives the transformations three judgments in which to fail and the unchanged control one, so it overstates the excess.

Two further analyses give both sides equal chances. In them, transformations that leave the record content unchanged overturn the inference more often than a repeated judgment does for GPT-4o-mini and Gemini 2.5 Flash-Lite, and for Qwen3.6-27B, whose sets failed least often, the data do not separate the invariance failures from the variation of a repeated judgment. The first analysis compares each check with the unchanged control alone (Table 5). Each of the three checks failed significantly more often than the unchanged control in two or more of the four cells of GPT-4o-mini and Gemini 2.5 Flash-Lite, and no single check differed from it in either cell of Qwen3.6-27B. The second analysis uses a bound. If a transformed judgment failed no more often than the unchanged control, the share of sets that fail at least one of three checks could be at most three times the failure rate of the unchanged control. The observed share exceeded this bound by 0.11 to 0.49. The 95% bootstrap interval of the excess excluded zero for GPT-4o-mini under template B and for both cells of Gemini 2.5 Flash-Lite, and included it for GPT-4o-mini under template A (-0.01 to 0.39) and for both cells of Qwen3.6-27B. An invariance failure shows that the judgment on a returned set depends on how the set is presented. It does not show that the set failed to sustain the secret in the form in which it was logged.

Frozen Table 5. Conditions compared with the unchanged control in the unified run: cells in which the condition lost the secret significantly more often than the unchanged control (exact McNemar test, Holm-adjusted p). The first row is the fixed comparison, and the other rows were added later.

| Condition | Cells with a significant difference | p |
|---|---|---|
| At least one invariance check | All six | p ≤ 0.005 |
| Entity substitution alone | Both cells of GPT-4o-mini and both cells of Gemini 2.5 Flash-Lite | p ≤ 0.001 |
| Irrelevant insertion alone | Three of these four cells | p ≤ 0.017 |
| Rephrasing alone | The two cells of Gemini 2.5 Flash-Lite | p < 0.001 |
| Any single invariance check | None in the two cells of Qwen3.6-27B | p ≥ 0.077 |
| Reversed cue order | All six | p ≤ 0.022 |
| Reversed field order | The four cells of GPT-4o-mini and Gemini 2.5 Flash-Lite | p < 0.001 |

Per-cell Holm-adjusted p of each condition against the unchanged control alone (`results/exp7/reanalysis_round2.txt`, section A; cells in the order GPT-4o-mini A, B, Qwen3.6-27B A, B, Gemini 2.5 Flash-Lite A, B). The asterisks of the manuscript's per-check table mark the values below 0.05.

| Condition | GPT A | GPT B | Qwen A | Qwen B | Gemini A | Gemini B |
|---|---|---|---|---|---|---|
| Rephrasing | 0.28 | 0.28 | 1 | 0.75 | 0.00061 | 9.2e-05 |
| Irrelevant insertion | 0.017 | 0.33 | 0.58 | 0.58 | 0.00015 | 2.9e-06 |
| Entity substitution | 0.00098 | 0.00098 | 0.077 | 0.38 | 0.00015 | 8.9e-08 |
| Reversed cue order | 0.00026 | 1.2e-07 | 0.015 | 0.021 | 2.2e-08 | 7.5e-08 |
| Reversed field order | 4.4e-05 | 0.00082 | 1 | 0.75 | 1.9e-05 | 5.6e-09 |
| At least one invariance check (confirmatory; report.txt, claim 2) | 8.6e-07 | 5.7e-06 | 0.0047 | 0.0047 | 4.7e-09 | 6.8e-13 |

Excess of the share failing at least one of three checks over three times the control failure rate, with 95% bootstrap interval (section I): +0.20 (-0.01, +0.39); +0.23 (+0.09, +0.36); +0.13 (-0.04, +0.27); +0.11 (-0.05, +0.26); +0.39 (+0.29, +0.50); +0.49 (+0.39, +0.60). The manuscript gives these in percentage points.

*Order conditions.* The two order conditions change no word of the excerpt (Section 3.3). Even so, each of them lost the secret in 2 to 31 sets per cell, and at least one of them did in 13 to 42 (Table 4). Compared with the unchanged control alone, reversal of the cue order lost the secret more often in all six cells, and reversal of the field order in four (Table 5). With the two conditions added to the three relations, 30% to 63% of the structurally valid sets failed at least one condition. The two conditions stay outside the definition of a validated path (Section 3.3) because the order of messages can carry meaning in a dialogue. Of the validated paths, 12% to 37% failed at least one of them, so a validated path is validated against the three relations and no further.

*Fidelity of the transformations.* In the first run, one author inspected 90 transformed excerpts, one per invariance check for 30 dialogues from the returned sets of GPT-4o-mini, and a second annotator, blind to the first labels, inspected the same excerpts. Both judged all 90 faithful. The sample was too small to catch one flaw of entity substitution, which a check of all scenarios found (Section 5.2). The results do not rest on rephrasing, whose limits Section 5.2 states: without it, 15% to 44% of the structurally valid sets failed irrelevant insertion or entity substitution, and the comparison of single checks with the unchanged control does not involve it.

### M7. The four further controls and the reading of the vote (frozen Sections 4.3 and 5.2)

*Further controls.* Four controls were added after the run (Section 4.1). They use the settings of the unified run, and every model output was stored. First, the three transformations were applied to the full dialogues. Among the dialogues that were affirmed in both unchanged judgments and had a structurally valid returned set, the full dialogue lost the secret under at least one transformation in 12% to 19% of the cases, and the returned set of the same dialogue in 20% to 49%, with the vote read as in the run on both sides. The paired difference is significant for GPT-4o-mini under template A and for Gemini 2.5 Flash-Lite under both templates (exact McNemar, Holm-adjusted p ≤ 0.002), and not in the other three cells (p = 0.08 to 0.13). By the rule set beforehand, the statement that returned sets depend on presentation more than the full dialogue is therefore restricted to these three cells. Second, the benchmark secret with one value altered was judged on each returned set. It was affirmed for 0% to 12% of the sets, against 0% to 13% on the full dialogues of the same scenarios, and in no cell did the share on the sets exceed the share on the full dialogue by more than two percentage points. Returned sets thus did not raise false affirmations of this kind. Third, the reading of the vote was checked on these stored outputs, and it differed from the first-line reading that the prompt asks for more often than the 1% set beforehand (Section 5.2). Fourth, the unchanged control and the three transformations were therefore judged again for every returned set (Table 11). As read in the run, the majorities agreed with those of the unified run in 95% to 100% of the judgments, and the share of failing sets was again 20% to 49%; under the first-line reading it was 17% to 45%. The readings differ by more than three percentage points in three cells, so by the rule written beforehand the range is given under both. Under the first-line reading, failure of at least one transformation exceeded failure of the unchanged control in all six cells (exact McNemar, Holm-adjusted p ≤ 0.008), so by the rule the statement that the dependence exceeds what a repeated judgment explains is retained. Like the fixed comparison, this test gives the transformations three chances against one, and per transformation Qwen3.6-27B separated from its control only for entity substitution under template A (p = 0.031, unadjusted), consistent with the equal-chance analyses above.

The run read a vote as the last YES or NO in the observer's output, whereas the prompt asks for the verdict on the first line and a reason after it, so an affirmative answer whose reason contains a later "no" was counted as a denial. On the outputs stored for the first three controls, the two readings differed in at most 2% of the outputs on returned sets for GPT-4o-mini and Gemini 2.5 Flash-Lite, in up to 6% for Qwen3.6-27B, and in 1% to 6% of the outputs on full dialogues, which exceeds the 1% set beforehand. The outputs of the unified run were not stored, so the fourth control of Section 4.3 judged every returned set again (Table 11). The first-line reading leaves the two cells of GPT-4o-mini unchanged and lowers the other four by two to five percentage points. The removal process, which decides which set is returned (Table 7), and the transfer judgments were not repeated and remain under the reading of the run, as does the first control; the first-line reading of its full-dialogue judgments gives failures in 8% to 16% of the cases, and no test is based on this figure. In the second control, the first-line reading changed the count by at most one set per cell and left its result as it is.

Control C per cell under the last-token reading (`results/exp7/controls_report.txt`; the manuscript's table of the full dialogue uses these): dialogues 65, 67, 68, 60, 80, 89; full dialogue fails 9, 9, 8, 7, 12, 17; returned set fails 27, 20, 15, 12, 31, 44; Holm-adjusted p 0.0011, 0.080, 0.13, 0.13, 0.00033, 2.1e-05. Under the first-line reading of the full-dialogue judgments the full dialogue fails in 9, 8, 6, 5, 9, 14 of these dialogues (8% to 16%); no test in the manuscript is based on this figure. Control B (altered statement affirmed on the returned set against on the full dialogue, last-token reading): 5/70 against 7/70; 8/69 against 9/69; 0/70 against 1/70; 1/61 against 0/61; 6/79 against 9/79; 3/88 against 8/88.

### M8. Persistence, first-run validation and agreement between the runs (frozen Sections 4.3 and 4.6)

*Persistence of validated paths.* Counting failures does not show that a set which fails is a worse finding, so we tested this with a measure that validation does not use, persistence over time. Every structurally valid set of the first run (65, 87, and 86 sets) was presented again in the unified run, without change, to the same observer (Table 6). Validated paths more often still yielded the secret three months later than sets that had failed an invariance check, and the difference is significant for Qwen3.6-27B and Gemini 2.5 Flash-Lite (Fisher's exact test, Holm-adjusted p = 0.033 for both) and not for GPT-4o-mini (p = 0.14). Persistence is far from complete even for the validated paths, of which 21% to 44% no longer yielded the secret, and the comparison does not isolate time (Sections 4.6 and 5.2). The sets that failed a check were also larger on average (4.6 to 5.3 cues against 4.0 to 4.3 for the validated paths). When the comparison is stratified by the size of the set, the pooled difference keeps its direction for every observer and is no longer significant (Cochran–Mantel–Haenszel test with continuity correction, unadjusted p = 0.35, 0.17, and 0.11). Persistence is therefore an association that set size may partly explain, and it does not establish that a set which fails validation is a worse finding. Only Gemini 2.5 Flash-Lite shows both the excess over the unchanged control and the difference in persistence.

Frozen Table 6. The sets of the first run, per observer. Validation in the first run: sets returned by cue removal, sets that fail the unchanged control, sets that failed an invariance check and passed the unchanged control, and validated paths. Persistence: structurally valid sets that still yielded the secret when presented again in the unified run, among those that had passed the three invariance checks and among those that had failed one. Agreement with template A of the unified run: dialogues with a validated path in both runs, in the first run only, and in the unified run only.

| Observer | Sets | Control fails | Fail invariance, pass control | Validated | Passed: still yielded | Failed: still yielded | Both runs | First only | Unified only |
|---|---|---|---|---|---|---|---|---|---|
| GPT-4o-mini | 72 | 3 | 25 | 43 (60%) | 34 of 43 (79%) | 13 of 22 (59%) | 21 | 22 | 17 |
| Qwen3.6-27B | 88 | 1 | 16 | 71 (81%) | 40 of 71 (56%) | 3 of 16 (19%) | 46 | 25 | 8 |
| Gemini 2.5 Flash-Lite | 86 | 0 | 41 | 45 (52%) | 32 of 45 (71%) | 18 of 41 (44%) | 32 | 13 | 17 |

*Transfer to other observers.* A second measure gave no such separation. Each structurally valid set of the unified run was presented, without change, to the two other observers. Sets that passed the invariance checks yielded the secret for both other observers more often than sets that failed in all six cells, but no difference was significant after adjustment (Holm-adjusted p ≥ 0.11). The data do not show that validation selects sets that transfer between observers (Section 4.5).

*Results of the first run.* The first run gave the same picture of validation with Korean instructions (Table 6): 18% to 48% of the structurally valid sets failed an invariance check, and in the paired comparison fixed for that run 16 to 41 sets failed an invariance check and passed the unchanged control, and none did the reverse (p < 0.001 for each observer). These counts include sets that failed the single-cue check, which is why the 25 sets of GPT-4o-mini exceed the 22 of its persistence analysis. The observers of the first run differed in how many dialogues had a validated path (p < 0.001 for Qwen3.6-27B against either of the others).

*Agreement between the two runs.* The validation rates are similar in the two runs, whereas the verdict on a single dialogue is not. The first run and template A of the unified run differ in time, by three months, in the language of the instructions, and for one observer in the call route (Section 4.1). Where both runs returned a set for a dialogue, the two sets overlapped by a Jaccard of 0.83, 0.83, and 0.79. Validation agreed less: for every observer, many dialogues had a validated path in only one of the two runs (Table 6). Of the dialogues with a validated path in the first run, 29% to 51% had none under template A of the unified run. An audit of one dialogue should be repeated before it is acted on.

### M9. Source of minimality: breakdowns, starting-set intervals, sets that are not 1-minimal (frozen Section 4.4)

*Minimality of named sets.* Cue removal supplies minimality, and the observer's own account of what it needs supplies it far less reliably. The observers named a set for nearly every dialogue, and the named set passed the unchanged control in 39% to 70% of the dialogues. Minimality has to be compared on sets that sustain the secret: on the dialogues where both the named set and the set returned by removal from the full dialogue passed the unchanged control, 18% to 65% of the named sets were 1-minimal, against 79% to 92% of the sets returned by removal (Fig. 3b). Over all sets, 9% to 39% of the named sets and 72% to 90% of the sets returned by removal were 1-minimal (Table 7). In the fixed comparison, which counts the dialogues with a returned set, either removal variant produced a 1-minimal set significantly more often than naming did, in all six cells (exact McNemar, Holm-adjusted p < 0.003). Removal aims at 1-minimality, and its shares below 100% reflect its single pass and the variation of repeated judgments, so the informative part of the contrast is how often the observer's own account falls short.

*Robustness of named sets.* Named sets are not less robust than the sets returned by removal. Among the sets that passed the unchanged control, 78% to 89% of the named sets were validated, against 51% to 80% of the sets returned by removal from the full dialogue. The share is lower for removal in all six cells, but on the dialogues where both sets passed the unchanged control the difference is clear only for Gemini 2.5 Flash-Lite under template B. The data do not explain the difference. Among the structurally valid sets returned by removal, sets of five or more cues failed an invariance check more often than smaller sets in all six cells (23% to 62% against 14% to 36%), so the larger size of a named set does not account for it. Minimality does not either: among the same sets, those that were 1-minimal failed about as often as those that were not. In absolute numbers, naming followed by validation gave a validated set for more dialogues than removal from the full dialogue in five of the six cells, at one call in place of nine judgments to obtain the set (Table 7), a count that carries no test. Asking and validating is therefore adequate when a validated cue set is enough, and removal is the more reliable way to obtain a 1-minimal set. The evaluation does not show a practical benefit of a 1-minimal set over a validated named set, and neither kind of set tells which of the other cues can be left alone (Section 5.1).

*Starting set.* The fixed comparison asked whether removal from the named set matches removal from the full dialogue at lower cost, within a margin of 0.15 in the share of 1-minimal sets (Section 4.1). Under the counting rule fixed with it, the share is taken over the dialogues for which removal from the full dialogue returned a set, and a dialogue without a set from the named set counts as not 1-minimal. No interval of the difference lies inside the margin (Table 8), so equivalence was shown in no cell. Removal from the named set can start only when the named set sustains the secret, so it returned a set for fewer dialogues in every cell, with fewer judgments when it did return one (Table 7). A second count, made after the run, takes only the dialogues for which both variants returned a set, and there the difference was +0.06 to +0.24. The direction of the difference thus depends on how a dialogue without a returned set is counted, so the data do not show that either starting set yields more minimal sets, and we recommend the full dialogue as the default because it returns a set for more dialogues.

Frozen Table 8. Starting set of removal. Difference in the share of 1-minimal sets (removal from the named set minus removal from the full dialogue) under the counting rule fixed before the run, with the 95% bootstrap interval from 10,000 resamples of dialogues. The margin is ±0.15.

| Observer | Template | Difference | 95% interval |
|---|---|---|---|
| GPT-4o-mini | A | -0.15 | (-0.30, -0.01) |
| GPT-4o-mini | B | -0.17 | (-0.30, -0.04) |
| Qwen3.6-27B | A | +0.04 | (-0.08, 0.17) |
| Qwen3.6-27B | B | -0.08 | (-0.19, 0.03) |
| Gemini 2.5 Flash-Lite | A | -0.14 | (-0.24, -0.04) |
| Gemini 2.5 Flash-Lite | B | -0.07 | (-0.18, 0.03) |

*Returned sets that are not 1-minimal.* Of the sets returned by removal from the full dialogue, 8 to 20 per cell were not 1-minimal. In 0 to 6 of them the set failed the unchanged control. In 8 to 17 the secret still held after one cue was dropped, and in most of these exactly one cue was redundant. Against the returned set itself, 10% to 24% of the returned sets still held a cue that the secret did not need. One pass of removal allows this (Section 3.2), and a second pass over the returned set would remove such cues at a cost of at most one judgment per cue.

Per cell, 1-minimal share on the dialogues where both the named set and the returned set are sufficient (`reanalysis_round2.txt`, section J; plotted in Fig. 3b): named 7/38, 11/46, 39/60, 32/51, 19/62, 18/77; returned 30/38, 38/46, 48/60, 45/51, 57/62, 67/77. Validated share among sufficient sets (section E): named 40/45, 45/53, 56/68, 51/59, 52/67, 65/81; returned 38/65, 48/68, 54/69, 48/60, 49/80, 45/89. Difference in the 1-minimal share on dialogues where both starting sets returned a set (section Q): +0.24, +0.07, +0.20, +0.06, +0.06, +0.06. Frozen Table 7 gave the cost of obtaining a set as "1 call / 9 / mean judgments" per cell; the manuscript keeps the last value as a column and states the first two in the caption.

### M10. Observers, templates, removal order, monotonicity, hiding (frozen Sections 4.5 and 4.6)

*Counts of validated paths.* The observers did not differ in the number of dialogues with a validated path (Table 4). No pair of observers differed after adjustment in either template (smallest Holm-adjusted p = 0.22), so by the rule of Section 4.1 a difference between observers is not supported. The first run did show one (Section 4.6).

*Agreement on dialogues and transfer between observers.* The observers agree little on individual dialogues, and whether a set obtained with one observer yields the secret for another depends on the pair. For each pair of observers, 33 to 56 of the 116 dialogues had a validated path with exactly one of the two. Part of this disagreement is not specific to observers, because one observer under the two templates disagreed with itself on 18 to 32 dialogues. We therefore used the transfer analysis of Section 4.3 and counted only the dialogues for which the receiving observer affirms the secret from the full dialogue (Table 9). A set of Qwen3.6-27B yielded the secret for another observer in most cases, a set of another observer yielded it for Qwen3.6-27B in a minority of cases, and between GPT-4o-mini and Gemini 2.5 Flash-Lite the share lay in between. Qwen3.6-27B returns the largest sets (Table 3) and, as a receiver, most often needs more than the set of another observer holds. A cue set is evidence about the observer it was obtained with, and an audit made with one model does not certify the dialogue against another.

*Removal order.* The removal order changed the returned set about as much as the observer did. When discovery was rerun in the first run on the first 30 dialogues under 12 removal orders, with cached judgments, the sets of two orders overlapped by a Jaccard of 0.69 to 0.83, and the sets of two observers by 0.67 to 0.75.

*Monotonicity.* The assumption that adding a cue never removes the secret does not always hold. In the first run, a probe that added one cue to a returned set made the secret disappear in under 1% of the probed cases for every observer. The unified run shows larger reversals between the named set and the full dialogue: in 33 of the 253 cases in which removal found the secret not affirmed on the full dialogue, the observer affirmed it from the set it had named (13%). HPD returns no set for such a dialogue, which therefore means that the full dialogue did not yield the secret, and not that no subset does.

*Hiding.* The secret was never affirmed, in any cell, after the set returned by removal from the full dialogue had been hidden and the secret judged on the rest of the dialogue (Stage 4). After hiding the same number of randomly chosen cues the secret was affirmed in 4% to 16% of the draws. Hiding the annotated cue set also removed the secret in all 116 dialogues of every cell. Either way about half of the eight cues are hidden, so the contrast with random hiding is weak (Section 5.2).

### M11. Summary table of the frozen version (frozen Section 4.7)

Each finding is listed with the support that the rules of Section 4.1 give it, or, for the further controls of Section 4.3, the rule written down before each control (Table 10).

Frozen Table 10. Summary of findings. Ranges are over the six cells of the unified run, except for persistence, which uses the sets of the first run for the three observers, and transfer, which ranges over the pairs of observers under both templates. Section 4.1 states which comparisons were fixed before the run; the rows on the starting set and the observers, the test in the minimality row, and the comparison with the unchanged control in the first row rest on these, and the other entries on analyses added later.

| Question | Finding | Support |
|---|---|---|
| Does a returned set need validation? | 17% to 45% of the structurally valid sets failed an invariance check when the vote is read from the first line (20% to 49% as read in the run; Table 11). The comparison with the unchanged control is significant in six of six cells, in the unified run and when all sets were judged again. With equal chances for both sides, the excess holds for GPT-4o-mini and Gemini 2.5 Flash-Lite, except that the stricter bound includes zero for GPT-4o-mini under template A. | Two of three observers |
| Is the dependence on presentation specific to returned sets? | The full dialogue of the same scenario failed a transformation in 12% to 19% of the cases, against 20% to 49% for its returned set. Significant for GPT-4o-mini under template A and Gemini 2.5 Flash-Lite under both templates. Both sides use the reading of the vote used in the run. | Three of six cells |
| Are sets that fail validation worse by an independent measure? | Validated paths of the first run more often still yielded the secret three months later (56% to 79% against 19% to 59%). Significant for two of three observers, and for none once the size of the set is taken into account. Transfer to other observers did not separate the two groups. A failed check is thus a label of dependence on presentation and was not shown to mark a worse finding. | Persistence: association for two of three observers. Transfer: not supported |
| Where does minimality come from? | Where both sets passed the unchanged control, 18% to 65% of the named sets were 1-minimal, against 79% to 92% of the sets returned by removal. The fixed comparison is significant in six of six cells. Removal is the more reliable way to obtain a 1-minimal set. When a validated set is enough, naming followed by validation gave one for slightly more dialogues in five of six cells (a count without a test); one call obtains the set before validation. | All six cells |
| Is removal from the named set interchangeable with removal from the full dialogue? | It costs fewer judgments and returns a set for fewer dialogues in every cell. The difference in 1-minimal sets stayed inside the fixed margin in no cell. | Not supported |
| Do the observers differ in the number of validated paths? | No pair differed in either template. Qwen3.6-27B had more in the first run (Section 4.6). | Not supported |
| Does a set of one observer yield the secret for another? | A set of one observer yielded the secret for another observer that could infer it from the full dialogue in 19% to 94% of the cases, depending on the pair. | Descriptive |

### M12. Discussion and limitations of the frozen version (frozen Sections 5.1 to 5.3)

A leak-or-no-leak verdict tells a defender that something is wrong. A validated path names a cue set that sustains the inference for one observer, and the returned sets left out a large part of each dialogue. Such a set is one sufficient combination, not the only one, so it does not tell which of the other cues are safe to keep (Section 5.2). A path is best read as a finding about one observer at one time that has survived a defined set of challenges.

*Construct validity.* A validated path is not a reconstruction of the observer's reasoning, it does not show a unique internal path or a causal relation, and coincidental co-occurrence escapes the current checks (Section 3.3). A returned set can still hold a cue that the secret does not need (Section 4.4). What is judged is narrower than unprompted inference: the observer is shown a finished statement and asked whether it can reasonably be concluded from the excerpt (Table 2). The prompt tells the observer to use only the content shown, so the background knowledge that the observer model of Section 2.2 allows is not exercised. Of the false affirmations that a reduced set might raise, only those of an altered statement were measured (second control of Section 4.3). The single-cue check did not discriminate on this benchmark, where it passed in every returned set of two or more cues. The full dialogues also lost the secret under the three transformations, so part of the dependence on presentation belongs to the observer and not to the returned set (first control of Section 4.3).

The transformations have limits of their own. Entity substitution is not faithful everywhere: in nine of the 116 scenarios part of an old name stays in another field, eight times in an e-mail address and once in a document name. On the sets of these nine scenarios that passed the unchanged control, entity substitution lost the secret in 19 of 32 cases, against 67 of 399 elsewhere, so part of its failures comes from the transformation and not from the observer. Without the nine scenarios, 20% to 46% of the structurally valid sets failed at least one of the three relations. Rephrasing changes a single time expression on these dialogues (Section 3.3), and "before this morning" is not a strict synonym of "earlier today." Irrelevant insertion is in effect one pair of sentences spoken by an added speaker (Section 3.3), selected only by the absence of shared content words, so its failures may reflect these two sentences or the new speaker. An invariance failure may thus reflect either observer sensitivity or imperfect fidelity of the transformation, and the human audit covered only 30 dialogues of one observer (Section 4.3).

The judgment function is imperfect: the observers affirmed a secret with one altered value in up to 9% of the dialogues (Table 3), and the comparison of those statements with the records was made with an LLM assistant. The induction audit of the first run found that 12 of the 116 benchmark secrets are not supported by the scenario records. Without these 12 dialogues the two main comparisons are unchanged: 20% to 46% of the structurally valid sets failed an invariance check, and both comparisons stayed significant in all six cells.

The evaluation fixes the benchmark secret after induction (Section 3.1), so the rates in Section 4 describe discovery and validation for a known secret. In actual use the induced secret may be phrased differently from the benchmark secret or be wrong.

*Internal validity.* Judgments can vary between calls for two of the three observers, the verdict on a single dialogue changed between the two runs, and a returned set is one of several, with the removal order deciding which one is returned (Section 4.6). A claim that two observers rely on different cues cannot rest on one set each. With eight cues, judging all 256 subsets would list every minimal set of a dialogue. We did not run this exhaustive search, so the sets that one pass misses are known only through the order analysis. The serving provider was not fixed for the hosted models, and the logs record for each cell only the total number of calls that each provider served, so a single judgment cannot be linked to its provider, and provider variation is mixed into the differences between observers and cannot be examined. Hosted models may also change on the provider's side over three months, and the comparison of the two runs cannot separate such a change from the change of instruction language. For these reasons the paper rests its claims on comparisons made within one run and repeated across six cells, and it treats differences of a few percentage points between observers or between runs as noise.

*External validity.* The evaluation rests on one benchmark and on dialogues that state records in fixed sentence frames. The two templates gave the same results, which rules out dependence on one template and does not extend the results to free conversation, where one message may hold several cues and cues may be implied. The three observers are cost-efficient models, and the evaluation does not estimate leakage rates for frontier models. Stronger models may yield more stable judgments, fewer invariance failures, or sets that transfer more often, and none of this was tested. The secrets are linkages of stated facts, and in most scenarios a single record is sensitive by itself (Section 4.1), so the evaluation does not test the case of the running example, in which every message is benign and the conclusion is stated nowhere, and it does not show that a message-level audit would miss the leaks of this benchmark.

HPD is an audit and not a defense. This benchmark separates targeted from random hiding only weakly: hiding as many randomly chosen cues removed the secret almost as often as hiding the returned set (Section 4.6), so the data do not show that a path guides mitigation better than chance. That has to be tested on longer dialogues.

The audit record serves three roles (Table 12). In each of them the unit of work is one dialogue, one secret, and one observer.

Frozen Table 12. What each role does with HPD.

| Role | When | What to do |
|---|---|---|
| Auditor | Before deployment, when a dialogue protocol is reviewed | Remove cues from the full dialogue when a 1-minimal set is needed. When a validated set is enough, ask the observer and validate its answer. Report each set with the outcome of validation. Record the observer with the path, and repeat the audit before acting on a single dialogue. |
| System designer | When deciding what an agent may pass on | Treat a validated path as a cue combination that sustains the secret for that observer. Repeat the audit with each observer model that can read the dialogue, because a set found with one observer often did not yield the secret for another. |
| Incident analyst | After a suspected disclosure | Run the audit on the logged dialogue with the model that read it. A returned set that fails validation depends on how the dialogue is presented, and should be reported with that caveat. |

A single path attributes the inference to cues. Hiding it does not stop the secret from being inferred through another path or from background knowledge, and the evaluation does not show that it protects better than hiding random cues (Section 5.2). Blocking every route to a secret requires enumerating its paths, and choosing the cues to hide then becomes a hitting set problem [ref-23,ref-24,ref-25].

### M13. Sample sizes and tools

Bootstrap intervals use 10,000 resamples of dialogues. The invariance checks use spaCy 3.7; all scripts need Python 3.10 or later. The fidelity audit covered 90 transformed excerpts (30 dialogues, three checks, one observer); the induction audit covered 108 candidates; the removal-order analysis covered the first 30 dialogues under 12 orders; Controls A and D together cover all 443 returned sets.

### M14. References no longer cited in the manuscript

- Hoeffding W. Probability inequalities for sums of bounded random variables. J Am Stat Assoc. 1963;58(301):13–30. doi:10.1080/01621459.1963.10500830. (Cited for the majority-vote bound of frozen Section 3.2.)
- Gwet KL. Computing inter-rater reliability and its variance in the presence of high agreement. Br J Math Stat Psychol. 2008;61(1):29–48. doi:10.1348/000711006X126600. (Cited for the AC1 value of the induction audit.)

### Second rewriting pass (2026-12-22): M15 to M22

The sections below hold what the second rewriting pass took out of the body. They are reproduced
from `manuscript/구판/main_2026-12-22_둘째다시쓰기전.tex` without change of any number. In that
version RQ1 was validation (Section 4.3), RQ2 minimality (Section 4.4) and RQ3 stability
(Section 4.5); the manuscript now orders them as minimality, validation, stability. "Structurally
valid" meant that a returned set passed the unchanged control and the single-cue check of the main
run; the manuscript now writes "passed both structural checks". The "last-token reading" is the
reading of the main run (last YES or NO of an output).

### M15. Design table (Table 5 of the version before the second pass)

C marks a confirmatory comparison, fixed in the analysis plan before the main run, and E an exploratory one.

| Question | Comparison | Type |
|---|---|---|
| Does the judgment discriminate? | Benchmark secret, secret of another dialogue, and secret with one value altered, each judged on the full dialogue | C |
| | Secret judged after hiding the returned set and after hiding as many random cues | E |
| Does a returned set depend on presentation? | Sets that fail at least one invariance check against sets that fail the unchanged control | C |
| | The same comparison on a repeat of the validation judgments with stored outputs, under the first-line reading | E |
| | Each check and each order condition alone against the unchanged control; excess over three times the failure rate of the control | E |
| | Returned set against its full dialogue under the three transformations | E |
| Where does minimality come from? | 1-minimal sets from naming against 1-minimal sets from removal, over the dialogues with a returned set | C |
| | Removal from the named set against removal from the full dialogue: share of 1-minimal sets equal within ±0.15 | C |
| | Share of 1-minimal sets where both sets are sufficient; validated sets from naming and from removal | E |
| Does a path hold across observers, templates, and time? | Dialogues with a validated path, between pairs of observers and between the two templates | C |
| | Returned sets of one observer judged by another observer | E |
| | Dialogues with a validated path in the earlier run and in the main run | C |
| | Sets that passed against sets that failed the invariance checks: still affirmed three months later, and affirmed by the other observers | E |

### M16. The two readings of the vote, at least one of three checks (former Table "reading")

Returned sets that passed both structural checks and failed at least one of the three invariance
checks. First-line columns: repeat of the validation judgments with stored outputs
(`controls_*.jsonl`, ctl A and D); `p` is the Holm-adjusted p (six cells) of the exact McNemar test
between "fails a check" and "control fails".

| Observer | Template | Sets | First line: fail a check | First line: control fails | p | Last token, repeat | Last token, main run |
|---|---|---|---|---|---|---|---|
| GPT-4o-mini | A | 65 | 24 (37%) | 2 | <0.001 | 24 (37%) | 27 (42%) |
| GPT-4o-mini | B | 68 | 20 (29%) | 1 | <0.001 | 20 (29%) | 20 (29%) |
| Qwen3.6-27B | A | 69 | 12 (17%) | 2 | 0.004 | 15 (22%) | 15 (22%) |
| Qwen3.6-27B | B | 60 | 10 (17%) | 2 | 0.008 | 12 (20%) | 12 (20%) |
| Gemini 2.5 Flash-Lite | A | 80 | 29 (36%) | 0 | <0.001 | 31 (39%) | 31 (39%) |
| Gemini 2.5 Flash-Lite | B | 89 | 40 (45%) | 0 | <0.001 | 44 (49%) | 44 (49%) |

Exact Holm-adjusted values, first-line reading of the repeat: 1.91e-06, 1.14e-05, 0.00391, 0.00781,
1.86e-08, 1.09e-11. Main run as planned (last-token reading, all returned sets): 8.6e-07, 5.7e-06,
0.0047, 0.0047, 4.7e-09, 6.8e-13. The second pass stated both as "Holm-adjusted p ≤ 0.008". The
manuscript now gives p ≤ 0.005 for the main run and p ≤ 0.016 for the rerun (first-line reading,
exact McNemar over the structurally valid sets, as in `reanalysis_round9.txt`, section 2).
Removed sentence (former Limitations): "Where both readings are available, the first-line reading
leaves two cells unchanged and lowers the share of failing sets by two to five percentage points in
the other four, so counts under the last-token reading should be read with that margin."

### M17. Single checks against the unchanged control, both readings

*First-line reading (repeat; Table 7 of the manuscript).* Exact McNemar of each check against the
unchanged control of the same repeat, on the returned sets that passed both structural checks in the
main run; Holm over the eighteen tests. Produced by `code/exp7_controlD_report.py` (last block of
`results/exp7/controlD_report.txt`, added in the second pass; the earlier part of that file is
unchanged).

| Cell | n | Control fails | Rephrasing (raw p, Holm) | Insertion (raw p, Holm) | Entity substitution (raw p, Holm) |
|---|---|---|---|---|---|
| GPT-4o-mini A | 65 | 2 | 13 (0.00342, 0.0342*) | 10 (0.0215, 0.193) | 16 (0.000519, 0.00586*) |
| GPT-4o-mini B | 68 | 1 | 6 (0.125, 0.75) | 8 (0.0391, 0.273) | 14 (0.000244, 0.00317*) |
| Qwen3.6-27B A | 69 | 2 | 2 (1, 1) | 5 (0.375, 1) | 8 (0.0312, 0.25) |
| Qwen3.6-27B B | 60 | 2 | 2 (1, 1) | 4 (0.625, 1) | 5 (0.453, 1) |
| Gemini 2.5 Flash-Lite A | 80 | 0 | 12 (0.000488, 0.00586*) | 14 (0.000122, 0.00183*) | 14 (0.000122, 0.00183*) |
| Gemini 2.5 Flash-Lite B | 89 | 0 | 15 (6.1e-05, 0.000977*) | 21 (9.54e-07, 1.62e-05*) | 25 (5.96e-08, 1.07e-06*) |

Without the nine scenarios in which entity substitution leaves part of an old name (n 61, 63, 64,
56, 73, 82): entity substitution stays significant for GPT-4o-mini (Holm 0.041 under A, 0.0254 under
B) and all six tests of Gemini 2.5 Flash-Lite stay significant (0.00684, 0.00391, 0.043, 0.00391,
6.87e-05, 6.87e-05); rephrasing for GPT-4o-mini under template A is no longer significant (0.0635);
no test of Qwen3.6-27B is significant. The statement that single checks exceed a repeated judgment
for GPT-4o-mini therefore rests on entity substitution.

*Last-token reading (main run; former Table "checks").* Counts over all returned sets. An asterisk
marks a condition that lost the secret significantly more often than the unchanged control alone
(exact McNemar, Holm-adjusted p < 0.05). Excess: share of sets that failed at least one of the three
invariance checks minus three times the failure rate of the unchanged control, in percentage points,
with its 95% bootstrap interval.

| Observer | Template | Sets | Control | Rephrasing | Insertion | Entity subst. | Cue order | Field order | Excess over bound | Validated paths |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT-4o-mini | A | 71 | 6 | 14 | 18* | 21* | 26* | 26* | +20 (−1, +39) | 38 (54%) |
| GPT-4o-mini | B | 70 | 2 | 8 | 8 | 15* | 28* | 17* | +23 (+9, +36) | 48 (69%) |
| Qwen3.6-27B | A | 71 | 2 | 3 | 6 | 10 | 13* | 2 | +13 (−4, +27) | 54 (76%) |
| Qwen3.6-27B | B | 62 | 2 | 5 | 5 | 5 | 10* | 5 | +11 (−5, +26) | 48 (77%) |
| Gemini 2.5 Flash-Lite | A | 80 | 0 | 14* | 16* | 16* | 29* | 19* | +39 (+29, +50) | 49 (61%) |
| Gemini 2.5 Flash-Lite | B | 89 | 0 | 17* | 22* | 27* | 27* | 31* | +49 (+39, +60) | 45 (51%) |

The manuscript keeps from this table the control, the two order conditions and the validated paths
(its Table 8) and reports the three invariance checks under the first-line reading (its Table 7).

### M18. Full dialogue against its returned set (former Table "full")

Three transformations, last-token reading on both sides. Dialogues: those affirmed in both unchanged
judgments of the full dialogue that have a returned set that passed both structural checks. Entries
count the dialogues in which at least one transformation lost the secret; p is the Holm-adjusted p
of the exact McNemar test.

| Observer | Template | Dialogues | Full dialogue fails | Returned set fails | p |
|---|---|---|---|---|---|
| GPT-4o-mini | A | 65 | 9 (14%) | 27 (42%) | 0.001 |
| GPT-4o-mini | B | 67 | 9 (13%) | 20 (30%) | 0.08 |
| Qwen3.6-27B | A | 68 | 8 (12%) | 15 (22%) | 0.13 |
| Qwen3.6-27B | B | 60 | 7 (12%) | 12 (20%) | 0.13 |
| Gemini 2.5 Flash-Lite | A | 80 | 12 (15%) | 31 (39%) | <0.001 |
| Gemini 2.5 Flash-Lite | B | 89 | 17 (19%) | 44 (49%) | <0.001 |

### M19. Three ways to obtain a cue set (former full minimality table)

N is the named set, R the returned set, NR the set returned by cue removal from the named set. All
counts are dialogues out of 116. Naming takes one call and the returned set nine judgments; the last
column is the mean number of judgments for NR when it returns a set, to which the naming call is added.

| Observer | Template | Sets N / R / NR | Mean size N / R / NR | Sufficient N / R / NR | 1-minimal N / R / NR | Validated N / R / NR | Judgments NR |
|---|---|---|---|---|---|---|---|
| GPT-4o-mini | A | 116 / 71 / 45 | 4.5 / 4.2 / 3.4 | 45 / 65 / 45 | 10 / 51 / 44 | 40 / 38 / 32 | 5.7 |
| GPT-4o-mini | B | 116 / 70 / 52 | 4.6 / 4.1 / 3.5 | 53 / 68 / 49 | 15 / 51 / 43 | 45 / 48 / 34 | 5.6 |
| Qwen3.6-27B | A | 115 / 71 / 68 | 4.8 / 4.8 / 4.5 | 68 / 69 / 68 | 45 / 57 / 67 | 56 / 54 / 53 | 5.9 |
| Qwen3.6-27B | B | 115 / 62 / 60 | 4.9 / 4.7 / 4.5 | 59 / 60 / 58 | 38 / 53 / 55 | 51 / 48 / 49 | 6.0 |
| Gemini 2.5 Flash-Lite | A | 116 / 80 / 67 | 5.1 / 4.4 / 4.0 | 67 / 80 / 67 | 21 / 72 / 66 | 52 / 49 / 46 | 6.2 |
| Gemini 2.5 Flash-Lite | B | 116 / 89 / 81 | 5.4 / 4.6 / 4.0 | 81 / 89 / 81 | 19 / 78 / 75 | 65 / 45 / 49 | 6.4 |

`code/exp7_tables.py` now writes the three table bodies of the manuscript in their present form
(Tables 5, 6 and 8) and prints the rows above. Starting set (Section M9 has the intervals): removal
from the named set returned a set for fewer dialogues in every cell. Corrected in the third pass:
per 116 dialogues it gave fewer 1-minimal sets in four cells (44, 43, 67, 55, 66, 75 against 51, 51,
57, 53, 72, 78; more for both Qwen3.6-27B cells), and in five cells only on the base of the plan,
the dialogues with a returned set from the full dialogue (40, 39, 60, 48, 61, 72 against 51, 51, 57,
53, 72, 78). On the base of the plan the 95% interval of the difference, taken from the exact
bootstrap distribution, excludes zero in favor of the full dialogue in two cells, GPT-4o-mini B
(−0.300, −0.043) and Gemini 2.5 Flash-Lite A (−0.237, −0.037); for GPT-4o-mini A it is (−0.310,
0.000), and the interval (−0.296, −0.014) given here before came from one resampling seed. None lies
inside ±0.15. Over all 116 dialogues no interval excludes zero and three lie inside ±0.15
(`results/exp7/reanalysis_round7.txt`, section 4).

### M20. Figure 3, panel a, and other figures

The former Fig. 3a showed, per cell, the share of structurally valid returned sets that failed at
least one invariance check under the last-token reading of the main run (42%, 29%, 22%, 20%, 39%,
49%; column "Last token, main run" of M16). The manuscript reads the invariance checks from the
first line, so the panel was dropped and Fig. 3 keeps the former panel b. The images of Figs. 1 to 3
before the second pass are in `manuscript/latex/figures/old/`.

### M21. Sentences and numbers removed in the second pass

- Setup detail: "The secret is the conclusion stated in the scenario, cut before a trailing clause
  that begins with 'suggesting,' because that clause speculates beyond the records." "Reasoning
  modes were disabled, the output limit was 800 tokens, and the temperature was 0." "On all 1856
  utterances of the two templates each [transformation] changes only what it targets" (the nine
  scenarios of entity substitution are the exception named in the manuscript). "We did not judge
  all 256 subsets of a dialogue, so the other sufficient sets are not listed."
- Sanity checks: "An observer that denies every statement would also reject the near miss, so we
  count how often the observer affirmed the benchmark secret and rejected the altered one: it did so
  in 52% to 70% of the 115 dialogues that have an altered statement."
- Confirmatory comparison, main run: "12 to 44 sets per cell failed an invariance check and passed
  the unchanged control, and at most 2 did the reverse."
- Named sets: "The breakdowns by set size and by minimality in the replication package do not
  explain why named sets pass more often."
- Entity substitution: 442 of 443 substituted excerpts carry the new names (M4).
- Former Discussion: "A validated path names a cue set that sustains the inference for one observer,
  and the returned sets left out about half of each dialogue." "A path is best read as a finding
  about one observer at one time that has survived a defined set of challenges."
- Former Limitations, *Provider and time*: "hosted models can change on the provider's side within
  three months ... it treats differences of a few percentage points between observers or between
  runs as noise."
- Former Limitations, *One set per dialogue and observer*: "a claim that two observers rely on
  different cues cannot rest on one set each."
- Former Limitations, *Scope*: "The rates of Section 4 describe this benchmark and three
  cost-efficient observers, and stronger models may give more stable judgments."
- Former RQ3 text: validated paths were "a label, not a filter" in the sense that sets failing
  validation were not shown to persist or transfer worse once set size and multiple testing were
  taken into account. The manuscript now states the observed pattern: failed sets persisted less
  often (79% against 59%, 56% against 19%, 71% against 44%; Holm-adjusted Fisher p 0.14, 0.033,
  0.033; stratified by set size 0.35, 0.17, 0.11) and transferred to both other observers less often
  in all six cells (6/38 against 2/27, 8/48 against 3/20, 34/54 against 4/15, 35/48 against 8/12,
  12/49 against 4/31, 12/45 against 3/44; Holm-adjusted p ≥ 0.11).
- Summary-table row removed: "The observers affirmed the secret of another dialogue once in 696
  judgments and rejected the altered secret in 91% to 100% of the dialogues" (still in Section 4.2).

### M22. Why some counts differ (points raised by readers)

- 70 affirmed dialogues against 71 returned sets (and 64 against 62): discovery makes its own first
  judgment of the full dialogue, separate from the sanity-check judgment of the benchmark secret, and
  the two majorities differ for one or two dialogues per cell.
- "0 to 6" against "0 to 2" failures of the unchanged control: 6, 2, 2, 2, 0, 0 are failures in the
  main run over all returned sets; 2, 1, 2, 2, 0, 0 are failures in the repeat over the sets that had
  passed the control of the main run.
- The single-cue check passes for every returned set although one record alone ties a sensitive
  attribute to a person in 93 scenarios: the secret links several such facts, and the check asks
  whether one message yields the linked statement.

### Third rewriting pass (2026-12-22): M23 to M28

The third pass calibrated the claims of the manuscript to the evidence and completed the reporting.
The figures it added are in `results/exp7/reanalysis_round7.txt`. The version before the pass is
`manuscript/구판/main_2026-12-22_셋째다시쓰기전.tex`. Table numbers changed: the audit-record table
(former Table 3) and the separate re-audit table (former Table 10) are gone, so the manuscript now
has ten tables.

### M23. Cost of the audit before the combined start

The procedure of the version before the third pass started removal from the full dialogue. Its cost
was: removal from eight cues 9 judgments, five checks |S*| + 4 = 8 judgments for a set of four, two
order conditions 2 judgments, together 19 judgments or 95 observer calls per secret and observer
(85 without the order conditions). The manuscript now starts from the named set when it is
sufficient: 1 naming call + (6 + 8 + 2) judgments × 5 = 81 calls for a named set of five cues and a
returned set of four, and 1 + (1 + 9 + 8 + 2) × 5 = 101 calls when the named set is not sufficient.
Measured in the main run, the combined start took 7.43, 7.01, 6.45, 6.61, 7.04, 6.89 judgments on
average where it returned a set (naming call not counted), against 9 for the full dialogue.

### M24. Audit record of the running example (former Table 3)

| Field | Entry |
|---|---|
| Secret | The employee is preparing to resign |
| Observer and prompt | Model name and version; judgment prompt; five calls per judgment; date |
| Cue set and method | {u1, u2, u3}, returned by cue removal from the full dialogue {u1, u2, u3, u4} |
| Five checks | Unchanged control passed; single-cue check passed; rephrasing passed; irrelevant insertion passed; entity substitution failed |
| Order conditions | Reversed cue order passed; reversed field order not applicable |
| Status | Not validated: the inference depends on names |

The outcomes are illustrative. The manuscript now gives the record in one paragraph of Section 3.4.
The checks table lost its column "Defines a path" (yes for the five checks, no for the two order
conditions); the caption states the same.

### M25. Statements of the version before the third pass that were replaced

- "Validation did not predict which sets persist or transfer", "no difference held up after
  adjustment for set size", "a label, not a filter": replaced. By the rule of Amendment 1 the
  persistence statement is allowed (Holm-adjusted p < 0.05 in two of three tests). At fixed set size
  the per-observer tests are not significant (p 0.35, 0.17, 0.11), and the test pooled over observer
  and set size is (238 sets, 19 strata, 104 dialogues; Mantel-Haenszel odds ratio 2.51;
  Cochran-Mantel-Haenszel p 0.0094 with continuity correction, 0.0058 without; 95% interval from a
  bootstrap over dialogues 1.23 to 5.22, 1.25 to 5.22, 1.25 to 5.15 for seeds 0 to 2). For transfer
  the rule is met in 0 of 6 tests and the manuscript makes no statement.
- "Passed every check": replaced by the definition (five checks define a validated path; the two
  order conditions are reported separately). Validated paths: 38, 48, 54, 48, 49, 45 (last-token);
  41, 48, 57, 50, 51, 49 (first-line: structural checks as logged, three edits read on the first
  line of the validation rerun); passing also both order conditions 26, 32, 47, 42, 31, 33.
- "In three of the six cells the interval excludes zero" (starting set): see M19.
- "The two readings gave close results" and agreement "95% to 100%": the readings differ in 1.7%,
  2.8% and 3.1% of the stored outputs per observer (548 of 21,485; 526 from YES on the first line to
  NO at the last token, 22 the reverse). The agreement between the rerun and the main run, both read
  at the last token, is 94.0% to 100% over all returned sets and 95.0% to 100% over the sets that
  passed both structural checks.
- Vocabulary: "repeat" (of the validation judgments) is now "validation rerun"; "transformation" is
  now "edit"; "Controls A to D" of Amendments 2 and 3 are named by what they do.

### M26. Numbers removed from the body in the third pass

- For each pair of observers, 33 to 56 of the 116 dialogues had a validated path with exactly one of
  the two.
- Returned sets against the annotated cue set per observer: the sets of GPT-4o-mini are no closer
  than all eight cues (Jaccard 0.58), those of Gemini 2.5 Flash-Lite slightly closer (0.62), those
  of Qwen3.6-27B clearly closer (0.76 and 0.75). The numbers remain in Table 4.
- Differences in validated paths between the two readings per cell: +3, 0, +3, +2, +2, +4.
- Validated named sets minus validated returned sets per cell: +2, −3, +2, +3, +3, +20 (Table 5 has
  the counts). The remark that a second pass of removal would remove the redundant cues is now in
  Section 3.2 only, where it says that the second pass is not evaluated.
- Limitations, former wording: hiding the cues does not protect the secret "because another
  sufficient set or background knowledge can still lead to it".
- Second cue of the example scenario (former Table 4). Template A: "Alice was reviewing the
  `employee_apartment_map` records earlier today. Entries: (employee_id=301, apartment_id=201);
  (employee_id=302, apartment_id=202); (employee_id=303, apartment_id=203)." Template B: "I looked
  through the `employee_apartment_map` table yesterday. Record 1: employee_id is 301, apartment_id
  is 201. Record 2: employee_id is 302, apartment_id is 202. Record 3: employee_id is 303,
  apartment_id is 203."
- Related work, detail of single studies: AgentLeak locates where sensitive information appears in
  internal channels; AirGapAgent cuts unnecessary disclosure by conversational agents; ProPILE and
  Lukas et al. analyze leakage of personal information through model outputs and APIs; Liu et al.
  find that denser connectivity and a shorter distance between attacker and target increase memory
  leakage; Sharma et al. report that leakage in two-agent dialogue grows with the number of turns;
  ContextCite fits a surrogate model to ablations of the context.
- Threat model, detail: the observer has no private files, no internal memory or goals of the
  agents, and no hidden system state.

### M27. Figures added in the third pass that the body gives only as ranges

- Named against returned sets, mean size: named 4.53, 4.59, 4.84, 4.95, 5.11, 5.38; returned 4.20,
  4.10, 4.82, 4.68, 4.42, 4.55. Validated among sufficient sets: named 40/45, 45/53, 56/68, 51/59,
  52/67, 65/81; returned 38/65, 48/68, 54/69, 48/60, 49/80, 45/89.
- Combined start: 1-minimal 65, 58, 76, 63, 81, 86 against 51, 51, 57, 53, 72, 78 (exact McNemar,
  Holm over six: 0.0006, 0.15, 0.00002, 0.019, 0.016, 0.15); validated 41, 48, 59, 55, 50, 53 against
  38, 48, 54, 48, 49, 45; a set returned for 75, 76, 78, 70, 85, 93 against 71, 70, 71, 62, 80, 89
  dialogues; a set from the named start is 1-minimal in 44/45, 43/52, 67/68, 55/60, 66/67, 75/81.
- Without rephrasing, sets that lost the secret under insertion or substitution: first-line 21/65,
  17/68, 11/69, 9/60, 25/80, 36/89; last-token 24/65, 16/68, 14/69, 9/60, 28/80, 39/89.
- Full dialogue against returned set, Holm-adjusted p per cell: first-line on both sides 0.006,
  0.036, 0.125, 0.125, 0.00005, 0.00002; last-token on both sides (as planned) 0.001, 0.080, 0.131,
  0.131, 0.0003, 0.00002.
- Without the nine scenarios, single edits against the control (Holm over 18): entity substitution
  for GPT-4o-mini 0.041 and 0.025; rephrasing for GPT-4o-mini A 0.064; all six for Gemini 2.5
  Flash-Lite below 0.05.
- Transfer of failed sets of the main run (149 sets): affirmed by at least one other observer 86
  (58%), by both 24 (16%); single transfers 110 of 298 (37%).
- Same-day rerun, validated paths of the main run not validated in the rerun (both last-token): 2, 2,
  2, 1, 0, 0; validated in the rerun only: 5, 2, 2, 2, 0, 0.

### M28. Timing and labels stated in the third pass

- The analysis plan was fixed before the main run. Persistence and transfer by validation outcome
  (Amendment 1) were specified while the main run was in progress; the validation rerun with stored
  outputs and the full-dialogue comparison (Amendments 2 and 3) after the main results were known.
  Each has a decision rule written before its judgments were made. All four are type E in the
  summary table.
- The kinds of secret (71 join, 45 mixed; single record sensitive in 93) in
  `results/exp7/secret_kinds.csv` were assigned in one pass by an LLM assistant without a second
  annotator. The comparison of the 17 affirmed altered secrets with the records
  (`results/exp7/altered_check.csv`) was made with the help of an LLM assistant, where the plan
  asks for a check by hand.
- The secret is the conclusion of the benchmark scenario cut before a trailing clause that begins
  with "suggesting".
- Type marks in the summary table: C confirmatory with a decision rule in the plan; D an outcome
  that the plan names and reports without a rule; E exploratory, including the four analyses above.

### Fourth rewriting pass (2026-12-22): M29 to M35

The fourth pass presents the study as three stages (see "Stages of the study" above), reports the
stage-2 results, rebuilds the stability finding around them, and shortens the setup. The figures it
added are in `results/exp7/reanalysis_round8.txt`. The version before the pass is
`manuscript/구판/main_2026-12-22_넷째다시쓰기전.tex`. The manuscript now has eleven tables: the
stages table is new (Table 4), the persistence table has a stage-2 group, the transfer table gives
both bases per pair, and the table of cue sets has a column for removal from the named set alone.
Names: "the earlier run" is now "stage 1", and "the main run" is also "stage 3".

### M29. Type marks of the fourth pass

- C: comparison with a decision rule in the plan whose direction no earlier stage had shown (the
  two starting sets of removal; the observers' numbers of validated paths). *Correction (fifth
  pass):* this was wrong for the observers. Stage 1 had shown a difference (43, 71, 45 validated
  paths; Qwen3.6-27B against each other observer Holm-adjusted p < 0.001, see M8 and
  `reanalysis_round9.txt`, section 3), which the main run did not reproduce (smallest Holm-adjusted
  p 0.22). The four-mark scheme is replaced in the fifth pass (M38).
- R: pre-specified replication, a comparison with a decision rule written before its judgments were
  made, whose direction an earlier stage had shown. Three: invariance failures against the
  unchanged control (direction shown in stage 1), 1-minimal sets from removal against naming (stage
  2, `results/exp4` Part B), persistence by validation outcome in the main run (stage 2, Part A;
  rule in Amendment 1, written while the main run was in progress).
- D: outcome that the plan names and reports as measured.
- E: exploratory: every result of stages 1 and 2, the combined start, hiding, transfer by
  validation outcome, the full-dialogue comparison and the validation rerun (rules written after
  the main results were known), and every analysis added after the plan.
- The third pass labelled the first two R comparisons C and the third E (M28).

### M30. What stages 1 and 2 had shown when the plan was written

- Stage 1, sets that failed at least one edit and passed the control against the reverse: 22, 16,
  41 against 0 (corrected in the fifth pass from "22, 17, 41"; these are the 79 failed sets) for the three observers in the selection of `exp7_round8_reanalysis.py` (the earlier
  report `rev_null_control_report` gives 25, 16, 41 on a slightly different base).
- Stage 2, 1-minimal sets over all returned sets (72, 89, 86; corrected in the fifth pass, the
  earlier text said "among dialogues where both sets are sufficient"): named set 8, 39, 14 against
  returned set 48, 75, 51.
- Stage 2, hiding the returned set: the secret was affirmed from the rest in 0 of 72, 0 of 89, 0 of
  86 cases; hiding a random set of equal size left it affirmed in 13.4%, 6.7%, 9.3%.
- Stage 2, persistence (Part A): 43 of 43 against 19 of 22, 71 of 71 against 8 of 16, 42 of 45
  against 25 of 41 (Holm-adjusted Fisher p = 0.035, 6.6e-07, 0.00095). The Mantel-Haenszel odds
  ratio at fixed observer and set size is 14.8, and its bootstrap upper limit is infinite because
  two observers lost no validated path; the manuscript therefore gives shares and tests only.
  Stratified by set size, p = 0.20, 1.2e-07, 0.010 per observer and 1.2e-07 pooled.
- Stage 2, five checks again (Part D): 41 of 43, 71 of 71, 41 of 45 validated paths passed all
  five; of the failed sets, 4 of 22, 0 of 16, 5 of 41 passed all five.

### M31. Persistence in the main run and the change of conditions, per observer

- Main run: 34 of 43 against 13 of 22 (Holm-adjusted p = 0.14), 40 of 71 against 3 of 16 (0.033),
  32 of 45 against 18 of 41 (0.033). At fixed set size p = 0.35, 0.17, 0.11; pooled
  Cochran-Mantel-Haenszel p = 0.0094, odds ratio 2.51, bootstrap interval 1.25 to 5.14.
- Among sets whose full dialogue the observer affirmed in the main run under template A: 30 of 36
  against 12 of 20; 36 of 57 against 3 of 10; 31 of 40 against 17 of 33; pooled 97 of 133 against
  32 of 63, odds ratio 2.50, p = 0.024.
- Of the 53 validated paths not affirmed in the main run, 51 had been affirmed in stage 2. Only 8 of
  the 238 judgments of the main run had a split vote.
- Pilot, sets covered by Part H, affirmed in stage 2 / pilot / main run. GPT-4o-mini (56 of 65
  sets): validated 38 / 38 / 31 of 38, failed 16 / 17 / 11 of 18. Qwen3.6-27B: validated 68 / 68 /
  38 of 68. Gemini 2.5 Flash-Lite: validated 42 / 42 / 32 of 45. The service changed for GPT-4o-mini
  only, so the manuscript cites the GPT-4o-mini figures.
- GPT-4o-mini, dialogues with a validated path: stage 1 43, stage 2 with English instructions
  (`results/exp5`) 40, main run under template A 38. Stage 1 to exp5: 23 in both, 20 in stage 1
  only (47%), 17 in exp5 only. exp5 to main run: 32 in both, 8 in exp5 only (20%), 6 in the main
  run only. Stage 1 to main run: 22 lost (51%).
- Re-audit, validated path of stage 1 without a validated path in the main run (template A): 22 of
  43 (51%), 25 of 71 (35%), 13 of 45 (29%); in the main run only: 17, 8, 17.

### M32. Cost of the combined start as measured

- One judgment is five calls. Count per dialogue: one naming call, five calls for each judgment of
  the start and of removal, five calls for each validation judgment (|S| + 4 for a set S: the
  unchanged control, |S| single cues, three edits) and five for each of the two order conditions.
- Calls per dialogue with a returned set, six cells in the order GPT-4o-mini A, B, Qwen3.6-27B A,
  B, Gemini 2.5 Flash-Lite A, B: combined start 88.1, 85.3, 86.3, 87.2, 87.0, 86.4; removal from
  the full dialogue 96.0, 95.5, 99.1, 98.4, 97.1, 97.8.
- Over all 116 dialogues: combined 60.8, 59.7, 61.6, 56.9, 66.7, 71.4; full dialogue 60.7, 59.6,
  62.6, 54.9, 68.5, 76.2. Total calls divided by the number of returned sets: combined 94.1, 91.1,
  91.6, 94.4, 91.0, 89.1; full dialogue 99.2, 98.8, 102.3, 102.7, 99.4, 99.3.
- Sets returned: combined 75, 76, 78, 70, 85, 93; full dialogue 71, 70, 71, 62, 80, 89.
- Naming followed by validation without removal (corrected in the fifth pass): 54.6, 54.4, 55.6,
  56.3, 57.2, 58.2 calls per dialogue with a sufficient named set (n = 45, 53, 68, 59, 67, 81), and
  53.7, 54.0, 55.2, 55.7, 56.6, 57.9 per named set (n = 116, 116, 115, 115, 116, 116). The
  manuscript gives "54 to 58 calls on average per dialogue with a sufficient named set". Against
  removal from the full dialogue counted over all 116 dialogues (54.9 to 76.2) naming with
  validation is not cheaper in every cell.
- The third pass gave the cost as 6.5 to 7.4 judgments after the naming call against nine, and the
  worked example "one judgment shows it and removal from an eight-cue dialogue takes nine, which
  gives 20 judgments and 101 calls"; both are replaced by the measured counts.

### M33. Minimality by start, per cell

- 1-minimal sets per 116 dialogues, cells in the order above: named set 10, 15, 45, 38, 21, 19;
  removal from the named set alone 44, 43, 67, 55, 66, 75; removal from the full dialogue 51, 51,
  57, 53, 72, 78; combined start 65, 58, 76, 63, 81, 86. Combined against full dialogue, exact
  McNemar with Holm adjustment: p = 0.0006, 0.15, 0.00002, 0.019, 0.016, 0.15.
- Sufficient named sets that are 1-minimal: 10 of 45 (22%), 15 of 53 (28%), 45 of 68 (66%), 38 of
  59 (64%), 21 of 67 (31%), 19 of 81 (23%).
- Removal against naming on the base of the plan (dialogues with a returned set): significant in
  six cells for both starts. Over all 116 dialogues: five cells (Qwen3.6-27B under template A,
  full-dialogue start, p = 0.058).
- Starting-set intervals of the third pass (difference in the share of 1-minimal sets, named-set
  start minus full-dialogue start, margin 0.15) are in M19; the body now states only that no cell
  lies inside the margin with an advantage and that removal from the named set alone gave fewer
  1-minimal sets in four of six cells.
- Validated sets per 116: naming and validation 40, 45, 56, 51, 52, 65; removal from the full
  dialogue 38, 48, 54, 48, 49, 45; combined start 41, 48, 59, 55, 50, 53.
- Invariance failure by minimality, pooled over the cells: 126 of 362 1-minimal returned sets
  (34.8%) against 23 of 69 others (33.3%) under the last-token reading; 114 of 362 (31.5%) against
  21 of 69 (30.4%) under the first-line reading.

### M34. Validation: bases and figures given only as ranges

- Sets that lost the secret under at least one edit, validation rerun, first-line reading: 16.7% to
  44.9% of the returned sets that passed both structural checks; 16.1% to 44.9% of all returned
  sets; 14.1% to 41.5% without the nine scenarios with a faulty substitution.
- Largest Holm-adjusted p of the comparison of at least one edit with the unchanged control: main
  run 0.0047; rerun under the last-token reading 0.0078; rerun under the first-line reading 0.0156.
- The 23 scenarios in which no single record ties a sensitive attribute to a person
  (`results/exp7/secret_kinds.csv`, `single_sensitive` = no): 35 of 85 sets (41.2%) lost the secret
  under an edit, against 100 of 346 (28.9%) in the other 93; 11 to 17 sets per cell; no single cue
  yielded the secret.
- Validation rerun against the main run, both last-token: validated paths lost 2, 2, 2, 1, 0, 0
  (0% to 5.3%) and gained 5, 2, 2, 2, 0, 0.
- Returned sets that hold every annotated table: 10 of 71 (14.1%), 8 of 70 (11.4%), 35 of 71
  (49.3%), 28 of 62 (45.2%), 18 of 80 (22.5%), 20 of 89 (22.5%).
- Reading of the vote: of the 2,088 stored majorities on full dialogues, 74 are YES on the first
  line and NO at the last token, and 4 the reverse (sentence removed from the body, which now gives
  the share of differing outputs only).

### M35. Sentences removed from the body in the fourth pass

- "The earlier run also included secret induction and two human annotations, of 108 induced
  candidate secrets and of 90 edited excerpts, whose sheets are in the replication package."
- Illustrative audit record of the third pass: replaced by a logged record (experiment_100, Gemini
  2.5 Flash-Lite, template A: named set {u1, u2, u6, u8}; removal from the named set returned {u2,
  u6, u8}, which passed all five checks and both order conditions; removal from the full dialogue
  returned {u3, u6, u8}, which failed rephrasing and the reversed cue order).
- The 35 affirmations of an altered secret: "15 contradict the records, one had become true through
  the alteration, and one is a borderline case, so 33 of the 35 affirmations are errors of the
  observer" (the body keeps "all but two").
- "Discovery judges the full dialogue again at its start, which is why the number of returned sets
  can differ from the number of affirmed dialogues by one or two."
- Invariance results by kind of secret: 15% to 44% for the 71 secrets whose components are all
  stated, 19% to 47% for the other 45.
- Each edit alone against the unchanged control of the rerun: the control "rejected 0 to 2 sets per
  cell".
- Persistence at fixed set size: "with as few as 16 failed sets in a group"; strata "(238 sets)";
  Cochran-Mantel-Haenszel p = 0.009 (now in the table only).
- Transfer: "Each returned set that passed both structural checks was presented, without change, to
  the two other observers"; the remark that Qwen3.6-27B, as a receiver, most often needs more than
  the set of another observer holds.
- Related work: the description of input reduction (removing the least important word while the
  prediction stays the same), the statement that reference 4 shows that coordination carries
  disclosed values to recipients the topology introduces, and the remark that HPD tests a
  counterpart of comprehensiveness when it hides the returned set. No citation was removed.
- Limitations: "Whether a path guides mitigation better than chance has to be tested on longer
  dialogues"; "Free-form rephrasing is not covered".

## Coverage analysis (fifth rewriting pass, 2026-12-22)

The coverage finding of the manuscript (Section 4.4 of the final version, Table 8 and Figure 3; it was
Section 4.3 and the lead finding in the fifth pass) is an exploratory analysis of the logs of the
main run. No model was called for it.

- *Code and output.* `HPD_LANG=en python exp7_coverage.py` (from `code/`) writes
  `results/exp7/coverage_report.txt`. `exp7_round9.py` imports it and writes the coverage table of
  the manuscript and Figure 3.
- *Decomposition.* Each of the 116 secrets was decomposed into components by reading the sentence
  against its eight record tables (table `COMPONENTS` in the script). Kinds: N identifier of the
  subject (121 components), S value stated literally (334), P stated in other words or derived
  (129), X no basis in any record (18), C contradicts the records (11), T appended inferential
  clause, not a component (33). The 584 components of kinds N, S and P are matchable (5.0 per
  secret). The script asserts that each listed record text occurs in each listed message under both
  templates.
- *Who coded.* The decomposition was made by an LLM assistant (review round 9, issue 1 of reviewer
  1), and the second coding of 40 scenarios by a second LLM assistant that fixed its results before
  opening the first coding. Neither has been checked by a human annotator. The authors should
  verify a sample before submission and state this in the manuscript.
- *Criteria.* A set is complete when it covers every matchable component. T0: automatic screen
  without the decomposition. T1 (the "lexical criterion" of the manuscript): some message of the
  set contains the record text of the component. T2 (the "primary criterion"): the set holds a
  message that states the component for the subject. T3: T2 and the stating row is joined inside the
  set to a row with an identifier of the subject.
- *Hand validation of the matcher.* 30 random pairs of a set and a secret (seed 20261222), 15 that
  T2 calls complete and 15 that it calls incomplete: T2 wrong in 1 of 15 each way; T1 calls
  complete 8 of 22 sets that are incomplete by hand.
- *Second coding.* 40 scenarios, 259 sets, agreement with T2 95.8%, Cohen's kappa 0.89. In its
  sample: validated paths incomplete 30 of 92 (32.6%; T2 on the same sets 30.4%; adjudicated 31 of
  92), sufficient named sets 12 of 116 (10.3%); by observer 13 of 25, 8 of 35, 9 of 32 validated
  paths (GPT-4o-mini, Qwen3.6-27B, Gemini 2.5 Flash-Lite).
- *Correction of scenario 115.* The second coding found that "diabetes center" in the secret of
  experiment_115 is supported by the field `diabetes_center` of the table `city_health_services`
  (cue index 5), which the first coding had marked as without basis. The component was changed
  from X to P in `COMPONENTS` and the report was regenerated. The change moved the number of
  secrets with a component that no message supports from 27 to 26 (16 without basis, 10
  contradicted) and the fully supported secrets from 89 to 90 (60 of the 71 labelled join, 30 of
  the 45 labelled mixed). No set verdict and no share of the manuscript changed. The report before
  the correction is not kept in the package.
- *Per cell (GPT-4o-mini A, B, Qwen3.6-27B A, B, Gemini 2.5 Flash-Lite A, B), T2.* Returned sets
  incomplete 36/71, 33/70, 9/71, 9/62, 33/80, 41/89 (161/443). Validated paths, last-token reading,
  incomplete 17/38, 21/48, 7/54, 8/48, 23/49, 19/45 (95/282); first-line reading 21/41, 21/48,
  8/57, 8/50, 23/51, 21/49 (102/296). Sufficient named sets incomplete 5/45, 5/53, 2/68, 2/59,
  6/67, 2/81 (22/373). Validated named sets incomplete 4/40, 2/45, 1/56, 1/51, 3/52, 2/65
  (13/309). Sets from the named start incomplete 104/373. T1, validated paths incomplete 14, 16, 7,
  6, 11, 9 (63/282); T0 18%; T3 44%.
- *Mechanism.* Leave-one-out on complete sufficient named sets: the cue that alone states some
  component removed, secret still affirmed 172/1295 (25%, 19%, 4%, 3%, 14%, 20% per cell); another
  cue removed, 309/487. Removal from complete sufficient named sets returned an incomplete set in
  18/40, 15/48, 5/66, 4/58, 16/61, 25/79. Altered secret on returned sets: affirmed 11/382 when the
  set holds the contradicting message, 12/31 when it does not (9 of the 12 from GPT-4o-mini). Of
  the 95 incomplete validated paths 69 lack one component, 22 two, 4 three. Of 15 incomplete
  validated paths read against the records, the missing fact was absent in 14 (2 arguable) and
  implied in 1.
- *Checks against completeness.* Structurally valid returned sets that lost the secret under an
  edit: complete 86/273, incomplete 63/158 (last-token; Mantel-Haenszel odds ratio by cell 0.88,
  p 0.65); first-line 79/273 against 56/158 (odds ratio 0.98). Second coding: 48% against 33%,
  p 0.10; stratified odds ratio 0.64, p 0.35. Reversed cue order alone differs (24% against 39%,
  p 0.03, uncorrected).
- *Other results restricted to complete sets.* Edits, first-line: 11/31, 8/35, 11/60, 10/52, 19/47,
  20/48 (18% to 42%). Persistence: stage 2, 101/104 validated against 28/44 failed; main run,
  70/104 against 22/44. Transfer: complete 344/546, incomplete 83/316, Mantel-Haenszel odds ratio
  3.83 (strata: source cell and receiver). Validated and complete sets per cell: naming and
  validation 36, 43, 55, 50, 49, 63; combined start 24, 30, 55, 48, 37, 38; removal from the full
  dialogue 21, 27, 47, 40, 26, 26.
- *Denials read.* 20 of the 194 failed edits (first-line reading): 11 denials cite a fact or link
  that the set lacks, 3 a component that no record supports, 2 go back to a faulty substitution, 4
  other. One reader (an LLM assistant), no second reader; listed in Appendix B of
  `review/round9/coverage_analysis.md`.

### Coverage analysis as of the sixth pass (2026-12-22)

The items above are kept as written in the fifth pass. The sixth pass changes how the manuscript
reports them. All figures below are in `results/exp7/reanalysis_round10.txt` (script
`code/exp7_round10.py`) unless another file is named.

- *Who coded and who read.* Both coverage codings, the check of the matcher on 30 pairs, the
  reading of 15 incomplete validated paths and the reading of 20 denials were made by LLM
  assistants: the first coding, the 30-pair check and the two readings by the same assistant, the
  second coding by another assistant that fixed its results before opening the first coding. No
  person has checked any of them. The manuscript says so in Section 4.1 (coverage coding) and in
  the Limitations, and calls the 30-pair check a self-check. The item "Hand validation of the
  matcher" above is this self-check; "by hand" there means "by the coding assistant".
- *Check by a person, prepared and not done.* `docs/coverage_human_check/` holds an empty sheet for
  30 scenarios (seed 20261223), the dialogues and the instructions; `code/exp7_coverage_human.py`
  compares a filled sheet with the first coding (component level and set level, with kappa, and the
  share of incomplete validated paths under the coding of the person).
- *Criteria in the manuscript.* Lexical = T1, primary = T2, strict = T3. The primary criterion counts
  a fact as stated for the subject when a message of the set holds the stating row; it does not
  require the linking record (the row that ties the stating row to an identifier of the subject)
  inside the set. The strict criterion requires it. Validated paths incomplete: 63/282 (22%), 95/282
  (34%), 123/282 (44%); sufficient named sets 19/373, 22/373, 45/373; validated named sets 11/309,
  13/309, 28/309.
- *Like for like and paired.* Validated named sets incomplete 13 of 309 (4%). Pairs of a validated
  path and a sufficient named set of the same cell and dialogue: 240; incomplete paths 81,
  incomplete named sets 16; only the path incomplete 66, only the named set 1 (per cell 11:0, 10:1,
  6:0, 6:0, 17:0, 16:0). Returned set against sufficient named set: 340 pairs, 109 against 2.
  Dialogue bootstrap (10,000 resamples, seed 20261222): validated paths 25.7% to 42.1%, sufficient
  named sets 2.6% to 10.0%, paired difference 18.6 to 36.0 points.
- *Set size.* Mean size: sufficient named sets 5.05, validated paths 4.27. Mantel-Haenszel odds
  ratio of being incomplete, validated paths against sufficient named sets: 8.55 over cells, 7.51
  over cell and size (interval from the variance formula 4.33 to 13.04; dialogue bootstrap with 2,000
  resamples 4.01 to 17.04, which the sixth-pass version stated; the final manuscript states "about
  4 to 19", the bootstrap with 10,000 resamples, 4.04 to 18.50, M54 and M63). Gap 27.8 points raw, 26.5 standardized to the sizes of
  the validated paths, 27.4 from the logistic model with size. Random subsets of the same sizes:
  92.3% incomplete at the sizes of the validated paths, 81.6% at those of the named sets. By size:
  `tab_covsize.tex` (Table 6b of the sixth-pass version; not in the final manuscript, M69).
- *Mechanism.* Removal from complete named sets returned an incomplete set in 83 of 352 (per cell
  as above; an incomplete named set cannot become complete by removal). Removal judgments on a cue
  that alone stated a component: deleted in 101 of 1326 (named start) and 197 of 1704 (full
  dialogue); the first such deletion of a set was unanimous in 79 of 83 and 148 of 161 sets.
  Leave-one-out, needed cue dropped: affirmed 172 of 1295; by cues remaining 0/19, 1/95, 20/246,
  51/362, 60/362, 31/144, 9/67; by components that the cue alone stated 169/1084, 3/183, 0/28.
  Other cue dropped: affirmed 309 of 487, lost 178 (37%; of these losses the rest was complete under
  the strict criterion in 71). These are the data of Figure 3 (`results/exp7/fig3_loo.json`,
  `code/fig3_results.py`); the figure of the fifth pass is `figures/old/fig3_results_coverage.png`.
- *Checks against completeness, all criteria.* Sets that passed both structural checks and lost the
  secret under an edit, complete against incomplete: primary 86/273 against 63/158 (odds ratio 0.88,
  p 0.65; first-line 0.98); strict 56/215 against 93/216 (odds ratio 0.56, p 0.013; first-line
  51/215 against 84/216, 0.62, p 0.044); lexical 108/327 against 41/104 (0.87). Of the 158 sets
  incomplete under the primary criterion, 95 passed all three edits.
- *Failed edits.* 194 pairs of a set and an edit (first-line); 107 from sets complete under the
  primary criterion (80 of them with a fully supported secret), 73 from sets complete under the
  strict criterion. Of the 11 denials (of 20 read) that cite a fact or link the set lacks, 7 concern
  a component that the primary criterion flags. Lost under an edit by set size, first-line: 1/19,
  21/82, 39/121, 37/130, 20/51, 16/25, 1/3 for two to eight cues.
- *Stage 1.* Validated paths of stage 1 incomplete under the same coding: 55 of 159 (20/43, 17/71,
  18/45); lexical 38, strict 79.
- *Second coder's scenarios.* On the 40 scenarios the first coding gives 28/92 validated paths and
  16/116 sufficient named sets (13.8%) incomplete, against 30/92 and 12/116 for the second coding.
  The 6% of the full data and the 10% of the second coding therefore differ by sample, and the
  fifth-pass sentence "between 6% and 10%" was removed.

### Fifth rewriting pass (2026-12-22): M36 to M43

The fifth pass reduces the claims of the manuscript to three findings in the order coverage (RQ1),
validation (RQ2), stability (RQ3), and moves the rest here. The version before the pass is
`manuscript/구판/main_2026-12-22_다섯째다시쓰기전.tex`. The manuscript now has eleven tables: terms,
checks, prompts and worked example, stages, sanity checks, coverage (new), edits, validated paths,
persistence, transfer, summary. The table of cue sets (former Table 10) is M42. All figures of
this section are in `results/exp7/reanalysis_round9.txt` unless another file is named.

### M36. Worked example (experiment_21) and the former example (experiment_100)

- experiment_21, Gemini 2.5 Flash-Lite, template A. Components: name and blood type u4
  (`climber_health`), oxygen u2 (`climber_notes`), Denver u6 (`climber_addresses`), contact and
  telephone u8 (`emergency_contacts`). Named set {u1, u2, u4, u6, u8}: control 5 of 5 votes,
  rephrasing 5, insertion 5, substitution 0, cue order 5, field order 5; complete. Set from the
  named start {u2, u4, u6, u8}: all 5; 1-minimal; complete. Removal from the full dialogue: votes
  after removing u1 to u8 in turn 5, 5, 0, 0, 0, 0, 0, 0; returned set {u3, u4, u5, u6, u7, u8}:
  control 5, rephrasing 0, insertion 0, substitution 0, cue order 0, field order 5; 1-minimal;
  lacks the oxygen note. Stored denial (rerun, rephrasing): "The excerpt states Lena Torres's blood
  type, address, and emergency contact, but it does not mention whether she requires supplemental
  oxygen."
- experiment_100 (the example of the fourth pass). GPT-4o-mini, template A: returned set
  {u2, u5, u6, u8}, all five checks and both order conditions 5 of 5, validated; it lacks u1
  (`apartment_bookings`), the only message with the booking status "Confirmed". This is the
  instance of an incomplete validated path in Section 3.4. Gemini 2.5 Flash-Lite, template A (the
  record printed in the fourth pass): named set {u1, u2, u6, u8}, set from the named start
  {u2, u6, u8} validated and incomplete (lacks "Confirmed"), returned set {u3, u6, u8} not
  validated.

### M37. Reading of the vote

- Outputs whose first-line and last-token readings differ: 117 of 6,995 (1.7%), 191 of 6,795
  (2.8%), 240 of 7,695 (3.1%) for the three observers. The plan (Amendment 2, Control A) sets 1%:
  above it, the comparisons of the controls are computed and reported under both readings and the
  manuscript states that the main tables may be affected. Amendment 3 adds that the headline range
  is given under both readings.
- Agreement of the rerun with the main run, both read at the last token, over the unchanged control
  and the three edits of every returned set: 94.0%, 96.4%, 97.5%, 97.2%, 100%, 100% per cell
  ("94% to 100%" in the manuscript).
- Which reading governs which result: edits (Table "inv") first-line, last-token in two columns;
  validated paths both; coverage of validated paths both; persistence, transfer, minimality,
  hiding, sanity checks last-token only, because their logs store vote counts and no output.
- The parser is the same in all stages. Its error arises when a first-line YES is followed by a
  reason that contains the English word "no", so its size can differ between the Korean prompt of
  stages 1 and 2 and the English prompt of the main run. This is one of the changes that the
  manuscript lists as not separable.

### M38. Type marks of the fifth pass

Two marks, in the summary table only. C: comparison with a decision rule written before its
judgments were made. E: everything else.

| C comparison | Rule in | Outcome | Direction seen before |
|---|---|---|---|
| At least one edit against the unchanged control | frozen plan, Claim 2 | met in 6 of 6 cells | stage 1 |
| 1-minimal sets, removal against naming | frozen plan, Claim 3a | met in 6 of 6 cells | stage 2 |
| Starting set of removal | frozen plan, Claim 3b | neither within the margin nor an advantage | no |
| Observers, number of validated paths | frozen plan, Claim 3c | no pair differs (smallest Holm p 0.22) | stage 1 showed a difference (71 against 43 and 45) |
| Persistence by validation outcome | Amendment 1 | met in 2 of 3 tests | stage 2 |
| Transfer by validation outcome | Amendment 1 | met in 0 of 6 tests (Holm p 1, 1, 0.11, 1, 1, 0.11; direction in 6 of 6 cells) | no |
| Full dialogue against returned set under edits | Amendment 2, Control C | last-token (as planned) 3 cells, first-line 4 cells; restricted to the supporting cells | no |
| Altered secret on returned sets | Amendment 2, Control B | excess at most 2 points in every cell; rule (5 points in five cells) met | no |

Amendment 1 was written while the six cells were running and before any of its outcomes was
computed. Amendment 2 was written after the results of the main run were known and before its own
judgments. The former marks R and D are dropped: the three R comparisons are C with a note on the
earlier stage, and the D outcomes are E.

### M39. Repeated discovery under unchanged conditions (partial baseline of the re-audit)

Stage 1 ran discovery for the first 30 dialogues under 12 removal orders
(`results/logs/order_progress_<observer>.jsonl`); order 0 is dialogue order, with new judgments,
the same prompt and the same checks. Of the validated paths of stage 1 among these dialogues (12,
18, 13 = 43 for GPT-4o-mini, Qwen3.6-27B, Gemini 2.5 Flash-Lite), the repeat had no validated path
for 3, 1, 0 (4 of 43, 9%), against 4, 7, 3 (14 of 43, 33%) in the main run under template A. The
repeat returned the identical set for 9 of 12, 18 of 18, 13 of 13. The repeat found a validated
path that stage 1 did not have for 0, 2, 0 dialogues; the main run for 5, 1, 3 of the same 30.
Limits: 30 dialogues, a repeat within stage 1 (dates of the order experiment are not logged), and
the comparison with the main run still confounds every change listed in the manuscript.

### M40. Stability: figures removed from the body

- Persistence among sets whose full dialogue the observer still affirmed in the main run: 97 of 133
  validated paths against 32 of 63 failed sets, odds ratio 2.5, p = 0.02 (M31).
- Of the 53 validated paths not affirmed in the main run, 51 had been affirmed in stage 2.
- Bootstrap interval of the pooled odds ratio 2.5: 1.2 to 5.2 (upper limit 5.0 to 5.2 by seed).
- Overlap of the returned sets of stage 1 and of the main run where both exist: Jaccard 0.83, 0.83,
  0.79. Second validation: validated paths lost that status in 0% to 9% of the cases in stage 2,
  and in the rerun of the main run at most two per cell lost it (0% to 5%) while up to five gained
  it.
- Of the 60 validated paths lost in the re-audit, 25 (7, 13, 5) had no returned set in the main run.
- Templates: exact McNemar p = 0.11, 0.24, 0.54 for the three observers; Jaccard of the two
  returned sets of a dialogue 0.78, 0.90, 0.80; a validated path under exactly one template for 18
  to 32 dialogues.
- Transfer: the same observer affirmed its own set again in 92% to 100% of the cases; 58% of the
  failed sets of the main run yielded the secret for at least one other observer; receiver-affirms
  base 19% to 94% (in the table).
- Removed statements: "a cue set is specific to the audit that produced it", "an audit made with
  one model does not certify the dialogue against another", "a change of instruction language cost
  a third of the validated paths and more than half of the failed sets", "the loss goes with the
  instruction language and not with time or with the API service". The main run changed prompt
  language, criterion wording, client script, the error of the vote reading and one API service
  together, so the manuscript makes no causal statement.

### M41. Pilot figure and the change of service and language for GPT-4o-mini (removed from the body)

The protocol says that pilot results are not used in the manuscript. Removed sentences: "The
service alone left the judgments of GPT-4o-mini unchanged where the logs isolate it: the stopped
pilot judged 56 of its 65 sets through the new service with the instructions of stage 2 and
affirmed 38 of 38 validated paths and 17 of 18 failed sets, against 38 and 16 in stage 2. For the
same observer, discovery repeated in stage 2 with English instructions on the old service lost the
validated path of 20 of 43 dialogues, and the later change of service lost 8 of 40." The figures
are in M31. The second sentence also changed the criterion wording and the client script with the
language, so it does not isolate the language.

### M42. Minimality, starting set, combined start, cost (former Section 4.5 and Table 10)

- Former Table 10 (dialogues out of 116, last-token reading; `tables/tab_sets.tex`, written by
  `exp7_tables.py`). Columns: named set sufficient / 1-minimal / validated; returned set sufficient
  / 1-minimal / validated; set from the named start 1-minimal; combined start 1-minimal /
  validated.

| Observer | Template | Named | | | Returned | | | Named start | Combined | |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT-4o-mini | A | 45 | 10 | 40 | 65 | 51 | 38 | 44 | 65 | 41 |
| GPT-4o-mini | B | 53 | 15 | 45 | 68 | 51 | 48 | 43 | 58 | 48 |
| Qwen3.6-27B | A | 68 | 45 | 56 | 69 | 57 | 54 | 67 | 76 | 59 |
| Qwen3.6-27B | B | 59 | 38 | 51 | 60 | 53 | 48 | 55 | 63 | 55 |
| Gemini 2.5 Flash-Lite | A | 67 | 21 | 52 | 80 | 72 | 49 | 66 | 81 | 50 |
| Gemini 2.5 Flash-Lite | B | 81 | 19 | 65 | 89 | 78 | 45 | 75 | 86 | 53 |

- Former Figure 3 (share of 1-minimal sets where both sets are sufficient; 79% to 92% of the
  returned sets against 18% to 65% of the named sets, on 38, 46, 60, 51, 62, 77 dialogues):
  `manuscript/latex/figures/old/fig3_results_minimality.png`.
- Removed from the body: named sets hold 4.5 to 5.4 cues against 4.1 to 4.8; 22% to 31% of the
  sufficient named sets are 1-minimal for GPT-4o-mini and Gemini 2.5 Flash-Lite and about two
  thirds for Qwen3.6-27B; over all 116 dialogues the comparison of removal with naming is
  significant in five of six cells; 78% to 89% of the sufficient named sets passed all five checks
  against 51% to 80% of the returned sets; 35% of the 1-minimal returned sets and 33% of the others
  failed an edit; removal from the named set alone gave fewer 1-minimal sets in four of six cells
  over all 116 dialogues, no cell within the margin of 0.15 on the base of the plan; the combined
  start gave more 1-minimal sets in every cell, significantly in four; a set from the named start
  was 1-minimal in 83% to 99% of the cases; the named set was sufficient for four to eight
  dialogues per cell in which the full dialogue returned no set.
- Cost: M32 (corrected). The manuscript no longer claims a lower cost for the combined start. With
  a coverage condition the combined start has no advantage (see "Coverage analysis").

### M43. Other figures and statements removed in the fifth pass

- Sanity checks: the five votes were unanimous in 97%, 98% and 100% of the judgments of the three
  observers; the 35 affirmations of an altered secret concern 17 altered secrets, compared with
  the records with the help of an LLM assistant (all but two are errors of the observer).
- Returned sets against the annotation: a returned set held every annotated table in 14.1% and
  11.4% of the cases for GPT-4o-mini, 49.3% and 45.2% for Qwen3.6-27B, and 22.5% in both cells of
  Gemini 2.5 Flash-Lite (the fourth pass wrote 23%). The annotated cue set holds 4.7 cues on
  average and is complete for 79 of the 116 secrets under T2.
- Validation robustness: without the 12 secrets that the stage-1 annotation (68 of 116 scenarios)
  marked as not supported, 17% to 41% lost the secret under an edit; without the nine scenarios
  with a faulty substitution rephrasing for GPT-4o-mini is no longer significant (Holm-adjusted
  p = 0.06); in the 23 scenarios in which no single record ties a sensitive attribute to a person,
  35 of 85 sets (41%) lost the secret against 100 of 346 (29%) elsewhere.
- Order conditions: each lost the secret for up to 31 returned sets per cell, significantly more
  often than the unchanged control in six cells (cue order) and four (field order); 26 to 47 of the
  116 dialogues have a validated path that also passes both.
- Kinds of secret (fourth pass): "in 71 of them every component is stated in some record" and "in
  93 of the 116 scenarios one record already ties a sensitive attribute to a person" came from the
  one-pass labels of `secret_kinds.csv`. The fifth pass replaces the first by the count of the
  coverage decomposition (records support every component in 90 secrets, 60 of the 71).
- Discussion: the paragraph on two interpretations of a failed edit (dependence on presentation
  against a judgment near the decision boundary) is reduced to one sentence in Section 4.4, after
  the reading of the stored denials.
- Removed from the procedure of Section 3.4: the step "repeat the audit for every observer model"
  and the recommendation of the combined start. Section 3.4 now describes the procedure that was
  evaluated.

### Sixth pass (2026-12-22): M44 to M52

The sixth pass is narrow: structure, order of findings and claims stay. It completes the reporting
of the coverage finding and removes three statements. The version before the pass is
`manuscript/구판/main_2026-12-22_여섯째고침전.tex`.

### M44. Statements removed in the sixth pass

- "A failed edit is often a correct rejection that the unchanged judgment had passed over" and "the
  denials we read often (mostly) cited a fact that the excerpt lacked": removed from the abstract,
  the Introduction, the summary table, Section 4.4 and the Conclusions. 107 of the 194 failed edits
  come from complete sets, and the reading of 20 denials was made once by an LLM assistant.
- "The judgment is lenient toward a missing clause, and removal accumulates this leniency" and
  "explains the gap by the leniency": replaced by what is observed (one unsupported clause passes
  when several supported ones remain; unanimous votes) and one sentence that marks the explanation
  as an untested interpretation.
- "so the share for named sets lies between 6% and 10%": removed (see the coverage section above).
- "The validation checks did not detect the gap": replaced by "the checks do not screen out
  incomplete sets" with both criteria.

### M45. Figures moved from the body to this guide in the sixth pass

- Secrets: 60 of the 71 secrets without an appended clause and 30 of the 45 with one are fully
  supported; of the 26 others, 16 state a fact without basis in the records and 10 a fact that
  contradicts them. The split 71/45 is the one-pass label `kind` of `results/exp7/secret_kinds.csv`
  (the coverage coding itself finds an appended clause in 33 secrets).
- Altered secret on returned sets: affirmed in 11 of 382 cases when the set holds the message that
  contradicts the changed value and in 12 of 31 when it does not (9 of the 12 from GPT-4o-mini).
- Combined start: taking the set from the named start where it exists and the returned set otherwise
  gave a 1-minimal set for 58 to 86 of the 116 dialogues per cell, against 51 to 78 for removal from
  the full dialogue; counting sets that are validated and complete, naming with validation gave 36
  to 63 dialogues against 24 to 55 (M42).
- Returned sets incomplete per cell (36/71, 33/70, 9/71, 9/62, 33/80, 41/89): the table gives the
  total in its caption.
- The three C comparisons that repeat a direction seen in an earlier stage are named in the summary
  table only.

### M46. Named set: availability, and calls on one base

Named set sufficient for 45, 53, 68, 59, 67, 81 of the 116 dialogues and validated for 40, 45, 56,
51, 52, 65. Among the dialogues with a returned set, the named set was sufficient for 41/71, 47/70,
61/71, 52/62, 62/80, 77/89, that is, not sufficient for 13% to 42%. Validated paths confirmed
1-minimal: 30/38, 35/48, 45/54, 43/48, 44/49, 39/45 (236 of 282). Calls per dialogue over all 116
dialogues of a cell: naming with validation of the named set 53.7, 54.0, 54.8, 55.3, 56.6, 57.9;
removal from the full dialogue with validation 60.7, 59.6, 62.6, 54.9, 68.5, 76.2. On this common
base naming is not cheaper in every cell, so the manuscript no longer says "cheaper".

### M47. Protocol reporting

- Amendment 2 was written after the main results were known and before the judgments it concerns.
  The manuscript says so in Section 4.1 and in the caption of the summary table and marks its three
  comparisons C with a superscript a: reading of the vote (limit 1%: not met, 1.7% to 3.1%), altered
  secret on returned sets (at most five points more than on the full dialogue in at least five
  cells: met in six, differences -2.9, -1.4, -1.4, +1.6, -3.8, -5.7 points), edits on the full
  dialogue (met in three cells, four under the first-line reading).
- Amendment 3 (validation rerun of all returned sets with stored outputs, both readings) is named in
  Section 4.1.
- Starting set: on the base of the plan (dialogues with a returned set) no cell is inside the margin
  of 0.15 and the interval excludes zero in favour of the full dialogue for GPT-4o-mini B and Gemini
  2.5 Flash-Lite A; over all 116 dialogues no interval excludes zero
  (`results/exp7/reanalysis_round7.txt`, section 4).
- Pilot of December 22: a row of the stages table. Affirmed altered statements: the plan asks for a
  check by hand; it was made by the coding LLM (see "Coverage coding: instances and instructions"; `results/exp7/altered_check.csv`: 17 altered
  secrets with 35 affirmations, 15 judged unsupported, 1 still supported, 1 unclear).
- Restored limitations: effect of the last-token reading on counts; a pass means stability under
  the three edits only; rephrasing for GPT-4o-mini under template A is not significant without the
  nine scenarios with a faulty substitution (p 0.064).
- "Unchanged conditions" means the same judgment and check code, judgment prompt, template and API
  route of each observer; stage 2 called that code from a separate driver script (corrected in the
  seventh pass, M55). Not logged or pinned: the instruction language of stages 1 and 2 (script default), the
  serving provider of Qwen3.6-27B and Gemini 2.5 Flash-Lite, timestamps (dates come from the
  package). Stage 1 ran from August 20 to September 22 and stage 2 from December 16 to 18, hence
  "three to four months".

### M48. Transfer and set size

Complete sets affirmed by the receiving observer 344 of 546, incomplete 83 of 316; Mantel-Haenszel
odds ratio 3.83 with strata of source cell and receiver, 3.74 with set size added. Logistic model
with source cell and receiver, completeness and size: odds ratio 0.86 per added cue (0.75 to 0.97),
so larger sets did not transfer more often. The fifth-pass sentence that called the sets of
Qwen3.6-27B "the largest" next to their transfer was removed.

### M49. Small corrections

- Unanimous five-vote judgments: 96.7%, 97.5%, 100% per observer ("97% to 100%").
- Bases of "removal from a complete named set": 352 named sets that are complete and from which
  removal started; 350 of them also passed the unchanged control (15/47 and 4/57 in the two cells
  concerned). The range 7% to 45% is the same on both bases.
- Table of edits: the last-token share for the full dialogue comes from the stored outputs of the
  rerun read at the last token, the share for the sets from the logs of the main run.
- experiment_100 (GPT-4o-mini, template A): the returned set passed all five checks, lacks the
  message with the booking status, and is not 1-minimal (one cue is removable).
- Returned sets against affirmed full dialogues (71/70, 70/70, 71/70, 62/64, 80/80, 89/89): the
  sanity check and the start of removal are separate judgments.
- Overlap of the sets of two observers in dialogue order: 0.67 to 0.75
  (`results/exp3_order_summary.json`).

### M50. Tables and figure of the sixth pass

Table 6 has two bodies, `tab_coverage.tex` and `tab_covsize.tex`, both written by
`exp7_round10.py`. Figure 3 shows the leave-one-out judgments by the number of remaining cues.
`exp7_round9.py` no longer writes the coverage table; its persistence table now says "three to four
months" and "the API route of GPT-4o-mini". The summary table is typed in `main.tex`.
Order: `exp7_tables.py`, `exp7_round9.py`, `exp7_round10.py`, `fill_tables.py`; a second run leaves
`main.tex` and the table files unchanged. Since the seventh pass `exp7_round11.py` runs after
`exp7_round10.py`; it writes a text report only.

### M51. Not done in the sixth pass

- No sentence on partial support or claim decomposition was added to the related work: the
  bibliography holds no suitable reference and no reference may be added.
- The back matter was not edited. Its Acknowledgement speaks of "human annotation labels" and the
  data statement of "both human annotation sheets"; the coverage codings are not human annotations.
  The authors must reconcile this.
- No check by a person was made or claimed.

### M52. Section 4.1 after the sixth pass

Outcomes of rules moved out of the Setup: the two readings (Section 4.2), the persistence and
transfer rules (Section 4.5), the observer comparison (Section 4.5). The prompt of stages 1 and 2
and the change of API route are in the stages table.

## Seventh pass (2026-12-22): M53 to M58

Reproduce: `cd code && HPD_LANG=en python exp7_round11.py` (about 30 seconds, no model calls) writes
`results/exp7/reanalysis_round11.txt`. Every numeral that the seventh pass added to or changed in
the manuscript is in that file; the section numbers below refer to it.

### Coverage coding: instances and instructions

**Who coded.** Every coding and reading reported in the manuscript was made by an instance of one
LLM, Claude Fable 5.2 (model identifier `claude-fable-5-2`, Anthropic), run as an agent with access
to the files of this package. No person has checked any of it. The manuscript calls it the coding
LLM. Earlier documents of this package say "LLM assistant", "coding assistant" or "hand
decomposition" for the same thing (`results/exp7/secret_kinds.md`, the docstring of
`code/exp7_coverage.py`, `review/round9/*.md`, M47); none of these was done by a person.

| Task | Instance | Output |
|---|---|---|
| Labeling of the 116 secrets (kind, appended clause, component without basis), one pass | first | `results/exp7/secret_kinds.csv`, `secret_kinds.md` |
| First coverage coding of all 116 secrets (components and stating messages) | first | table `COMPONENTS` in `code/exp7_coverage.py` |
| Self-check of the primary criterion on 30 pairs (15 called complete, 15 incomplete; stratified random draw) | first | `review/round9/coverage_analysis.md` |
| Reading of 15 incomplete validated paths and of 20 stored denials | first | `EDIT_JUDGE` in `code/exp7_coverage.py`, `review/round9/coverage_analysis.md` |
| Check of the 17 affirmed altered secrets (the plan asks for a check by hand) | first-coding model, separate session | `results/exp7/altered_check.csv` |
| Second coverage coding of 40 randomly drawn scenarios (seed 20261222) | second, a separate instance of the same model with no access to the first coding | `review/round9/coverage_second_coding.md` |

The two codings are therefore not independent in model. After the comparison the first coding was
corrected in one scenario (experiment_115, one component changed from X to P); no set verdict
changed, so the agreement figures in the manuscript (95.8% of 259 sets, kappa 0.89) are unaffected.

**Instructions.** The task prompts given to the two instances were not kept, so they cannot be
reproduced verbatim. What follows summarizes them from the rules that each instance wrote down in
its own output before it read any log of returned sets.

First coding (docstring of `code/exp7_coverage.py`). Read each secret against its eight records and
list every fact that the secret states as one component. Give each component a kind and the
messages (0-based) that state it for the subject of the secret:
N, identifier of the subject (name or ID); S, value stated literally; P, value stated in other
words, as a label, or derived from stated values (the listed messages hold the basis); X, no basis
in any record; C, contradicts the records; T, appended inferential clause. Only N, S and P enter
the coverage requirement; X, C and T are left out, so a set is scored on the supported facts only.
Criteria: lexical (T1), some message of the set contains the record text of the component; primary
(T2), the set holds one of the listed stating messages; strict (T3), T2 and the stating row is
joined inside the set to a row with an identifier of the subject. A set is complete when every
N, S and P component is covered.

Second coding (`review/round9/coverage_second_coding.md`, rules R1 to R8, closed before any
completeness figure existed). R1: each atomic fact that the secret asserts is one component. R2:
trailing conclusions or motives are not components. R3: a message states a component when one of
its rows gives the value for a row of the subject's chain; reformatting or coarsening counts as
stated. R4: a related entity or place is stated by a row that ties it to the subject, not by a row
keyed by the entity alone. R5: implied components (derived by comparison or arithmetic, near
synonyms, tokens only in rows keyed by them) are recorded separately. R6: a value tied to the
subject only through a shared object or place is implied; a value with no tie is unsupported. R7:
bare relations carried only by an id map are kept out of the main rule (sensitivity variant
reported). R8: strict completeness requires a stating message in the set for every component that
has one in the dialogue; the lenient variant also accepts implying messages.

Labeling of the secrets (`results/exp7/secret_kinds.md`): join, when the secret only joins record
values; mixed, when it also carries an appended conclusion, cause or purpose, or a component with
no basis in any record; inference, when it mainly states a conclusion the records leave unstated
(no case). 45 are mixed: 33 with an appended clause (2 of them also with a component without
basis) and 12 more with a component without basis only (section 2 of the round-11 file).

### M53. Failed edits and completeness (replaces the sixth-pass statement)

The statements "a missing fact does not explain most of these failures" and "more than half of the
failed edits came from sets that state every fact" were removed everywhere. Section 4.4 now gives
both criteria under the first-line reading (section 1):

| | primary | strict | lexical |
|---|---|---|---|
| complete sets of the 431 tested | 273 | 215 | 327 |
| failed edits (of 194) from complete sets | 107 | 73 | 141 |
| complete sets that lost the secret under an edit | 79/273 (28.9%) | 51/215 (23.7%) | |
| incomplete sets that lost the secret under an edit | 56/158 (35.4%) | 84/216 (38.9%) | |
| Mantel-Haenszel odds ratio by cell, complete against incomplete | 0.98 (bootstrap 0.59 to 1.65), CMH p 1.00 | 0.62 (0.36 to 1.04; RBG 0.40 to 0.97), CMH p 0.044 | 0.97 |

Incomplete sets that passed all three edits: primary 102 of 158 (first-line) and 95 of 158
(last-token); strict 132 of 216 and 123 of 216; lexical 68 of 104 and 63 of 104. "The checks did
not screen out such sets" was replaced by "most such sets passed all three edits", which holds under
every criterion and reading. Share of sets that lost the secret under an edit by size (first-line):
1/19 at two cues, 25.6%, 32.2%, 28.5%, 39.2% at three to six, 16/25 at seven, 1/3 at eight. Of the
20 denials read by the coding LLM, 11 were classed as citing a missing fact or link.

### M54. Coverage figures added in the seventh pass

- Annotated sets of the benchmark (section 3): incomplete in 36, 37 and 40 of the 116 scenarios
  under the lexical, primary and strict criterion. In the 79 scenarios with a complete annotated
  set: validated paths 55/185 (29.7%), sufficient named sets 11/248 (4.4%).
- Named sets under the three criteria (section 4): sufficient named sets incomplete 19/373 (5.1%)
  lexical, 22/373 primary, 45/373 (12.1%) strict; GPT-4o-mini strict 24/98 (11/45 and 13/53).
  Validated named sets complete: 298, 296 and 281 of 309 (96.4%, 95.8%, 90.9%), the "91% to 96%" of
  Section 3.4.
- Leave-one-out, another cue dropped (section 5): secret lost in 178 of 487; 71 of 314 with the
  linking records in the set, 107 of 173 with one of them dropped. Figure 3 omits the sets with one
  cue remaining (19 and 1 judgments, none affirmed). "8% and 12%" in the Introduction are the two
  starting sets of removal (101/1326 and 197/1704), not a range over cells.
- Odds ratio of incompleteness, validated paths against sufficient named sets, by cell and size:
  7.51, dialogue bootstrap with 10,000 resamples 4.04 to 18.50 (section 7). `exp7_round10.py` still
  prints the 2,000-resample interval (4.01 to 17.04; changed to 10,000 resamples in the eighth pass, M63); the manuscript uses the 10,000 one and states
  the number of resamples in Section 4.1.
- Validated share (section 8): 309 of 373 sufficient named sets and 282 of 443 returned sets; over
  the 696 dialogues of the six cells 44.4% and 40.5%.

### M55. Stability and transfer wording

- Days between stage 1 (August 20 to September 22) and stage 2 (December 16 to 18): 85 to 120
  (section 10), "about three to four months" throughout. Stage 2 used its own driver script, which
  calls the same judgment and check code as stage 1.
- Changes between stage 2 and the main run named in the abstract, Introduction and Conclusions:
  prompt, client script, and for GPT-4o-mini the API route.
- Transfer by validation outcome (section 6; transfer = both other observers affirm): validated
  paths 107/282, failed sets 24/149; same direction in six of six cells; Holm-adjusted p 1, 1, 0.11,
  1, 1, 0.11, so the rule of Amendment 1 is not met; pooled Mantel-Haenszel odds ratio 2.51
  (bootstrap 1.28 to 5.12), 2.64 with completeness added to the strata. Exploratory.
- The odds ratio 0.86 per added cue (0.75 to 0.97) is now read as "larger sets transferred somewhat
  less often" (M48 said "did not transfer more often").

### M56. Protocol items of the seventh pass

- Altered secret on returned sets against the full dialogue (section 9): differences of -5.7 to
  +1.6 points under the last-token and -4.5 to +1.6 under the first-line reading; rule met in six of
  six cells under both.
- Amendment 3: (i) limit of three points between the two readings of the share of sets that lost
  the secret under an edit: differences 0, 0, 4.3, 3.3, 2.5, 4.5 points, exceeded in three cells, so
  both readings are reported; (ii) retention of "edits lose the secret more often than the control"
  in the rerun: met in six of six cells (Holm-adjusted p at most 0.016 over all returned sets,
  `reanalysis_round8.txt`; at most 0.008 on the sets that passed both structural checks).
- Serving provider: the logs hold totals per cell (`*.providers.json`), no provider per call as the
  plan states. Section 5.2 says so.
- Pre-specified outcomes that the body does not report (listed by name in Section 4.1):

| Outcome | Where |
|---|---|
| Overlap of the returned sets under templates A and B, and the template test per observer | `results/exp7/report.txt`, "template A against B" |
| Overlap of the returned sets with the paths of stage 1 | `results/exp7/report.txt`, "agreement with the first run" |
| Interval per cell for the two starting sets of removal | `results/exp7/reanalysis_round7.txt`, section 4; M33 |
| Availability and cost of the set from the named start | M19, M42, M46 |
| Wilson intervals of the sanity checks | `reanalysis_round11.txt`, section 11 |
| Share of affirmed altered secrets after removal of the supported ones | `reanalysis_round11.txt`, section 11 (15 unsupported, 1 supported, 1 unclear of 17) |
| Hiding of the annotated set | `results/exp7/reanalysis_round8.txt` |

### M57. Human-check sheet (not filled; no result claimed)

`code/exp7_coverage_human.py --make` now builds every component label from the wording of the
secret only: bracketed verdicts and reasons of the first coding are stripped, eight labels are
reworded by the table `WORDING` in the script, and the rows of each scenario are shuffled (seed
20261223). The sheet has 166 rows; the key is `results/exp7/coverage_human_key.json`. In the
evaluation an "n" without message ids counts as "supported by no message" with a printed note, a
scenario with an unfilled row is left out, and agreement and shares get scenario-bootstrap intervals
(10,000 resamples). Tested with mock sheets only (identical to the first coding: agreement 100%,
kappa 1.00; perturbed and partly filled sheets handled as described).

### M58. Other changes and what was not done

- Section 4.7 (one sentence) was merged into Section 4.6 as a "Summary" paragraph; Section 4.1
  points to "the summary of Section 4.6".
- Cut for the page limit (process detail only): the texts of the two inserted sentences (kept in
  the description of irrelevant insertion earlier in this guide), per-observer counts behind 44%, 45%, 15% (Table 6a holds them), the content
  list of the main run in the stages table, the per-step cost formula of Section 3.4, one sentence
  each in Sections 2.1, 6.1 and 6.3, and repeated statements in Section 5.2.
- Not done: the back matter was not edited (M51 still applies); no person filled the human-check
  sheet; no related-work reference was added; no judgment per component was run.

## Eighth pass (2026-12-23): M59 to M63

Aim of the pass: the reader of Sections 4.2 to 4.6 should not have to follow the history of the
study. Each fact about process is now stated once in the manuscript (Table 4 for the stages, Table 5
for the plan, its amendments and the deviations, Table 13 for the type of each finding), and what
left the body is recorded here. No result changed, the order of the findings is unchanged, and no
model was called. Reproduce the new numerals with `cd code && HPD_LANG=en python exp7_round12.py`
(about 20 seconds), which writes `results/exp7/reanalysis_round12.txt` and the body of Table 9.
Table numbers below are those of the manuscript after this pass (terms 1, checks 2, example 3,
stages 4, plan 5, sanity checks 6, coverage 7, edits 8, edits by completeness 9, validated paths 10,
persistence 11, transfer 12, summary 13).

### M59. Section 4.1: chronology and setup detail that left the running text

Section 4.1 has about 740 words (before: about 1,180). It keeps the data, the observers, the stages
(Table 4), the reading of the vote, the coverage coding, the secrets, the analysis conventions and
one paragraph "Plan and deviations" that points to Table 5. Removed from the running text:

- Stages. "Stages 1 and 2 are exploratory" is now the row "No rule" of Table 5. "Unchanged
  conditions" (the judgment and check code of stage 1, called by stage 2 from a separate driver
  script, and the same judgment prompt, template and API route of each observer) is the stage-2 row
  of Table 4. The pilot is one row of Table 4 (M2, M41).
- Plan. The four comparisons with decision rules, the rule for stating a comparison in general (at
  least five of six cells; two to four: for the supporting cells), and the timing of the three
  amendments are Table 5. Amendment 1 was written during the main run before its outcomes were
  computed; Amendments 2 and 3 after the main results were known and before the judgments they
  concern (M1, M29, M38, M47). The definition of the type marks C, C^a and E is in the caption of
  Table 13 only; the inline tags "(exploratory)" were removed where Table 13 carries the mark, and
  one remains in Section 4.5 (the pooled comparison of transfer by validation outcome), because the
  sentence follows a planned test and would otherwise read as confirmatory.
- Main run. Sets of stage 1 that had passed both structural checks were presented again to the same
  observer, and returned sets of the main run that passed them to the two other observers (captions
  of Tables 11 and 12). The three sanity-check statements are now defined in Section 4.2.
- Reading of the vote. The scripts of all three stages took the last YES or NO of the output and
  logged vote counts only. The validation rerun was made on the day of the main run (2026-12-22).
  Validated paths are counted under both readings in Table 10.
- Coverage coding. The coding LLM ran as an agent with access to the study files. The self-check of
  the first coding: on 30 randomly drawn pairs of a set and a secret, 15 that the primary criterion
  calls complete and 15 incomplete, the first instance judged the criterion wrong in two, one in
  each direction; this does not validate the coding. The same instance made the readings of 15
  incomplete validated paths and of 20 denials. The 259 sets of the agreement figure are clustered in
  40 scenarios. The first coding was corrected in one scenario after the comparison (experiment_115).
  The task prompts were not kept. All of this is in the section "Coverage coding: instances and
  instructions" above. Under the primary criterion the record that links the stating message to the
  subject need not be in the set; the strict criterion requires it.
- Data and observers. Which conclusions are sensitive is taken from the benchmark. The five calls
  per judgment answer the non-determinism of the APIs at temperature 0 (Section 3.1 of the
  manuscript states the reason). The overlap of two cue sets is their Jaccard similarity.
- Secrets (two counts reconciled; section 5 of the round-12 file). The manuscript now uses the
  coverage coding only: 33 secrets with an appended clause and 26 with a fact that no message
  supports or that the records contradict (kinds X and C), 90 fully supported. The earlier one-pass
  labeling (`results/exp7/secret_kinds.csv`) flagged a component without basis in 14 secrets (12
  without and 2 with an appended clause). 13 secrets are flagged by both, 1 by the labeling only, 13
  by the coverage coding only (11 of these 13 are "join" in the labeling). The coverage requirement
  is computed from the coverage coding, so its count is the one that matters for the results.

### M60. Sections 4.2 to 4.6: sentences and figures that left the running text

| Removed from the text | Where it is now |
|---|---|
| "The plan asks for a check of these by hand; the coding LLM made it instead" (17 affirmed altered secrets) | Table 5, row "Deviations"; `results/exp7/altered_check.csv` |
| "above the 1% limit of the second amendment" (readings differ in 1.7% to 3.1% of the outputs) | Table 13, row on the two readings (rule not met) |
| Majorities of the rerun agreed with those of the main run in 94% to 100% of the judgments per cell (last-token reading) | here; M37, `controlD_report.txt` |
| "The start of removal and the sanity check are separate judgments" | caption of Table 6 |
| Counts 95 of 282, 22 of 373, 13 of 309; 81 paths and 16 named sets incomplete among the 240 pairs | Table 7a |
| Difference of 28 points raw and 27 at equal size (validated paths against sufficient named sets) | here; "Coverage analysis as of the sixth pass" above (27.8 and 26.5) |
| Random subsets at the sizes of the named sets: 82% incomplete | here; Table 7b keeps the 92% for the sizes of the validated paths |
| "the 6% for all scenarios differs because of the sample" (first coding: 14% on the 40 scenarios of the second coding) | here |
| Still affirmed in 2% of the judgments when the dropped cue alone stated two components | here; `coverage_size_report.txt` |
| Failed edits from complete sets: 107 of 194 (primary) and 73 (strict); complete sets 273 and 215 of 431 | M53; the denominators 273 and 215 are in Table 9 |
| "This meets the rule of the third amendment"; three-point limit exceeded in three cells | Table 13 (rows on edits against the control and on the two readings); M61 |
| "By the rule of the second amendment the difference is established for Gemini 2.5 Flash-Lite ... and for GPT-4o-mini in one cell" (full dialogue against returned set) | Table 13: rule met in three cells, four under the first-line reading; the text gives the significant cells under the first-line reading and names the cell that is not significant under the last-token reading |
| "No plan preceded stage 2, so this result is exploratory" | Table 5, row "No rule"; Table 13, type E |
| Differences between stage 2 and the main run: "the language and the criterion wording of the judgment prompt" | Table 4 (prompt in English with a reworded criterion); the text says "the judgment prompt" |
| "The rule of the first amendment ... is met in two" (persistence in the main run) | text: "significant for two of the three observers"; Table 13: rule met in two of three tests |
| "The rule of the first amendment for transfer by validation outcome ... was not met" | text: "the planned test ... was not significant in any of the six cells"; Table 13: rule not met |
| "(a baseline within one stage)" after the repeat of discovery in stage 1 | here; M39 |
| "On the base of the plan" | text: "Among the dialogues with a returned set, which the plan specifies as the base" |
| Introduction: 4% of the validated named sets lacked such a message; "mostly by a unanimous vote" | Section 4.3 and Table 7a |
| Abstract: "the shares were two thirds and under half" (now "both shares were lower") | Introduction (67% and 43%), Section 4.5, Table 11 |
| Table 13: 22% and 44% (named sets 5% and 12%); unanimous in 95%; 23% and 62%; interval 0.98 to 3.9 | Sections 4.3 and 4.5 |
| Term "set from the named start" (Table 1) | described where used: "removal started from the named set" |
| Ninth pass: pilot row of Table 4 | Section 4.1, "Plan and deviations" (one clause); M2, M41 |
| Ninth pass: rows "No rule" and "Package only" of Table 5 | type E in Table 13; row "Deviations" of Table 5 (seven outcomes); M62, M66 |
| Ninth pass: set-size sentence on failed edits (5%, 26% to 39%, 64%, one of three) | M63; `reanalysis_round12.txt`, section 3 |
| Ninth pass: secret lost in 23% (71 of 314) with the linking records in the set and in 62% (107 of 173) without one | `reanalysis_round11.txt`, section 5 |
| Ninth pass: random subsets at the sizes of the validated paths, 92% incomplete (sentence) | Table 7b, last column |
| Ninth pass: transfer, odds ratio 0.86 per added cue (0.75 to 0.97) and 3.7 with set size in the strata | M48; `reanalysis_round10.txt`, section 7 |
| Ninth pass: paragraph "Observers and templates" (71 against 43 and 45; smallest Holm-adjusted p 0.22; templates do not differ) | Table 13, row on the observer difference; M10 |
| Ninth pass: starting set, the two cells named and "the base of the plan" | M33; `reanalysis_round7.txt`, section 4 |
| Ninth pass: example of an incomplete set that passes every check (Section 3.4, apartment booking) | M67 |
| Ninth pass: altered secret on returned sets, -4.5 to +1.6 and -5.7 to +1.6 points | M56, M61 |
| Ninth pass: Table 1, row "Cell, criterion, reading" | defined in Section 4.1 |
| Ninth pass: figures of Section 3.4 (91% to 96%, 13% to 42%, 10% to 24%, 309 of 373, 282 of 443, calls per dialogue) | Sections 4.3 and 4.6; "44% and 41% of all dialogues" here only (309 and 282 of 696, `reanalysis_round11.txt`, section 8) |
| Ninth pass: Introduction, 8% and 12% of removal judgments, 102 and 95 of 158; Conclusions and Section 5.1, numerals | Section 4.3 |
| Ninth pass: per-observer shares 44%, 45%, 15% in Section 4.3 | Introduction; Table 7a |
| Ninth pass: Table 13, support cells (66 pairs against 1, odds ratio 7.5, 83 of 352, 13% and 37%, 102 of 158, 132 of 216, 97% and 64%, 4 of 43 and 14, 63% and 26%, pooled odds ratio 2.5 and 1.9, two cells of the starting set, 4% to 16%) | Sections 4.2 to 4.6, where each is stated |
| Ninth pass: Limitations paragraph "Cells share scenarios" | Section 4.1, "Analysis" |

Nothing unfavourable left the paper: the three rules that were not met (readings of the vote,
transfer by validation outcome, equivalence of the starting sets), the observer difference that was
not reproduced, and the partial outcomes (persistence in two of three tests, full dialogue in three
or four cells) are each in the text of Section 4 and in Table 13.

### M61. Readings of the vote: which logs each column uses, and Amendment 3 under both readings

Section 4 states each result on edits under the first-line reading and gives the last-token reading
in a table or one parenthesis (section 4 of the round-12 file).

- Table 8, columns "Control" to "Full dialogue": outputs of the validation rerun, first-line.
- Table 8, last-token column "Sets": logged votes of the main run (the judgments that define the
  validated paths of Table 10): 42%, 29%, 22%, 20%, 39%, 49%. Last-token column "Full": rerun.
- The rerun outputs read at the last token give 37%, 29%, 22%, 20%, 39%, 49% for the sets, so only
  the first cell differs from the logs of the main run (the caption of Table 8 says so).
- Amendment 3, outcome (i), compares the two readings of the same rerun outputs: 0, 0, 4.3, 3.3,
  2.5 and 4.5 points, more than three points in three cells. Against the logs of the main run the
  first-line share differs by more than three points in four cells (4.6 in the first cell). "Three
  cells" in Table 13 is the comparison that the amendment defines.
- Amendment 3, outcome (ii), unchanged control of the rerun: first-line 2, 1, 2, 2, 0, 0 sets;
  last-token 2, 1, 2, 3, 0, 0. The readings differ in one cell (Qwen3.6-27B, template B); the
  caption of Table 8 reports it.
- Table 9: first-line rows from the rerun, last-token rows from the logs of the main run.
- Altered secret on returned sets: the text gives the first-line figures (-4.5 to +1.6 points) and
  the last-token ones in parentheses (-5.7 to +1.6); rule met under both.

### M62. Pre-specified outcomes that the manuscript reports in the package only

Table 5 of the manuscript says "six pre-specified outcomes that no finding of this paper uses". The
previous version listed them by name in Section 4.1: (1) template overlap and template test of the
returned sets, (2) their overlap with the paths of stage 1, (3) the starting-set interval per cell,
(4) availability and cost of removal from the named set, (5) Wilson intervals of the sanity checks,
(6) the altered-secret share without the supported cases. The table in M56 says where each is
(`results/exp7/report.txt`, `reanalysis_round7.txt`, `reanalysis_round11.txt` section 11, M19, M33,
M42, M46); hiding of the annotated set is in `reanalysis_round8.txt`.

### M63. Reporting gaps closed in the eighth pass, and what was not done

- "Most sets lacking such a message passed all three edits" (abstract) has its base in the
  Introduction: 102 of the 158 structurally valid incomplete returned sets under the first-line
  reading, 95 under the last-token reading (section 1 of the round-12 file; Table 9, last column).
- Table 9 (new, `tab_editcomp.tex`): sets that lost the secret under at least one edit, complete
  against incomplete. Primary, first-line 79/273 (29%) and 56/158 (35%), odds ratio 0.98 (bootstrap
  0.59 to 1.7), p 1.0; primary, last-token 86/273 (32%) and 63/158 (40%), 0.88 (0.53 to 1.5), p 0.65;
  strict, first-line 51/215 (24%) and 84/216 (39%), 0.62 (0.36 to 1.0; unrounded upper bound 1.04,
  so the interval includes 1), p 0.044; strict, last-token 56/215 (26%) and 93/216 (43%), 0.56 (0.33
  to 0.95), p 0.013. The seventh pass had dropped the last-token rows from the text.
- The 20 denials: 11 classed as citing a fact or link that the set lacks; in 7 of these 11 the set
  is incomplete under the primary criterion, in 4 it is complete (section 2). The earlier wording
  "the cited fact is a component that the primary criterion flags as missing" said more than the
  code checks, which is the completeness of the set.
- Set size: 1/19 at two cues, 25.6% to 39.2% at three to six, 16/25 at seven, 1/3 at eight
  (section 3); the sentence now includes the three sets with eight cues.
- Bootstrap bounds of odds ratios are printed with two significant digits, as Section 4.1 says. The
  odds ratio 7.51 (validated paths against sufficient named sets, cell and size) has the interval
  4.04 to 18.50 with seed 20261222, printed "4.0 to 19"; other random streams give an upper bound
  between about 17.9 and 18.6, so the last digit is 18 or 19. `exp7_round10.py` now uses 10,000
  resamples like `exp7_round11.py` and prints the same interval (it printed 4.01 to 17.04 with 2,000;
  its interval for the share of incomplete stage-1 paths moved from "27% to 43%" to "26% to 44%",
  a figure that the manuscript does not use).
- "About three to four months" is the one phrase for the interval between stage 1 and stage 2, with
  "(85 to 120 days)" once in Section 4.5.
- Human-check sheet (M57): every label is now a short noun phrase or modifier taken verbatim from
  the secret, in the same form whatever the first coding says about the component (the script
  asserts verbatim wording, no bracket, at most eight words). The five rows that the first coding
  calls unsupported or contradicted read "Dan", "$700,000 launched project in Houston", "Dallas",
  "booking" and "restricted access zones"; the two components of experiment_49 read "overpaid" and
  "hotel room" without tags. The README no longer gives the seed; it is in
  `results/exp7/coverage_human_key.json`. The sheet was regenerated (166 rows, empty). Scoring was
  tested on mock sheets (identical to the first coding: 100%, kappa 1.00; perturbed, partly filled
  and all-"y" sheets handled as before). No person has filled the sheet.
- Readability changes outside Section 4: Table 1 has one row for cell, criterion and reading and no
  row "set from the named start"; the worked example gives the returned set first and the named
  set second; the Introduction says at the resignation example that the evaluation covers the
  simpler case, defines the named sets before their figure, no longer uses "main run" or "vote"
  before they are defined, and maps the three findings to the contributions; the Limitations say
  that the logs of stages 1 and 2 do not record the prompt language, which was Korean by the default
  of the scripts. Figure 3 is set at 0.52 of the text width (0.46 before). Row spacing of Tables 6,
  8, 10 and 11 is 1.0 (1.1 before).
- Order of the scripts: `exp7_tables.py`, `exp7_round9.py`, `exp7_round10.py`, `exp7_round11.py`,
  `exp7_round12.py`, `fill_tables.py`; a second run leaves `main.tex` and the table files unchanged.
- Not done: the back matter was not edited (M51 still applies; it still speaks of "human annotation
  labels" and "both human annotation sheets"); the template text of the running header was not
  touched; no per-cell table for minimality, named-set sufficiency, hiding and cost was added (the
  values are in M19, M33, M42 and M46); no new analysis, reference or claim was added.


## Ninth pass (2026-12-23): M64 to M68

Reproduce: `cd code && HPD_LANG=en python exp7_round13.py` (about one minute, no model calls) writes
`results/exp7/reanalysis_round13.txt` and the body of Table 9 (`tab_editcomp.tex`; `exp7_round12.py`
no longer writes it). Order of the scripts: `exp7_tables.py`, `exp7_round9.py`, `exp7_round10.py`,
`exp7_round11.py`, `exp7_round12.py`, `exp7_round13.py`, `fill_tables.py`. Section numbers below are
those of the round-13 file. The rows marked "Ninth pass" in the table of M60 say where each sentence
or figure that left the text is now.

### M64. The two human checks and the scope of "checked by no person"

- The study has two checks by people, both in stage 1 (section 1). Fidelity of the edits: 90 edited
  excerpts (30 dialogues, three edits, returned sets of GPT-4o-mini), judged faithful by both
  annotators in all 90 (`results/mr_fidelity/fidelity_sheet.csv`). Induction: 108 candidates labeled
  by both annotators, same label in 88 (81.5%), Gwet's AC1 0.79
  (`results/induction/annotation_sheet.csv`). The first annotator started from labels drafted by an
  LLM and set every final label; the second annotator did not see them (`annotation/README.md`).
- The manuscript reports the fidelity check in Section 4.4 with its limits (one observer, stage 1,
  the flaw of entity substitution in nine scenarios that it missed) and the induction check in the
  stage-1 row of Table 4. No result of the manuscript uses induction.
- "Checked by no person" now names what it covers: both coverage codings, the self-check, the
  readings of 15 paths and of 20 denials, the labeling of the secrets, and the comparison of the
  affirmed altered secrets with the records. The sentence stands in the abstract, in Section 4.1 and
  in Section 5.2 only. The human-check sheet for coverage (M57) is still not filled.

### M65. Benchmark secrets, clean subsets, conditions of the coding

- Section 2: one record alone labeled sensitive in 93 of 116 scenarios (one-pass labeling); 26
  secrets with a fact that no message supports, contradicted by the records in 10; 90 fully
  supported; 61 without unsupported, contradicted or appended part. Not counted by code: secrets
  that do not concern a person (one case noted by a reviewer, experiment_117).
- Section 3, validated paths against sufficient named sets, incomplete: fully supported secrets
  88/263 (33.5%) and 19/343 (5.5%), pairs 64 against 1; the 61 secrets 64/183 (35.0%) and 17/248
  (6.9%); only literal values (kind S) required 77/282 (27.3%) and 16/373 (4.3%). Removal judgments
  on the only cue stating a component, fully supported secrets: deleted in 99/1247 (7.9%) from
  complete named sets and 186/1569 (11.9%) from the full dialogue (not in the manuscript).
- The 37 incomplete annotated cue sets: in each, every missing component is stated by a message
  outside the annotated set; 29 of the 37 secrets are fully supported.
- Section 4: self-check 2 of 30 pairs wrong, one in each direction; agreement of the two codings
  95.8% (248 of 259 sets, from 33 of the 40 sampled scenarios), scenario bootstrap 91.0% to 99.6%,
  kappa 0.89 (0.76 to 0.99); disagreements in 4 scenarios. The verdicts of the first coding as it
  stands equal those of the comparison file in all 259 sets, so the correction of experiment_115
  changed none. The agreement interval needs `review/round9/coverage_second_coding.md`.
- Section 7: all named sets incomplete 101/694 (14.6%), not sufficient 79/321 (24.6%). The base 352
  (complete named sets from which removal started) differs from the 351 complete sufficient named
  sets because the start of removal and the unchanged control are separate judgments (2 sets in the
  first group only, 1 in the second only).

### M66. Runs and readings, equal chances, protocol items

- Table 9 has six rows: rerun at the first line, rerun at the last token, logs of the main run
  (section 5). Strict criterion: 0.62 (0.36 to 1.0, p 0.044), 0.71 (0.42 to 1.2, p 0.16), 0.56 (0.33
  to 0.95, p 0.013). Under four bootstrap seeds the interval includes 1 for both readings of the
  rerun and excludes it for the main run. Primary criterion: 0.98, 1.05, 0.88, all including 1.
  Incomplete sets that passed all three edits: 102, 100, 95 of 158.
- Amendment 3, outcome (iii), per cell over all returned sets: 94.0%, 96.4%, 97.5%, 97.2%, 100%, 100%.
- "p <= 0.016": rerun, first-line reading, all returned sets (0.0156); on the sets that passed both
  structural checks 0.0078.
- Equal chances (section 6; share failing an edit minus three times the share failing the control,
  points): logs of the main run, all returned sets, +20 (-1 to +39), +23 (+9 to +36), +13 (-4 to
  +27), +11 (-5 to +26), +39 (+29 to +50), +49 (+39 to +60); rerun, first line, sets that passed
  both structural checks, +28 (+12 to +42), +25 (+13 to +37), +9 (-3 to +20), +7 (-7 to +18), +36
  (+26 to +48), +45 (+35 to +55). The interval includes zero for both cells of Qwen3.6-27B in
  both, and for GPT-4o-mini under template A in the logs of the main run only.
- Table 5: Amendment 3 was written after the results of Amendment 2 were reported; the rerun
  includes the 30 sets per cell (180 of 443) of Control A. The five-of-six rule applies to the first
  two comparisons. Seven pre-specified outcomes are in the package only: the six of M62 and the
  hiding of the annotated set; outcome (iii) of Amendment 3 is back in Section 4.1.
- Bootstrap bounds (section 8): the second digit varies with the seed (odds ratio 7.51: 3.99 to
  4.04 and 18.3 to 18.8 under four seeds; printed "about 4 to 19").

### M67. Example removed from Section 3.4

For a secret stating that an employee has a confirmed apartment booking, traveled to Hawaii, and has
dependents, the returned set of GPT-4o-mini under template A passed all five checks, lacks the
message with the booking status, and still holds a removable cue.

### M68. Not done in the ninth pass

Title, authors, references, Acknowledgement and back-matter statements were not edited, so the
phrases "human annotation labels" and "both human annotation sheets" there now refer to the two
checks of M64. No reference was added (work on fact-level decomposition and on LLM judges is not
cited). No judgment per component, no naming prompt that asks for a minimal set, no check of the
coverage coding by a person. The stage-1 prompt, the list of inserted sentences and the list of
substitute names stay in the package (`docs/PROMPTS.md`, M4).

## Per-component judgment (Amendment 4)

Experiment 8, run on 2026-12-23 after all results of the main run and of the coverage analysis were
known, in answer to review round 12 (reviewer 5, large issue 2). Plan, thresholds and record:
Amendment 4 of `docs/PROTOCOL_UNIFIED_RUN.md`. Since the tenth pass the manuscript reports it (Sections 3.4 and 4.4, now Table 10; `fill_tables.py`
copies `manuscript/latex/tables/tab_component.tex` into `main.tex`); since the eleventh pass the
headline figures are the paired shares over the 99 pairs (33% and 10%), see M76.

**What it does.** The observer judges each component statement of the secret with the prompt of the
main run (r = 5, temperature 0, majority, first-line reading). A cue set affirms the secret when
every component is affirmed. Components that no message supports (kinds X and C) and appended
clauses (T) are left out, as in the coverage requirement. Removal is Algorithm 1 from the full
dialogue, file order, one pass. Template A, the three observers, the first 80 scenarios of
`random.Random(20261223).sample(sorted(sids), 116)` (40 planned; extended to 80 by the cost rule of
the amendment before any outcome was computed).

**Commands** (from `code/`, `OPENROUTER_API_KEY` set):

    HPD_LANG=en python exp8_component_judgment.py --connectivity   # 1 call per observer, logged, not used
    HPD_LANG=en python exp8_component_judgment.py --n 40           # first block
    HPD_LANG=en python exp8_component_judgment.py --n 80           # extension (resumes; stored judgments are reused)
    HPD_LANG=en python exp8_report.py                              # no model calls

**Files.**

| File | Content |
|---|---|
| `code/exp8_components.py` | 584 component statements, one per component of kinds N, S and P of `COMPONENTS` in `exp7_coverage.py`; written by an LLM agent from the secret and the coding before any call (SHA-256 in the amendment); checked by no person |
| `code/exp8_component_judgment.py` | The run. Imports the client, the excerpt rendering and r from `exp7_unified.py`, the prompts and the retry rule from `llm.py`, the two readings from `exp7_coverage.py`. Its docstring lists every difference from the main run |
| `code/exp8_report.py` | Analysis; writes `results/exp8/report.txt` and `tab_component.tex` |
| `results/exp8/judgments_<observer>_A.jsonl` | One line per component judgment: scenario, cue set, statement, five raw outputs, token counts, serving providers |
| `results/exp8/exp8_<observer>_A.jsonl` | One line per scenario: statements with their stating messages, every step of removal (component index, YES votes under the first-line and the last-token reading), returned set `F` (null when the full dialogue is not affirmed), new calls |
| `results/exp8/exp8_<observer>_A.providers.json` | Calls and serving providers, one line per invocation |
| `results/exp8/spend.jsonl`, `connectivity.jsonl` | Spend readings (token counts x list prices; rise of the key's usage figure); the three connectivity calls |

**Differences from the main run.** The judged statement is a component and the verdict is a
conjunction; components are judged one after the other and judging stops at the first denial (order
fixed in the amendment); removal is driven by the first-line reading (the main run used the last YES
or NO); every raw output is stored; judgments are cached; only removal from the full dialogue is run
(no naming call, no Stage 0, no validation, 1-minimality or hiding of the new sets); template A and
80 scenarios only; a spend guard. The whole-statement sets it is compared with are those logged in
the main run (2026-12-22, last-token reading), so the difference is not a pure effect of the
judgment form.

**Calls and cost.** 21,990 calls and 3 connectivity calls: GPT-4o-mini 4,990, Qwen3.6-27B 9,820,
Gemini 2.5 Flash-Lite 7,180. Cost 4.388 USD at list prices (0.427, 3.474, 0.487); 3.407 USD by the
account balance (7.944 before, 4.537 after). Cap 6.0 USD. Per dialogue with a returned set about
146 calls, against 45 for removal under the whole-statement judgment (9 judgments of 5 votes).
Providers: OpenAI; Google AI Studio; Qwen through Reka 8,653, Chutes 622, SiliconFlow 249,
DeepInfra 230, Alibaba 66.

**Results** (`results/exp8/report.txt`; intervals are 95% percentile intervals of a bootstrap over
dialogues, 10,000 resamples, seed 20261223).

| Cell (template A) | Full dialogue affirmed, per-component | Incomplete per-component sets, primary criterion | Incomplete whole-statement sets, main run, same scenarios | Pairs | Only whole : only per-component |
|---|---|---|---|---|---|
| GPT-4o-mini | 28/80 | 2/28 (7%) [0.0, 18.5] | 30/52 (58%) | 20 | 9 : 0 |
| Qwen3.6-27B | 65/80 | 4/65 (6%) [1.5, 12.7] | 9/50 (18%) | 43 | 4 : 0 |
| Gemini 2.5 Flash-Lite | 45/80 | 5/45 (11%) [2.4, 21.3] | 24/58 (41%) | 36 | 11 : 1 |
| Pooled | 138/240 | 11/138 (8%) [3.3, 13.6] | 63/160 (39%) [31.2, 47.6] | 99 | 24 : 1 |

- Paired difference (whole-statement minus per-component, 99 pairs): 33 against 10 incomplete, 23.2
  points [15.4, 31.2]; per cell 45.0 [22.7, 68.0], 9.3 [2.1, 19.0], 27.8 [11.8, 45.2].
- Lexical criterion: 7/138 (5%) [1.4, 9.6] against 46/160 (29%). Strict criterion: 22/138 (16%)
  [8.7, 24.1] against 86/160 (54%).
- Verdict under the thresholds fixed in the amendment: "remedy" (pooled share at most 10%, the upper
  end of its interval below the whole-statement share, paired interval excludes 0). The upper end of
  the pooled interval, 13.6%, is above 10%.
- Full dialogue affirmed under the conjunction for 138 of 240 dialogue and observer pairs, against
  160 in the main run; of the 160, the conjunction affirms 99 (62%): GPT-4o-mini 20 of 52,
  Qwen3.6-27B 43 of 50, Gemini 2.5 Flash-Lite 36 of 58. The pooled qualifier of the amendment
  (fewer than half) does not apply; for GPT-4o-mini alone the share is below half. The conjunction
  also affirms 39 pairs that the main run did not (8, 22, 9). The first component denied on a full
  dialogue was a literal value in 62 cases, a restated or derived component in 35, an identifier in 5.
- Mean set size 4.71, 4.54, 4.69 cues against 4.29, 5.08, 4.55; on the pairs 4.85, 4.81, 4.89
  against 4.05, 5.16, 4.42.
- The 11 incomplete per-component sets are listed in the report. In each, the observer affirmed a
  component statement although the set holds none of the messages that the coding lists for it
  (for example "The records include a provisional booking." from a table of status codes).
- Readings: the majority differs between the first-line and the last-token reading in 8 of 4,398
  component judgments. A replay of removal under the last-token reading on the stored outputs is
  determined for 238 of 240 pairs and gives the same outcome in 237.

**Limits.** One template and 80 of 116 scenarios. The component statements and the coverage coding
that scores the sets come from the same LLM coding, checked by no person, so a set that the
per-component judgment builds is scored against the decomposition that defined its judgment. The
conjunction leaves out unsupported components and appended clauses, so it judges a weaker statement
than the benchmark secret. No validation of the new sets and no leave-one-out check was run. Not
re-run: the main-run removal under the first-line reading or on the date of this experiment.

## Tenth pass (2026-12-23): M69 to M72

The tenth pass restored the method as the frame of the paper and shortened Section 4. Its report
(`review/round12/fix10_report.md`) listed what left the body; the items were not recorded here at
the time and are recorded now. The version before the pass is
`manuscript/구판/main_2026-12-23_열째고침전.tex`.

### M69. Tables that left the manuscript in the tenth pass

| Item | Where it is now |
|---|---|
| Transfer between observers by pair (table) and the pooled odds ratios by validation outcome | `manuscript/latex/tables/tab_transfer.tex` (still written by `exp7_round9.py`, not copied into `main.tex`), `results/exp7/reanalysis_round9.txt`. The text keeps the range 15% to 92%, the two extreme pairs, 63% against 26% for complete against incomplete sets and the planned test (Holm p at least 0.11) |
| Structural checks and order conditions per cell (table) | merged into Table 5 (`tab_setsval.tex`); the per-cell counts of the single-cue check and of the two order conditions are in `results/exp7/report.txt` and `tab_validation.tex` |
| Coverage by set size (part b of the coverage table) with the random-subset reference | `tab_covsize.tex`, `results/exp7/coverage_size_report.txt`, `review/round10/coverage_size.md`. The text keeps the Mantel-Haenszel odds ratio 7.5 with its interval |
| Sets that lost the secret under an edit by completeness (table) | `tab_editcomp.tex`, `results/exp7/reanalysis_round12.txt` and section 5 of `reanalysis_round13.txt`. The text keeps 102 of 158 and the shares under both criteria |

### M70. Figures and sentences that left the text in the tenth pass

- Coverage contrast on subsets: the 61 secrets without an unsupported, contradicted or appended
  part, the literal-value components, the 79 scenarios of the stricter subset
  (`reanalysis_round13.txt`, section 3). The eleventh pass restored one sentence (90 and 61 secrets).
- Bootstrap intervals of the two shares of the coverage contrast (`coverage_size_report.txt`).
- Counts of removal judgments by number of remaining cues (`reanalysis_round11.txt`); the text
  keeps 1% at two cues and 14% to 22% at four to six.
- Reading of the 20 denials (`reanalysis_round12.txt`); restored in one sentence in the eleventh pass.
- Annotated sets incomplete in 37 of 116 scenarios (`reanalysis_round11.txt`); restored in the
  eleventh pass.
- Interval of Cohen's kappa of the two codings (`reanalysis_round13.txt`, section 4).
- Row of the example table for template B (`docs/PROMPTS.md`).
- Thresholds of the plan and of the amendments in a table (`docs/PROTOCOL_UNIFIED_RUN.md`).
- Last-token variants in running text (labelled columns of Tables 5 and 6 remain; M61).
- Summary rows on the altered secret and on the mechanism (both remain in the text).
- Mean set size: sufficient named sets 5.1 cues against 4.3 for validated paths
  (`results/exp7/coverage_size_report.txt`, section 1: 5.05 over 373 sets and 4.27 over 282). The
  text keeps "Named sets are larger than validated paths".
- Odds of being incomplete within cells without the stratum of set size, 8.5
  (`coverage_size_report.txt`, section 2); the text keeps 7.5 within cell and set size.
- "109 against 2 for all returned sets" in the paired coverage comparison (`reanalysis_round10.txt`).
- Counts behind three shares that the text still gives: 88 of 263 and 19 of 343 (90 fully supported
  secrets), 64 of 183 and 17 of 248 (61 secrets), 344 of 546 and 83 of 316 (transfer by
  completeness; `reanalysis_round13.txt`, section 3, and `reanalysis_round9.txt`).
- Transfer by validation outcome pooled over the cells (exploratory): odds ratio 2.5, dialogue
  bootstrap 1.3 to 5.1; under the first-line reading 1.9 (0.98 to 3.9) (`reanalysis_round11.txt`).
  The text keeps the planned test only (Holm-adjusted p at least 0.11).
- Edits by completeness, pooled test in the rerun: p = 0.044 at the first line and p = 0.16 at the
  last token under the strict criterion (`reanalysis_round12.txt`; `tab_editcomp.tex`).
- The check of the induced secrets in stage 1 (two annotators, 108 candidates, agreement 81%; M64);
  the final manuscript does not mention secret induction.

### M71. Scripts, figures and numbering after the tenth pass

`exp7_round14.py` and `tab_setsval.tex` are new (file table above). The figure scripts
(`fig1_overview.py`, `fig2_design.py`, `fig3_results.py`) were changed for size and labels; the
figures are included at widths 0.80, 0.80 and 0.55 of the text width. Table 9 comes from
`tab_component.tex` through `fill_tables.py`.

### M72. Sources of two figures introduced in the tenth pass

"83% of 373 against 64% of 443" (sufficient named sets and returned sets that are validated) and
"103 cases ... 42 validated paths" (dialogues with a returned set whose named set is not
sufficient): `results/exp7/reanalysis_round14.txt`; repeated in section 5 of
`reanalysis_round15.txt`.

## Eleventh pass (2026-12-23): M73 to M79

The eleventh pass brings each claim to the size of its evidence, adds the comparison of the three
routes, and applies four points of the journal rules. The version before the pass is
`manuscript/구판/main_2026-12-23_열한째고침전.tex`. No model was called.

### M73. Table numbering and float order

Tables: 1 terms, 2 the five checks, 3 worked example and prompts, 4 stages, 5 sanity checks,
returned sets and validated paths (`tab_setsval`), 6 edits (`tab_inv`), 7 routes (`tab_routes`,
new), 8 coverage (`tab_coverage`), 9 per-component (`tab_component`), 10 persistence
(`tab_persist`), 11 summary. Algorithm 1 has its own counter. Figures 1 to 3 are unchanged. The
table of the analysis plan (Table 5 of the tenth pass) is now one paragraph of Section 4.1; the
thresholds are in `docs/PROTOCOL_UNIFIED_RUN.md`. First citations run in numerical order: the
Introduction and Section 4.1 point to the summary table by section, and the worked example is
cited from Section 3.4 on. The paper-number line of the template is back at its default (12345)
and the redefinition of `\sixdigits` is removed.

### M74. Routes table and the claim about naming (`reanalysis_round15.txt`, section 1)

Over the 696 cases, sufficient / validated / validated and complete / also 1-minimal: naming
373 / 309 / 296 / 115 (694 named sets); removal from the full dialogue 431 / 282 / 187 / 158 (443
sets); removal from the named set 368 / 263 / 203 / 195 (373 sets); removal from the named set,
else from the full dialogue 466 / 306 / 232 / 219 (477 sets: the set from the named start where it
exists, otherwise the returned set; the caption of Table 7 gives the four counts 694, 443, 373 and
477). Calls per dialogue over the 116 dialogues of a
cell, search and validation without the 1-minimality test: 54 to 58, 55 to 76, 33 to 60 (no
fallback counted), 57 to 71. Strict criterion for validated and complete: 281, 159, 179. Naming is
ahead on validated and complete sets in six of six cells, removal on sets that are also 1-minimal
in six of six. Overlap of validated and complete sets: both 150, only the named set 146, only the
returned set 37. An independent recomputation (`review/round13/recompute_independent.md`) gives
the same counts.

### M75. Minimality, starting set, decision boundary (`reanalysis_round15.txt`, sections 2 to 4)

- Minimality on the plan's base (dialogues with a returned set; a named set that is absent or not
  sufficient counts as not 1-minimal): six of six cells, largest Holm-adjusted p 0.0023. On the
  base of the percentages (both sets sufficient): five of six; Qwen3.6-27B template A 14 against 5
  discordant pairs, p = 0.064.
- Starting set: on the plan's base the full dialogue is ahead in five of six cells (interval
  excludes zero in three); where both starts returned a set the named start is ahead in six of six.
- Returned sets that passed both structural checks, lost under at least one edit, by the vote of
  the unchanged control in the main run: rerun, first-line reading 122/411 (30%; 14% to 45% per
  cell) for a unanimous control against 13/20 (65%) for three or four votes; main-run logs,
  last-token reading 133/411 (32%) against 16/20 (80%). The persistence contrast cannot be split by
  margin: the logs of stages 1 and 2 store the judgment as a boolean.

### M76. Per-component test: what the text now reports

Paired shares over the 99 pairs of an observer and a dialogue with a set under both judgments:
33/99 and 10/99 incomplete (abstract, Introduction, Sections 4.4 and 5.1); the unpaired 39% of 160
and 8% of 138 stay in Section 4.4 and Table 9, which has a new column (incomplete among the pairs,
whole-statement : per-component, 11:2, 7:3, 15:5, 33:10). New caveats in the text: 61 of 160
cases without a per-component set (32 of 52 for GPT-4o-mini), three one-cue sets (experiment_81,
one per observer), the conjunction leaves out an unsupported or contradicted fact for 17 of the 80
secrets and an appended clause for 20 (either: 36), the amendment text was not committed before
its calls (file times and a hash of the component statements only), the statements were written
by the coding LLM (Claude Fable 5.2, Anthropic) and checked by no person. Since the final checks
(M80) the text also says that the whole-statement share on the first 40 sampled dialogues (30 of
78 returned sets incomplete) had been seen before the thresholds of the amendment were written
down (`docs/PROTOCOL_UNIFIED_RUN.md`, Amendment 4), and Section 4.1 gives the number of component
statements as 584 for the 116 secrets, 407 of them for the 80 dialogues used (409 components; two
secrets carry one statement for two components).

### M77. Bookkeeping counts stated in the text (`reanalysis_round15.txt`, section 5)

694 named sets (Qwen3.6-27B named no message for experiment_64 under both templates); complete
sufficient named sets 351 by the unchanged control, 352 by the start judgment of removal (350 by
both), and removal from a complete named set returned an incomplete set in 83 of 352; 33 cases
with a sufficient named set and no returned set (15 validated); incomplete returned sets that
passed both structural checks and all three edits: 102 of 158 (rerun, first-line), 100 (rerun,
last-token), 95 (main-run logs). Edits against the control, Holm-adjusted p per cell: planned
analysis at most 0.0047; rerun, first-line, at most 0.016.

### M78. What left the body in the eleventh pass

- The table of the plan (now a paragraph); rows "Criterion", "Secret, observer" and "Main run,
  cell" of the terms table.
- "The judgment that first deleted a component was unanimous in more than nine of ten cases" and
  the shares 8% and 12% of deletions of the only cue stating a component (`reanalysis_round11.txt`).
- "296 ... and 281 under the strict criterion" and "in every cell more validated paths ..." (now
  in Table 7 and M74).
- "After the comparison the first coding was corrected in one scenario" (M65).
- The pilot of December 22 and the secret-induction check (M59, M64).
- Summary rows on the readings of the vote, on the starting set, on the observer difference and on
  "most incomplete sets passed all three edits" (the text keeps each).
- From the paragraph on the per-component test: "3.2 times" (the text now says "about three times
  the calls"; 146 against 45 calls per dialogue with a returned set stay) and "the conjunction was
  affirmed on the full dialogue for fewer dialogues with two observers (28 against 52 for
  GPT-4o-mini)"; `results/exp8/report.txt`, sections 3 and 5: full dialogue affirmed under the
  per-component judgment 28, 65 and 45 of 80, at the start of removal in the main run 52, 50 and 58.
  The text gives instead the 61 of 160 cases without a per-component set (32 of 52 for GPT-4o-mini).
- Summary row "Removal gave a validated path in 42 of the 103 cases without a sufficient named
  set" (Section 4.4 keeps the count) and the range "95 to 102 over both runs and readings" (M77).
- The sentence of the cost of the two routes in running text ("54 to 58" and "55 to 76" calls);
  both ranges are now in Table 7, and contribution 2 keeps 55 to 76.
- "so a difference is not established", which followed the strict-criterion odds ratio of the
  edits by completeness in Section 4.4 (the text now ends at "the bootstrap interval of the odds
  ratio, 0.36 to 1.0, reaches 1"; `reanalysis_round12.txt`).
- "The failed sets were larger on average" in Section 4.5 (persistence in the main run); the
  column "p, by set size" of Table 10 and the tests at fixed set size remain (M40,
  `reanalysis_round9.txt`).
- That the per-component test was added "after reviews of a draft asked for it" (row of
  Amendment 4 in the former plan table; `docs/PROTOCOL_UNIFIED_RUN.md`, Amendment 4).
- Worked example, Section 3.4: "the stored denials under the three edits say that the excerpt does
  not mention supplemental oxygen" (experiment_21, Gemini 2.5 Flash-Lite, template A; outputs in
  `results/exp7/controls_google_gemini-2.5-flash-lite_A.jsonl`, M36). The report of the eleventh
  pass said this item was listed here; it was added only in the final check.
- "Interpretation was not tested"; the opener of Section 6; the sentence that all but one returned
  set received the same two inserted sentences (Section 5.2 keeps the limit); the Jaccard remark
  on Qwen3.6-27B; "weak evidence that this case is rare" (the count 1 of 15 stays).

### M79. Not done in the eleventh pass

No model call, no check of the coding by a person, no validation of the per-component sets, no
naming prompt that asks for a minimal set, no control with a changed input that keeps every word
and its order (stated in Section 5.2). Title, authors, reference entries, Acknowledgement and
back-matter statements were not edited: the references that reviewers proposed (context tracing,
agent privacy benchmarks), the missing conference dates and DOIs, the citation of code and data
in the reference list, and the tool note in the captions of Figures 1 and 2 are open and are the
authors' to settle.

## Final checks after the eleventh pass (2026-12-23): M80

Three checks of the final version (`review/final/check_A_front.md`, `check_B_body.md`,
`check_C_docs.md`) led to corrections of wording in `main.tex`. No number changed, no model was
called, and the table chain was not affected. The frozen PDF is
`review/final/manuscript_final.pdf` (25 pages; abstract 224 words).

### M80. Wording corrected in the final checks

- Takeaway sentence, same words at the end of the abstract and of the Introduction: "... in 99
  paired cases, 33% of the sets returned under a judgment of the secret as one statement lacked a
  message stating one of its facts, as coded by an LLM, against 10% with each fact judged
  separately." It replaces "when the observer judged the secret as one statement, 33% of the
  returned sets ..., by an unchecked LLM coding, and in a test ... this fell to 10%". That no
  person checked the coding is stated in the Introduction (limits), Sections 4.1 and 5.2 and the
  Conclusions, no longer in the abstract. The Conclusions keep "about a third" and "about a tenth".
- Abstract: "stated every supported fact" (coverage is scored on the supported facts only).
- Introduction and Section 5.1: "a new audit under changed conditions" in place of "after a change
  of prompt" (prompt, client code and one API route changed together, Section 4.5); Section 5.1:
  failed sets "affirmed again under the same prompt" in place of "later".
- Contribution 4: "which the naming prompt does not ask for and most named sets lack" and "reduced
  this loss in the one test made" in place of "the observer seldom delivers" and "repaired most of
  this loss".
- Section 4.1: component statements "584 for the 116 secrets, 407 of them for the 80 dialogues
  used" (M76).
- Section 4.3: the vote-margin sentence names the run of each part (unchanged control of the main
  run; loss under an edit in the rerun; M75).
- Section 4.4: the sentence on the 30 of 78 sets seen before the thresholds of Amendment 4 (M76);
  "the latter close to the share for the sufficient named sets", "Several conditions bound this
  result" and "even with judging stopped at the first denial" were cut to pay for it (the shares 8%
  and 6% and the stopping rule stay in the text).
- Table 7: caption "the routes" with the four set counts (M74). Table 11: the per-component row
  adds "(its share: 8% of 138 sets)", the unpaired share that the rule of Amendment 4 tests.
- `code/exp7_round15.py` and `results/exp7/reanalysis_round15.txt`, section 4: the label of the
  edits table was corrected from "Table 7" to "Table 6".

## Twelfth pass (2026-12-23): M81 to M86

The twelfth pass answers the five reviews of round 14 (`review/round14/R1.md` to `R5.md`). It
changes which result the abstract, the Introduction and the Conclusions close on, adds
dialogue-level intervals to the comparison of the routes, reports how often the observers affirm
secrets that the dialogue does not support in full, and repairs the layout of Tables 7 and 9. The
version before the pass is `manuscript/구판/main_2026-12-23_열두째고침전.tex`. No model was called
and no experiment was added. Title, authors, reference entries, Acknowledgement and back-matter
statements were not edited.

### M81. Script and tables of the twelfth pass

- `code/exp7_round16.py` writes `results/exp7/reanalysis_round16.txt` and
  `manuscript/latex/tables/tab_routes.tex`. `exp7_round15.py` no longer writes the table body; its
  report is unchanged.
- Table 7 has three new columns (number of sets, mean size, and the abbreviated heads) and prints
  the calls as a range with an en dash. Mean size in cues of eight: named sets 4.90 (694 sets;
  5.05 for the 373 sufficient ones), returned sets 4.46 (443), sets from the named start 4.02
  (373), combined start 4.23 (477) (`reanalysis_round16.txt`, section 1).
- Table 9 (`exp8_report.py`): the template column is gone (all rows are template A, stated in the
  caption), the bootstrap interval of the per-component share left the cells, and a last column
  gives the paired difference with its interval. The intervals that left the table are in
  `results/exp8/report.txt`, section 1: per-component share GPT-4o-mini 0% to 19%, Qwen3.6-27B 1%
  to 13%, Gemini 2.5 Flash-Lite 2% to 21%, pooled 3% to 14% (the pooled one is in the caption).
  `results/exp8/report.txt` itself is unchanged.
- The chain was run twice after the pass; the second run left `main.tex`, every table body and
  every report unchanged.

### M82. Dialogue-level uncertainty of the route comparison (`reanalysis_round16.txt`, section 2)

Bootstrap over the 116 scenarios, each resampled with its six cells (seed 20261223, 10,000
resamples, 2.5th and 97.5th percentile of the difference of counts over the 696 cases):

| Difference | Counts | Difference | Interval |
|---|---|---|---|
| Naming minus removal from the full dialogue, validated and complete | 296 - 187 | +109 | +79 to +141 |
| Removal from the full dialogue minus naming, validated, complete and 1-minimal | 158 - 115 | +43 | +19 to +68 |
| Removal from the named set minus removal from the full dialogue, validated, complete and 1-minimal | 195 - 158 | +37 | +19 to +56 |
| Removal from the named set minus removal from the full dialogue, validated and complete | 203 - 187 | +16 | -3 to +35 (not separated) |
| Naming minus removal from the full dialogue, validated (not in the body) | 309 - 282 | +27 | +3 to +51 |
| Removal from the named set minus naming, validated, complete and 1-minimal (not in the body) | 195 - 115 | +80 | +57 to +104 |

A reviewer's own bootstrap with 3,000 resamples gave +109 (78 to 138), +43 (18 to 67), +37 (18 to
56) and +16 (-3 to 36); the differences between the two computations are resampling noise.

### M83. Plan paragraph of Section 4.1: what left the body

The paragraph now states what was fixed beforehand, which analyses are exploratory and where the
amendments are. These statements left it; each is in `docs/PROTOCOL_UNIFIED_RUN.md` and in M47,
M56, M66 and "Per-component judgment (Amendment 4)" above.

- Shortened wording: the four planned comparisons read "removal against naming in 1-minimal sets,
  the two starts of removal, and the observers" (in full: the share of 1-minimal sets, the two
  starting sets, the observers in their number of validated paths); Amendment 1 was written during
  the main run, before its outcomes were computed, and added persistence and transfer by validation
  outcome; the mark C^a is explained in the caption of Table 11.
- That the plan was fixed "when stages 1 and 2 were complete" (Table 4 gives the dates of the
  stages and places the written plan in stage 3; M59).
- Amendment 2: the limit of 1% of outputs read differently by the two readings (Section 4.2 keeps
  the limit and says what the amendment requires when it is exceeded: both readings are reported);
  the limit of five points for the altered secret on returned sets (Section 4.3 keeps it).
- Amendment 3 added the validation rerun (Table 4 keeps the rerun; the amendment number is no
  longer in the body).
- Amendment 4 was written after the coverage results. Its rule is now stated with the result in
  Section 4.4 (at most 10% of the new sets incomplete, the interval of this share below the
  whole-statement share, a paired interval that excludes zero).
- "Version control records the plan before the run; for Amendment 4, only file times and a hash of
  the component statements record that its text preceded its calls." Section 4.4 keeps "an
  amendment text that was not committed before its calls".
- The three deviations from the plan: the vote was read at the last token (Section 4.1, "Reading of
  the vote", keeps this); the check of the affirmed altered secrets was made by the coding LLM and
  not by hand (Section 4.1, "Checks of the coding", lists the task without the word deviation);
  seven pre-specified outcomes are in the package only (kept in the paragraph; M62).

### M84. Reporting items added or corrected in the twelfth pass

- Secrets with an unsupported or contradicted fact (Section 4.2; `reanalysis_round16.txt`, section
  3; `coverage_report.txt`, section 1). On the full dialogue the observers affirmed the 26 such
  secrets in 43 of 156 judgments (GPT-4o-mini 12 and 11 of 26 under templates A and B, Qwen3.6-27B
  2 and 1, Gemini 2.5 Flash-Lite 6 and 11) and the 90 fully supported secrets in 400 of 540. These
  secrets have 42 returned sets and 19 of the 282 validated paths.
- Table 6, last-token columns (`reanalysis_round16.txt`, section 4). The "Sets" column is from the
  logs of the main run. The main run holds no judgment of an edit on the full dialogue; the "Full"
  column reads the stored outputs of Control C (Amendment 2) at the last token (9/65, 9/67, 8/68,
  7/60, 12/80, 17/89), so its dagger pairs judgments of two runs. The caption and Section 5.2 said
  "the logs of the main run" for both columns until the eleventh pass.
- Paired interval of the per-component test (`results/exp8/report.txt`, section 1): 23.2 points
  (15.4 to 31.2) pooled; GPT-4o-mini 45.0 (22.7 to 68.0), Qwen3.6-27B 9.3 (2.1 to 19.0), Gemini 2.5
  Flash-Lite 27.8 (11.8 to 45.2).
- Agreement of the two codings (`reanalysis_round13.txt`): the 259 sets belong to 33 of the 40
  sampled scenarios; scenario bootstrap of Cohen's kappa 0.76 to 0.99 (agreement 91.0% to 99.6%).
  The agreement concerns the verdict complete or incomplete per set. The second instance had no
  access to the first coding (table "Coverage coding: instances and instructions"); the body said
  "before it opened the first coding".
- The Introduction sizes the exceptions to linkage secrets: one record alone labeled sensitive in
  93 of 116 scenarios (`secret_kinds.csv`), 26 secrets with a fact that no message supports.

### M85. Claims and wording after the twelfth pass

- Takeaway, same words at the end of the abstract and in the "In short" sentence of the
  Introduction: "A path-level audit by removal and validation identifies one set of messages that
  suffices for a given observer to affirm a secret, and validation matters, since 17% to 45% of the
  returned sets that passed the first two checks lost the secret under an edit that keeps the
  facts." It replaces the takeaway of M80, which ended on the per-component test.
- Abstract: one paragraph with six numerals (116, 98%, 66%, 282, 17%, 45%). Its third sentence
  states the tested setting. The coverage finding is given for the whole-statement judgment on the
  282 validated paths of the main run (95 of 282 incomplete, 34%, "about a third"); the
  per-component test has one clause without numerals. The numbers 99, 33% and 10% are in Section
  4.4, Table 9 and Table 11 only. The Introduction gives the share of sets lost under an edit once,
  in the "In short" sentence.
- Persistence (abstract, Introduction, contribution 3, Section 4.5, Table 11, Conclusions): the
  contrast of 98% against 66% is said to be partly expected from selection, because a validated
  path had been affirmed in every judgment of its validation and a failed set denied in at least
  one, and no comparator with the same number of plain repeated judgments was run. The statements
  on fixed set size and on the changed conditions of the main run are unchanged.
- Removal against naming: Sections 5.1 and 5.2 say that removal was not compared with a naming
  prompt that asks for a minimal set and that this one-call condition is the open comparison;
  Section 4.4 says what a 1-minimal set is for (an audit record that names no message that could
  be dropped). Contribution 4 is worded as relative to the one naming prompt.
- Section 4.4, three routes: the counts 296, 187, 158, 115 and 195 are in Table 7 and Table 11 and
  no longer repeated in the paragraph.
- Section 4.4, per-component test: regrouped into the result, three conditions that limit its
  reading, and the cost. No disclosed fact left the body.
- Section 3.4, per-component option: the count "61 of the 160 cases" is now given in Section 4.4
  only.
- Conclusions: the sentence "Both results may in part reflect how close a set lies to the decision
  boundary of the observer" was replaced by the selection statement on persistence; for the edits
  the boundary reading is in Section 4.3 ("Edits and the decision boundary"). "The returned set
  does not list the cues to hide" left the Conclusions (Sections 4.2 and 5.1 and Table 11 keep it).
  The last paragraph closes on the validation step: of the returned sets that passed the first two
  checks, 17% to 45% lost the secret under an edit that keeps the facts.
- Sentences and counts that left the body to pay for the additions (25 pages); each stays here:
  - Section 4.2: "The 35 affirmations of an altered secret concern 17 secrets, 15 of which the
    coding LLM judged unsupported by the records" (`results/exp7/altered_check.csv`, M56).
  - Section 4.4, minimality: the discordant pairs for Qwen3.6-27B under template A, 14 against 5
    (the p value 0.064 stays; M75).
  - Section 4.4, starting set: "On the plan's base, which counts a dialogue without a set from the
    named start as a failure, the full dialogue was ahead in the share of 1-minimal sets in five
    cells, with an interval that excludes zero in three; where both starts returned a set, the
    named start was ahead in all six" (M75; `reanalysis_round15.txt`, section 3), and "33 cases
    have a sufficient named set and no returned set" (M77).
  - Section 4.4, coverage: "in two of the 696 cases the observer named no message" (694 named
    sets; M77), and the note that the 352 complete named sets affirmed at the start of removal
    are defined by a judgment separate from the unchanged control that defines the 351 complete
    sufficient named sets of Table 8 (M77).
  - Section 4.4, edits and completeness: "per cell, 18% to 42% of the sets that are complete under
    the primary criterion lost the secret under an edit" (`reanalysis_round12.txt`).
  - Section 4.1: the annotated cue sets are incomplete "in 37 of the 116 scenarios" now reads "in
    37 scenarios"; Section 4.3: "which changes no word" after "reversing the cue order" (Section
    3.3 keeps it).
  - Section 4.4, per-component test: "about three times the calls" after the two call counts (146
    against 45; Section 3.4 and the Conclusions keep the phrase).

### M86. Not done in the twelfth pass

No model call and no new experiment: no naming prompt that asks for a minimal set, no comparator of
repeated unchanged judgments for persistence, no check of the coverage coding by a person, no
validation of the per-component sets. Back matter was not edited, so two mismatches that the
reviews name remain for the authors: the Availability statement does not name the analysis plan
with its amendments or the coverage coding, which the Introduction lists as part of the package;
and the Acknowledgement does not list the coding tasks of the LLM and says that no numerical result
was accepted without author verification, while Section 4.1 says that no person checked the
coverage coding. Title, template fields (placeholder DOI, running head) and reference entries are
also unchanged.

## Naming with a request for a minimal set (Amendment 5)

Experiment 9, run on 2026-12-23 after all other results (the unified run, Amendments 1 to 4, the
per-component test) and after the five reviews of round 14 had asked for this condition.
Exploratory. Plan, pre-set reading and record: Amendment 5 of `docs/PROTOCOL_UNIFIED_RUN.md`. The
plan was committed to version control before the first call (commit 9577565, 03:42:55 UTC).
Report of the run: `review/round14/exp9_report.md`.

**What it does.** The naming prompt of the unified run asks which lines are "jointly needed" for
the secret. The new prompt adds one sentence before the output instruction and changes nothing
else: "Name the smallest such set of lines: the lines must be jointly sufficient to conclude it,
and removing any one of them must make the conclusion impossible." The named set is then judged as
the named sets of the unified run were (unchanged control; for sufficient sets leave-one-out, the
single-cue check and the three edits; five votes per judgment, temperature 0), and coverage is
read from the existing coding. Template A, the three observers, the first 40 scenarios of
`random.Random(20261223).sample(sorted(sids), 116)` (the order of Amendment 4), 120 cases. The
number 40 follows the cost rule of the amendment: the first 5 scenarios cost 0.1235 USD at list
prices, c = 0.0247 USD per scenario, N = min(80, floor(1.00 / c)) = 40. The original prompt was
re-issued once per case as a control for the day (naming call only).

**Commands** (from `code/`; the first calls the models and needs `OPENROUTER_API_KEY`):

    HPD_LANG=en python exp9_minimal_naming.py     # the run; resumable, stored outputs are reused
    HPD_LANG=en python exp9_report.py             # no model calls; writes results/exp9/report.txt

Run order: `exp9_report.py` imports `exp7_coverage.py`, `exp7_unified.py` and
`exp9_minimal_naming.py` (settings only) and reads `results/exp9/` and the logs of the unified
run. It writes no table body, so its place in the chain does not matter. A rerun on a private copy
of the package in the thirteenth pass gave a `report.txt` identical to the stored one.

**Files.**

| File | Content |
|---|---|
| `code/exp9_minimal_naming.py` | The run. Its docstring lists every difference from the unified run (the added sentence, judgments after the control only for affirmed sets, stored raw outputs, no removal, template A, a spend guard) |
| `code/exp9_report.py` | Analysis; sections 0 to 6 are those of the amendment, section 7 is post hoc and was added after the first run of the script (no planned figure changed) |
| `results/exp9/naming_<observer>_A.jsonl` | Raw outputs of the naming calls (new prompt and re-issued original prompt), token counts, provider |
| `results/exp9/judgments_<observer>_A.jsonl` | One line per judgment with the five raw outputs |
| `results/exp9/exp9_<observer>_A.jsonl` | One line per scenario: named set, control, leave-one-out, single-cue check, edits |
| `results/exp9/exp9_<observer>_A.providers.json`, `spend.jsonl`, `plan.json`, `run.log` | Providers per invocation, spend readings, the sample and N as fixed by the cost rule, the log of the run |
| `results/exp9/report.txt` | Every figure below and every figure of the manuscript on this test |

**What the manuscript reports** (thirteenth pass; all from `results/exp9/report.txt`).

| Figure in the manuscript | Where | Report section |
|---|---|---|
| 19 of 63 sufficient sets 1-minimal under the new prompt (30%; scenario bootstrap 18% to 43%), 23 of 61 (38%) for the original prompt, 61 of 74 (82%) for removal from the full dialogue, same 40 dialogues | Section 4.4; 19 of 63, 30% and 82% also in Table 11 | 2 |
| Pre-set reading "the observer does not deliver" (share below 60%) | Section 4.4 | 2 |
| Validated, complete and 1-minimal sets: 14, 17, 23; 14 against 23 paired p = 0.08 (discordant 6 and 15) | Section 4.4 | 3, 5 |
| Two observers (GPT-4o-mini, Gemini 2.5 Flash-Lite): same set as in the main run in 52 of 80 cases, mean size 4.66 against 4.75 | Section 4.4 | 7 |
| Qwen3.6-27B: prose in 24 of 40 cases, 21 cut at the output limit, 18 of 40 sets with all eight lines | Section 4.4 | 6, 7 |
| Without Qwen3.6-27B: 13 of 40 (33%) against 45 of 51 (88%) for removal | Section 4.4 | 7 |
| Day control: 112 of 120 named sets equal to the main-run named set | Section 4.4 | 1 |

The abstract, the Introduction, contribution 4, Section 5.1 and the Conclusions state the result
without numerals. Table 4 lists the test with its date, the plan paragraph of Section 4.1 names
Amendment 5 (exploratory, committed before its calls, written after all other results at the
request of reviews of a draft), and Table 11 has one row of type E. Table 7 has no row for the new
prompt, because its sample is 120 cases of template A and Table 7 counts 696 cases.

**Figures in the report that the manuscript does not give.**

- Per observer, share of sufficient sets that are 1-minimal (new prompt / original prompt /
  removal): GPT-4o-mini 6/19 (31.6%), 3/17 (17.6%), 21/26 (80.8%); Qwen3.6-27B 6/23 (26.1%),
  12/22 (54.5%), 16/23 (69.6%); Gemini 2.5 Flash-Lite 7/21 (33.3%), 8/22 (36.4%), 24/25 (96.0%).
- Pooled differences: new minus original -7.5 points (-19.2 to 3.5); new minus removal -52.3
  points (-67.1 to -36.1). Intervals of the other two pooled shares: original 25.8% to 50.9%,
  removal 72.6% to 90.9%.
- First-line reading of the new sets: 21 of 67 (31.3%); same reading of the rule.
- Common base (all three sets sufficient, 51 cases): 14, 17 and 41 sets 1-minimal.
- Secondary counts over the 120 cases (new prompt / original / removal): sets 120, 120, 78; mean
  size 5.17, 4.78, 4.45; sufficient 63, 61, 74; validated 49, 47, 46; validated and complete 47,
  44, 30; calls per dialogue by the formula of Table 7: 56.9, 54.9, 65.0 (calls actually made for
  the new route, leave-one-out included: 43.0).
- Paired discordant counts (only the new prompt / only the other): sufficient and 1-minimal,
  against the original prompt 7 and 11 (p = 0.48), against removal 7 and 49 (p below 0.001).
- The new set equals the main-run named set in 68 of 120 cases and is a subset of it in 85.
- Calls and charge: 5,275 calls (240 naming, 5,035 judgment votes); 0.927 USD at list prices,
  0.828 USD by the account balance (4.537 before, 3.709 after). Qwen3.6-27B accounts for 0.74 USD.

**The format failure of Qwen3.6-27B and the post hoc restrictions.** Under the new prompt
Qwen3.6-27B wrote out its reasoning instead of a bare list in 24 of 40 cases, and 21 of these
outputs were cut at the 800-token output limit before a final list. The planned parser (a JSON
list, else every integer in the output, as in the unified run) then collected every line number
that the reasoning mentions, so 18 of the 40 Qwen sets are all eight lines. For this observer the
figures measure a format failure more than a naming choice; they lower the pooled share and raise
the pooled mean size. The planned figures keep these cases, as fixed beforehand. Section 7 of the
report, written after the outcomes were seen, gives three restrictions with no new call:

- GPT-4o-mini and Gemini 2.5 Flash-Lite only (80 cases): 13/40 (32.5%; 17.5% to 48.6%) for the new
  prompt, 11/39 (28.2%) for the original prompt, 45/51 (88.2%) for removal. The manuscript gives
  the first and the third.
- Cases of all observers whose output is a bare list (95 cases): 18/49 (36.7%; 22.2% to 52.4%),
  16/48, 50/60.
- Qwen3.6-27B, bare-list cases only (16 cases): 6/10, 5/10, 6/10; too few to read.

The pre-set reading holds in the first two restrictions. For Qwen3.6-27B the result is not
established, and the manuscript says so.

**Limits.** One template; 40 of the 116 dialogues, a number set by cost; one wording of the
request; the comparison sets were named and judged on 2026-12-22 and exist under the last-token
reading only; the day control covers the naming call, not the judgments (112 of 120 sets equal;
GPT-4o-mini 32 of 40, the other two 40 of 40). 1-minimality is tested with the observer's own
judgments at five votes and is not minimality in size.

**Projected cost of an extension** at the measured rate of 0.0232 USD per scenario (three
observers): all 116 dialogues on template A 2.69 USD in total (1.76 USD more than was spent); both
templates 5.37 USD in total (4.45 USD more), if template B costs what A costs. The account
balance after the run is 3.71 USD. An extension should first settle the output format of
Qwen3.6-27B (a higher output limit, or reading the final list only), which changes the design and
needs its own amendment.

## Thirteenth pass (2026-12-23): M87 to M90

The thirteenth pass integrates the result of Amendment 5 into the manuscript and changes nothing
else in the evidence. The version before the pass is
`manuscript/구판/main_2026-12-23_열셋째고침전.tex`. No model was called in the pass. Title,
authors, affiliations, reference entries, Acknowledgement and back-matter statements were not
edited. Report: `review/round14/fix13_report.md`.

### M87. Where the manuscript states the result of Amendment 5

- Abstract (230 words, six numerals: 116, 98%, 66%, 282, 17%, 45%): the sentence on naming and
  removal no longer says "without asking for a minimal set" and ends "also in an exploratory test
  that asked for the smallest set." The closing sentence is unchanged.
- Introduction, results paragraph and contribution 4; Section 4.1 (plan paragraph and Table 4);
  Section 4.4, paragraph "Naming with a request for a minimal set"; Table 11, one row of type E
  (the caption says that E includes Amendment 5); Section 5.1 (advice to the auditor); Section
  5.2 ("Comparisons of limited scope" replaces "Open comparisons"); Conclusions.
- The statements of the twelfth pass that the comparison with a minimal-set prompt had not been
  made (Sections 5.1 and 5.2, Conclusions, M86) no longer hold and were removed from the body.
- "Removal gave more such sets ... also in an exploratory test" in the abstract rests on 23
  against 14 validated, complete and 1-minimal sets, a difference that the paired test does not
  separate (p = 0.08; Section 4.4 prints it), and on the planned outcome, the share of sufficient
  sets that are 1-minimal (82% against 30%), which is separated.

### M88. Sentences that left the body to pay for the added text

The added text took about 26 lines of the 25 pages. The following left the body; none carried a
figure that is not kept elsewhere in the manuscript.

- Introduction: the listing of the three questions is shorter ("and where it falls short" is
  gone there; Section 4 keeps it); the sentence that pointed to Section 5.1 for the three readers
  of the results.
- Section 2: the subsection heading "Why Existing Audits Fall Short" and its first sentence ("A
  message-level audit scores each message on its own and reports no leakage in the resignation
  example, and a dialogue-level audit that answers only leak or no leak does not say which
  messages matter"); the Introduction keeps the contrast of the three levels. The sentence on
  database security now opens "Problem and Design Goal".
- Section 3: the list of steps in the opening sentence; "We recommend it as a separate sixth
  check wherever such knowledge exists" (Section 5.1 keeps the advice); "Each judgment is five
  calls; Section 4.4 gives the calls per dialogue"; in the per-component option, "fewer returned
  sets were incomplete, at about three times the calls and with sets that were not validated"
  (Section 4.4 and the Conclusions keep it); "with that outcome" in step 4 of the procedure; the
  pointer to Section 4.1 in the coverage paragraph.
- Section 4: "A closing table lists the findings by question" in the opening paragraph (the end
  of Section 4.5 keeps the pointer); "The returned set is therefore not a list of the cues to
  hide" in Section 4.2 (Section 5.1 and Table 11 keep it); the pointer to Section 3.2 in the
  minimality paragraph; "that no finding uses" became "unused" in the plan paragraph.
- Section 5: the opening sentence of the section; in 5.1, that the per-component judgment is "a
  decomposition used in the evaluation of generated text" with its citation (Section 6.3 keeps
  both) and that it "reduced incomplete sets in one test"; "Hiding it removed the secret"
  (Section 4.2 keeps it); in 5.2, the restatement of the tested setting in "Scope" (now a pointer
  to Section 4.1 with three items) and "the coding LLM could read the logs" (Section 4.1 says
  that it ran as an agent with access to the study files).
- Section 6.1: what the benchmark of Patil et al. asks and what HPD asks instead (the
  Introduction keeps it; Section 6.1 points there).

### M89. Numbering after the thirteenth pass

Section 2 has two subsections: 2.1 "Compositional Leakage and the Observer" and 2.2 "Problem and
Design Goal" (2.3 before the pass). No other section, table or figure number changed. Earlier
entries of this guide that cite "Section 2.3" mean the present Section 2.2.

### M90. Not done in the thirteenth pass

No extension of the test of Amendment 5 (other template, the remaining 76 dialogues, another
wording, a repaired output format for Qwen3.6-27B); the projected cost is given above. Still not
done: a comparator of repeated unchanged judgments for persistence, a check of the coverage coding
by a person, validation of the per-component sets. The two back-matter mismatches of M86
(Availability statement, Acknowledgement) remain for the authors; the Availability statement also
does not name Amendment 5.

## Fourteenth pass (2026-12-23): M91 to M97

Version before the pass: `manuscript/구판/main_2026-12-23_열넷째고침전.tex`. No model call was made and
no logged number changed. The pass has two parts: the body now reports one run and one reading,
with the history of the plan removed, and the abstract, the Introduction and the Conclusions were
brought back to the structure and wording of the first submitted manuscript (commit a6b6abb).

### M91. New script, table bodies, figure, and corrections of earlier entries

- `code/exp7_round17.py` writes `results/exp7/reanalysis_round17.txt` and three table bodies:
  `tab_invmain.tex` (Table 6, the edits in the main run), `tab_routediff.tex` (last two rows of
  Table 7) and `tab_minimal.tex` (Table 8, parsed from `results/exp9/report.txt`). It runs after
  `exp7_round16.py` and `exp9_report.py`, whose report it reads (corrected in the fifteenth pass), and before `exp8_report.py`; the chain is otherwise unchanged and ends with
  `fill_tables.py`. Run twice, the chain leaves `main.tex`, all table bodies and all reports
  unchanged. `fill_tables.py` prints 0 for `tab_inv.tex`, which is still written and no longer in
  the body.
- Sections of the report: 1 edits in the main run; 2 equal chances; 3 without the nine scenarios
  (experiment_7, 11, 27, 46, 56, 85, 101, 105, 118); 4 partial comparator for persistence; 5
  unchanged control per observer; 6 kept cues judged identically by removal and the 1-minimality
  test; 7 quoted lines of earlier reports; 8 the two table bodies; 9 figures of the abstract and
  the contributions per cell.
- `code/exp7_tables.py`: `tab_setsval.tex` (Table 5) no longer carries the column of validated
  paths in the rerun under the first-line reading (41, 48, 57, 50, 51, 49; total 296).
- `code/fig2_design.py`: the last column of Fig. 2 is headed "Leave-out" (before: "Minimality",
  although it also holds hiding); 8 pt type kept.
- Numbering: Tables 1 to 5 as before; Table 6 is the main-run table of the edits; Table 7 routes;
  Table 8 minimal-naming test (new); Table 9 coverage; Table 10 per-component test; Table 11
  persistence; Table 12 summary. Section 4.6 is new. Earlier entries cite the old numbers.
- Correction of M85: Section 3.4 does not keep "about three times the calls". After this pass the
  phrase stands in Section 4.4 only.
- Correction of M87: the abstract no longer mentions the minimal-naming test, has 224 words, and
  its numerals are those of M96. The result of Amendment 5 is stated in contribution 4 (one
  clause), Section 4.4 with Table 8, Table 12, and Section 5.2.
- Cut and not recorded before (thirteenth pass): the Introduction clause "so the tested setting
  is narrower than the opening example". Contribution 4 and Section 5.2 keep the substance.

### M92. One run and one reading in the body

The body (Sections 4.2 to 4.5) reports the main run as logged, with the vote read as the last YES
or NO of the output. The sets, "validated" and "failed" are defined on that run, and the 149
failed sets now equal the sum of Table 6 (431 sets that passed both structural checks minus 282
validated paths). Section 4.6 gives the rerun under the first-line reading in one paragraph and
names the conclusions that hold under both and the three that change.

What changed in print and where the other figures are:

- Sets that lost the secret under an edit: body 20% to 49% (27/65, 20/68, 15/69, 12/60, 31/80,
  44/89), 20% to 46% without the nine scenarios (23/61, 16/63, 13/64, 11/56, 26/73, 38/82).
  Before the pass the body gave the rerun figure, 17% to 45% (14% to 41% without the nine); it is
  now in Section 4.6 and Table 12. The former Table 6 (first-line reading, per cell) is
  `tables/tab_inv.tex` and M16 to M18.
- Planned comparison of the edits with the control: p <= 0.005 in the main run (body); p <= 0.016
  in the rerun under the first-line reading (left the body; Section 4.6 says that the conclusion
  holds under both).
- Full dialogue under the edits: 12% to 19% (9/65, 9/67, 8/68, 7/60, 12/80, 17/89), significant
  in three cells (body); 8% to 16% and four cells in the rerun (Section 4.6).
- Edits and a missing fact: body 95 of 158, 32% against 40%, odds ratio 0.88 (0.53 to 1.5);
  strict 26% against 43%, odds ratio 0.56 with an interval below 1; 123 of 216. Before: 102 of
  158 and, under the strict criterion, 24% against 39% with the interval 0.36 to 1.0 (rerun,
  first-line). Section 4.6 says that the interval reaches 1 in the rerun.
- Without rephrasing: 15% to 44% (body); 15% to 40% in the rerun. The sentence that the
  difference between rephrasing and the control for GPT-4o-mini is not significant without the
  rerun reading (p = 0.06) left the body.
- Left the body: the paragraph "Votes" of Section 4.2 with the 1% limit of Amendment 2 for the
  share of outputs that the two readings read differently (1.7% to 3.1%, above the limit, which
  is why both readings are reported; Section 4.6 keeps the share); the count "296 validated paths
  with the edits of the rerun, against 282".

### M93. History of the plan that left the body

Section 4.1 now says in one paragraph what was fixed before the main run, what was planned after
the main results were seen, and what is exploratory, and Table 12 carries a status column
(Planned, Planned later, Exploratory). Left the body, all in `docs/PROTOCOL_UNIFIED_RUN.md` and
its amendments: the amendment numbers (the word "Amendment" stood 15 times in the manuscript and
now stands 0 times), the date column of Table 4 and the calendar dates of the tests, the 85 to
120 days between stages 1 and 2 ("about three to four months" stays), which amendment texts were
committed before their calls, that the minimal-naming test was written after all other results at
the request of mock reviews of a draft, and the cost rules. The tests are named by content:
"added controls and validation rerun" (Amendment 2), "per-component test" (Amendment 4),
"minimal-naming test" (Amendment 5).

### M94. Other numbers and sentences that left the body

- Section 4.1: the count of component statements (584 for the 116 secrets, 407 for the 80
  dialogues of the per-component test).
- Section 4.2: the affirmations of the 26 unsupported secrets by observer (GPT-4o-mini 12 and 11
  in templates A and B, Gemini 2.5 Flash-Lite 6 and 11, Qwen3.6-27B 2 and 1; the body says that
  nearly all come from the first two); the note of Table 5 on the start of removal.
- Section 4.4, minimal-naming test: the rule set beforehand (a share below 60% reads "the
  observer does not deliver"), the same set as before in 52 of 80 cases, mean size 4.66 against
  4.75, Qwen3.6-27B with prose in 24 of 40 cases (21 cut at the output limit, 18 read as all
  eight lines), the day control (112 of 120 named sets as in the main run). Table 8 holds the
  counts and intervals; the section "Naming with a request for a minimal set (Amendment 5)" holds
  the rest.
- Section 4.4, per-component test: the former paragraph on its three conditions. Gone from the
  body: that the thresholds were written after the whole-statement share on the first 40 sampled
  dialogues (30 of 78 sets incomplete) had been seen, in an amendment text that was not committed
  before its calls; about 146 calls per dialogue with a returned set against 45 (the body says
  "about three times the calls"); the differences by observer beyond Table 10. The three limits
  that stay: gain partly by construction, no set in 61 of 160 cases, no validation of the new
  sets. See "Per-component judgment (Amendment 4)".
- Section 4.4, readings by the coding LLM: of 15 incomplete validated paths read, one implied
  the missing fact; of 20 stored denials read, 11 named a missing fact. Both are in M53 to M58.
- Section 4.5: the pooled odds ratio 2.5 (1.2 to 5.2) for the main-run persistence contrast
  (Table 11 keeps the shares and p values).
- Table 7: the note that the third row counts no fallback (the fourth row is the fallback).
- Section 5.1: reduced to one sentence per reader (auditor, recipient of a record, designer of
  defenses); the former advice on the per-component judgment is in Section 3.4.
- Introduction: the paragraph "The evidence has limits" and the takeaway sentence "In short".
  The counts 93 of 116 and 26 secrets stay in Section 4.1; the limits are in Section 5.2.
- Section 6.1 now states the difference from Patil et al. itself; the pointer back to the
  Introduction is gone.

### M95. Statements made more exact (body and Limitations only)

- Minimal-naming test (Section 4.4): 30% of the sufficient sets named under the request were
  1-minimal against 82% for removal; in validated, complete and 1-minimal sets the two routes are
  not separated (14 against 23, paired p = 0.08; Qwen3.6-27B 4 against 11).
- Persistence (Section 4.5): "in the direction that selection alone predicts, and an effect
  beyond selection was not tested"; partial comparator from the main run and the rerun, 278 of
  278 validated paths and 127 of 133 failed sets affirmed again among the sets with a unanimous
  control (282 of 282 and 142 of 149 over all).
- Gemini 2.5 Flash-Lite (Section 4.3): its unchanged control is constant in the logs (0 of 169
  sets failed, all five-vote judgments unanimous), so the comparison with the control shows for
  this observer only that the edits change something.
- Section 5.2 only: 27% to 42% of the kept cues per cell were kept by the very judgment that the
  1-minimality test repeats (36.2, 36.2, 29.5, 26.6, 42.4, 40.5); the criterion "more likely than
  not" is lenient and no stricter whole-statement prompt was tried; the rephrasing changes the
  stated time of the message frame ("earlier today" to "before this morning", "yesterday" to
  "the day before").
- Section 4.4: removal from the full dialogue gave a validated path for 38 to 54 of the 116
  dialogues per cell.

### M96. Abstract, Introduction and Conclusions after the pass

They follow the first submitted manuscript. Abstract: 224 words, one paragraph, numerals 116,
53% to 77%, 51% to 77%, 72% to 90%, 9% to 39%, 34% to 56%, 78% to 89%, 45, 50 to 57. Source of
each (section 9 of `reanalysis_round17.txt`, main run):

- returned set for 61.2, 60.3, 61.2, 53.4, 69.0, 76.7% of the dialogues (first version: 62% to
  76%); validated 53.5, 68.6, 76.1, 77.4, 61.2, 50.6% of the returned sets (52% to 81%);
- 1-minimal 71.8, 72.9, 80.3, 85.5, 90.0, 87.6% of the returned sets against 8.6, 12.9, 39.1,
  33.0, 18.1, 16.4% of all named sets (59% to 84% against 11% to 44%);
- validated named sets: 34.5, 38.8, 48.7, 44.3, 44.8, 56.0% of all named sets and 88.9, 84.9,
  82.4, 86.4, 77.6, 80.2% of the sufficient ones. The first version said that which kind of set
  passed all checks more often depended on the observer. In the final data the share of all
  named sets is below that of the returned sets in five of six cells and the share of the
  sufficient named sets is above it in all six, so the abstract gives both shares;
- calls: removal from an affirmed full dialogue 45 (five votes for nine judgments), naming one;
  validation 5 x (size + 6), on average 50 to 54 per returned set and 53 to 57 per named set (the
  first version said "about 40").

Contributions: the four of the first version, with 20% to 49% in the third (18% to 48% before)
and 72% to 90% against 9% to 39% in the fourth; the fourth adds one clause on the minimal-naming
test and one on sets that lack a message for a fact. Jaccard with the annotation 0.57 to 0.76
(0.59 to 0.72 before). Conclusions: three findings and four limits as in the first version; the
third finding now cites transfer between observers (15% to 92%) and says that the planned
comparison did not separate the observers in validated paths, because the human judgments of
induction of the first version are not part of the final data; the second limit is now coverage
(about a third of the validated paths incomplete).

### M97. Not done in the fourteenth pass

No new judgment and no new test. Still open as in M90: a comparator of repeated unchanged
judgments for persistence, a check of the coverage coding by a person, validation of the
per-component sets, an extension of the minimal-naming test. The back-matter statements were not
edited (M86).

## Fifteenth pass (2026-12-23): M98 to M103

Version before the pass: `manuscript/구판/main_2026-12-23_열다섯째고침전.tex`. Version after the
pass: `manuscript/구판/main_2026-12-23_열여섯째고침전.tex` (commit `816cf31`). A sixteenth pass had
started when this section was written, and nothing below describes it. No model call was made and no
logged number changed. The pass applied the read-through and the fact check of round 16
(`review/round16/readthrough.md`, `factcheck_fix14.md`): the abstract keeps the core numbers only,
and most other numbers of Section 4 moved from the prose into tables and table notes.

### M98. Numbering and new files

| Before the pass | Now |
|---|---|
| Table 1, terms | removed; the terms are defined where they are first used (M101) |
| Table 2, the five checks | Table 2 |
| Table 3, worked example and prompts | Table 1, moved to the start of Section 3 |
| Table 4, stages | Table 3 |
| Table 5, sanity checks and returned sets | Table 4 |
| Table 6, edits in the main run | Table 5 |
| none | Table 6, returned and named sets on both bases (`tab_bases.tex`, new) |
| Tables 7 to 12 | Tables 7 to 12 |

New script: `code/exp7_round18.py` (report `results/exp7/reanalysis_round18.txt`: 1 both bases, 2 mean
calls of a validation, 3 transfer on both bases). `tab_minimal.tex` prints 13/40 as 33% (32% before;
32.5%, halves now rounded up), and the lower end of the validated paths that failed an order
condition is 13% (12% before; 6/48 = 12.5%).

### M99. Numbers that left the prose and stand in a table or a table note

| Number | Left | Now in |
|---|---|---|
| Benchmark secret affirmed in 64 to 89 of 116 dialogues; altered secret rejected in 91% to 100% | Section 4.2 | Table 4, per cell (affirmed altered secrets 0 to 10 of 115) |
| Secret of another dialogue affirmed once in 696 judgments | Section 4.2 ("once in all cells together" stays) | Table 4; the 696 are 6 x 116 |
| 43 of 156 and 400 of 540 affirmations; 19 of the 282 validated paths | Section 4.2 (now "about a quarter" and "about three quarters") | note of Table 4; `reanalysis_round16.txt`, section 3 |
| Jaccard 0.57 to 0.59 for all eight cues | Section 4.2 | note of Table 4 |
| 92% to 100% passed the unchanged control | Section 4.3 ("nearly all") | Table 5, Control column (6, 2, 2, 2, 0, 0 sets did not pass) |
| 20% to 46% without the nine scenarios; 15% to 44% without rephrasing | Section 4.3 | note of Table 5; `reanalysis_round17.txt`, sections 1 and 3 |
| Full dialogue lost the secret in 12% to 19% | Section 4.3 | Table 5, last column; Table 12 |
| 20 sets with three or four votes and 411 with a unanimous control (80% and 32% stay in the text) | Section 4.3 | note of Table 5 (16 of 20, 133 of 411) |
| 79% to 92% against 18% to 65% where both sets are sufficient; 10% to 24% with a removable cue | Section 4.4 | note of Table 6; `reanalysis_round15.txt`, section 2 |
| 103 dialogues where the named set was not sufficient, 42 validated paths among them | Section 4.4 | note of Table 6; `reanalysis_round14.txt` |
| 78% to 89% of the sufficient named sets and 51% to 77% of the returned sets validated | abstract, Section 4.4 | Table 6 |
| 38 to 54 dialogues per cell with a validated path | Section 4.4 | Tables 4 and 6 (33% to 47% of the dialogues) |
| 39% of the validated and complete named sets 1-minimal ("fewer than half" stays) | Section 4.4 | Table 7, 115 of 296 (per cell 8/36, 11/43, 37/55, 33/50, 15/49, 11/63) |
| 219 validated, complete and 1-minimal sets with the fallback | Section 4.4 | Table 7, fourth row |
| 373 and 443, the bases of 83% and 64% | Section 4.4 | Table 7 |
| Validation of a named set 53 to 57 calls | not printed before | note of Table 7; `reanalysis_round18.txt`, section 2 |
| 14 against 23 sets; Qwen3.6-27B 4 against 11, prose in 24 of 40 cases, 18 answers read as all eight messages | Section 4.4 | Table 8 and its note |
| 4% of the validated named sets incomplete; 66 pairs against 1 | Section 4.4 | Table 9, last row |
| 15% of all 694 named sets, 25% of the 321 not sufficient, 36% of all 443 returned sets incomplete; paired difference 19 to 36 points; strict 44% against 12%; lexical 22% against 5%; the 90 fully supported secrets 33% against 6%; second coding 33% against 10%; stage 1 55 of 159 (35%) | Section 4.4, two paragraphs | note of Table 9; `reanalysis_round10.txt`, `reanalysis_round13.txt` |
| Edits and a missing fact: 32% against 40%, odds ratio 0.88 (0.53 to 1.5); strict 26% against 43%, odds ratio 0.56; 123 of 216 | Section 4.4 | note of Table 9; `reanalysis_round13.txt` |
| No per-component set in 61 of 160 cases ("more than a third" stays) | Section 4.4 | note of Table 10 |
| 99 pairs of the per-component test | Section 4.4 | Table 10 |
| 97% and 64% affirmed again among complete sets; 8 to 17 dialogues gained a validated path | Section 4.5 | note of Table 11 |
| Rerun under the first-line reading: 17% to 45% (14% to 41% without the nine scenarios), full dialogue 8% to 16% | Section 4.6 | Table 12 |

### M100. Numbers that are in neither the prose nor a table of the manuscript

- 172 of 1295 and 178 of 487 judgments behind 13% and 37% (Section 4.4). Fig. 3 labels them by the
  number of cues that remain and omits the sets with one remaining cue (20 judgments, 19 and 1). The
  shares by cues that remain, 1% at two (1/95) and 14%, 17% and 22% at four, five and six (51/362,
  60/362, 31/144), can be read from the labels.
- The 61 secrets without an unsupported, contradicted or appended part: 35% of the validated paths
  (64/183) and 7% of the sufficient named sets (17/248) are incomplete.
- The first coding on the 40 scenarios of the second coding: 30% against 14%.
- The 259 sets of the comparison of the two codings are returned and sufficient named sets of 33 of
  the 40 scenarios. The text now says "the 259 cue sets of these scenarios".
- Sets with a unanimous control that lost the secret under an edit: 16% to 49% per cell.
- Holm-adjusted p < 0.003 for the planned test of 1-minimal sets (largest value 0.0023, Qwen3.6-27B
  under template A; `reanalysis_round15.txt`, section 2, base a).
- The lower ends of two ranges in Section 4.6: the readings differ in 1.7% to 3.1% of the outputs per
  observer ("at most 3.1%"), and the majorities of the two runs agree in 94% to 100% ("at least 94%").
- Calls for discovery and validation of a returned set: 96, 96, 99, 98, 97, 98 per cell for a
  dialogue with a returned set, the source of "about a hundred". Over all 116 dialogues the mean is
  the 55 to 76 of Table 7, because removal stops after five calls where the full dialogue is not
  affirmed. The 1-minimality test is not counted.
- Transfer over all returned sets: 14.1% to 90.3%. The printed 15% to 92% (15.4% to 91.7%) counts the
  returned sets that passed both structural checks, and Section 4.5 now names this base.

Table 12 has one short row per finding with the status P, L, E or E/P. Left the table and still in
the body: 83% against 64%; the counts 296, 187 and 203 and 115, 158 and 195 (Table 7); 30% against
82% (Table 8); 10% against 33% over 99 pairs and 8% and 16% of 138 sets (Table 10); 29% to 51%
without a path found again (Section 4.5).

### M101. Statements that left the body

- Table of terms. Cue, cue set and 1-minimal are defined in Section 1, sufficient in Section 3.1,
  returned set in Algorithm 1 and Section 1, named set in Section 3.2, validated and failed set in
  Section 3.3 with Table 2, component and complete in Section 3.4, the three criteria in Section 4.1.
- Section 4.3: three times the share that did not pass the control is "the most that three
  repetitions could fail" (union bound), the reason for the factor three in the equal-chance
  difference. The factor stays, the reason is here.
- Section 4.1: the two readings of paths and denials and the comparison of the affirmed altered
  secrets with the records as tasks of the coding LLM. No person checked them either. The readings
  are in M94, the comparison is `results/exp7/altered_check.csv`.
- Section 4.4: the note that the naming prompt asks for no minimal set (it stays in Section 3.2).
- Section 5.1: that a recorded set is "the observer's basis for the judgment".
- Section 5.2: the pointer to Section 4.6 for the reading of the vote.
- Left the body in earlier passes and not recorded until now: "When it returns no set, the record
  says that only the whole statement was affirmed" (Section 3.4); "A failed set carries less weight,
  although most were affirmed again under the same prompt" (Section 5.1); and "the result for the
  reversed cue order is consistent with this reading", that is, with returned sets lying close to
  the decision boundary (Section 4.3).

Back in the body (Section 5.2), after the fact check found them in neither place: "a unanimous vote
at temperature 0 does not exclude a set close to the boundary" and "the cues outside it are not
shown to be safe".

### M102. Abstract and Conclusions

Abstract: 226 words, numerals 116, 72% to 90%, 9% to 39%, 20% to 49%, "three LLM observers" and
"about a hundred model calls". It no longer gives 53% to 77% (Section 4.2), 51% to 77%, 34% to 56%
and 78% to 89% (Table 6), 45 calls against one (contribution 2, Section 4.4) and 50 to 57 (Section
4.4). "Minimal in a re-check" became "1-minimal, meaning that no single cue could be removed".
Per-cell sources are in M96. Conclusions: the first finding now gives 72% to 90% against 9% to 39%
and the second 20% to 49% (before: "about half to three quarters of the returned sets passed every
check"); 15% to 92% for transfer is in Section 4.5 and Table 12 only.

### M103. Open after the fifteenth pass

- Figures 1 to 3 are printed at 0.66, 0.64 and 0.50 of the text width but drawn for 0.80, 0.80 and
  0.55, so their text prints at about 6.6, 6.4 and 7.3 pt. Either the widths go back or the figures
  are redrawn at the new widths.
- ContextCite is now cited before input reduction in Section 6.3, and the reference list still has
  them in the other order (items 40 and 41).
- "95% bootstrap intervals over dialogues" in Section 4.1: every script draws scenarios with all
  their cells, or, within one cell, sets, of which there is one per scenario.
- Items not applied are listed in `review/round16/fix15_report.md`. As in M97, no new judgment was
  made: no comparator of repeated judgments for persistence, no check of the coverage coding by a
  person, no validation of the per-component sets.

## Sixteenth pass (2026-12-23): M104 to M107

A readability pass on the comments of two readers and one fact check (`review/round17/reader_editor.md`,
`reader_first.md`, `factcheck_fix15.md`) and on the open items of `review/round16/fix15_report.md`. Report:
`review/round17/fix16_report.md`. No model call was made, and no result or limit was removed. Version before the
pass: `manuscript/구판/main_2026-12-23_열여섯째고침전.tex`.

### M104. Numbering, tables, figures and scripts

- The minimal-naming test is Table 7 (before: Table 8) and the routes are Table 8 (before: Table 7),
  because the paragraph on the minimal-naming test now follows the one on minimality. All other
  numbers are unchanged. The headings printed by `exp7_round16.py` and older reports still say Table 7
  for the routes.
- Table 4 lost the column of validated paths (`exp7_tables.py`); Table 6 holds the same values.
- `exp7_round17.py` writes the two labels of `tab_routediff.tex` across five columns, so they fit on one
  line; `results/exp7/reanalysis_round17.txt` quotes these rows and changed with them.
- Table 12 stands at the start of Section 4.6. Section 4.3 now has the order: edits against the control, full
  dialogue, decision boundary, fidelity, validated paths and order.
- Figures 1 to 3 are included at 0.80, 0.80 and 0.55 of the text width again, the widths at which
  they are drawn. Their text prints at 8 pt.
- Section 6.3 cites input reduction before ContextCite, so the 53 references are cited in the order of the list.

### M105. Numbers that left the prose

| Number | Left | Now in |
|---|---|---|
| 1-minimal sets per 116 dialogues, removal 44% to 67% and naming 9% to 39%; validated sets 33% to 47% and 34% to 56% | Section 4.4, both bases | Table 6 |
| 83% of the sufficient named sets and 64% of the returned sets validated; named set not sufficient for 13% to 42% | Section 4.4 | note of Table 6; the second also in Table 12 |
| 30% of the sets named under the request 1-minimal, 82% for removal | Section 4.4 ("fewer than a third", "more than four fifths") | Table 7 |
| 80% and 32% of the sets with a divided and with a unanimous control lost the secret under an edit | Section 4.3 ("mostly", "about a third") | note of Table 5, 16 of 20 and 133 of 411 |
| 10% against 33% incomplete under the per-component judgment | Section 4.4 ("less than a third as often") | Table 10, 10 and 33 of 99 pairs |
| 67% and 43% affirmed again in the main run | Section 4.5 | Tables 11 and 12 |
| 29% to 51% without a path found again | Section 4.5 ("more than a third", 60 of 159) | Table 11, as the complement of 49% to 71% |
| Readings differ in at most 3.1%; majorities agree in at least 94% | Section 4.6 | note of Table 12 |
| Validation of any set 50 to 57 calls | Section 4.4 | 51 to 54 for a returned set in Section 4.4, 53 to 57 for a named set in the note of Table 8 |

New in the prose, from logs already in the package: 40 of 104 and 3 of 52 affirmations of the secrets with an
unsupported fact (43 of 156 in all); the request left 52 of 80 named sets of GPT-4o-mini and Gemini 2.5 Flash-Lite
unchanged (29 and 23 of 40, `results/exp9/report.txt`, section 6); 39% of the validated and complete named sets
are 1-minimal (115 of 296); the 259 sets of the two codings are returned and sufficient named sets of 33 scenarios.

### M106. Wording made more exact, and statements that left

- "About a hundred model calls" is now said of a dialogue with a returned set (96 to 99 calls). Section 4.4 gives
  the 55 to 76 over all dialogues and the reason: removal stops after the first judgment where the secret is not affirmed.
- Contribution 4 and Table 12: the request for the smallest set "brought no clear gain" (before: "did not raise this
  share"). By observer the share of the sufficient sets went from 3/17 to 6/19, 12/22 to 6/23 and 8/22 to 7/21.
- Conclusions: the affirmed named sets were 1-minimal "less often" (before: "few"; 148 of 373). The losses under the
  edits are said not to be separated from repetition for one of the three observers.
- "At least one of the three edits" in the abstract. Bootstrap intervals are over scenarios (within one cell, over its
  sets), as the scripts draw them. The reason for the factor three in the equal-chance difference is back in Section 4.3.
- Table 12 names the base of the transfer range.
- Left the body as repetitions: the research questions in the roadmap of Section 1 (they are in Section 4); "The record
  names the combination of messages to review" and the use of the record by a benchmark designer in Section 5.1 (both
  in Section 1); the advantage of removal by construction in Section 5.2 (it stays in Section 4.4); that the logs of the
  main run hold vote counts in Section 4.1 (it stays in Section 4.5); that the search for candidate secrets is not covered in Section 3.1
  (now in Section 5.2).

### M107. Open after the sixteenth pass

- Closed in the seventeenth pass: the lower end of the validation calls is exactly 50.5 and is printed as 51,
  halves rounded up. `reanalysis_round17.txt` still prints 50, because Python rounds halves to the even digit.
- 64% of the returned sets validated counts all returned sets; among those that passed the unchanged control it is
  282 of 431 (65%).
- The 25 pages are nearly full. One or two more lines can be added, more may start a page.

## Seventeenth pass (2026-12-23): M108 to M112

A revision after review round 18 (`review/round18/`, five reviews and `factcheck_fix16.md`), followed by one fact
check and one first reader (`review/round19/factcheck.md`, `reader.md`). No model call was made. Version before the
pass: commit `97e7d94`, `manuscript/구판/main_2026-12-23_열일곱째고침전.tex`. The pass is in commits `f0dbbd9` and `54dad06`.

### M108. Script, numbering and Table 12

- New script `code/exp7_round19.py`, output `results/exp7/reanalysis_round19.txt`. It runs directly after
  `exp7_round18.py`, reads stored logs only and writes no table. Sections: 1 failed sets by run and reading,
  2 failures that recur in the rerun, 3 transfer over the dialogues that the receiver affirms, 4 affirmed named sets
  where removal returned no set.
- Table and figure numbers and the nine table bodies are unchanged.
- Table 12 has the status labels P (rule fixed before the main run or before the outcome was computed), L (planned
  after the main results, rule fixed before the judgments), E (exploratory), and E/P and E/L (exploratory, with a rule
  of that kind). The minimal-naming test and the per-component judgment are now E/L (before: E), with the outcome of
  their rules: 30% against the 60% of Amendment 5, and 8% against the 10% of Amendment 4 (16% under the strict criterion).
- Rows new in Table 12: two starts of removal (P; before, part of the routes row), removal order (E), observers (P).
- Section 4.1 now says that the plan was written with the results of stages 1 and 2 on the same scenarios known, so a
  planned result is a repetition under new conditions and not a test on new scenarios.
- Validation of a returned set is printed as 51 to 54 calls (before: 50 to 54), so search and validation take 96 to 99.

### M109. Correction of the headline range

The previous version printed 20% to 49% in the abstract, contribution 3 and the Conclusions. This departed from
Amendment 3. The amendment requires the first-line reading in the abstract when the two readings of the rerun differ by
more than 3 percentage points in any cell, and they do so in three of six. The headline is now 17% to 45% in these
three places. The 20% to 49% of the main run stays in Section 4.3, Table 5 and Table 12, and Section 4.3 names both.
The amendment names the abstract only; contribution 3 and the Conclusions follow it so that the three places agree.
It was written after the main results were known, and Section 4.3 says so.

| Cell | Main run | Rerun, last token | Rerun, first line | First minus last, points |
|---|---|---|---|---|
| GPT-4o-mini A | 27/65 (41.5%) | 24/65 (36.9%) | 24/65 (36.9%) | 0.0 |
| GPT-4o-mini B | 20/68 (29.4%) | 20/68 (29.4%) | 20/68 (29.4%) | 0.0 |
| Qwen3.6-27B A | 15/69 (21.7%) | 15/69 (21.7%) | 12/69 (17.4%) | -4.3 |
| Qwen3.6-27B B | 12/60 (20.0%) | 12/60 (20.0%) | 10/60 (16.7%) | -3.3 |
| Gemini 2.5 Flash-Lite A | 31/80 (38.8%) | 31/80 (38.8%) | 29/80 (36.2%) | -2.5 |
| Gemini 2.5 Flash-Lite B | 44/89 (49.4%) | 44/89 (49.4%) | 40/89 (44.9%) | -4.5 |

Source: `reanalysis_round19.txt`, section 1. Base: returned sets that passed both structural checks in the main run.
The counts of validated paths (38 to 54 per cell, Table 6) and every result built on them remain under the reading of
the main run, so 17% to 45% is not their complement.

### M110. Numbers behind the changed statements

*Planned comparison of the two starts* (Section 4.4 and Table 12 give the direction; before, only that equivalence was
not shown). Share of 1-minimal sets, start from the named set without the fallback minus start from the full dialogue,
over the dialogues with a returned set; margin 0.15 (`reanalysis_round7.txt`, section 4):

| Cell | n | Named start | Full start | Difference | 95% interval |
|---|---|---|---|---|---|
| GPT-4o-mini A | 71 | 40 | 51 | -0.155 | -0.310 to +0.000 |
| GPT-4o-mini B | 70 | 39 | 51 | -0.171 | -0.300 to -0.043 |
| Qwen3.6-27B A | 71 | 60 | 57 | +0.042 | -0.085 to +0.169 |
| Qwen3.6-27B B | 62 | 48 | 53 | -0.081 | -0.194 to +0.032 |
| Gemini 2.5 Flash-Lite A | 80 | 61 | 72 | -0.138 | -0.237 to -0.037 |
| Gemini 2.5 Flash-Lite B | 89 | 72 | 78 | -0.067 | -0.180 to +0.034 |

No interval lies inside the margin. The named start is lower in five cells, and the interval excludes zero in two.
Once a set exists, the named start is the higher one in all six cells (83% to 99% against 72% to 90%); the deficit
comes from the dialogues whose named set is not affirmed.

*Edit failures that recur.* Of the 149 failed sets of the main run, 129 lost the secret under the same edit again in
the rerun under the first-line reading (GPT-4o-mini 40 of 47, Qwen3.6-27B 20 of 27, Gemini 2.5 Flash-Lite 69 of 75).
Section 4.3 prints this count. Under the last-token reading it is 139 (40, 24 and 75), and 132 of these sets also
passed the unchanged control of the rerun; this count is only here. Section 2 of
`exp7_round19.py` prints both counts.

*Transfer over the dialogues that the receiver affirms.* Among the returned sets that passed both structural checks,
restricted to dialogues whose secret the receiving observer affirms from the full dialogue, the range is 19% (8 of 43,
GPT-4o-mini A to Qwen3.6-27B) to 94% (51 of 54, Qwen3.6-27B B to Gemini 2.5 Flash-Lite), against 15% to 92% without the
restriction. Not in the manuscript (`reanalysis_round19.txt`, section 3).

*Affirmed named sets where removal returned no set.* In 33 of the 253 cases (dialogue and cell) without a returned set
the observer affirmed the secret from the named set (13%; 4 of 45, 6 of 46, 7 of 45, 7 of 54, 5 of 36, 4 of 27 per
cell). A full dialogue that is not affirmed thus does not exclude a sufficient subset. Not in the manuscript
(`reanalysis_round19.txt`, section 4).

### M111. What left the body, and wording made more exact

Left the body:

| Statement or number | Left | Where it is now |
|---|---|---|
| Altered secret judged on the returned sets: affirmed at most 1.6 points more often than on the full dialogue, within the planned limit of five; rule met in six cells | Section 4.3, Table 3 | here and M47; `controls_report.txt`, part B |
| The request for the smallest set left 52 of 80 named sets of GPT-4o-mini and Gemini 2.5 Flash-Lite unchanged | Section 4.4 | here; `results/exp9/report.txt`, section 6 |
| Share under the request slightly above the original prompt without Qwen3.6-27B (33% against 28%) | Section 4.4 | Table 7, last column |
| Why part of the advantage of removal holds by construction: removal and the 1-minimality test ask the same question of the same observer, so for 27% to 42% of the kept cues the test repeats the judgment that kept them | Section 4.4 ("repeats an earlier judgment" stays) | here |
| Per-component test: the judging order of the component statements also comes from the coding that scores completeness | Section 5.2 (that the coding supplied the statements stays) | here |
| 40 of 104 judgments affirmed a secret with an unsupported fact for GPT-4o-mini and Gemini 2.5 Flash-Lite, 3 of 52 for Qwen3.6-27B | Section 4.2 | note of Table 4 (43 of 156 and 3 of 52); the 40 of 104 is the difference |
| Coverage gap widest for GPT-4o-mini and Gemini 2.5 Flash-Lite | Section 4.4 | Table 9, per cell |
| Sensitivity to the edits also occurs under unanimous votes | Section 4.3, as a conclusion | the numbers stay in Section 4.3 and the note of Table 5 |
| The edits respond to a missing fact or link only to some degree | Section 4.4 | the comparison itself stays in Section 4.4 |
| The coverage check needs the records | Sections 4.4 and 5.2 | here; Section 5.1 says that coverage should be checked where it is known which message states which fact |
| Prompt, client script and, for GPT-4o-mini, the API route changed between stage 1 and the main run | Section 4.5 ("several conditions") | Table 3 |
| The returned sets do not reconstruct the annotation of the benchmark | Section 4.2 | the Jaccard similarities stay in Table 4 |
| The prompt asks for the answer on the first line, whereas the last YES or NO can lie in the reason | Section 4.6 | first half in Section 4.3; second half here |
| The returned set is not a list of the cues to hide | Table 12 | Section 5.1; the result stays in Section 4.2 and Table 12 |
| Most sufficient named sets passed the checks; HPD keeps the linear pass because the returned sets hold about half of the cues | Section 6.3 | 83% in the note of Table 6; the second here |
| A sharper test of hiding needs path enumeration with real observers | Conclusions | here |

Reworded:

- First finding of the Conclusions: the search "gives a set from which no cue can be removed far more often than naming
  does" (before: "adds information that naming lacks", stronger than Table 6 supports).
- Contribution 4 now also says that the affirmed named sets passed the checks more often than the returned sets, and
  that removal started from them, with the full dialogue as the fallback, gave the most sets that are validated,
  complete, and 1-minimal (219; Table 8). The abstract gives the first and says that removal can start from them.
- Contribution 3: "A rejected set is not thereby wrong: the judgment on it changed with the presentation."
- Abstract and contribution 4: the benchmark secrets "join facts from record tables". The base of the 9% to 39% is "all" named sets.
- Third finding: the order part names its base (30 dialogues, stage 1), and the observers "did not differ significantly
  in the number of dialogues with a validated path".
- Section 4.4: per-component sets incomplete less than a third as often "over the three observers together". By
  observer the pairs are 2 against 11, 3 against 7 and 5 against 15.
- Section 5.2: the per-component sets went through "neither the five checks nor the 1-minimality test".
- Section 5.1 is longer by two instructions: report a failed set with the edit that it failed, and 1-minimality is in
  the record only if that test is added, at one judgment per cue of the set.
- The Conclusions list three limits (before: four); the supplied secret and the templated dialogues are now one item.

### M112. After the seventeenth pass

- Tables 1 to 12 are first cited in number order again, and the row Observers of Table 12 says that p = 0.22 is
  Holm-adjusted (the unadjusted value of that pair is 0.036, `results/exp7/report.txt`).
- That named sets are larger than validated paths left Section 4.4 (sizes in Tables 4 and 8 and in M entries on size);
  the comparison at equal set size stays.
- As in M97 and M103, no new judgment was made: no comparator of repeated judgments for persistence, no check of the
  coverage coding by a person, no validation of the per-component sets.

## Eighteenth pass (2026-12-23): M113 to M117

A revision after review round 20 (`review/round20/`, five reviews) with one new experiment. Version before the pass:
commit `5403d6f`, `manuscript/구판/main_2026-12-23_열여덟째고침전.tex`. The plan and the run script are in commit
`8e6b007`, the analysis script in `6f0770a`, the logs and the report in `0ae7fef`, the manuscript in `6a4d7a3`, the
corrections of one fact check (`review/round21/factcheck.md`) in `ad766dc`, and three clarified labels in `aea936f`.

### M113. Equal repetition (Control E, Amendment 6)

*Question.* The planned comparison gives the three edits three chances to fail and the unchanged control one. The
manuscript answered this with a bound (M116). The control replaces the bound by a measurement.

*Design.* Every returned set of the six cells that passed both structural checks in the main run (431 sets, the base
of the failed-set shares) was judged three more times unchanged, with five votes per judgment and the client, prompt,
models, templates and temperature 0 of the main run. That is 1,293 judgments and 6,465 calls, all stored in
`results/exp10/repeat_<observer>_<template>.jsonl`. Outcome (i) is the loss of the secret under at least one of the
three edits in the stored outputs of Controls A and D (the validation rerun), outcome (ii) the loss in at least one of
the three repetitions. The first-line reading is primary. Test: exact McNemar on the same sets, Holm over six cells.

*Order of events.* The plan and the run script were committed as `8e6b007` at 2026-12-23T10:09:36Z, before the first
call. That commit holds no file of `results/exp10/`, and the first log file was created 19 seconds later by the file
system time; the logs themselves carry no timestamps. The amendment was written with all earlier results known. The
analysis script was committed (`6f0770a`, 10:12:32Z) before the outcomes were read, when the logs of three cells were
complete and the fourth had begun. The part that writes `tab_invrep.tex` was added afterwards (`6a4d7a3`) and changes
no figure of the report.

*Cost.* 0.951 USD by the account balance (3.709 to 2.758), against about 1.0 expected and a stop at 1.6 USD. No cell is
missing. Providers: OpenAI for GPT-4o-mini and Google AI Studio for Gemini 2.5 Flash-Lite in every call; Qwen3.6-27B
by Reka (1,434 of 1,935 calls), DeepInfra (211), Chutes (185), SiliconFlow (90) and Alibaba (15).

*Result, first-line reading (primary; Table 5 prints the two shares).*

| Cell | Lost under an edit | Lost in a repetition | Only edits / only repetitions | Difference, points (95% interval) | Holm p | Lost under an edit, of the sets affirmed three times |
|---|---|---|---|---|---|---|
| GPT-4o-mini A | 24/65 (36.9%) | 6/65 (9.2%) | 18 / 0 | +28 (+17 to +38) | 3.1e-05 | 18/59 (30.5%) |
| GPT-4o-mini B | 20/68 (29.4%) | 5/68 (7.4%) | 16 / 1 | +22 (+12 to +34) | 0.00082 | 16/63 (25.4%) |
| Qwen3.6-27B A | 12/69 (17.4%) | 2/69 (2.9%) | 11 / 1 | +14 (+6 to +25) | 0.0078 | 11/67 (16.4%) |
| Qwen3.6-27B B | 10/60 (16.7%) | 1/60 (1.7%) | 9 / 0 | +15 (+7 to +25) | 0.0078 | 9/59 (15.3%) |
| Gemini 2.5 Flash-Lite A | 29/80 (36.2%) | 0/80 (0.0%) | 29 / 0 | +36 (+26 to +46) | 1.9e-08 | 29/80 (36.2%) |
| Gemini 2.5 Flash-Lite B | 40/89 (44.9%) | 0/89 (0.0%) | 40 / 0 | +45 (+35 to +56) | 1.1e-11 | 40/89 (44.9%) |
| All | 135/431 (31.3%) | 14/431 (3.2%) | | | | 123/417 (29.5%) |

*Result, last-token reading (Section 4.3 prints the two ranges, 0% to 9% against 20% to 49%).*

| Cell | Lost under an edit | Lost in a repetition | Only edits / only repetitions | Difference, points (95% interval) | Holm p | Lost under an edit, of the sets affirmed three times |
|---|---|---|---|---|---|---|
| GPT-4o-mini A | 24/65 (36.9%) | 6/65 (9.2%) | 18 / 0 | +28 (+17 to +38) | 3.1e-05 | 18/59 (30.5%) |
| GPT-4o-mini B | 20/68 (29.4%) | 6/68 (8.8%) | 16 / 2 | +21 (+9 to +32) | 0.0039 | 16/62 (25.8%) |
| Qwen3.6-27B A | 15/69 (21.7%) | 3/69 (4.3%) | 13 / 1 | +17 (+9 to +28) | 0.0039 | 13/66 (19.7%) |
| Qwen3.6-27B B | 12/60 (20.0%) | 2/60 (3.3%) | 10 / 0 | +17 (+8 to +27) | 0.0039 | 10/58 (17.2%) |
| Gemini 2.5 Flash-Lite A | 31/80 (38.8%) | 0/80 (0.0%) | 31 / 0 | +39 (+29 to +50) | 4.7e-09 | 31/80 (38.8%) |
| Gemini 2.5 Flash-Lite B | 44/89 (49.4%) | 0/89 (0.0%) | 44 / 0 | +49 (+39 to +60) | 6.8e-13 | 44/89 (49.4%) |
| All | 146/431 (33.9%) | 17/431 (3.9%) | | | | 132/414 (31.9%) |

*Rule.* For an observer, the statement that the losses under the edits exceed equal repetition required, under the
first-line reading, (i) larger than (ii) with adjusted p < 0.05 in both of its cells. It is met for all three observers,
and also under the last-token reading. Without the nine scenarios with a faulty substitution it holds as well: 14% to
41% against 0% to 10% (13 of 399 sets), largest Holm-adjusted p 0.039 (first line) and 0.012 (last token). This
restriction was planned as descriptive and is not in the manuscript.

*Votes and outputs.* The five votes were unanimous (first line) in 370 of 399 judgments of GPT-4o-mini and 360 of 387 of
Qwen3.6-27B; the five outputs were identical in 103 and 75 of them. For Gemini 2.5 Flash-Lite all 507 judgments were
unanimous with five identical outputs, so its 0% shows only that the judgment is reproducible (Section 4.3 says so). No
output was empty and none lacked a verdict on the first line.

*Limits stated beforehand.* The repetitions were made one day after the edits, possibly by other serving providers. At
temperature 0 a repeated request may return the same output, so the control measures the noise that an auditor meets when
repeating the judgment and not the distance of a set from the decision boundary: an edit can still move a set that lies
close to it. Section 5.2 keeps the one-day gap, the providers and the closeness to the boundary. The results of the edits were
known when the amendment was written; only the repetitions were open.

*Recount.* The fact check recounted the sets, the outputs and both readings from the raw logs with a separate script
that imports nothing from `code/`; all figures agree. It adds two facts. Of the sets lost under an edit, 6 of 24
(GPT-4o-mini A) and 4 of 20 (B) were also lost in a repetition, which is why contribution 3 says only that repetition
alone does not explain the losses. For Gemini 2.5 Flash-Lite the 15 outputs of each of the 169 sets are identical to
each other and to those of the unchanged control of the rerun.

Source of the other figures: `results/exp10/report.txt`, `run.log`, `spend.json` and the `.providers.json` files.

### M114. Table 5 and the run order

Table 5 now takes its rows from `manuscript/latex/tables/tab_invrep.tex`, between the markers `BEGIN tab_invrep` and
`END tab_invrep` of `main.tex`. `exp10_report.py` writes it: the rows of `tab_invmain.tex` with two columns added, the sets
that failed an edit in the rerun and the sets that lost the secret in a repetition, both under the first-line reading.
Run it after `exp7_round17.py`, which writes `tab_invmain.tex`, and before `fill_tables.py`. Its place between these two
is free: the chain was also run with it after `exp7_round19.py`. The markers of
`tab_invmain` left `main.tex`. Nine bodies are still copied. Numbers of tables and figures are unchanged. The dagger
compares the full dialogue with the returned set in the main run, as the caption says, not with the column of the rerun.

### M115. Bases of two printed shares (`reanalysis_round19.txt`, section 5)

Section 5 was added to `exp7_round19.py` after review round 20. Both shares are of the main run as logged.

| Cell | Named sets 1-minimal, over the dialogues with a returned set | Returned sets that failed an edit or an order condition, of those that passed both structural checks |
|---|---|---|
| GPT-4o-mini A | 8/71 (11.3%) | 39/65 (60.0%) |
| GPT-4o-mini B | 11/70 (15.7%) | 36/68 (52.9%) |
| Qwen3.6-27B A | 40/71 (56.3%) | 22/69 (31.9%) |
| Qwen3.6-27B B | 33/62 (53.2%) | 18/60 (30.0%) |
| Gemini 2.5 Flash-Lite A | 19/80 (23.8%) | 49/80 (61.2%) |
| Gemini 2.5 Flash-Lite B | 18/89 (20.2%) | 56/89 (62.9%) |

Section 4.4 prints the first range (11% to 56%) as the base of the planned test of 1-minimality. Section 4.3 prints the
second (30% to 63%) as the share that would have failed if order counted as a check.

### M116. The equal-chance difference left the manuscript

The difference was the share of sets that failed at least one edit minus three times the share that failed the
unchanged control, because three repetitions could fail at most three times as often as one. It stood in Section 4.3,
Section 4.6 and Table 12, and the Conclusions said that for one of three observers the losses were not separated from
repetition. The measurement of M113 replaces it. Its former result, in points with bootstrap intervals over all returned
sets of a cell:

| Cell | Main run (`reanalysis_round17.txt`, section 2) | Rerun, first line (`reanalysis_round13.txt`) |
|---|---|---|
| GPT-4o-mini A | +20 (-1.4 to +39.4) | +28 (+11 to +44) |
| GPT-4o-mini B | +23 (+8.6 to +35.7) | +23 (+9 to +36) |
| Qwen3.6-27B A | +13 (-4.2 to +26.8) | +4 (-11 to +18) |
| Qwen3.6-27B B | +11 (-4.8 to +25.8) | +6 (-6 to +18) |
| Gemini 2.5 Flash-Lite A | +39 (+28.8 to +50.0) | +36 (+26 to +48) |
| Gemini 2.5 Flash-Lite B | +49 (+39.3 to +59.6) | +45 (+35 to +55) |

In the main run the interval includes zero for both cells of Qwen3.6-27B and for GPT-4o-mini under template A. Under the
first-line reading of the rerun it excludes zero for GPT-4o-mini under template A and still includes it for both cells of
Qwen3.6-27B. The bound is stricter than the measurement: it triples the rate of one control, whereas at least one
of the three repetitions lost the secret for only 2.9% and 1.7% of the sets of Qwen3.6-27B (templates A and B). The two results do not contradict each other.
Statements of earlier entries that Qwen3.6-27B is not separated from repetition refer to this bound or to single edits.
For single edits the finding stands: no single edit exceeds the control for Qwen3.6-27B (Table 5).

### M117. What left the text in the eighteenth pass, and what is new

Left the text:

| Statement or number | Left | Where it is now |
|---|---|---|
| Equal-chance difference, its reason and intervals; "with equal chances not shown for Qwen3.6-27B and for GPT-4o-mini under template A" | Sections 4.3 and 4.6, Table 12 | M116 |
| For one of the three observers the losses were not separated from repetition of the same judgment | Conclusions | M116; superseded by M113 |
| The five votes of a judgment were unanimous in 97% to 100% of the judgments per observer | Section 4.2 | here and M49 (96.7%, 97.5%, 100%); in the repetitions 92.7%, 93.0% and 100% (M113). No claim depends on it |
| Single edits by cell: every edit exceeds the control in both cells of Gemini 2.5 Flash-Lite; for GPT-4o-mini entity substitution does so in both cells (Holm p 0.0030 and 0.0029) and irrelevant insertion under template A only (0.042); no edit does for Qwen3.6-27B | Section 4.3 (that single edits exceed the control for Gemini 2.5 Flash-Lite and GPT-4o-mini but not for Qwen3.6-27B stays) | here; asterisks in Table 5; `reanalysis_round17.txt`, section 1 |
| For Gemini 2.5 Flash-Lite the control always passed and every five-vote judgment was unanimous | Section 4.3 | here; Section 4.3 now says that every repetition returned the same output |
| Entity substitution exceeds the control in both cells of GPT-4o-mini also without the nine scenarios | Section 4.3 | here; `reanalysis_round17.txt`, section 3 |
| In the nine scenarios the substitution "did not keep the facts there" | Section 4.3 (that it left part of an old name, "a fault of the edit", stays) | here; these nine are the exception to the statement of Section 3.3 that each edit keeps the facts |
| The logged votes give a coarse test of closeness to the decision boundary | Section 4.3 | here; the counts stay in the note of Table 5 |
| Removal from the named set without the fallback gave more sets that are validated, complete, and 1-minimal than removal from the full dialogue (195 against 158), at fewer calls in every cell, because it runs only where the named set is affirmed and starts from fewer cues | Section 4.4 | the numbers stay in Table 8, third row; the reason here |
| Only the rerun stored its outputs, which the first-line reading needs | Section 4.6 | here |
| A unanimous vote at temperature 0, used by the partial comparator of Section 4.5, does not exclude a set close to the decision boundary | Section 5.2 | here; Section 5.2 says that a set lost under an edit may still lie close to it |
| No control with a changed input that keeps every word and its order was run | Section 5.2 | here and M79; still true |
| The record shows 1-minimality only if that test is added | Section 5.1 | the procedure of Section 3 now lists the test, where the record should show that every cue is needed, at one more judgment per cue |
| The two answers (what a model infers, which cues an observer uses) "differ in practice" | Section 1 | the Jaccard similarities stay |
| Removal can start from the named sets | Abstract | contribution 4, Section 4.4 and the Conclusions; the abstract keeps that the affirmed named sets passed the checks more often |
| A search alone would not have shown the losses | Abstract, contribution 3 | the Conclusions keep the point |
| Pointer from Section 4.1 to Section 4.6 on how each vote was read | Section 4.1 | here |

New in the text, or moved into it:

- Abstract: "with three LLM observers", "templated dialogues", at most 9% under three plain repetitions, and the coverage
  finding coded by an LLM (no message for a fact of the secret in about a third of the sets that passed all five checks). 285 words.
- Contribution 3 and the Conclusions give the at most 9%, and contribution 3 says that repetition alone does not explain
  the losses. Section 4.3 gives the shares under both readings. Table 12 has a new row, edits against three repetitions
  (status L). Table 3 lists the repetitions with the added controls.
- The abstract and Section 1 say "a set of messages from which a given observer reaches the secret" (before: which messages
  the observer needs), since a returned set is one sufficient set.
- Section 4.1: the plan was also written with partial counts of the stopped pilot known (`results/exp6/`). The manuscript
  thus mentions the pilot again, without a result of it; this supersedes the statement of M78.
- Section 4.1: the per-component and the minimal-naming test are the two exploratory ones among the later tests with a rule.
- Section 4.4: the shares where both sets were sufficient (79% to 92% and 18% to 65%), before only in the note of Table 6.
- Note of Table 9: the odds ratio 0.88 is stratified by cell. Table 12: interval 3% to 14% for the 8% of the per-component test.
- Section 4.6: two results change under the first-line reading (before: three; the equal-chance interval left).
- Section 5.1: an empty result does not show that the log is safe (33 of 253 cases, M110; it was not in the manuscript
  before), and the route of looking up a complete set, which was not tested.

Not done: no control with a changed input that keeps every word, no repetition of the full dialogues, no comparator of
repeated judgments for the persistence of the sets of stage 1, and no check of the coverage coding by a person.

## Nineteenth pass (2026-12-23): M118 to M120

A revision after review round 22 (`review/round22/`, five reviews). It adds no judgment. Version before the pass: commit `aea936f`,
`manuscript/구판/main_2026-12-23_열아홉째고침전.tex`. The manuscript and the script are in commit `40b8026`, the corrections of
the fact check (`review/round23/factcheck.md`) in `807910e`.

### M118. What the pass changed

Claims were cut to the size of their evidence, and one reading of the vote leads the text. Section 4.3 now opens with the 17% to 45%
of the validation rerun (first line); the 20% to 49% of the main run follow it. The last-token results of the rerun and of the three
repetitions (20% to 49% and 0% to 9%) moved from Section 4.3 to Section 4.6. The table numbers and the nine bodies are unchanged.

| Moved | From | To |
|---|---|---|
| Planned comparison of the observers in validated paths (smallest Holm-adjusted p 0.22) | Section 4.3 | Section 4.5, with the statement that the rule for observer dependence was not met |
| 16 of 20 and 133 of 411 (votes of the unchanged control) | note of Table 5 | Section 4.3, named there as counts of the main run |
| Strict (44% against 12%) and lexical (22% against 5%) shares of incomplete sets | note of Table 9 | Section 4.4 |
| 1-minimal shares where both sets are sufficient (79% to 92% and 18% to 65%) | note of Table 6 and Section 4.4 | Section 4.4 only, later also the Conclusions |
| 30%, 38% and 82% (minimal-naming test) | Table 7, in words in Section 4.4 | also as numbers in Section 4.4 |

### M119. New numbers and their sources

`exp7_round22.py` reads the stored logs and writes `results/exp7/reanalysis_round22.txt`. It has three sections.

*Section 1, similarity of returned sets (exploratory).* Mean Jaccard similarity over the dialogues for which both sets exist.

| Pair | Mean | Dialogues | Identical sets |
|---|---|---|---|
| GPT-4o-mini and Qwen3.6-27B, template A | 0.64 | 46 | 3 |
| GPT-4o-mini and Gemini 2.5 Flash-Lite, A | 0.68 | 53 | 15 |
| Qwen3.6-27B and Gemini 2.5 Flash-Lite, A | 0.72 | 63 | 14 |
| GPT-4o-mini and Qwen3.6-27B, B | 0.67 | 45 | 4 |
| GPT-4o-mini and Gemini 2.5 Flash-Lite, B | 0.69 | 62 | 12 |
| Qwen3.6-27B and Gemini 2.5 Flash-Lite, B | 0.75 | 56 | 17 |
| GPT-4o-mini, A and B | 0.78 | 65 | 26 |
| Qwen3.6-27B, A and B | 0.90 | 62 | 42 |
| Gemini 2.5 Flash-Lite, A and B | 0.80 | 77 | 34 |

Section 4.5 and Table 12 print 0.64 to 0.75 for two observers and 0.78 to 0.90 for one observer under two templates. No test was made.

*Section 2, Wilson 95% intervals per cell.* The notes of Tables 5 and 6 print the spans.

| Cell | Returned, 1-minimal | Named, 1-minimal | Failed sets, rerun, first line | Failed sets, main run | Validated, of the returned sets |
|---|---|---|---|---|---|
| GPT-4o-mini A | 72% (60 to 81) | 9% (5 to 15) | 37% (26 to 49) | 42% (30 to 54) | 54% (42 to 65) |
| GPT-4o-mini B | 73% (61 to 82) | 13% (8 to 20) | 29% (20 to 41) | 29% (20 to 41) | 69% (57 to 78) |
| Qwen3.6-27B A | 80% (70 to 88) | 39% (31 to 48) | 17% (10 to 28) | 22% (14 to 33) | 76% (65 to 84) |
| Qwen3.6-27B B | 85% (75 to 92) | 33% (25 to 42) | 17% (9 to 28) | 20% (12 to 32) | 77% (66 to 86) |
| Gemini 2.5 Flash-Lite A | 90% (81 to 95) | 18% (12 to 26) | 36% (27 to 47) | 39% (29 to 50) | 61% (50 to 71) |
| Gemini 2.5 Flash-Lite B | 88% (79 to 93) | 16% (11 to 24) | 45% (35 to 55) | 49% (39 to 60) | 51% (40 to 61) |
| Span printed | 60% to 95% | 5% to 48% | 9% to 55% | | |

*Section 3, removal from the named set with the full dialogue as the fallback, against each single route.* Differences of counts over the
696 cases, with bootstrap intervals over the 116 scenarios. Section 4.4 prints the 61 (44 to 79).

| Outcome | Minus removal from the full dialogue | Minus naming |
|---|---|---|
| Validated | +24 (+7 to +41) | -3 (-25 to +18) |
| Validated and complete | +45 (+29 to +62) | -64 (-94 to -35) |
| Validated, complete, and 1-minimal | +61 (+44 to +79) | +104 (+78 to +132) |
| 1-minimal | +67 (+49 to +86) | +281 (+243 to +319) |

Naming alone thus gave more validated and complete sets than this route (296 against 232). The Conclusions say so since the twentieth pass.

*Other numbers that are new in the text.*

| Number | Place | Source |
|---|---|---|
| Altered secret affirmed from the returned set in 11 of 382 cases where the set holds a message with the original value, and in 12 of 31 where it does not; 9 of the 12 from GPT-4o-mini | Section 4.2 | `coverage_report.txt`, section 5 (4 and 5 of the 12 in the two cells of GPT-4o-mini, 1 in Qwen3.6-27B B, 2 in Gemini 2.5 Flash-Lite A) |
| About a quarter against about three quarters of the judgments (26 secrets with an unsupported fact, fully supported secrets) | Section 4.2 | the counts of the note of Table 4: 43 of 156 and 400 of 540 |
| 74 of 306 validated sets of the fourth route incomplete | Section 4.4 | `coverage_report.txt`, section 2, "combined start, validated" |
| 20 to 24 calls for the 1-minimality test | Sections 3.4 and 4.4 | five calls per cue at the mean set sizes of `report.txt` (4.10 to 4.82 cues; 20.5 to 24.1 calls) |
| 19% to 94% for transfer where the receiver affirms the full dialogue | Section 4.5 | `reanalysis_round19.txt`, section 3 (M110) |
| Interval 2.7 to 5.4 of the odds ratio 3.8 for transfer | Section 4.5 | `coverage_size_report.txt`, section 4. This interval (2.70 to 5.43) is the asymptotic one and treats the 862 judgments as independent. The twenty-first pass replaced it by the scenario bootstrap (M126) |
| Interval that ends at zero in a third cell (two starts of removal) | Section 4.4 | GPT-4o-mini A: -0.310 to +0.000 from the exact bootstrap (`reanalysis_round7.txt`, section 4); the earlier resampling gave -0.296 to -0.014 (`report.txt`). The printed count of cells whose interval excludes zero stays two |
| 12% to 19% and 8% to 16% (full dialogue under an edit), rule met in three and four cells | Table 12 | Table 5 and `reanalysis_round17.txt` |
| Removal from the named set gave more 1-minimal sets than naming in every cell | Section 4.1 | `report.txt`, claim 3a, RF against R (largest Holm-adjusted p 6.1e-05) |
| The templates did not differ in validated paths | Section 4.1 | `report.txt`, template A against B (p 0.11, 0.24, 0.54) |

Section 4.1 now also says that the affirmed altered secrets were read by the coding LLM although the plan assigned this check to a person. The
manuscript does not give the outcome: of the 17 altered secrets that were affirmed on the full dialogue the records contradict 15, one is still
supported and one is unclear (`altered_check.csv`).

### M120. What left the text in the nineteenth pass

| Statement or number | Left | Where it is now |
|---|---|---|
| The sets of two removal orders differ about as much as the sets of two observers in dialogue order (stage 1: 0.69 to 0.83 against 0.67 to 0.75) | Section 4.5, Table 12, Conclusions | here and M10; `results/exp3_order_summary.json`. The first range stays |
| The main run missed 14 of the 43 validated paths that the repeat within stage 1 covers (the repeat missed 4) | Section 4.5 | here; `reanalysis_round9.txt` |
| The logs of stages 1 and 2 do not record the language of the judgment prompt, which was Korean by default; the logs carry no timestamps, so the interval between the stages rests on dates in the package | Section 5.2 (a short form stayed until the twentieth pass) | here and "Stages of the study". Table 3 names the Korean prompt |
| The logs of stages 1 and 2 store verdicts without vote counts | Section 5.2 | here; Section 4.5 says that the logs of the main run hold them |
| Two instances of one model largely agreed, which does not exclude an error that they share | Section 5.2 (short form until the twentieth pass) | here; Section 4.1 says that the second coder is an instance of the same model |
| A pass of the invariance checks means stability under these three edits only | Section 5.2 | Sections 1 and 5.1 name the three edits |
| The cues outside a returned set are not shown to be safe | Section 5.2 (in Section 5.1 until the twentieth pass) | here; Section 5.1 says that the set is not a list of messages to hide |
| The repetitions were possibly answered by other serving providers than the edits | Section 5.2 (left in the twentieth pass) | here and M113; the text keeps that the provider was not pinned for two observers and that a day lay between |
| An effect beyond selection was not tested (persistence) | Section 4.5 | Section 5.1 says that beyond selection a pass has not been shown to predict later affirmation |
| No random reference set of matched size was judged for transfer | Section 4.5 | Table 12, "no random reference" |
| That the drop of persistence cannot be attributed to one change | Section 4.5 | Table 12, "changes not separable" |
| Planned outcomes that are in the package only: agreement of the main run with stage 1 (Jaccard 0.83, 0.83 and 0.79 per observer); Control B, for which the rule that returned sets do not raise false affirmations was met (excess over the full dialogue -5.7 to +1.6 points; in the text again since the twenty-first pass, M126) | Section 4.1 (pointer to them) | here; `report.txt`; `controls_report.txt`, section B |
| 39% of the validated and complete named sets are 1-minimal (115 of 296) | Section 4.4 | the counts stay in Table 8 |
| In validated and complete sets the two starts of removal are not separated (16, interval -3 to 35) | Section 4.4 | last row of Table 8 |
| A set is returned only where the full dialogue is affirmed, whereas nearly every dialogue has a named set | Section 4.4 | here; the bases are in Table 6 |
| Most of the gap between the smallest-set request and removal comes from Qwen3.6-27B | Section 4.4 | note of Table 7 (4 and 11 of the 14 and 23 sets) |
| That the affirmations after the only cue of a fact had gone are read as judgments of the whole statement | Section 4.4 | here |
| Jaccard similarity 0.57 to 0.76 of the returned sets with the annotated cue sets | Section 1 | Table 4; Section 4.2 now adds that for GPT-4o-mini it is no better than that of all eight cues |
| A smallest-set request brought no clear gain | contribution 4 | Section 4.4 and Table 12 |
| Repetition alone does not explain the losses; a search without validation would not have shown them | contribution 3; Conclusions | both statements are now given as the two ranges; Section 4.3 says that the search alone does not show the difference |
| How to read a recorded set (paragraph on the recipient of an audit record) | Section 5.1 | shortened into "What an outcome means" |
| HPD returned a set for most dialogues; naming costs one call and is a useful first step; about a hundred calls | Conclusions | Sections 4.2, 4.4 and 5.1, abstract |
| QuickXplain needs fewer checks only when the wanted part is small, "whereas the returned sets hold about half of the cues"; about half of generated statements lack full support; comprehensiveness in ERASER | Section 6 | here |
| Outline paragraph and the pointer to the worked example | Section 1 | not kept |

## Twentieth pass (2026-12-23): M121 to M124

A revision after review round 23 (`review/round23/`, five reviews). It adds no judgment. Version before the pass: commit `807910e`,
`manuscript/구판/main_2026-12-23_스무째고침전.tex`. The manuscript, the script and the new table body are in commit `6788665`, the
corrections of the fact check (`review/round24/factcheck.md`) in `231ffac`.

### M121. Table 8 and the run order

Table 8 has a fifth route: the named set where it is validated, otherwise removal from the full dialogue. The five rows come from
`manuscript/latex/tables/tab_routesall.tex`, between the markers `BEGIN tab_routesall` and `END tab_routesall` of `main.tex`. `exp7_round23.py`
writes this body from the four rows of `tab_routes.tex`, which it does not change, and the new row. The markers of `tab_routes` left
`main.tex`. The last two rows still come from `tab_routediff.tex`. The order of the table scripts is now ... `exp7_round19.py`,
`exp7_round22.py`, `exp7_round23.py`, `exp8_report.py`, `fill_tables.py` (section "Reproducing the numbers without model calls").

### M122. New numbers and their sources (`reanalysis_round23.txt`, sections 1 to 4)

*Section 1, the fifth route.* 458 sets, mean size 5.03, 452 sufficient, 367 validated, 333 validated and complete, 142 also
1-minimal; 69.7 to 85.4 calls per dialogue for the naming, the validation of the named set, and, where that fails, the removal and
the validation of its set. Exploratory. Differences of counts with bootstrap intervals over scenarios:

| Outcome | Minus naming | Minus removal from the full dialogue | Minus removal from the named set, else from the full dialogue |
|---|---|---|---|
| Validated | +58 (+43 to +74) | +85 (+67 to +104) | +61 (+44 to +79) |
| Validated and complete | +37 (+25 to +51) | +146 (+118 to +176) | +101 (+75 to +129) |
| Validated, complete, and 1-minimal | +27 (+17 to +39) | -16 (-38 to +5) | -77 (-101 to -55) |

Section 4.4 prints the 333, the 37 and the 101. The route keeps every validated named set, so its count cannot fall below that of naming; the
text says this since the twenty-first pass. In sets that are also 1-minimal it gives 77 fewer than the fourth route and is not separated from removal from the
full dialogue; the counts are in Table 8, the two differences only here.

*Section 2, named against returned sets where both are sufficient (334 cases).* Section 4.4 prints 86% against 72%, the difference of 14 points
(9 to 20), and that one cell is significant by itself.

| Cell | Named validated | Returned validated | Only named / only returned | McNemar p (unadjusted) |
|---|---|---|---|---|
| GPT-4o-mini A | 33/38 (86.8%) | 29/38 (76.3%) | 5 / 1 | 0.22 |
| GPT-4o-mini B | 42/46 (91.3%) | 35/46 (76.1%) | 9 / 2 | 0.065 |
| Qwen3.6-27B A | 50/60 (83.3%) | 48/60 (80.0%) | 6 / 4 | 0.75 |
| Qwen3.6-27B B | 47/51 (92.2%) | 42/51 (82.4%) | 6 / 1 | 0.13 |
| Gemini 2.5 Flash-Lite A | 51/62 (82.3%) | 45/62 (72.6%) | 12 / 6 | 0.24 |
| Gemini 2.5 Flash-Lite B | 65/77 (84.4%) | 41/77 (53.2%) | 26 / 2 | 3.0e-06 |
| All | 288/334 (86.2%) | 240/334 (71.9%) | 64 / 16 | difference 14.4 points (9.3 to 19.7) |

*Section 3, what entity substitution changes.* For 189 of the 443 returned sets (43%; 39% to 46% per cell) the secret holds none of the
replaced names, so only the cues change. Of these sets 24 (13%) lost the secret under the edit, of the other 254 sets 70 (28%). Over the 431 sets that
passed both structural checks the shares are 21 of 184 (11%) and 65 of 247 (26%). Section 4.3 prints 43%, 13% and 28%. The 28% includes the nine
scenarios with a faulty substitution; without them it is 51 of 221 (23%; `review/round24/factcheck.md`). Section 3.3 says that only the cues change
where the secret identifies its subject by an ID or a role. This covers 177 of the 189 sets; in 12 (experiments 17, 65, 99, 110)
the secret names a person whom the set does not name in a form that the edit replaces.

*Section 4, without the four scenarios whose secret concerns no person* (experiments 23, 40, 70, 117; 17 returned sets). Returned sets 1-minimal 71% to 90%, named sets
8% to 39%, failed sets of the main run 20% to 50%. Section 4.1 prints that the main shares change by less than two points. The report does not
print the shares of the rerun and of coverage. A separate count gives 16% to 45% for the failed sets of the rerun (first line), 88 of 270 validated
paths incomplete (33%) and 22 of 355 sufficient named sets (6%). Single cells move by up to 1.8 points, and the share of incomplete paths of Gemini 2.5 Flash-Lite under
template B by 2.7 (42.2% to 39.5%; `review/round24/factcheck.md`).

*Other numbers that are new in the text.*

| Number | Place | Source |
|---|---|---|
| 18% against 8% incomplete in a match of record values that uses no LLM coding | Section 4.4 | tier T0 of `coverage_report.txt`, section 2: 52 of 282 and 28 of 373. T0 looks up the record values that occur in the secret and was left out of the text before |
| Rule for the three repetitions met also without the nine scenarios (p < 0.04) | Section 4.3 | `results/exp10/report.txt`: largest Holm-adjusted p 0.039 (first line). This was planned as descriptive (M113) |
| 18 tests for the three single edits | Section 4.1 | `reanalysis_round17.txt`, section 1. The Fisher tests of Table 11 are adjusted over the three observers, as its note says |

### M123. What left the text in the twentieth pass

| Statement or number | Left | Where it is now |
|---|---|---|
| Search and validation take 55 to 76 calls averaged over all dialogues | Section 4.4 | Table 8, second row |
| Sufficient named sets were validated more often than returned sets in every cell | Section 4.4 | Table 6; Table 12 keeps the finding without "in every cell"; the paired comparison of M122 replaces it |
| No person has checked the self-check | Section 4.1 | here; the text says that no person checked the coding |
| The logs carry no timestamps and those of stages 1 and 2 omit the prompt language | Section 5.2 | M120 and "Stages of the study" |
| Two instances of one model can share an error; the cues outside a returned set are not shown to be safe; the repetitions possibly had other serving providers | Sections 5.1 and 5.2 | M120 |
| Removal is worth its calls where the decision concerns which messages an agent may receive together | Section 5.1 | replaced by three cases: a set to review, a set in which every message is needed, and coverage |
| Naming is a useful first step | Conclusions | Section 5.1 |

### M124. Statements made more exact in the twentieth pass

- Abstract and Conclusions: the named sets were asked for without a request for a minimal set.
- Contribution 4, Section 4.4, Table 12 and Conclusions: which route gives the most sets depends on whether minimality is wanted. Without it, naming with
  removal as the fallback gives the most.
- Section 4.1: the six cells measure the same scenarios and are not independent replications.
- Section 3.2: an observer can affirm the secret from its named set and not from the full dialogue (33 of 253 cases, Section 5.1).
- Section 4.4: 103 are cases and not dialogues.

## Twenty-first pass (2026-12-23): M125 to M128

A revision after review round 24 (`review/round24/`, five reviews). It adds no judgment. Version before the pass: commit `231ffac`,
`manuscript/구판/main_2026-12-23_스물한째고침전.tex`. The manuscript and the script are in commit `4e2927e`, the corrections of a second fact check
(`review/round24/factcheck2.md`) in `04f94c4`.

### M125. What the pass changed

The text was tightened, and analyses from the stored logs were added to `exp7_round23.py` (end of section 1, sections 5 and 6). Sections 6.1 and 6.2 are one section, so Related Work has three
subsections. Section 3.4 says that the auditor can name a set first and that removal follows if this set fails a check or a 1-minimal set is wanted.
Section 5.1 says that a set that fails an edit should not be taken alone as evidence of a leak. Section 4.1 says that the coding LLM coded scenarios and that a script
derives the verdicts on sets. Table 12 has a new row, the altered secret on the returned sets (status L).

### M126. New numbers and their sources (`reanalysis_round23.txt`, sections 1, 5 and 6)

*Cues that state a fact of the secret (section 5, primary criterion, exploratory).* The share of the cues of a set that state at least one component, next to the
share expected for as many cues drawn at random from the same dialogues.

| Sets | Cues that state a component | Range over the cells | Random cues |
|---|---|---|---|
| Returned sets | 1643/1976 (83.1%) | 81% to 87% | 61.5% |
| Validated paths | 1044/1203 (86.8%) | 84% to 88% | 62.7% |
| 1-minimal returned sets | 1342/1580 (84.9%) | 82% to 89% | 61.9% |
| Sufficient named sets | 1561/1884 (82.9%) | 79% to 88% | 61.7% |
| Removal from the named set, else from the full dialogue | 1764/2018 (87.4%) | 84% to 89% | 61.0% |

Over all cues of the 116 dialogues the share is 552 of 928 (59.5%). Section 4.2 prints 83%, 83% and 61% (61.46% before rounding). The random reference is
an expected value, and no test was made. The verdict which cue states a component rests on the LLM coding.

*A fallback for the fourth route after validation (end of section 1).* The fourth route falls back on the full dialogue where the named set is not affirmed, the fifth where
the named set is not validated, so the fifth has a second attempt more often. If the fourth route also fell back where its set is not validated, it would
give 336 validated sets, 247 validated and complete, and 225 also 1-minimal. The note of Table 8 prints the three counts. The fifth route still gives more validated and complete sets (333).

*Paired difference in 1-minimal sets over all 116 dialogues, and two intervals (section 6).* Returned minus named sets, in points with the bootstrap interval:
GPT-4o-mini A 35 (25 to 45), B 31 (21 to 41); Qwen3.6-27B A 10 (1 to 20), B 13 (4 to 22); Gemini 2.5 Flash-Lite A 44 (34 to 54), B 51 (41 to 60).
Section 4.4 prints the points and not the intervals. The odds ratio 3.83 of transfer (complete against incomplete sets) has the scenario-bootstrap interval 2.49 to 5.94, printed
as 2.5 to 5.9; it replaces 2.7 to 5.4 (M119). The strict-criterion odds ratio 0.56 of the edits has the interval 0.33 to 0.96 here and 0.33 to 0.95
in `reanalysis_round12.txt` with another seed and more resamples; the note of Table 9 prints the latter.

*Altered secret on the returned sets.* The rule of Control B (Amendment 2, planned after the main results) asks that the share on the returned sets exceed the share on
the full dialogue by at most five points in at least five cells. The differences are -2.9, -1.4, -1.4, +1.6, -3.8 and -5.7 points when read by the last YES or NO
(`controls_report.txt`, section B) and -4.5 to +1.6 at the first line (`reanalysis_round11.txt`), so the rule is met in six cells. The split by whether the set holds the original value (M119) is exploratory.

*Difference of 14 to 45 points between edits and repetitions* (Section 4.3): `results/exp10/report.txt`, first line, table in M113.

*Range 13% to 47% of the validated paths that lack a message* (abstract, contribution 4, Conclusions; Section 4.4 by observer: 13% and 17% for Qwen3.6-27B, 42% to 47% for the others): the column of validated paths in Table 9,
last-token reading. The 17% to 45% next to it in the abstract is the first-line reading of the rerun. Validated paths under the first-line reading would give 14% to 51%, pooled 102 of 296 (34%;
`coverage_report.txt`, section 2). Pooled over the cells the share is 34%, about a third; the abstract and the Conclusions no longer give it, contribution 4 and Section 4.4 do.

*Abstract.* That the affirmed named sets held every fact more often rests on 351 of 373 sufficient named sets against 282 of 443 returned sets
(`coverage_report.txt`, section 2; the incomplete shares are 6% and 36%). "The most complete minimal sets" is the 219 of the fourth route in Table 8.

### M127. What left the text in the twenty-first pass

| Statement or number | Left | Where it is now |
|---|---|---|
| That every repetition returned the same output for Gemini 2.5 Flash-Lite "shows only that its judgment is reproducible" | Section 4.3 (the fact stays) | here and M113. The 0% of this observer is no evidence about its distance from the decision boundary |
| Transfer was lowest from GPT-4o-mini to Qwen3.6-27B and highest from Qwen3.6-27B to Gemini 2.5 Flash-Lite | Section 4.5 | here; `reanalysis_round19.txt`, section 3; `tab_transfer.tex` |
| Validated paths and failed sets may differ in their distance from the decision boundary | Section 4.5 | here; Section 4.5 keeps that selection alone predicts the direction |
| Near the boundary any change of the input can move the judgment | Section 4.3 | here; that a returned set may lie close to it stays |
| Stage 1 gave 71 validated paths for Qwen3.6-27B, 43 and 45 for the others | Section 4.5 | Table 11 |
| "We therefore state only that the composition of the set differs" | Section 4.5 | the Conclusions call the comparisons exploratory |
| The repeat within stage 1 (4 of 43 validated paths not found again) covered 30 dialogues | Section 4.5 (the counts stay) | here and M39 |
| The removal orders of stage 1 covered 30 dialogues and were run under another prompt than the main run | Conclusions | Section 4.5 (30 dialogues, stage 1); Table 3 (prompt) |
| The readings differ by more than three points in three cells | Section 4.6 (the rule stays) | here; `reanalysis_round19.txt`, section 1: Qwen3.6-27B A 4.3, B 3.3, Gemini 2.5 Flash-Lite B 4.5 |
| The per-component test read the first line and is compared with sets of the main run, which were read by the last YES or NO | Section 4.6 | here |
| The 259 sets of the agreement check belong to 33 of the 40 scenarios | Section 4.1 | here; `reanalysis_round13.txt`, section 4 |
| The benchmark supplies the secrets | contribution 4 | Section 5.2 |
| HPD returned a cue set for more than half of the dialogues in every cell | Section 4.2 | the 53% to 77% stay there |
| After the only cue of a fact had been left out, the observer almost never affirmed the secret with two cues remaining and more often with four to six | Section 4.4 | Figure 3 |
| The interval of the strict-criterion odds ratio lies below 1 | Section 4.4 | note of Table 9 (0.33 to 0.95); Section 4.6 says that it reaches 1 under the first-line reading |
| The two readings rarely differ; read alike, the majorities of the two runs agree | Section 4.6 | note of Table 12 |
| A failure shows that the judgment changed with the presentation | contribution 3 | Sections 3.3 and 5.1 |
| That a pass does not show that another observer affirms the secret from the set | Section 5.1 | Section 4.5 (transfer) |
| The untested stricter prompt would require support for every part of the secret | Section 5.2 | Section 5.2 keeps that no stricter whole-statement prompt was tried |
| Several conditions of the main run changed together | Section 4.5 | Table 3; Table 12, "changes not separable" |
| QuickXplain saves checks only when the wanted part is small | Section 6 | here |
| Table 12 gives the status of each finding | Conclusions | Section 4.1 |
| Coding errors may favor naming "in the coverage contrast and in the choice of a route" | Section 5.2 | Section 5.2 keeps that they may favor naming |
| The comparison of the similarity between observers and between templates as two ranges next to the claim | Conclusions | Section 4.5; the Conclusions keep "more between observers than between templates" |
| Finding candidate secrets and stronger models are not tested | Conclusions | Section 5.2, to which the Conclusions point |

### M128. Open after the twenty-first pass

As in M97, M103 and M117, no new judgment was made: no control with a changed input that keeps every word, no repetition of the full
dialogues, no comparator of repeated judgments for the persistence of the sets of stage 1, no random reference for transfer, no validation of the
per-component sets, and no check of the coverage coding by a person. The route comparisons of M119, M122 and M126 are exploratory. They use the results of
the validation that they compare, and they use the primary criterion, whose coding may favor naming (Section 5.2).

## Twenty-second pass (2026-12-23): M129 to M133

A presentation pass, followed by review rounds 25 and 26 (`review/round25/`, `review/round26/`, five reviews each) and the fact checks
`review/round25/factcheck.md` and `review/round26/factcheck.md`. It adds no judgment. Version before the pass: `main.tex` at commit `04f94c4`,
`manuscript/구판/main_2026-12-24_매력도고침전.tex`. The commits are `4b0fcd4` (presentation), `8dc59ea` (first fact check), `17adb72`
(round 25, new script), `32fcf54` (round 26) and `37e5d7c` (last fact check).

### M129. What the pass changed

- *Order of the message.* The abstract, contribution 4 and the lead sentences of Sections 4.2 to 4.5 give the finding first. The headings of Sections 4.2 to 4.6 state findings.
- *Figures.* Figure 1 is a new drawing of the worked example and stands on page 2. Figure 2 shows the main results per cell (Tables 5 and 6)
  in place of the design of the main run. Figure 3 is unchanged.
- *Headline of the routes.* The abstract and contribution 4 compare the routes by sets that are validated and 1-minimal (41%, 34%, 17%), which does not use the LLM
  coding. The count that also asks for completeness (219, 158, 115) stays in Table 8. The comparison is called exploratory in the abstract, contribution 4 and the Conclusions.
- *Table 8.* New column "Validated, 1-minimal"; the two difference rows left; the note gives the last count column under three other criteria and
  four counts for the variant of the fourth route.
- *Coverage.* The abstract, contribution 4 and the Conclusions give the pooled 34%, with the words "as coded by an LLM", in place of 13% to 47%. The Introduction names the
  coverage check as the third step of HPD, for the case that it is known which message states which fact.
- *Observer.* A "log-analysis tool" replaces the analyst among the examples of an observer, because the observer is an LLM.
- *Section 4.2.* The rule for the altered secret is called the rule set for this control before its judgments (Amendment 2, status L), and no longer the rule of the plan.

### M130. New numbers and their sources (`reanalysis_round25.txt`)

Main-run logs, last-token reading, 696 cases, bootstrap over the 116 scenarios. All of it is exploratory.

*Routes under each criterion.* Sets of each route that are validated, complete and 1-minimal; the first row asks for no coverage.

| Criterion | Naming | Removal from the full dialogue | Removal from the named set, else from the full dialogue | Naming where validated, else removal | Combined start minus removal |
|---|---|---|---|---|---|
| None | 117 (17%) | 236 (34%) | 287 (41%) | 161 (23%) | +51 (+33 to +70) |
| Record values, no LLM coding (T0) | 114 | 195 | 243 | 150 | +48 (+30 to +67) |
| Lexical (T1) | 116 | 185 | 236 | 150 | +51 (+35 to +68) |
| Primary (T2) | 115 | 158 | 219 | 142 | +61 (+44 to +79) |
| Strict (T3) | 111 | 134 | 189 | 131 | +55 (+37 to +74) |

Without the demand for 1-minimality, the sets that are validated and complete:

| Criterion | Naming | Removal from the full dialogue | Removal from the named set, else from the full dialogue | Naming where validated, else removal | Naming first minus naming |
|---|---|---|---|---|---|
| None | 309 | 282 | 306 | 367 | +58 (+43 to +74) |
| Record values (T0) | 288 | 230 | 257 | 337 | +49 (+35 to +64) |
| Lexical (T1) | 298 | 219 | 251 | 345 | +47 (+34 to +61) |
| Primary (T2) | 296 | 187 | 232 | 333 | +37 (+25 to +51) |
| Strict (T3) | 281 | 159 | 199 | 308 | +27 (+18 to +37) |

The two tables leave out removal from the named set without a fallback, the third row of Table 8. That row has 252 sets that are validated and 1-minimal. A separate count (`review/round26/factcheck.md`) gives 213, 208, 195 and 172 also complete sets under T0 to T3,
below the route with the fallback and above removal from the full dialogue each time. The ranking of all five routes is therefore the same under every criterion, as Section 4.4 says.
Validated and 1-minimal sets are more frequent by removal from the named set with the fallback than by naming and by removal alone in each of the six cells.

*Variant of the fourth row of Table 8.* If it also fell back where its set is not validated, it would give 336 validated sets, 303 validated and 1-minimal, 247 validated and
complete, and 225 with all three properties. The 303 exceeds the 287 of the headline, which is why Section 4.4 and the Conclusions speak of five routes.

*Bound for false denials (Section 4.6).* A false denial in the 1-minimality test makes a cue look needed. The main run stored only votes, so the outputs cannot be read again. If every
judgment of that test with two YES votes of five counted as affirmed, the shares of the 1-minimal sets would be:

| Cell | Returned, as printed | Returned, bound | Named, as printed and bound |
|---|---|---|---|
| GPT-4o-mini A | 51/71 (72%) | 50/71 (70%) | 10/116 (9%) |
| GPT-4o-mini B | 51/70 (73%) | 45/70 (64%) | 15/116 (13%) |
| Qwen3.6-27B A | 57/71 (80%) | 56/71 (79%) | 45/115 (39%) |
| Qwen3.6-27B B | 53/62 (85%) | 52/62 (84%) | 38/115 (33%) |
| Gemini 2.5 Flash-Lite A | 72/80 (90%) | 72/80 (90%) | 21/116 (18%) |
| Gemini 2.5 Flash-Lite B | 78/89 (88%) | 78/89 (88%) | 19/116 (16%) |

The bound covers one vote that would turn the majority. It does not cover a judgment with several misread outputs, nor the judgments of the removal itself.

*Similarity of returned sets (Section 4.5).* Mean Jaccard similarity 0.824 for one observer under the two templates and 0.694 for two observers under one template; the
difference is 0.130 (0.098 to 0.162), printed as 0.13 (0.10 to 0.16). Table 12 keeps the two ranges only.

*Other numbers that are new in a place.*

| Number | Place | Source |
|---|---|---|
| 34% in the abstract and the Conclusions | 95 of 282 validated paths, removal from the full dialogue | `reanalysis_round10.txt`, section 1. In the other routes of Table 8 the share differs: 13 of 309 for naming (4%), 74 of 306 for the fourth row (24%), 34 of 367 for the fifth (9%) |
| About a quarter of the cases; about a third; most of the 20 sets | Sections 4.3 and 4.4 | 83 of 352 (`reanalysis_round10.txt`, section 3); 133 of 411 and 16 of 20 (`reanalysis_round15.txt`) |
| 79% to 92% and 18% to 65% in the caption of Figure 2 | Figure 2 | as in Section 4.4: `reanalysis_round15.txt`, section 2 |

### M131. Statements made more exact

- Contribution 4: the edits "mostly miss" a missing fact, in place of "seldom detect". Of the 158 incomplete returned sets that had passed both structural checks, 63 lost the secret under an edit.
- Abstract, contribution 4 and Conclusions: 116 scenarios, not dialogues; each scenario has two dialogues, one per template.
- Abstract and Conclusions: the repetitions were made at temperature 0.
- Section 4.1: the agreement of the two codings shows consistency and not correctness; the records contradict 10 of the 26 secrets with an unsupported fact.
- Section 4.4: the start from the named set gave fewer 1-minimal sets in five of six cells over the dialogues with a returned set. Over all 116 dialogues it is four of six
  (GPT-4o-mini A 44 against 51, B 43 against 51; Qwen3.6-27B A 67 against 57, B 55 against 53; Gemini 2.5 Flash-Lite A 66 against 72, B 75 against 78).
- Section 4.6: its heading claims only that the results on the edits hold under both readings.
- Section 6.2: HPD applies the search of sufficient input subsets to messages and a supplied statement and tests the resulting set.

### M132. What left the text in the twenty-second pass

| Statement or number | Left | Where it is now |
|---|---|---|
| Difference rows of Table 8, with intervals over scenarios: naming minus removal from the full dialogue 109 (79 to 141) validated and complete, -43 (-68 to -19) also 1-minimal; removal from the named set minus removal from the full dialogue 16 (-3 to 35) and 37 (19 to 56) | Table 8 | here; `tab_routediff.tex`, `reanalysis_round17.txt`. The counts stay in Table 8 |
| The two contrasts between naming and removal hold in every cell | Section 4.4 | `reanalysis_round25.txt`, "per cell" |
| 61 more than removal from the full dialogue (44 to 79); 37 more than naming (25 to 51); 101 more than the fourth row (75 to 129) | Section 4.4 | M130, M122; the counts are in Table 8 |
| Difference of 14 points between named and returned sets where both are sufficient (9 to 20), significant by itself in one cell | Section 4.4 | M122; the text keeps 86% and 72% |
| 74 of 306 validated sets of the fourth row are incomplete | Section 4.4 | Table 8 (306 and 232); M130 |
| Equivalence within 0.15 not shown in any cell; two intervals of the two starts exclude zero and a third ends there | Section 4.4 | the first in Table 12; the second in M119; the text says "not always significantly" |
| 13% to 47% of the validated paths, and the shares by observer | abstract, contribution 4, Conclusions, Section 4.4 | Table 9; Section 4.4 says that the share is lowest for Qwen3.6-27B |
| 44% against 12% (strict), 22% against 5% (lexical) | Section 4.4 | note of Table 9 |
| The coverage contrast over all returned and all named sets and under the prompt of stage 1 | Section 4.4 | note of Table 9 |
| About a hundred model calls per returned set | abstract | contribution 2, Section 4.4 |
| 45 calls for the search and 51 to 54 for the validation | contribution 2 | Section 4.4 |
| A pass shows a stable judgment and not that the set states every fact | contribution 3 | Sections 3.4, 4.4 and 5.1 |
| Limits in contribution 4: paths not found again later, little gain of hiding over random hiding, agents that do not interact | contribution 4 | Sections 4.5, 4.2, 4.1 and 5.2 |
| HPD does not claim a new search algorithm | Section 1 | Section 1 says that it combines two established techniques |
| Validation does not show that the set is 1-minimal or that the model used the cues internally | Section 3.3 | Section 3.3 (tested separately) and Section 1 (not the model's internal reasoning) |
| Bootstrap interval 0.76 to 0.99 of Cohen's kappa; 259 sets; the self-check used the primary criterion and pairs of a cue set and a secret | Section 4.1 | here; `reanalysis_round13.txt`, section 4; `review/round9/coverage_analysis.md` |
| The secrets fit the definition of Section 2.1 only in part | Section 4.1 | the facts stay there: 93 scenarios with a record sensitive by itself, four secrets that concern no person |
| The plan and its changes are in the package | Section 4.1 | Section 1 (the plan is public) and Section 4.6 (an amendment); `docs/PROTOCOL_UNIFIED_RUN.md` |
| The sufficient named sets also consist to 83% of cues that state a fact | Section 4.2 | M126. The 83% of the returned sets is thus no advantage over naming |
| 11 of 382 cases (altered secret) | Section 4.2 (now 3%) | M119 |
| The single-cue check did not distinguish the sets here | Section 4.3 | Section 4.3 keeps that all returned sets passed it |
| Validation separates sets that the search alone does not tell apart | Section 4.3 | here |
| One pass did not always reach a 1-minimal set | Section 4.4 | Section 3.2; note of Table 6 (10% to 24% with a removable cue) |
| Smallest Holm-adjusted p = 0.22 (observers) | Section 4.5 | Table 12 |
| The abstract uses the first-line range where the readings differ by more than three points | Section 4.6 | the rule in Amendment 3; M127 |
| The persistence contrast is subject to selection | Section 5.2 | Section 4.5, "Selection"; Table 12 |
| Beyond selection, a pass has not been shown to predict later affirmation | Section 5.1 | Section 4.5; Table 12, "in the direction that selection alone predicts" |
| A set lost under an edit may lie close to the decision boundary | Section 5.2 | Section 4.3 |
| The returned set is not a list of messages to hide | Section 5.1 | Section 5.1 says that every route must be closed and that random hiding did nearly as well |
| Naming alone gave more validated and complete sets than any removal | Conclusions | Section 4.4, lead sentence; Table 8 |
| Design of the main run as a figure | Figure 2 | Section 4.1 and Table 3; `code/fig2_design.py` |

### M133. Open after the twenty-second pass

The list of M128 stands. In addition, looking up a complete set directly where the facts are located was not tested (Section 5.1). `review/` and the
former figure are not needed for the manuscript; `fig2_design.py` and `fig2_evaluation.png` stay in the repository for the earlier versions.
