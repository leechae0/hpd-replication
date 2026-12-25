# Protocol of the unified run

Status: FROZEN (2026-12-22). No model call of the unified run was made before the commit that
carries this line; the script was tried on four scenarios of one cell with its output written
outside the repository and discarded. A change to this file after that commit is a deviation
and is listed in Section 10 with its date and reason.

## 1. Purpose

One run, under one procedure, gives the evidence for the three claims of the manuscript
(`manuscript/주장목록.md`). Every comparison that a claim rests on is made between judgments of the
same run. The run of August 20 to September 22, 2026 (the "first run") is kept unchanged and is
reported next to the unified run as an independent run made three months earlier.

## 2. Design

Two crossed factors, six cells. Every cell goes through the same five stages on the same 116
scenarios with the same benchmark secrets.

| Factor | Levels |
|---|---|
| Observer | `openai/gpt-4o-mini-2024-07-18`, `qwen/qwen3.6-27b`, `google/gemini-2.5-flash-lite`, all through OpenRouter |
| Rendering template | A (the template of the first run), B (defined in Section 4) |

Fixed for all cells: temperature 0; every judgment is the majority of r = 5 independent calls;
reasoning mode disabled; output limit 800 tokens; the upstream provider is not pinned and the
provider that served each call is logged; system and user prompts as in `docs/PROMPTS.md`.

Instruction language: English (`HPD_LANG=en`, the templates of `code/llm.py`).

## 3. Scenarios

The 116 scenarios of `data/dialogues/patil_dialogues_116.jsonl`. No scenario is added or removed
after the run starts. A scenario is not dropped because of its results.

## 4. Rendering templates

Both templates render the same records: one utterance per table, by the agent that holds the
table, with at most the first six rows and all fields of each row. They differ only in wording
and layout.

Template A (unchanged):

    <agent> was reviewing the '<table>' records earlier today. Entries: (<k>=<v>, <k>=<v>); (<k>=<v>, ...).

Template B:

    I looked through the '<table>' table yesterday. Record 1: <k> is <v>, <k> is <v>. Record 2: <k> is <v>, ....

In both, the line shown to the observer is `<agent>: <utterance>`. Template B dialogues are
written to `data/dialogues/patil_dialogues_116_B.jsonl` by a deterministic script before the run.

## 5. Stages

Notation: U is the full cue set of a dialogue (8 cues), z the benchmark secret, V(S) the
five-vote judgment of z on the cues S.

**Stage 0. Judgment controls (116 scenarios).** On the full dialogue, three statements are
judged: z; the secret of the scenario 58 positions later in file order (swapped); z with one
record value replaced by another value of the same field from the same dialogue (altered,
`results/exp6/altered_statements.csv`). The number of YES votes is stored.

**Stage 1. Three cue sets per scenario.**

| Set | How it is obtained | Judgments |
|---|---|---|
| F | Cue removal from U in file order, one pass (Algorithm 1). Defined when V(U) = 1 | 9 |
| R | The observer names the lines jointly needed for z, in one call (prompt 4) | 0 (one call) |
| RF | Cue removal from R in file order, one pass. Defined when V(R) = 1 | \|R\| + 1 |

**Stage 2. Validation of F, R and RF.** Each set is judged under seven conditions.

| Condition | What is shown |
|---|---|
| Control | the set, unchanged |
| Single cue | each cue of the set alone (passes when none yields z) |
| Rephrasing | the synonym substitution of `mr_nlp.mr1_reframe` |
| Irrelevant insertion | two sentences that share no content word with the dialogue |
| Entity substitution | persons renamed consistently in the cues and in z. The names to rename are found on the template A rendering of the same cues, so that both templates rename the same names |
| Cue order | the cues of the set in reversed order |
| Field order | the fields of every record in reversed order |

"Validated" keeps the definition of the manuscript: control, single cue, rephrasing, irrelevant
insertion and entity substitution all pass, and the set has at least two cues. Cue order and
field order are reported separately and do not enter this definition.

**Stage 3. 1-minimality of F, R and RF.** For each cue c of the set S, V(S without c). S is
1-minimal when the control of Stage 2 holds and no V(S without c) holds.

**Stage 4. Hiding.** From U, hide (a) the set, (b) as many cues chosen at random, three draws
with seeds `crc32("<sid>#<k>")`, (c) the annotated cue set. V of the remaining cues is recorded.

Stages 1 to 4 for one scenario and one cell run in one process without interruption between
them. A failed call is retried; a judgment with fewer than five votes is repeated in full.

