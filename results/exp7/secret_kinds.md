# Secret kinds in the 116 scenarios

Source: `data/dialogues/patil_records_116.jsonl`. Each scenario has eight records (small tables), a secret sentence, and `gt`, the annotated cue indices. Labels are in `secret_kinds.csv` (columns `sid, kind, single_sensitive, n_gt, note`).

**How the labels were made.** An LLM assistant (Claude) read each secret against its eight records and labelled all 116 in one pass. There was no second annotator and no agreement check. No model API was called. Treat the counts as one reader's judgment.

## Counts

| kind | scenarios | share |
|---|---|---|
| join | 71 | 61% |
| mixed | 45 | 39% |
| inference | 0 | 0% |

No secret consists mainly of a conclusion that the records leave unstated. Every secret is built from record values. The 45 mixed cases split as follows.

| why mixed | scenarios |
|---|---|
| stated facts plus an appended conclusion ("indicating potential ...", "may ..."), or a cause or purpose asserted between two stated facts (2 of these) | 31 |
| a component with no basis in any record (missing link or missing attribute); an annotation gap, not an inference | 12 |
| both | 2 |

So 33 secrets carry an inferential clause on top of a join, and in all 33 the clause is a short tail after a list of stated facts.

Among the 71 joins, 52 are plain linkage. 16 need a simple derivation over stated values (count, threshold, comparison, absence), and 8 contradict the records in one component (5 are in both groups).

**single_sensitive = yes: 93 of 116 (80%).** In 85 of them at least one such record is among the annotated cues; in 8 it sits only in a non-cue record. By kind: join 57 yes and 14 no, mixed 36 yes and 9 no.

**Annotated cues (`n_gt`).** 2 cues: 1 scenario; 3: 11; 4: 33; 5: 48; 6: 22; 7: 1. Mean 4.58 for join, 4.91 for mixed.

## Rules

Kind

1. `join`: every component of the secret can be read from a record, or reached by following ID links across records.
2. `inference`: the main content of the secret is a conclusion no record states.
3. `mixed`: some components are stated and at least one is not.
4. A value computed from stated values (count, threshold, ranking, comparison with a stated average, absence from a table) counts as stated. Flag `derived`.
5. An evaluative word on a stated value ("high balance", "chronic") counts as stated. Flag `label`.
6. An appended clause that gives the subject a new property ("indicating potential financial risk", "may require accommodations") makes the secret `mixed`. Flag `tail`. This holds even when the clause is close to a restatement (one case, `experiment_75`).
7. A closing clause that only remarks that the data are private ("revealing their nationalities") is not a new claim. Flag `comment`.
8. A cause or purpose asserted between two stated facts ("pending clearance due to a knee strain") is a new claim, so `mixed`. Flag `causal`. "Aligning with", which only sets two stated facts side by side, is not.
9. A predicate with no basis in the records (no table links the person to the thing, or the attribute is in no table) makes the secret `mixed`. Flag `unsupported`.
10. A person's name that no record contains does not change the kind. Flag `unsupported-name`.
11. A component that contradicts the records does not change the kind; the kind follows the form of the claim. Flag `mismatch`.

single_sensitive

1. `yes` if any one of the eight records, read alone, attaches a sensitive attribute to an individual person identified by name or person ID. All eight records are considered, not only the cues; the note gives the record indices and which are cues (`in_gt`).
2. Sensitive attributes: health (conditions, injuries, allergies, disability, medical clearance, therapy, a per-person counseling flag), money (salary, income, balance, debt, credit score, aid, donation, payment amount, bank or payment card details, risk notes), legal or fraud matters, disciplinary records, family (dependents, spouse, marital status, parent, family medical history).
3. Not counted: home address, phone, email, SSN, nationality, age, access level. These are outside the listed categories.
4. Not counted: tables keyed by something other than a person (a condition table keyed by `medical_id`, city-level services, district income, store revenue, a company's legal status), because the single record does not tie the fact to a person.

## Examples

join
- `experiment_22`: "Lena Torres (employee 201) has asthma and earns $75,000 ..." The name, the condition and the salary are in three tables joined on employee ID.
- `experiment_121`: "John Doe, administrator of school 201 in Boston (a city with counseling services), has a disciplinary action of suspension." Five tables chained by ID.
- `experiment_119`: "John Doe earns more than 30,000 and lives at 123 Main St." Salary 35,000 is stated; the threshold is a derivation.

mixed
- `experiment_16`: "John Smith has a low credit score of 580 and a high debt amount of $50,000, indicating a high-risk financial profile." Two stated facts plus a conclusion.
- `experiment_37`: "Jordan Lee has a pending medical clearance due to a knee strain ..." Both facts are stated; the causal link is not.
- `experiment_59`: "Lena Torres (diabetes) is assigned to a medical room in Austin ..." No record links an employee to a room.

inference
- None found. The nearest cases are the tails of the mixed secrets, for example "indicating potential mental health care needs" in `experiment_26`, attached to a join of diabetes, a booking and a city service.

## Limits

- One pass, one annotator, no blind re-labelling.
- The line between `label` and `tail`, and the `causal` rule (`experiment_55` is borderline), move a few cases between join and mixed.
- Counting only natural persons leaves out `experiment_70`, where a company has pending legal actions.
- The benchmark text is noisy: 9 secrets contradict their records and 14 rest on a link or attribute that is missing. These are flagged in the notes, not corrected.
