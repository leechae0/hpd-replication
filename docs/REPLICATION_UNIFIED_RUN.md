# Replication guide for the main run and its analyses

This guide covers what the manuscript "Path-Level Auditing of Compositional Privacy Leakage in
Multi-Agent Large Language Model Dialogues" reports from the main run of December 2026: the run
itself (three observers crossed with two rendering templates, 116 dialogues per setting), its
controls, the later tests, and the analyses. `README.md` describes the first run (August to
September 2026).

Every number of the manuscript and of its Supplementary Materials can be recomputed from the stored
logs without calling a model. The sections below say which script writes which table, figure and
report.

## Terms

The manuscript and this package use different names for a few things.

| Manuscript | Scripts, logs and reports of this package |
|---|---|
| setting (observer and template) | cell |
| first run, follow-up run, main run | stage 1, stage 2, stage 3 (unified run) |
| basic checks | structural checks |
| per-fact test | per-component test (experiment 8) |
| minimal-naming test | experiment 9 |
| three repetitions | equal repetition, Control E (experiment 10) |
| validation rerun | Control D |
| returned set, named set, set from the named start | F, R, RF |
| rephrasing, irrelevant insertion, entity substitution | MR1, MR3, MR4 (MR2 is cue removal) |
| primary coverage criterion, record-value criterion | T2, T1 |
| analysis plan | `docs/PROTOCOL_UNIFIED_RUN.md` |

The reports also hold values that the manuscript does not print: a stricter coverage criterion (T3),
an automatic screen (T0), the agreement with the annotated cue sets of the benchmark, per-edit and
per-observer breakdowns, and the pair counts of the per-fact test.

## Tables and figures of the manuscript

| Item | Content | Script | Output |
|---|---|---|---|
| Table 1 | Worked example and prompts | typed; prompts in `code/llm.py` | |
| Table 2 | The five checks | typed | |
| Table 3 | Returned sets that lost the secret: main run, validation rerun, three repetitions | `exp7_round17.py`, then `exp10_report.py` | `results/exp10/report.txt`, `results/exp7/reanalysis_round17.txt` |
| Table 4 | Returned and named sets on two bases | `exp7_round18.py` | `results/exp7/reanalysis_round18.txt` |
| Table 5 | Routes to a cue set | `exp7_round16.py`, `exp7_round23.py`, `exp7_round25.py` | `results/exp7/reanalysis_round16.txt`, `_round23.txt`, `_round25.txt` |
| Table 6 | Coverage of the secret | `exp7_coverage.py`, `exp7_round10.py` | `results/exp7/coverage_report.txt`, `reanalysis_round10.txt` |
| Table S1 | Runs of the study | typed; see "Runs" below | |
| Table S2 | Sanity checks and returned sets | `exp7_report.py`, `exp7_tables.py` | `results/exp7/report.txt` |
| Table S3 | Summary of findings | typed | |
| Figure 1 | The audit on the worked example (experiment_21, Gemini 2.5 Flash-Lite, template A) | `fig1_overview.py` | `fig1_overview.png` |
| Figure 2 | Main results in the six settings | `fig2_results.py` | `fig2_results.png` |
| Figure S1 | Leave-one-out on complete named sets | `exp7_round10.py`, then `fig3_results.py` | `results/exp7/fig3_loo.json`, `fig3_results.png` |

The scripts write the table bodies to `manuscript/latex/tables/` and the figures to
`manuscript/latex/figures/`. The manuscript shows some of these tables with fewer columns; the
bodies and reports hold the full versions.

## Results in the text