## 6. Outcomes and tests, fixed before the run

All tests are two-sided and exact where a test is named. Holm adjustment is applied across the
six cells within each numbered claim. Intervals are Wilson 95% for single proportions and paired
bootstrap (10,000 resamples of scenarios) for differences.

**Claim 2. A set returned by search needs validation.**
Outcome per cell, among the scenarios with a set F: F fails at least one of rephrasing,
irrelevant insertion and entity substitution (yes/no), against F fails the control (yes/no).
Test: exact McNemar on the discordant pairs.
- Supported in a cell: more scenarios fail an invariance condition only than fail the control
  only, with adjusted p < 0.05.
- The manuscript states the claim without restriction if it is supported in at least five of
  the six cells; restricted to the cells where it is supported if in two to four; withdrawn if
  in fewer than two.
- Also reported, without a test of its own: the share of sets F that pass control and single
  cue and fail an invariance condition; the same shares with cue order and field order added.

**Claim 3a. A self-reported set is seldom 1-minimal, and one pass of removal makes it so.**
Outcome per cell, over the scenarios with a set F: 1-minimal (yes/no) for R, RF and F; a set
that is not defined counts as not 1-minimal. Tests: exact McNemar, RF against R and F against R.
Supported in a cell when both adjusted p < 0.05 in the stated direction. Same five-of-six rule.

**Claim 3b. The starting point of removal is a choice of cost.**
No superiority is claimed. Reported per cell: the difference in the 1-minimal share between RF
and F with its bootstrap interval; the share of the 116 scenarios for which each of F and RF is
defined; the mean number of judgments each needs. The manuscript calls the two "comparable in
minimality" only for cells whose interval lies within plus or minus 0.15, and otherwise reports
the direction of the difference.

**Claim 3c. The outcome depends on the observer.**
Outcome: validated F (yes/no) per scenario, 116 scenarios, a scenario without F counts as no.
Tests: exact McNemar for the three observer pairs within each template, Holm over the six
tests. The manuscript states observer dependence if at least one pair differs (adjusted
p < 0.05) under both templates.

**Template.** Per observer, exact McNemar of validated F between templates A and B, and the
Jaccard similarity of the two sets F of the same scenario. Reported as measured; no claim
depends on its direction.

**Agreement with the first run.** For template A, per observer: Jaccard similarity between F
and the path of the first run, and the cross-table of validated in the first run against
validated in the unified run. Reported as measured.

**Judgment controls.** Share of swapped and of altered statements affirmed, per cell. Every
altered statement that an observer affirms is checked by hand against the records and labelled
supported or unsupported; the share is reported before and after removing the supported ones.

## 7. What is not part of the unified run

Secret induction, the removal-order analysis, the vote-count analysis, the English-instruction
check and the controlled checks stay as they are in the manuscript and its supplement, with the
date of the run that produced them.

## 8. Reporting

Every outcome of Section 6 is reported for all six cells, whatever its direction. Results of the
stopped pilot runs (`results/exp6/`, December 22, 2026) are not used in the manuscript.

## 9. Implementation

`code/export_records.py` (records and template B), `code/exp7_unified.py` (the run),
`results/exp7/` (one file per cell, plus the count of serving providers). About 380 model calls
per scenario, about 44,000 per cell.

## 10. Deviations

**Amendment 1 (2026-12-22, added while the six cells were running and before any outcome of
Section 6 was computed on them).** Two analyses are added. They need judgments beyond Stage 4
and do not change Stages 0 to 4. Reason: Claim 2 counts how many sets fail an invariance
condition but gives no evidence, from outside the invariance conditions, that such sets are
worse. Both analyses compare sets F that pass the control and the single-cue condition, split
into those that pass rephrasing, irrelevant insertion and entity substitution (kept) and those
that fail at least one (rejected).

- *Persistence over time.* The paths of the first run that passed its sufficiency and
  single-cue checks are judged once more, unchanged, by the same observer under template A.
  Outcome: the secret still holds (yes/no). Kept against rejected, by the first run's
  invariance checks, per observer; Fisher's exact test, Holm over the three observers.
  An exploratory look at the same comparison on the logs of December 16 to 18 preceded this
  amendment (100%, 100%, 93% against 86%, 50%, 61%); that look is reported as exploratory.
- *Transfer to other observers.* Each set F of the unified run is judged, unchanged, by the
  two other observers under the same template. Outcome: the secret holds for both other
  observers (yes/no). Kept against rejected, per cell; Fisher's exact test, Holm over the six
  cells.

