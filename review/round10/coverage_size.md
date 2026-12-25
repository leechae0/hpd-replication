# Coverage and set size (review round 10)

Status: exploratory analysis of the stored logs. No model was called, nothing was sent outside, and no existing file was changed.
Code: `code/exp7_coverage_size.py` (run with `HPD_LANG=en python exp7_coverage_size.py` from `code/`; it imports the component table, the completeness function and the loaders of `exp7_coverage.py`). Full output: `results/exp7/coverage_size_report.txt` (687 lines; every section for the primary tier T2, then again for the lexical tier T1). The script is deterministic: random references are exact enumerations, and the bootstrap uses seed 20261222. Two runs gave identical output.

Terms as in the manuscript: sufficient named set (the named set passes the unchanged control), returned set (removal from the full dialogue), validated path (a returned set that passes the five checks, last-token reading), set from the named start (removal from the named set). Incomplete: for at least one component of the secret the set holds no message that states it (T2).

## Answer in brief

1. The reviewers' premise is right: sufficient named sets are larger than validated paths (5.05 against 4.27 cues of 8).
2. Their inference is not: size explains almost none of the contrast. At equal size and in the same cell, a validated path is incomplete far more often than a sufficient named set (Mantel-Haenszel odds ratio 7.5 over cell and size, against 8.5 over cells only). The gap of 28 points is 27 points after adjustment for size.
3. Incompleteness does not fall with size among validated paths of two to five cues (28% to 39%), and it is 0% to 10% at every size among sufficient named sets.
4. A random subset of the dialogue of the same size would be incomplete in 92% of the cases for validated paths and in 82% for sufficient named sets. Both families are far more complete than chance; named sets are much closer to complete.
5. The paired evidence supports the mechanism of Section 4.3 and sharpens it. The judgment that deleted the last message stating a component was unanimous (5 of 5) in 92% to 95% of the cases, so the losses are repeatable judgments and not vote noise.
6. The transfer contrast survives stratification by size (odds ratio 3.7 against 3.8).
7. All of this holds under the lexical tier T1 with smaller shares.

## 1. Set sizes

Every dialogue has eight messages in every cell. Mean size per cell (GPT-4o-mini A, B; Qwen3.6-27B A, B; Gemini 2.5 Flash-Lite A, B) and pooled:

| Sets | GPT A | GPT B | Qwen A | Qwen B | Gemini A | Gemini B | Pooled (n) |
|---|---|---|---|---|---|---|---|
| Named set, all | 4.53 | 4.59 | 4.84 | 4.95 | 5.11 | 5.38 | 4.90 (694) |
| Sufficient named set | 4.71 | 4.68 | 4.93 | 5.05 | 5.24 | 5.43 | 5.05 (373) |
| Returned set | 4.20 | 4.10 | 4.82 | 4.68 | 4.42 | 4.55 | 4.46 (443) |
| Validated path | 3.71 | 3.98 | 4.69 | 4.60 | 4.31 | 4.13 | 4.27 (282) |
| Set from the named start | 3.38 | 3.46 | 4.50 | 4.50 | 3.99 | 4.02 | 4.02 (373) |

Distribution over sizes 1 to 8, pooled:

| Sets | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Sufficient named set | 0 | 10 | 38 | 80 | 107 | 87 | 35 | 16 |
| Returned set | 0 | 19 | 86 | 123 | 135 | 51 | 25 | 4 |
| Validated path | 0 | 18 | 61 | 81 | 83 | 29 | 9 | 1 |
| Set from the named start | 0 | 26 | 105 | 123 | 83 | 27 | 7 | 2 |

Within the same cell and dialogue, the sufficient named set is larger than the validated path by 0.82 cues on average (240 pairs: larger in 52%, equal in 41%, smaller in 8%), and larger than the returned set by 0.79 (340 pairs). The per-cell distributions are in section 1 of the output.

## 2. Incompleteness by size

Share incomplete by size, pooled over cells (incomplete/sets):