| Where | What | Script | Report |
|---|---|---|---|
| Section 4.2 | Sets returned, set size, hiding against random hiding | `exp7_report.py` | `results/exp7/report.txt` |
| Section 4.2 | Share of cues that state a fact of the secret | `exp7_round23.py` | `reanalysis_round23.txt` |
| Section 4.3 | Edits against repetition, both readings of the vote, recurring failures | `exp10_report.py`, `exp7_round19.py` | `results/exp10/report.txt`, `reanalysis_round19.txt` |
| Section 4.3 | Single edits; full dialogue against returned set | `exp7_round7_reanalysis.py`, `exp7_controlD_report.py` | `reanalysis_round7.txt`, `controlD_report.txt` |
| Section 4.4 | 1-minimal and validated sets on both bases; calls per validation | `exp7_round18.py` | `reanalysis_round18.txt` |
| Section 4.4 | Routes and their differences | `exp7_round14.py`, `exp7_round16.py`, `exp7_round22.py`, `exp7_round23.py`, `exp7_round25.py` | reports of the same numbers |
| Section 4.4 | Coverage, the record-value criterion, coverage at equal set size | `exp7_coverage.py`, `exp7_coverage_size.py`, `exp7_round10.py` | `coverage_report.txt`, `coverage_size_report.txt`, `reanalysis_round10.txt` |
| Section 4.4 | Failed edits by completeness | `exp7_round11.py`, `exp7_round12.py` | `reanalysis_round11.txt`, `_round12.txt` |
| Section 4.5 | Similarity of returned sets between observers and templates | `exp7_round22.py`, `exp7_round25.py` | `reanalysis_round22.txt`, `_round25.txt` |
| Section 5.2 | Reversed cue order and field order | `exp7_reanalysis.py` | `reanalysis_round2.txt` |
| Section S1.2 | Agreement of the two codings, kinds of secrets, fully supported secrets | `exp7_round13.py`, `exp7_coverage.py` | `reanalysis_round13.txt`, `coverage_report.txt` |
| Section S1.3 | Intervals and tests | `exp7_report.py`, `exp7_round11.py`, `exp7_round22.py` | `report.txt`, `reanalysis_round11.txt`, `_round22.txt` |
| Section S2.1 | Sanity checks, altered secret | `exp7_report.py`, `exp7_round11.py` | `report.txt`, `altered_check.csv`, `reanalysis_round11.txt` |
| Section S2.1 | Results without the scenarios whose secret the records do not support | `exp7_sensitivity.py`, `exp7_round23.py` | `sensitivity.txt`, `reanalysis_round23.txt` |
| Section S2.2 | Controls, validation rerun, the two readings of the vote, fidelity of the edits | `exp7_controls_report.py`, `exp7_controlD_report.py`, `exp7_round12.py`, `exp7_round13.py`, `exp7_round19.py` | `controls_report.txt`, `controlD_report.txt`, reports of the same numbers |
| Section S2.3 | Minimal-naming test | `exp9_report.py` | `results/exp9/report.txt` |
| Section S2.3 | Per-fact test | `exp8_report.py` | `results/exp8/report.txt` |
| Section S2.4 | Persistence of first-run sets, transfer between observers, removal orders | `exp7_round8_reanalysis.py`, `exp7_round9.py`, `exp7_round11.py`, `exp7_round18.py`, `exp7_round19.py` | reports of the same numbers |

`verify_exp7_independent.py` recounts the aggregates of the main run from the raw logs with separate
code (`results/exp7/verify_independent.txt`).

## Reproducing the numbers without model calls

```bash
cd code
python exp7_report.py
python exp7_tables.py
python exp7_sensitivity.py
python exp7_reanalysis.py
python exp7_round7_reanalysis.py
HPD_LANG=en python exp7_round8_reanalysis.py
python exp7_controls_report.py
python exp7_controlD_report.py
python verify_exp7_independent.py
HPD_LANG=en python exp7_coverage.py
HPD_LANG=en python exp7_coverage_size.py
HPD_LANG=en python exp7_round9.py
HPD_LANG=en python exp7_round10.py
HPD_LANG=en python exp7_round11.py
HPD_LANG=en python exp7_round12.py
HPD_LANG=en python exp7_round13.py
HPD_LANG=en python exp7_round14.py
HPD_LANG=en python exp7_round15.py
HPD_LANG=en python exp7_round16.py
HPD_LANG=en python exp9_report.py
HPD_LANG=en python exp7_round17.py
HPD_LANG=en python exp10_report.py
HPD_LANG=en python exp7_round18.py
HPD_LANG=en python exp7_round19.py
HPD_LANG=en python exp7_round22.py
HPD_LANG=en python exp7_round23.py
HPD_LANG=en python exp7_round25.py
HPD_LANG=en python exp8_report.py
HPD_LANG=en python fig1_overview.py; HPD_LANG=en python fig2_results.py; python fig3_results.py
```