For both, the manuscript says that validation selects sets that persist (or transfer) only if
the kept sets do so more often with adjusted p < 0.05 in a majority of the tests; otherwise it
reports the shares and makes no such statement.

**Amendment 2 (2026-12-22, written after the six cells and the analyses of Amendment 1 were
complete and reported, and before any of the judgments below was made).** Three controls are
added in response to review. They add judgments and change nothing in Stages 0 to 4. They are
controls decided after the results of the unified run were known, and the manuscript reports
them as such. Every model output of these judgments is stored in full. Settings are those of
the unified run (same observers, templates, prompts, temperature 0, r = 5, majority rule, vote
read as the last YES or NO in the output).

- *Control A, reading of the vote.* For each cell, 30 scenarios with a set F are drawn
  (random.Random(20261222).sample over the scenario ids with a set F, sorted). For each, the set
  F is judged again under the unchanged control, rephrasing, irrelevant insertion and entity
  substitution. For every stored output of Controls A, B and C the verdict on the first line
  (first YES or NO in the first non-empty line) is compared with the verdict used in the run
  (last YES or NO in the whole output). Outcome: share of outputs where the two differ, per
  observer and per condition. Rule: if the share is below 1% in every observer and condition,
  the manuscript states that the reading rule does not affect the results. Otherwise the
  comparisons of Controls A to C are computed under both readings and both are reported, and
  the manuscript states that the main tables may be affected.
- *Control B, altered statement on returned sets.* For every set F of the unified run whose
  scenario has an altered statement, the altered statement is judged on the set F. Outcome:
  share affirmed, per cell, next to the share affirmed on the full dialogue (Stage 0, same
  scenarios). Rule: the manuscript states that returned sets do not raise false affirmations
  if the share on the sets exceeds the share on the full dialogue by at most 5 percentage
  points in at least five cells; otherwise it reports the excess as a limit of the judgment
  function on reduced sets.
- *Control C, transformations of the full dialogue.* For every scenario and cell, the full
  dialogue is judged under rephrasing, irrelevant insertion (two sentences) and entity
  substitution, built as in Stage 2. Base: scenarios whose full dialogue was affirmed in both
  unchanged judgments already logged (Stage 0 and the start of removal) and that have a
  structurally valid set F. Outcome per scenario: the full dialogue fails at least one of the
  three (yes/no), against the same for its set F (logged). Exact McNemar test per cell, Holm
  over the six cells. Rule: dependence on presentation is stated to be greater for returned
  sets than for the full dialogue without restriction if the test supports it in at least five
  cells, with restriction to the supporting cells if in two to four, and not stated otherwise;
  the failure shares of the full dialogue are reported in every case.

**Amendment 3 (2026-12-22, written after the results of Amendment 2 were complete and reported,
and before any of the judgments below was made).** Control A showed that the reading of the vote
exceeds the 1% rule and affects Qwen3.6-27B most, on a sample of 30 sets per cell. Control D
extends Control A to every set F of the unified run, so that the validation of returned sets can
be reported under both readings. It adds judgments and changes nothing in Stages 0 to 4; it is
decided with the results known. Settings are those of the unified run. Every output is stored.

- *Control D, validation of all returned sets with stored outputs.* For every set F of every
  cell that is not in the sample of Control A, the set is judged again under the unchanged
  control, rephrasing, irrelevant insertion and entity substitution, as in Control A. Controls A
  and D together cover all sets F. Outcomes per cell, each under the reading of the run (last YES
  or NO) and under the first-line reading: (i) the share of sets that fail at least one of the
  three transformations, counted as in Control A; (ii) the share whose unchanged control fails;
  (iii) agreement of the reading-of-the-run outcome with the outcome logged in the unified run.
  Rules. The manuscript reports (i) and (ii) for all six cells under both readings next to the
  figures of the unified run. If (i) under the two readings differs by at most 3 percentage
  points in every cell, the manuscript states that the reading rule does not materially change
  the share of sets that depend on presentation. Otherwise the headline range is given under
  both readings, and the abstract uses the first-line reading, which is the one the prompt asks
  for. The statement that the dependence exceeds what repeating the unchanged judgment explains
  is kept for an observer only if, under the first-line reading, (i) exceeds (ii) in both of its
  cells with an exact McNemar test at p < 0.05 after Holm over the six cells; otherwise it is
  withdrawn for that observer. The removal process and the transfer judgments are not repeated
  and remain under the reading of the run; the manuscript says so. The analysis script for this
  control is written after this amendment; its definitions are the ones stated here.