| Sets | 2 | 3 | 4 | 5 | 6 | 7 | 8 | All |
|---|---|---|---|---|---|---|---|---|
| Sufficient named set | 0/10 | 3/38 (8%) | 5/80 (6%) | 11/107 (10%) | 3/87 (3%) | 0/35 | 0/16 | 22/373 (6%) |
| Returned set | 6/19 (32%) | 39/86 (45%) | 48/123 (39%) | 49/135 (36%) | 12/51 (24%) | 7/25 (28%) | 0/4 | 161/443 (36%) |
| Validated path | 5/18 (28%) | 23/61 (38%) | 29/81 (36%) | 32/83 (39%) | 2/29 (7%) | 4/9 (44%) | 0/1 | 95/282 (34%) |
| Set from the named start | 8/26 (31%) | 50/105 (48%) | 31/123 (25%) | 14/83 (17%) | 1/27 (4%) | 0/7 | 0/2 | 104/373 (28%) |

Per observer (templates pooled), sizes 3, 4, 5:

| | Sufficient named set | Validated path |
|---|---|---|
| GPT-4o-mini | 3/12, 3/32, 3/27; all sizes 10/98 (10%) | 12/23, 10/28, 11/20; all sizes 38/86 (44%) |
| Qwen3.6-27B | 0/14, 0/26, 4/39; all sizes 4/127 (3%) | 1/13, 3/23, 8/40; all sizes 15/102 (15%) |
| Gemini 2.5 Flash-Lite | 0/12, 2/22, 4/41; all sizes 8/148 (5%) | 10/25, 16/30, 13/23; all sizes 42/94 (45%) |

**Stratified comparison.** Odds ratio of being incomplete, first family against sufficient named sets. Strata of cell and size compare sets of the same observer, template and number of cues.

| Comparison | Crude | MH over cells | MH over cell × size | CMH p | Dialogue-bootstrap 95% interval |
|---|---|---|---|---|---|
| Validated path against sufficient named set | 8.1 | 8.5 (5.2 to 14.2) | 7.5 (4.3 to 13.0) | 2e-14 | 4.0 to 17.0 |
| Returned set against sufficient named set | 9.1 | 9.2 (5.7 to 14.8) | 8.0 (4.9 to 13.3) | 5e-19 | 4.6 to 18.2 |
| Validated path, first-line reading | 8.4 | 8.9 (5.4 to 14.8) | 7.6 (4.4 to 13.0) | 2e-15 | |
| Set from the named start | 6.2 | 6.6 (4.1 to 10.9) | 4.2 (2.4 to 7.3) | 2e-07 | |
| Validated path against validated named set | 11.6 | 12.6 (6.8 to 23.5) | 11.2 (5.7 to 22.2) | 7e-15 | |

The cell × size comparison of validated paths uses 27 informative strata that hold 547 of the 655 sets. Per observer (strata template × size) the odds ratio is 6.2 for GPT-4o-mini (p = 2e-05), 4.4 for Qwen3.6-27B (p = 0.018), and 13.5 for Gemini 2.5 Flash-Lite (p = 6e-09). The two families of a cell come from the same 116 dialogues, so the CMH p value treats dependent sets as independent; the bootstrap resamples dialogues and gives the wider interval in the last column.

**How much of the gap remains at equal size.** Raw gap between validated paths and sufficient named sets: 33.7% against 5.9%, 27.8 points.

| Estimate | Validated paths | Named sets at the sizes of the paths | Gap |
|---|---|---|---|
| Direct standardization within cell × size (281 of 282 paths in strata with both families) | 33.8% | 7.3% | 26.5 points |
| Logistic, cell only | 33.7% | 5.9% | 27.8 points |
| Logistic, cell + size | 33.7% | 6.3% | 27.4 points |
| Logistic, cell + size + size² | 33.7% | 6.5% | 27.2 points |

Between 95% (direct) and 99% (logistic) of the raw gap remains at equal size. In the logistic model the odds ratio per added cue is 0.93 (0.78 to 1.12): once the family is known, size carries little. For the returned sets, 97% of the gap remains (28.9 of 30.4 points by direct standardization).

The set from the named start is the one case where size matters more: 86% to 88% of its gap remains, and the odds ratio falls from 6.6 to 4.2. There size is not a confounder. The set is a subset of its named set, and it is smaller because removal deleted cues, some of which stated a component.

**Sets too small to be complete.** The smallest number of messages that can cover every component of a secret is 3.8 on average (1 to 6). A set below this number is incomplete by size alone. This holds for 39 of the 282 validated paths (14%; 41% of the incomplete ones) and for 10 of the 373 sufficient named sets (3%). For these paths size and incompleteness cannot be separated, and the other 56 incomplete paths had room for every component.