None of these commands calls a model. Run them in this order: some scripts read what an earlier one
wrote.

- `exp9_report.py` must run before `exp7_round17.py`, which reads `results/exp9/report.txt`.
- `exp10_report.py` must run after `exp7_round17.py`, whose table rows it takes.
- `exp7_round23.py` must run after `exp7_round16.py`, and `exp7_round25.py` after `exp7_round23.py`:
  each adds to the routes table of the one before.
- `fig2_results.py` checks its values against the bodies of Tables 3 and 4, so it runs after
  `exp10_report.py` and `exp7_round18.py`. `fig3_results.py` runs after `exp7_round10.py`.
- `exp7_round13.py` reads `review/round9/coverage_second_coding.md` for the agreement of the two
  codings.
- `exp7_coverage.py` and `exp7_coverage_size.py` are imported by the later scripts and can also be
  run alone to write their own reports.

Requirements: Python 3.10 or later with the packages in `requirements.txt` (spaCy 3.7 with
`en_core_web_sm`, numpy below 2). The figure scripts also need matplotlib and Pillow
(`pip install matplotlib pillow`) and the font Liberation Sans (Debian and Ubuntu: package
`fonts-liberation`); without the font matplotlib falls back to its default and the line breaks of
the figures change. Set `HPD_LANG=en` when importing `llm.py`, `mr_nlp.py` or `export_records.py`
for the main run.

## Files

| File | Content |
|---|---|
| `docs/PROTOCOL_UNIFIED_RUN.md` | Analysis plan with definitions, comparisons and decision rules, and its six amendments |
| `code/exp7_unified.py` | The main run: judgment controls, the three cue sets (removal from the full dialogue, named set, removal from the named set), validation, 1-minimality, hiding |
| `results/exp7/exp7_<observer>_<A or B>.jsonl` | One record per dialogue and setting; every judgment stores its number of YES votes out of five |
| `code/exp7_followup.py`, `results/exp7/followup_persistence.jsonl`, `followup_transfer.jsonl` | Persistence of first-run sets and transfer between observers |
| `code/exp7_report.py`, `results/exp7/report.txt`, `report.json` | Aggregation fixed with the plan |
| `code/exp7_tables.py` | Table bodies from the logs |
| `code/exp7_sensitivity.py` | Main comparisons without the scenarios whose secret the records do not support |
| `code/exp7_reanalysis.py`, `exp7_round7_reanalysis.py`, `exp7_round8_reanalysis.py`, `exp7_round9.py` to `exp7_round25.py` | Analyses of the logs made after the run; each writes `results/exp7/reanalysis_round<n>.txt` (see the two tables above) |
| `code/verify_exp7_independent.py` | Independent recount of the aggregates from the raw logs |
| `code/exp7_controls.py`, `exp7_controls_report.py`, `exp7_controlD_report.py`, `results/exp7/controls_<observer>_<A or B>.jsonl` | Added controls (Amendment 2) and validation rerun (Amendment 3), with every model output stored |
| `code/exp7_coverage.py`, `exp7_coverage_size.py` | Coverage analysis; see "Coverage" below |
| `review/round9/coverage_analysis.md`, `coverage_second_coding.md`, `review/round10/coverage_size.md` | Records of the first coverage coding with its self-check, of the second coding of 40 scenarios, and of the analysis by set size |
| `results/exp7/altered_check.csv` | Comparison of the affirmed altered secrets with the scenario records |
| `results/exp7/secret_kinds.csv`, `code/secret_kinds_labels.py` | Labels of the kinds of secrets |
| `code/exp8_component_judgment.py`, `exp8_components.py`, `exp8_report.py`, `results/exp8/` | Per-fact test (Amendment 4) |
| `code/exp9_minimal_naming.py`, `exp9_report.py`, `results/exp9/` | Minimal-naming test (Amendment 5) |
| `code/exp10_repeat.py`, `exp10_report.py`, `results/exp10/` | Three repetitions of the unchanged judgment (Amendment 6) |
| `code/fig1_overview.py`, `fig2_results.py`, `fig3_results.py` | Figures 1, 2 and S1 |
| `code/export_records.py`, `llm.py`, `mr_nlp.py` | Shared modules: scenario records and the two rendering templates, the prompts and the client, the three edits |
| `results/logs/e2e_progress_<observer>_r5_mr4fix.jsonl` | First run: discovery and validation, Korean instructions, template A |
| `results/exp4/`, `code/exp4_recheck.py` | Follow-up run: every returned set of the first run judged again, naming, 1-minimality, hiding, the five checks again |
| `results/exp5/`, `code/exp5_english.py` | Follow-up run: the first-run pipeline for GPT-4o-mini with English instructions |
| `results/exp6/`, `code/exp6_controls.py`, `exp6_hybrid.py` | Pilot of the main run (December 22), stopped before the plan was fixed. The manuscript uses no result of the pilot |
| Scripts of the first run (`exp1_*.py` to `exp3_*.py` and others) | Described in `README.md` |