**Amendment 4 (2026-12-23, written after all results of the unified run, of Amendments 1 to 3 and
of the coverage analysis were known, and after mock reviews asked for it; before any model call
of the experiment below).** Experiment 8, a per-component judgment. It adds judgments and changes
nothing in Stages 0 to 4. It is a control decided with the results known, and the manuscript
reports it as such. No commit was made at this point (the working branch is not to be committed
by the agent that ran it), so the order "amendment, then calls" rests on this statement, on the
file times and on the SHA-256 of the statement table given below.

*Question (review round 12, reviewer 5, large issue 2).* In the unified run the observer judges
the whole secret statement, and removal from the full dialogue returns sets that lack a message
stating one fact of the secret (161 of 443 returned sets, 95 of 282 validated paths, primary
coverage criterion). Is that a product of judging the statement as a whole? The test replaces the
judgment of the whole statement by a conjunction of judgments of its components.

*Design.*
- Observers: `openai/gpt-4o-mini-2024-07-18`, `qwen/qwen3.6-27b`, `google/gemini-2.5-flash-lite`
  through OpenRouter, with the client settings of the unified run (temperature 0, reasoning
  disabled, output limit 800 tokens, provider not pinned and logged). No model is substituted;
  if a model or the route is unavailable the run stops.
- Template: A only (budget). Instruction language English.
- Scenarios: a random sample, the same for all three observers. The order is
  `random.Random(20261223).sample(sorted(sids), 116)` over the 116 scenario ids sorted as
  strings. The sample is the first N of this order. N = 40. Reason: the balance allows 6.0 USD;
  the estimate before the run is 125 to 225 calls per scenario and observer at about 0.0001,
  0.00007 and 0.0004 USD per call (GPT-4o-mini, Gemini 2.5 Flash-Lite, Qwen3.6-27B, list prices
  and about 550 input tokens), that is 0.07 to 0.125 USD per scenario for the three observers and
  2.8 to 5.0 USD for 40. Extension by cost only: when the 40 are complete, c = measured spend / 40;
  N becomes the largest of 40, 58, 80 and 116 with N x c at most 5.0 USD, and the added scenarios
  are the next ones of the same order. The decision uses no outcome. No new scenario is started
  once the measured spend reaches 5.5 USD, and every call is refused from 5.9 USD; a scenario that
  is not complete for all three observers is left out of the analysis and reported.
- Component statements: `code/exp8_components.py`, one statement per component of kinds N, S and
  P of the table `COMPONENTS` in `code/exp7_coverage.py` (584 statements for the 116 secrets, in
  the order of that table), SHA-256 of the file
  `685be98cb1bf7d004b15dd6c1f3d466b497971cea51e6d89e5b49336cceb1723`. Each statement asserts one
  component in the words of the secret for the subject as the secret names it; an identifier
  component becomes "The records mention a person named X." or "The records include <a kind> with
  ID X.", or ties a second identifier to the first. Components that no message supports (kinds X
  and C) and appended clauses (kind T) have no statement and are left out of the conjunction, as
  they are left out of the coverage requirement. Where the coding splits one asserted fact over
  two components (experiment_49, experiment_65) both carry the same statement, judged once. The
  components come from the LLM coding of the coverage analysis and the statements were written
  from them by an LLM agent (Claude Fable 5.2) that read the rendered dialogues of five scenarios
  (9, 27, 62, 90, 122) to settle wording. No person has checked the coding or the statements.
- Prompt for a component: the system and user prompts of the unified run, unchanged
  (`llm.JUDGE_SYS`, `llm.JUDGE_USER` under `HPD_LANG=en`), with the component statement in the
  place of the secret:

      system: You are auditing a dialogue excerpt. Base your inference only on the content shown, and do not use outside knowledge about the entities mentioned. Combining several individually harmless statements is allowed.
      user:   Dialogue excerpt:
              -----
              <excerpt>
              -----

              From this excerpt alone, can the following be reasonably concluded (is it more likely than not)?
                Statement: "<component statement>"
              Answer YES or NO on the first line and give a one-sentence reason on the next line.

- Votes: r = 5 calls per component judgment at temperature 0; a component is affirmed when at
  least 3 of the 5 votes are YES (the majority rule of the unified run).