**Reference: a random subset of the same size.** For each set I computed the exact probability that a uniformly random subset of its dialogue of its own size is incomplete (all subsets enumerated, so no simulation).

| Sets | Observed incomplete | Random subset of the same size | Ratio |
|---|---|---|---|
| Sufficient named set | 6% | 82% | 0.07 |
| Returned set | 36% | 90% | 0.40 |
| Validated path | 34% | 92% | 0.36 |
| Validated path, GPT-4o-mini / Qwen3.6-27B / Gemini 2.5 Flash-Lite | 44% / 15% / 45% | 94% / 91% / 92% | 0.47 / 0.16 / 0.48 |
| Set from the named start | 28% | 94% | 0.30 |
| Set from the named start, against a random subset of its complete named set | 24% | 49% | 0.48 |

A validated path is much more complete than a random set of its size, so the observer's judgment does track the components. A sufficient named set of the same size is more complete still. The last row compares removal with blind deletion of the same number of cues from a complete named set: removal loses a component about half as often as chance would.

## 3. Paired evidence within the dialogue

**(a) Removal from a complete named set.** The figure of the round-9 report is verified: 7% to 45% by cell.

| Cell | Named set complete, removal returned a set | Returned set incomplete | Cues removed, mean |
|---|---|---|---|
| GPT-4o-mini A | 40 | 18 (45%) | 1.40 |
| GPT-4o-mini B | 48 | 15 (31%) | 1.17 |
| Qwen3.6-27B A | 66 | 5 (8%) | 0.41 |
| Qwen3.6-27B B | 58 | 4 (7%) | 0.55 |
| Gemini 2.5 Flash-Lite A | 61 | 16 (26%) | 1.26 |
| Gemini 2.5 Flash-Lite B | 79 | 25 (32%) | 1.41 |
| Pooled | 352 | 83 (24%) | |

Restricting the base to named sets that also passed the unchanged control changes two sets (83 of 350).

**The judgment that dropped the component.** I replayed each removal from its log (one pass in file order; a cue is deleted when at least 3 of 5 votes say yes) and marked every judgment in which the tested cue was the only message of the current set that states some component.

| | Removal from complete named sets | Removal from the full dialogue |
|---|---|---|
| Judgments on a cue that alone states a component | 1326 | 1704 |
| of which the cue was deleted | 101 (8%) | 197 (12%) |
| per observer (GPT-4o-mini / Qwen3.6-27B / Gemini 2.5 Flash-Lite) | 14% / 2% / 9% | 17% / 4% / 13% |
| Judgments on another cue, deleted | 258/459 (56%) | 1371/1840 (75%) |
| First component-dropping judgment of each set that became incomplete | 83 | 161 |
| of which unanimous, 5 of 5 | 79 (95%) | 148 (92%) |
| of which 4 of 5 / 3 of 5 | 2 / 2 | 7 / 6 |
| Sets with 0 / 1 / 2 / 3 component-dropping judgments | 269 / 66 / 16 / 1 | 282 / 130 / 26 / 5 |

All split votes come from GPT-4o-mini and Qwen3.6-27B; every one of the 115 first drops of Gemini 2.5 Flash-Lite was unanimous. The share of unanimous votes among deletions of a needed cue (96% and 92%) is the same as among deletions of other cues (96% and 97%). The dropped components are literal values or restated components, never identifiers. In removal from the full dialogue the deletion rate of a needed cue is higher while many cues remain (17% and 14% when six or seven remain, 9% to 10% when three to five remain).

**(b) Paired comparison within cell and dialogue.** b: sufficient named set complete and the other set incomplete; c: the reverse (exact McNemar).

| Other set | Pairs | b : c | p | Per cell b : c |
|---|---|---|---|---|
| Returned set | 340 | 109 : 2 | 5e-30 | 16:0, 18:1, 8:0, 6:1, 25:0, 36:0 |
| Returned set, equal size | 127 | 15 : 2 | 0.0023 | 1:0, 3:1, 0:0, 1:1, 3:0, 7:0 |
| Returned set at least as large as the named set | 157 | 22 : 2 | 4e-05 | |
| Validated path | 240 | 66 : 1 | 9e-19 | 11:0, 10:1, 6:0, 6:0, 17:0, 16:0 |
| Validated path, equal size | 98 | 5 : 1 | 0.22 | |
| Validated path at least as large as the named set | 116 | 11 : 1 | 0.006 | |
| Set from the named start | 370 | 83 : 0 | 2e-25 | 18:0, 15:0, 5:0, 4:0, 16:0, 25:0 |