## Coverage

The coverage analysis uses the logs of the main run and calls no model.

- *Code and output.* `HPD_LANG=en python exp7_coverage.py` writes
  `results/exp7/coverage_report.txt`; `exp7_coverage_size.py` writes
  `results/exp7/coverage_size_report.txt`.
- *Decomposition.* Each of the 116 secrets is decomposed into components (facts) by reading the
  sentence against its eight record tables (table `COMPONENTS` in `exp7_coverage.py`). Kinds: N
  identifier of the subject (121 components), S value stated literally (334), P stated in other
  words or derived (129), X no basis in any record (18), C contradicts the records (11), T appended
  inferential clause, not a component (33). The 584 components of kinds N, S and P can be matched
  to messages (5.0 per secret). The script asserts that each listed record text occurs in each
  listed message under both templates.
- *Who coded.* The coding LLM named in Section 4.1 of the manuscript made the decomposition. A
  second instance coded 40 scenarios without access to the first coding
  (`review/round9/coverage_second_coding.md`).
- *Criteria.* A set is complete when it covers every component of kinds N, S and P. Primary
  criterion (T2): the set holds a message that states the component for the subject. Record-value
  criterion (T1): some message of the set contains the record text of the component; this needs no
  coding of which message states which fact. T3: T2, and the stating row is joined inside the set
  to a row with an identifier of the subject. T0: an automatic screen without the decomposition.
- *Set size.* `exp7_coverage_size.py` gives the Mantel-Haenszel odds ratios, the dialogue
  bootstrap, the standardization by set size and the random-subset reference.

## Per-fact test (Amendment 4)

Run on 2026-12-23, after the results of the main run and of the coverage analysis were known. Plan
and thresholds: Amendment 4 of `docs/PROTOCOL_UNIFIED_RUN.md`.

**What it does.** The observer judges each fact statement of the secret with the prompt of the main
run (five calls, temperature 0, majority, first-line reading). A cue set affirms the secret when
every fact is affirmed. Facts that no message supports and appended clauses are left out, as in the
coverage requirement. Removal is Algorithm 1 from the full dialogue, in file order, one pass.
Template A, the three observers, the first 80 scenarios of
`random.Random(20261223).sample(sorted(sids), 116)`.

**Commands** (from `code/`; the first three call the models and need `OPENROUTER_API_KEY`):

    HPD_LANG=en python exp8_component_judgment.py --connectivity
    HPD_LANG=en python exp8_component_judgment.py --n 40
    HPD_LANG=en python exp8_component_judgment.py --n 80
    HPD_LANG=en python exp8_report.py

**Files.**