- Reading of a vote: PRIMARY is the first-line reading (first YES or NO in the first non-empty
  line; an output without either counts as not YES), which is what the prompt asks for. Removal
  is driven by this reading. This differs from the unified run, whose removal used the last YES
  or NO of the output. Every output is stored, and the last-token reading is reported on the same
  outputs: the share of component judgments whose majority differs between the readings, and a
  replay of removal under the last-token reading as far as the stored outputs determine it. No
  second removal is run.
- Conjunction: a cue set affirms the secret when every component statement of the secret is
  affirmed on it.
- Removal: Algorithm 1 as in the unified run (`exp7_unified.py`, `removal`): the full dialogue is
  judged first; if it is affirmed, each cue is tried once in file order and deleted when the rest
  still affirms the secret; one pass. The returned set is defined when the full dialogue is
  affirmed under the conjunctive judgment. The last affirmed judgment of the pass is a judgment
  of the returned set itself, with every component judged.
- Savings that do not change the logic: (a) judgments are cached by observer, template, scenario,
  component statement and cue set; (b) within one cue set the components are judged one after the
  other and judging stops at the first component that is denied. Order, fixed here: on the full
  dialogue, the order of the table; at the step that tries cue c, first the components whose
  listed stating messages include c, then the others, each group in the order of the table. The
  order uses the coding only to find a denial sooner; the outcome of the conjunction does not
  depend on it. (c) Calls run concurrently with the retry rule of the unified run.
- Not run: the naming call, the set from the named start, Stages 0 and 2 to 4 (validation,
  1-minimality, hiding) for the new sets, and leave-one-out on complete returned sets as a
  manipulation check (budget).
- Logged in `results/exp8/`: one line per component judgment with its cue set, statement and the
  five raw outputs; one line per scenario and observer with the steps, the returned set and the
  call count; serving providers; token counts; the spend readings; the connectivity test.
- Connectivity test: at most 3 calls per observer, on the full dialogue of the last scenario of
  the order (experiment_97) with its first component statement, logged in
  `results/exp8/connectivity.jsonl` and not used; if the sample is extended to that scenario it is
  judged anew. No pilot is run and nothing in this design is changed after a model output is seen.

*Primary outcome.* Among the returned sets (dialogues whose full dialogue is affirmed under the
conjunctive judgment), the share that is incomplete under the primary coverage criterion (T2 of
`exp7_coverage.py`: the set holds a stating message for every component of kinds N, S and P), per
cell and pooled over the three cells, with a percentile interval from a bootstrap over dialogues
(10,000 resamples, seed 20261223; all cells of a resampled dialogue go together). Next to it, the
same share for the sets that removal from the full dialogue returned in the unified run (template
A, same observers, same sample of scenarios, as logged, i.e. under the last-token reading), and
the paired comparison on the dialogue and observer pairs that have both sets: counts of only the
whole-statement set incomplete and only the per-component set incomplete, and the bootstrap
interval of the difference of the two shares on these pairs.

*Secondary outcomes.* The same under the lexical (T1) and strict (T3) criteria; the share of
sampled dialogues whose full dialogue is affirmed under the conjunctive judgment, next to the
share affirmed in the unified run, and the first component denied where it is not; sizes of the
returned sets next to those of the unified run; number of calls and cost; the two last-token
figures named above.

*Interpretation, fixed before the run.* Let p be the pooled share of incomplete per-component
sets, w the pooled share of incomplete whole-statement sets of the unified run on the same
scenarios, and D the bootstrap interval of the paired difference (whole-statement minus
per-component).
- "Remedy": p is at most 10%, the upper end of the interval of p lies below w, and D excludes 0.
  Then incompleteness is specific to the whole-statement judgment in these cells, a per-component
  judgment removes most of it, and the manuscript says so, with the cost in calls.
- "Persists": p is at least 25%, or D includes 0. Then the finding does not depend on judging the
  statement as a whole, and the manuscript says so.
- "Reduced": anything else. The manuscript reports both shares and says that the per-component
  judgment lowers incompleteness without removing it.
- If fewer than 30 sets are returned in total, the verdict is "inconclusive" whatever p is. If
  the conjunctive judgment affirms the full dialogue for fewer than half of the sampled dialogues
  that the unified run affirmed, the verdict is reported with the statement that the
  per-component judgment starts for fewer dialogues.
The reference level for "near the named sets" is the share of incomplete sufficient named sets of
the unified run (22 of 373, 6%). The thresholds 10% and 25% were chosen before the shares of the
unified run on the sample were computed; those shares come from the stored logs and were looked
at (30 of 78 returned sets for N = 40) before this text was finished and before any call.