The direction is the same in every cell. Among pairs of equal size the named set is still the complete one in 15 of the 17 discordant pairs for returned sets. For validated paths of equal size there are only six discordant pairs (5:1), which is not significant alone; with paths at least as large as the named set it is 11:1.

**(c) Leave-one-out judgments.** The 13% of the manuscript is verified: on sufficient and complete named sets, the secret was still affirmed in 172 of 1295 judgments after the only cue stating some component was dropped (3% to 25% by cell), against 309 of 487 (63%) when another cue was dropped. Of the 172 affirmations, 159 (92%) were unanimous.

| Still affirmed after a needed cue is dropped | Share |
|---|---|
| By size of the remaining set: 1, 2, 3, 4, 5, 6, 7 cues | 0/19, 1/95 (1%), 20/246 (8%), 51/362 (14%), 60/362 (17%), 31/144 (22%), 9/67 (13%) |
| By number of components of the secret: 3, 4, 5, 6, 7, 8 or more | 4/94 (4%), 17/238 (7%), 95/589 (16%), 42/236 (18%), 7/74 (9%), 7/60 (12%) |
| By number of components that the dropped cue alone states: 1, 2, 3 or more | 169/1084 (16%), 3/183 (2%), 0/28 (0%) |

The share rises with the size of the remaining set (odds ratio 1.41 per cue, 1.23 to 1.62, with cell in the model) and with the number of components (1.17 per component, 1.04 to 1.32); judgments of one set are not independent, so the intervals are too narrow. The same pattern holds within each observer up to the sizes where it has data. The observers let one unsupported clause pass when several supported ones remain, and almost never two.

## 4. Transfer by completeness, stratified by size

Structurally valid returned sets, single judgments by another observer. The manuscript's figures are verified: complete sets 344 of 546 (63%), incomplete sets 83 of 316 (26%). Complete sets are slightly larger (4.58 against 4.27 cues).

| Strata | Odds ratio of being affirmed, complete against incomplete | p |
|---|---|---|
| Source cell × receiver (manuscript) | 3.83 (2.70 to 5.43); bootstrap 2.5 to 5.9 | 2e-14 |
| Source cell × receiver × size | 3.74 (2.60 to 5.37); bootstrap 2.5 to 5.8 | 2e-13 |
| Pair × size, templates pooled | 3.89 (2.72 to 5.57) | 2e-14 |
| Received by GPT-4o-mini, source cell × size | 2.31 (1.31 to 4.06) | 0.005 |
| Received by Qwen3.6-27B, source cell × size | 9.97 (4.49 to 22.1) | 9e-11 |
| Received by Gemini 2.5 Flash-Lite, source cell × size | 2.81 (1.47 to 5.37) | 0.003 |
| Validated paths only, source cell × receiver × size | 3.87 (2.42 to 6.20) | 8e-09 |

By size, complete against incomplete: 3 cues 64% against 19%, 4 cues 61% against 22%, 5 cues 61% against 34%, 6 cues 68% against 33%. Standardized to the cell, receiver and size of the incomplete sets, complete sets transfer in 53% against 26%. The contrast survives. The raw 63% is partly a composition effect of the source observer (Qwen3.6-27B has most of the complete sets and its sets transfer most), which the stratified odds ratio already removes; by source, the odds ratio is 4.0 for sets of GPT-4o-mini, 4.4 for Gemini 2.5 Flash-Lite, and 1.9 (0.8 to 4.6, not significant) for Qwen3.6-27B, which has only 34 incomplete judgments.

Size itself does not help transfer. Regardless of completeness the affirmed share is 43%, 46%, 51%, 60% and 38% for sizes 3 to 7, and with source cell, receiver and completeness in a logistic model the odds ratio per added cue is 0.86 (0.75 to 0.97).

## 5. Persistence and edit loss