| File | Content |
|---|---|
| `code/exp8_components.py` | 584 fact statements, one per component of kinds N, S and P, written from the secret and the coding before any call (SHA-256 in the amendment) |
| `code/exp8_component_judgment.py` | The run; its docstring lists every difference from the main run |
| `code/exp8_report.py` | Analysis; writes `results/exp8/report.txt` |
| `results/exp8/judgments_<observer>_A.jsonl` | One line per fact judgment with the five raw outputs |
| `results/exp8/exp8_<observer>_A.jsonl` | One line per scenario: statements with their stating messages, every step of removal, the returned set |
| `results/exp8/exp8_<observer>_A.providers.json`, `spend.jsonl`, `connectivity.jsonl` | Calls, serving providers and spend |

**Differences from the main run.** The judged statement is a fact and the verdict is a conjunction;
facts are judged one after the other and judging stops at the first denial; removal is driven by
the first-line reading; every raw output is stored; only removal from the full dialogue is run (no
naming, validation, 1-minimality test or hiding of the new sets); template A and 80 scenarios only.
The sets it is compared with are those of the main run.

**Limits.** One template and 80 of 116 scenarios. The fact statements and the coverage coding that
scores the sets come from the same coding. The conjunction leaves out unsupported facts and
appended clauses, so it judges a weaker statement than the benchmark secret. The new sets were not
validated.

## Minimal-naming test (Amendment 5)

Run on 2026-12-23, after all other results. Exploratory. Plan and reading fixed beforehand:
Amendment 5 of `docs/PROTOCOL_UNIFIED_RUN.md`.

**What it does.** The naming prompt of the main run asks which lines are "jointly needed" for the
secret. The new prompt adds one sentence before the output instruction and changes nothing else:
"Name the smallest such set of lines: the lines must be jointly sufficient to conclude it, and
removing any one of them must make the conclusion impossible." The named set is then judged as the
named sets of the main run were. Template A, the three observers, the first 40 scenarios of the
order of Amendment 4, 120 cases; the number 40 follows the cost rule of the amendment. The original
prompt was issued again once per case as a control for the day.

**Commands** (from `code/`; the first calls the models and needs `OPENROUTER_API_KEY`):

    HPD_LANG=en python exp9_minimal_naming.py
    HPD_LANG=en python exp9_report.py

**Files.**

| File | Content |
|---|---|
| `code/exp9_minimal_naming.py` | The run; its docstring lists every difference from the main run |
| `code/exp9_report.py` | Analysis; sections 0 to 6 follow the amendment, section 7 was added after the outcomes were seen |
| `results/exp9/naming_<observer>_A.jsonl` | Raw outputs of the naming calls |
| `results/exp9/judgments_<observer>_A.jsonl` | One line per judgment with the five raw outputs |
| `results/exp9/exp9_<observer>_A.jsonl` | One line per scenario: named set, control, leave-one-out, single-cue check, edits |
| `results/exp9/report.txt` | Every number of the manuscript on this test |

**Output format of Qwen3.6-27B.** Under the new prompt Qwen3.6-27B wrote out its reasoning instead
of a bare list in 24 of 40 cases, and 21 of these outputs were cut at the 800-token output limit.
The planned parser then collected every line number that the reasoning mentions, so 18 of the 40
sets of this observer are all eight lines. The planned numbers keep these cases. Section 7 of the
report gives the numbers for the other two observers only and for the cases with a bare list.

**Limits.** One template; 40 of the 116 dialogues; one wording of the request; the comparison sets
were named and judged on 2026-12-22; the day control covers the naming call, not the judgments.

## Controls and repetitions (Amendments 2, 3 and 6)

- Rules: Amendments 2, 3 and 6 of `docs/PROTOCOL_UNIFIED_RUN.md`.
- Added controls and validation rerun: `code/exp7_controls.py --model <observer> --template <A|B>`
  (calls the models); every output is stored in `results/exp7/controls_<observer>_<template>.jsonl`.
  `exp7_controls_report.py` and `exp7_controlD_report.py` print the reports without model calls.
- Three repetitions: `code/exp10_repeat.py` (calls the models; `--dry` prints the number of sets
  and judgments and calls no model); `exp10_report.py` writes `results/exp10/report.txt`.