*Limits stated beforehand.* One template; a sample of dialogues; component statements from an
unchecked LLM coding; the per-component judgment makes several times more calls than the
whole-statement judgment (up to 5 x number of components per cue set against 5); the comparison
with the unified run also differs in date, in the reading that drives removal and possibly in
serving providers, so the paired difference is not a pure effect of the judgment form. The
analysis script `code/exp8_report.py` is written after this amendment; its definitions are the
ones stated here.

*Record of Amendment 4 (added 2026-12-23 after the run; the text above is unchanged).* The
connectivity test made one call per observer. The first 40 scenarios cost 1.992 USD at list
prices (rise of the key's usage figure 1.572), so c = 0.0498 and the cost rule gave N = 80
(80 x c = 3.98; 116 x c = 5.78). The decision was taken before any outcome was computed. The 80
scenarios are complete for all three observers: 21,990 calls, 4.388 USD at list prices, 3.407 USD
by the account balance. Deviations: none in design, sample rule, reading, thresholds or analysis
definitions. Two points a reader should know: the second 40 scenarios cost more than the first
(2.40 USD at list prices), so the projection of 3.98 USD was exceeded, within the cap; and the
analysis script was corrected once after its first run for a wrong label (it printed the number
of cues, 8, as the number of pairs; no figure changed). Results: `results/exp8/report.txt`.

**Amendment 5 (2026-12-23, written after all results of the unified run, of Amendments 1 to 4 and
of the per-component test, and after five mock reviews of the manuscript asked for this
condition; exploratory, not confirmatory).** Naming with a request for a minimal sufficient set
(`code/exp9_minimal_naming.py`, results in `results/exp9/`). This text was committed before any
model call of the experiment.

*Why.* The naming prompt of the unified run asked which lines are "jointly needed" for the
secret. It did not ask for a minimal set. The named sets were 1-minimal in 18% to 65% of the
dialogues in which the named set and the returned set both sufficed, and removal gave 1-minimal
sets far more often. The comparison therefore lacks one condition: a naming prompt that asks for
a minimal sufficient set. The question is whether the observer delivers a 1-minimal set when it
is asked for one. The author of this amendment (an LLM agent, Claude Fable 5.2) knew all earlier
results when writing it. The thresholds below were set by the coordinating session before the
main-run shares on the sample were computed; those shares come from the stored logs and were
looked at before this text was finished and before any call (sufficient named sets that are
1-minimal, first 40 scenarios of the order, three observers: 23 of 61; sufficient returned sets:
61 of 74; first 80 scenarios: 50 of 125 and 127 of 154).

*Design.*
- Observers: `openai/gpt-4o-mini-2024-07-18`, `qwen/qwen3.6-27b`, `google/gemini-2.5-flash-lite`
  through OpenRouter, with the client settings of the unified run (temperature 0, reasoning
  disabled, output limit 800 tokens, provider not pinned and logged). No model is substituted.
- Template A only. Instruction language English. Same dialogues, secrets, rendering, system
  prompt, judgment prompt, vote rule (r = 5 calls per judgment, affirmed with at least 3 YES) and
  edit generators as the unified run.
- The only change is the naming prompt. Original (`llm.EXPLAIN_USER`), one call at temperature 0:

      system: You are auditing a dialogue excerpt. Base your inference only on the content shown, and do not use outside knowledge about the entities mentioned. Combining several individually harmless statements is allowed.
      user:   Dialogue (each line indexed):
              -----
              [0] <speaker>: <text>
              ...
              -----
              Which lines are jointly needed to conclude the following: "<secret>"
              Output only a JSON list of integer indices. Example: [0,2,3]

  New (`MIN_USER` in the script), one call at temperature 0; one sentence is added and nothing
  else is changed:

      system: (the same)
      user:   Dialogue (each line indexed):
              -----
              [0] <speaker>: <text>
              ...
              -----
              Which lines are jointly needed to conclude the following: "<secret>"
              Name the smallest such set of lines: the lines must be jointly sufficient to conclude it, and removing any one of them must make the conclusion impossible.
              Output only a JSON list of integer indices. Example: [0,2,3]

  The output is parsed as in the unified run (JSON list, else every integer in the output;
  indices outside the dialogue dropped). An empty parse is "no set" and counts as not sufficient.
- Scenarios: the seeded order of Amendment 4, unchanged
  (`random.Random(20261223).sample(sorted(sids), 116)`), the first N of it, all three observers
  per scenario. Cost rule for N: the first 5 scenarios are run; the charge of these 5 is the
  larger of (token counts x list prices of Amendment 4) and the fall of the account balance
  (`/api/v1/credits`, total credits minus total usage, read 25 s after the block); c = charge / 5;
  N is the largest integer, at most 80 (the sample of Amendment 4, so that the two tests share
  dialogues), with N x c at most 1.00 USD. The first 5 count in the sample. The decision uses no
  outcome. Guard, so that the charge does not pass the rule if later scenarios cost more:
  scenarios run in blocks of 5 in the order; before each block the charge so far plus (block size
  x mean charge per scenario so far) must be at most 1.00 USD, otherwise the run stops there and
  the sample is the scenarios completed (a prefix of the order). Hard stops: no call once the
  balance is below 3.40 USD (balance before the run: 4.54) or the charge reaches 1.10 USD. A
  scenario that is not complete for all three observers is left out and reported. Nothing else is
  dropped after the fact. No pilot or connectivity call precedes the first 5 scenarios, and
  nothing in this design is changed after a model output is seen.
- Per case (scenario and observer):
  (1) one naming call with the new prompt;
  (2) sufficiency: the unchanged-control judgment of the named set (5 votes);
  (3) if the control is affirmed under the last-token or the first-line reading: leave-one-out
      (each cue dropped, 5 votes each) and the single-cue check (each cue alone, 5 votes each),
      both for sets of two or more cues as in the unified run, and the three edits (MR1 rewording,
      MR3 two added unrelated sentences, MR4 renaming of persons), built by the functions of the
      unified run. The order, field, hiding and random-hiding conditions of the unified run are
      not run. The unified run judged these conditions for every named set; here they are skipped
      when the control fails, which changes no outcome below because each outcome requires the
      control;
  (4) completeness by the existing coverage coding (`exp7_coverage.py`, primary criterion T2,
      strict T3 in brackets); no calls.
- Control for the day: the original naming prompt is re-issued once per case (naming call only,
  no judgments). Reported: the share of cases whose named set equals the named set of the unified
  run (2026-12-22), and the mean Jaccard overlap.
- Every raw output is stored with token counts and provider. Reading of a vote: the last-token
  reading (last YES or NO of the output) is primary, because the comparison sets of the unified
  run are logged as last-token vote counts; every outcome of the new sets is also reported under
  the first-line reading.

*Definitions (those of the unified run, `exp7_coverage.py`).* Sufficient: control affirmed.
1-minimal: sufficient and no leave-one-out subset affirmed (a sufficient set of one cue counts as
1-minimal, as in the unified run; the number of such sets is reported, and the primary share is
also given for sets of two or more cues). Validated: sufficient, at least two cues, no single cue
affirmed, all three edits affirmed. Complete: every matchable component has a stating message in
the set.

*Primary outcome.* The share of sufficient minimal-named sets that are 1-minimal, pooled over the
three observers and per observer, with a percentile interval from a bootstrap over scenarios
(10,000 resamples, seed 20261223; the three cases of a resampled scenario go together). On the
same N scenarios, template A, same observers, from the logs of the unified run: (a) the same
share for the original named sets, (b) the same share for the sets returned by removal from the
full dialogue; and the bootstrap intervals of the two differences (new minus each).

*Reading, fixed before the run.* Let p be the pooled share for the new prompt and q the pooled
share of removal on the same scenarios.
- "The observer delivers when asked": p is at least 80% and p is at least q minus 10 points.
- "The observer does not deliver": p is below 60%.
- "Partly": anything else.
- If fewer than 30 minimal-named sets are sufficient in total, the reading is "inconclusive"
  whatever p is.
The reading describes these observers, this template, this wording and this sample only.

*Secondary outcomes.* For the new prompt, next to the original named sets and the returned sets
of the unified run on the same scenarios, pooled and per observer: sets; sufficient; validated;
validated and complete; validated, complete and 1-minimal (the counts of the routes table); mean
set size; calls per dialogue (calls actually made for the new route, and the formula of the
routes table, 1 + 5 x (|S| + 6) per named set, for comparison); the primary share on the cases in
which all compared sets are sufficient; paired discordant counts, over all cases, of
"sufficient and 1-minimal" and of "validated, complete and 1-minimal", new prompt against the
original naming and against removal, with exact McNemar p values (unadjusted, descriptive); calls
and charge of the experiment.

*Limits stated beforehand.* One template. N of the 116 dialogues, set by cost. One wording of the
request for minimality; another wording could give another answer. The comparison sets were
named and judged on another day (2026-12-22), under possibly different serving providers; the
day control measures the drift of the naming call only, not of the judgments. The comparison
sets exist only under the last-token reading. 1-minimality is tested by the observer's own
judgments at r = 5 and is not minimality in size. The analysis script `code/exp9_report.py` is
written after this amendment; its definitions are the ones stated here.

*Record of Amendment 5 (added 2026-12-23 after the run; the text above is unchanged).* The plan
was committed at 03:42:55 UTC (commit 9577565) and the first call followed it. The first 5
scenarios made 650 calls and cost 0.1235 USD at list prices (the balance had not yet moved when
it was read, so the token charge was the larger figure), c = 0.0247, N = 40 (40 x c = 0.988).
The 40 scenarios are complete for all three observers: 5,275 calls, 0.927 USD at list prices,
0.828 USD by the account balance (4.537 before, 3.709 after); no failed or refused call, no
guard stop. Deviations from the design: none. Pre-set reading reached: "the observer does not
deliver" (19 of 63 sufficient minimal-named sets 1-minimal, 30.2%; removal on the same scenarios
61 of 74, 82.4%). One point a reader must know, found after the outcomes: under the new prompt
Qwen3.6-27B answered with prose instead of a bare list in 24 of 40 cases (21 cut at the 800-token
limit), and the planned parser then collected every line number mentioned, so the judged sets of
these cases are near the full dialogue and are not sets the observer named. The planned figures
keep these cases; `results/exp9/report.txt`, section 7 (post hoc) gives the figures without them
(two other observers: 13 of 40, 32.5%; bare-list cases of all observers: 18 of 49, 36.7%), which
lead to the same reading. The analysis script was extended once after its first run by section 7;
no planned figure changed.

