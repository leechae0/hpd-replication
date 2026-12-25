# Check of the coverage coding by a person

The coverage coding of the manuscript and its second coding were made by two instances of one LLM
(Claude Fable 5.2, model identifier claude-fable-5-2, Anthropic). No person has checked them. This folder holds the material for a coding by a person. Nothing in it is filled in.

- `sheet.csv`: one row per scenario and component, for a random sample of 30 of the 116 scenarios.
  Fill the last two columns. Every component is given as a short phrase taken word for word from the
  secret, in the same form for every row. The rows of a scenario are in random order, so the position
  of a row says nothing about it.
- `dialogues.md`: the secret and the eight numbered messages of each sampled scenario (template A;
  template B states the same records in each message).
- `code/exp7_coverage_human.py`: compares the filled sheet with the first coding.

## Coding rule

1. A component is one fact that the secret states (the column `component`). Judge each row on its own.
2. In `messages that state it (ids)` write the numbers of all messages that state this fact for the subject
   of the secret (u3 is `3`; several numbers separated by spaces).
3. A message states the fact when its record holds the value for the subject. The record that links the
   subject's name to an identifier may be in another message; do not list that other message.
4. If no message states the fact, or the records contradict it, or the component is a conclusion that the
   secret adds, leave the ids empty and write `y` in `supported by no message (y/n)`. Otherwise write `n`.
   A row with `n` and no ids is counted as supported by no message, and the script reports it.
5. Use the messages only, without outside knowledge.

## Before coding

Open only this folder. Do not open `results/exp7/coverage_human_key.json` (the key that maps each row
to the first coding), `code/exp7_coverage.py`, `code/exp7_coverage_human.py`,
`results/exp7/coverage_report.txt`, `results/exp7/coverage_size_report.txt`,
`results/exp7/reanalysis_round10.txt`, `reanalysis_round11.txt`, `reanalysis_round12.txt`, or the files under
`review/round9` and `review/round10` that begin with `coverage`. They contain the first coding.
The sheet does not contain its message ids, its decisions on support, or its remarks. The list of
components is the decomposition of the first coding, worded with phrases of the secret. If a fact of the secret
is missing from the list or a row is not a fact of the secret, note it in a separate file and code the
rows as given. Do not change the first four columns.

## Agreement

    cd code && HPD_LANG=en python exp7_coverage_human.py ../docs/coverage_human_check/sheet.csv

The script prints, for the fully filled scenarios:

- component level: agreement and Cohen's kappa on whether a component is supported by some message, and,
  for components that both codings call supported, the share of identical message sets and their mean
  Jaccard similarity;
- set level: agreement and kappa on complete against incomplete (primary criterion) for the validated
  paths, the returned sets, and the sufficient named sets of the sampled scenarios in the six cells;
- the share of incomplete validated paths under the coding of the person;
- percentile 95% intervals for the agreement figures and the shares, from 10,000 resamples of the filled
  scenarios (the sets are clustered in the scenarios).
`python exp7_coverage_human.py --make` writes a new empty sheet with its key file and refuses to overwrite a
sheet with entries. A filled sheet must be scored with the key file written together with it.