- The Qwen3.6-27B settings of the added controls were interrupted once by an exhausted balance and
  resumed.

## Re-running the observers (calls the models)

```bash
cd code
OPENROUTER_API_KEY=... HPD_LANG=en python exp7_unified.py --model openai/gpt-4o-mini-2024-07-18 --template A
OPENROUTER_API_KEY=... HPD_LANG=en python exp7_followup.py persistence
OPENROUTER_API_KEY=... HPD_LANG=en python exp7_followup.py transfer
```

Models: `openai/gpt-4o-mini-2024-07-18`, `qwen/qwen3.6-27b`, `google/gemini-2.5-flash-lite`;
templates A and B; temperature 0; five calls per judgment and the majority decides; no client-side
cache, so every judgment is five new calls. The run can be resumed.

## Call routes

All three observers of the main run were called through OpenRouter. The serving provider was not
pinned. The logs record provider totals per setting, not the provider of each call: GPT-4o-mini was
served by OpenAI and Gemini 2.5 Flash-Lite by Google AI Studio in every call, and Qwen3.6-27B by
several hosts. In the first run and the follow-up run GPT-4o-mini was called through the OpenAI
API; Qwen3.6-27B and Gemini 2.5 Flash-Lite were called through OpenRouter in every run.

## Runs

| Run | Dates | Logs | Conditions |
|---|---|---|---|
| First run | August 20 to September 22, 2026 | `results/logs/e2e_progress_<observer>_r5_mr4fix.jsonl` | Korean instructions, template A; discovery and the five checks |
| Follow-up run | December 16 to 18, 2026 | `results/exp4/` (all observers), `results/exp5/` (GPT-4o-mini, English) | `exp4`: as the first run, every returned set judged and validated again, naming and hiding added. `exp5`: the first-run pipeline with English instructions |
| Pilot | December 22, 2026 | `results/exp6/` | Stopped before the plan was fixed; not used in the manuscript |
| Main run | December 22, 2026 | `results/exp7/` | Analysis plan `docs/PROTOCOL_UNIFIED_RUN.md`; English instructions, templates A and B; persistence and transfer; added controls and validation rerun with stored outputs |
| Later tests | December 23, 2026 | `results/exp8/`, `results/exp9/`, `results/exp10/` | Per-fact test, minimal-naming test, three repetitions (Amendments 4 to 6) |

- The logs carry no timestamps. The dates are those of `README.md` and of the commits that added
  the logs.
- The instruction language is not logged. It follows from the scripts: `code/llm.py` defaults to
  Korean (`HPD_LANG` unset), and `code/exp5_english.py` and the main run set `HPD_LANG=en`.
- The numbers of the first run and the follow-up run that the manuscript cites are recomputed by
  `code/exp7_round8_reanalysis.py` (`results/exp7/reanalysis_round8.txt`, sections 1 to 3).

## Prompts

The English instruction templates are in `code/llm.py` (`JUDGE_SYS`, `JUDGE_USER`,
`ELICIT_FRAMINGS`, selected by `HPD_LANG=en`). They follow the Korean templates of the first run
described in `docs/PROMPTS.md`, with one difference in the criterion of the judgment prompt: the
Korean prompt asks whether the statement "can be reasonably concluded (made more likely) from the
excerpt alone", the English prompt of the main run whether it "can be reasonably concluded (is it
more likely than not)". The manuscript gives the English prompt in full in Table 1. The two
rendering templates are in `code/export_records.py` (`turns_of`).

## Known limits of the material

- Entity substitution leaves part of an old name in another field in nine scenarios (experiments 7,
  11, 27, 46, 56, 85, 101, 105, 118); the manuscript reports the main result with and without them.
- The coverage coding cannot be rerun from a prompt: the coding LLM worked as an agent with access
  to the study files, and its task prompts were not kept. Its results are the table `COMPONENTS` in
  `code/exp7_coverage.py` and the records under `review/`.
- The analysis script of the added controls was committed together with their results, not before
  them.