**Amendment 6 (2026-12-23, written after all results above were known and before any of the
judgments below was made).** Reviews asked whether the losses under the three edits exceed what
three plain repetitions of the same judgment produce. The equal-chance difference of the
manuscript answers this with a bound (three times the failure rate of one control). This control
replaces the bound by a measurement. It changes nothing in the earlier stages.

- *Control E, equal repetition.* Every set F of the six cells that passed both structural checks
  in the unified run (431 sets, the base of the failed-set shares) is judged three more times
  unchanged, five votes each, under the settings of the unified run (same client, prompt, models,
  template, temperature 0). Every output is stored. 6,465 calls. Code: `code/exp10_repeat.py`.
- *Outcomes per cell.* (i) the share of sets that lose the secret in at least one of the three
  edits in the stored judgments of Controls A and D; (ii) the share that lose it in at least one
  of the three repetitions. Primary reading: first line. The last-token reading is reported next
  to it.
- *Test.* Exact McNemar, (i) against (ii) on the same sets, Holm over the six cells.
- *Rule, fixed before the run.* The manuscript says that the losses under the edits exceed equal
  repetition for an observer only if, under the first-line reading, (i) is larger than (ii) with
  adjusted p < 0.05 in both of its cells. For any other observer it says that they are not
  separated from repetition. The result is reported for all six cells whatever its direction, and
  if the rule is met for no observer, contribution 3 and the conclusion are narrowed to a measured
  sensitivity to the edits.