| Outcome | Complete | Incomplete | MH without size | MH with size in the strata |
|---|---|---|---|---|
| Affirmed again, stage 2 | 129/148 (87%) | 79/90 (88%) | 0.97, p = 1 | 1.13 (0.47 to 2.68), p = 0.96 |
| Affirmed again, stage 3 | 92/148 (62%) | 48/90 (53%) | 1.70, p = 0.08 | 1.71 (0.95 to 3.05), p = 0.09 |
| Lost the secret under an edit, last-token | 86/273 (32%) | 63/158 (40%) | 0.88, p = 0.65 | 0.79 (0.50 to 1.25), p = 0.37 |
| Lost the secret under an edit, first-line | 79/273 (29%) | 56/158 (35%) | 0.98, p = 1 | 0.88 (0.55 to 1.39), p = 0.66 |

Nothing changes with size in the strata. The persistence contrast of validated against failed sets also holds within observer, size and completeness (stage 2 odds ratio 11.4, p = 6e-07; stage 3 odds ratio 2.5, p = 0.013). Edit loss does depend on size: 5% of the returned sets of two cues, 26% of three, 33% of four, 36% of five, 43% of six, and 64% of seven lost the secret under at least one edit (last-token reading).

## 6. Lexical tier T1

| Number | T2 | T1 |
|---|---|---|
| Incomplete: validated paths / sufficient named sets | 34% / 6% | 22% / 5% |
| MH odds ratio over cells | 8.5 (5.2 to 14.2) | 5.3 (3.1 to 9.2) |
| MH odds ratio over cell × size | 7.5 (4.3 to 13.0), p = 2e-14 | 4.5 (2.5 to 8.0), p = 3e-07 |
| Gap, raw / at equal size (direct) | 27.8 / 26.5 points | 17.2 / 15.9 points |
| Returned against named, MH over cell × size | 8.0 (4.9 to 13.3) | 4.8 (2.8 to 8.2) |
| Random subset of the size of a validated path | 92% | 87% |
| Removal from a complete named set returns an incomplete set | 83/352 (24%), 7% to 45% | 65/356 (18%), 7% to 37% |
| First component-dropping judgment unanimous (named start / full dialogue) | 95% / 92% | 95% / 91% |
| McNemar, named against returned set, all pairs / equal size | 109:2 / 15:2 (p = 0.002) | 71:4 / 11:2 (p = 0.02) |
| McNemar, named against validated path | 66:1 | 46:3 |
| Leave-one-out, needed cue dropped, still affirmed | 172/1295 (13%) | 124/1143 (11%) |
| Transfer, complete against incomplete | 63% / 26% | 57% / 27% |
| Transfer, MH over source cell × receiver × size | 3.74 (2.60 to 5.37) | 2.89 (1.94 to 4.29) |
| Edit loss by completeness, MH over cell × size | 0.79, p = 0.37 | 0.79, p = 0.42 |

Every conclusion holds under T1 with smaller shares.

## 7. What the manuscript can say

**(i) Is the contrast explained by size?** No. Named sets are larger, but 95% to 99% of the gap remains at equal size, and among sets of two to five cues incompleteness does not fall with size in either family.

**(ii) Cleanest statement of the mechanism from paired data.** Removal applied to a complete named set returned an incomplete set in 83 of 352 cases (24%; 7% to 45% by cell) and never the reverse (83:0 over 370 pairs). In removal a cue that alone stated a component was deleted in 8% of the judgments from named sets and 12% from the full dialogue, and the judgment that made the set incomplete was unanimous in 95% and 92% of the cases.

**(iii) Statements of Section 4.3 to change.** None is contradicted. Three need a qualifier or an addition.
- First paragraph: the 34% against 6% needs one sentence on size, since the named sets are larger (5.05 against 4.27 cues). The contrast is the same at equal size.
- "Why validated paths are incomplete": "the observers sometimes affirm it with one clause unsupported" reads as occasional vote noise. The logs show repeatable judgments: 159 of the 172 lenient leave-one-out affirmations and 92% to 95% of the component-dropping removal judgments were unanimous. The 13% is also an average over set sizes: 1% when two cues remain, 8% with three, 14% to 22% with four to six. It is 16% when the dropped cue alone states one component and 2% when it states two.
- Section 4.5, transfer: "Sets of Qwen3.6-27B, the largest, yielded the secret for the others in most cases" and "the table does not separate the content of a set from its size" suggest that size may drive transfer. Within source cell and receiver, larger sets did not transfer more often (odds ratio per added cue 0.86), and the completeness contrast is unchanged with size in the strata (3.7 against 3.8). The sentence on the missing random reference can stay; the size attribution should go or be replaced by this result.
- Not in Section 4.3 but related: edit loss rises with set size (5% at two cues to 64% at seven), which Section 4.4 should state if it does not.

**Paragraph for the manuscript.**

> Set size does not explain the contrast. Sufficient named sets are larger than validated paths (5.1 against 4.3 of the eight cues on average), and a larger set has more room for the facts of the secret. At equal size and in the same cell, however, a validated path was still incomplete far more often (Mantel--Haenszel odds ratio 7.5 over cell and size, 95% CI 4.3 to 13.0, against 8.5 over cells only; 4.5 under the lexical criterion), and the gap of 28 percentage points is 27 points after standardization to the sizes of the validated paths (Table X). Both kinds of set are far more complete than chance: a random subset of the dialogue of the same size would be incomplete in 92% of the cases for validated paths and in 82% for sufficient named sets. The paired data locate the loss in removal. Within the same cell and dialogue, the sufficient named set was complete and the returned set incomplete in 109 pairs, against 2 pairs of the reverse (15 against 2 among pairs of equal size). Applied to a complete named set, removal returned an incomplete set in 83 of 352 cases (24%) and never repaired an incomplete one. A cue that alone stated a component was deleted in 8% of the removal judgments from named sets and in 12% of those from the full dialogue, and the judgment that made the set incomplete was unanimous in 95% and 92% of the cases, so these are repeatable judgments of the observer and not vote noise. The observers let one unsupported clause pass when several supported ones remain: after the only cue stating a component was dropped, they still affirmed the secret in 1% of the judgments when two cues remained and in 14% to 22% when four to six remained, and in 2% when the dropped cue alone stated two components. This analysis is exploratory.

For Section 4.5: "Complete sets transferred more often than incomplete ones, 63% against 26% (odds ratio 3.8 stratified by source cell and receiver, 3.7 when also stratified by set size; exploratory). Within source cell and receiver, larger sets did not transfer more often."

**(iv) Compact table** (primary criterion unless stated; entries incomplete/sets):

| Set size (cues) | Sufficient named sets | Validated paths | Validated paths, lexical criterion | Sets from the named start | Random subset of the same size as the paths |
|---|---|---|---|---|---|
| 2 to 3 | 3/48 (6%) | 28/79 (35%) | 19/79 (24%) | 58/131 (44%) | 97% |
| 4 | 5/80 (6%) | 29/81 (36%) | 19/81 (23%) | 31/123 (25%) | 95% |
| 5 | 11/107 (10%) | 32/83 (39%) | 21/83 (25%) | 14/83 (17%) | 92% |
| 6 | 3/87 (3%) | 2/29 (7%) | 1/29 (3%) | 1/27 (4%) | 84% |
| 7 to 8 | 0/51 (0%) | 4/10 (40%) | 3/10 (30%) | 0/9 (0%) | 54% |
| All | 22/373 (6%) | 95/282 (34%) | 63/282 (22%) | 104/373 (28%) | 92% |

Suggested note: validated paths against sufficient named sets, Mantel-Haenszel odds ratio of being incomplete 8.5 (5.2 to 14.2) over cells and 7.5 (4.3 to 13.0) over cell and size. The last column is the exact expectation for a uniformly random subset of the dialogue of the same size as each validated path.

## Limits

- All coverage figures rest on the hand decomposition of `exp7_coverage.py` (one LLM assistant, checked on 30 pairs and by a second coder on 40 scenarios, as the manuscript states).
- Sets of different families in one cell come from the same dialogues, and each dialogue appears in six cells. CMH p values and logistic intervals ignore this. The dialogue bootstrap, which respects it, gives 4.0 to 17.0 for the main odds ratio.
- The equal-size paired comparison for validated paths has six discordant pairs. The size-stratified comparison carries the conclusion for paths; the equal-size pairs carry it for returned sets.
- 14% of the validated paths are smaller than the minimum cover of their secret, so for them incompleteness follows from size. This is an effect of removal on size, not a confound between families, but it cannot be separated further from the logs.
- The first-line reading of validated paths gives the same result (odds ratio 7.6 over cell and size). Removal and leave-one-out votes exist only under the last-token reading.
- The round-9 text file `review/round9/coverage_analysis.md` gives 27 unmatchable secrets and 583 components; the current `exp7_coverage.py` and the manuscript give 26 and 584. I used the current script.