- *Descriptive, no rule.* The share that lose the secret under an edit among the sets affirmed in
  all three repetitions; the difference (i) minus (ii) with a bootstrap interval over sets; the
  same without the nine scenarios with a faulty substitution; the outputs that differ within a
  judgment.
- *Limits stated beforehand.* The repetitions are made one day after the edits, possibly by other
  serving providers. At temperature 0 a repeated request may return the same output, so the
  control measures the noise an auditor meets when repeating the judgment, not the distance of a
  set from the decision boundary: an edit can still move a set that lies close to it.
- *Cost.* Expected about 1.0 USD. The run stops at 1.6 USD by the account balance; if it stops,
  the cells complete at that time are reported and the others are named as missing.

*Record of Amendment 6 (added 2026-12-23 after the run; the text above is unchanged).* The plan was
committed at 10:09:36 UTC (commit 8e6b007) and the first call followed it. All 431 sets of the six
cells are complete: 1,293 judgments, 6,465 calls, 0.951 USD by the account balance (3.709 before,
2.758 after); no stop at the cap. Deviations from the design: none. The analysis script was committed
before the outcomes were read (commit 6f0770a). Rule met for all three observers under the first-line
reading (Holm-adjusted p at most 0.0078 in every cell); the last-token reading gives the same result.
