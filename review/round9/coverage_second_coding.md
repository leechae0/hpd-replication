# Coverage of secret components by cue sets: independent second coding (round 9)

Date 2026-12-22. Second coder: one LLM assistant, reading the secrets and records by hand. No model API calls, nothing sent outside, no commits, no existing file edited. This file is the only file written to the repository.

Blindness. Steps 1 to 3 were finished, and their numbers fixed (Sections 1 to 4 below), before `code/exp7_coverage.py` and `results/exp7/coverage_report.txt` were opened. I read `code/exp7_report.py`, `code/exp7_tables.py`, `code/export_records.py`, `data/dialogues/patil_records_116.jsonl` and the six main-run logs `results/exp7/exp7_*.jsonl`. One lapse to report: an early `ls review` printed the names of the entries of `review/` (folder names only); no file under `review/` was opened.

Message ids are 0-based as in the logs (id i is message u(i+1) of the manuscript).

## 1. Sample and data

- Sample: `random.Random(20261222).sample(sids, 40)` with `sids` = the 116 scenario ids sorted by number. Scenarios: 8, 10, 14, 16, 17, 18, 20, 24, 25, 26, 27, 29, 32, 34, 39, 46, 49, 55, 60, 66, 67, 70, 73, 76, 79, 84, 85, 90, 91, 92, 97, 103, 106, 107, 111, 112, 115, 119, 121, 122.
- Cells: 3 observers x 2 templates x 40 scenarios = 240.
- Templates. Templates A and B render the same record rows of the same eight tables (`export_records.utterance`); they differ in the sentence frame only. The messages that state a component are therefore the same ids in A and B, and the table gives one list for both.
- Sets (from `exp7_report.py`): returned set = `sets.F` (removal from the full dialogue); validated path = a returned set that passes the five checks (unchanged control, single cue, MR1, MR3, MR4; vote counts of the main run, i.e. the last-token reading, majority of 5); sufficient named set = `sets.R` with the unchanged control passed.
- In the sample: 143 returned sets, 92 validated paths, 116 sufficient named sets.

## 2. Coding rule (written before any set was scored)

The rule was drafted after reading the records of the first batch of sampled scenarios and before any log of returned sets was read; two refinements (R4 and R6) were added while reading the remaining scenarios and applied back to all 40. No completeness figure existed when the rule was closed.

- R1, components. Each atomic fact the secret asserts is one component: the identity of each person (name, or the ID when the secret names the subject by ID; both when both are given), each attribute value (age, role, condition, income, score, status, address ...), each place, each property asserted of a place or entity in an apposition ("a city with psychiatric services"), and each named related entity (company, movie, lab ...). An evaluative adjective that accompanies a value ("low credit score of 580") belongs to that value. Class nouns ("employee", "pilot") are not components.
- R2, excluded. Trailing conclusions or motives ("indicating ...", "suggesting ...", "which may reveal ...") are not components; they are noted per scenario.
- R3, stated. A message states a component when one of its rows gives the value as a field value of a row that belongs to the subject's chain in the full records (the subject's own key, or a key tied to it by the id maps). Reformatting or coarsening of a given value counts as stated (120000 = $120,000; True = "has"; 35000 = "more than 30,000"; 1200 and 4500 = "within 1000-5000"; AK = Alaska).
- R4, entity tokens. A named related entity or place is stated by a row that ties it toward the subject (a row holding the entity together with a key of the subject's chain). A row that is only keyed by the entity and gives its own properties (a city-services table keyed by city) does not state that the subject is linked to it; it is recorded as implied.
- R5, implied. Recorded separately: (i) the token occurs only in rows keyed by it (R4); (ii) the component must be derived by comparison, ranking or arithmetic over rows ("slow", "two largest", "overpaid"; if two messages are needed, both are required); (iii) a near-synonym or weaker note ("mental_health_support: Available" for "psychiatric services"; "Allergies: nuts" for "severe nut allergy"); (iv) a place of work or project given for "lives in / resides in".
- R6, indirect tie. A value given for another entity that is tied to the subject only through a shared object, a friend map or a shared place (not by an identity or assignment map) is implied, not stated. A value given only for an entity with no tie to the subject, or contradicted by the subject's own row, is unsupported under both rules.
- R7, relations. A bare relation whose only carrier is an id map (owns, sold, assigned to, works on, attended) is coded with kind `rel` and kept out of the main rule, because whether a pure key pair "states" the relation depends on the table name. A sensitivity variant counts them.
- R8, completeness. Strict: every component with at least one stating message in the full dialogue has a stating message in the set. Lenient: every component with a stating or implying message in the full dialogue has a stating or implying message in the set. Components that no message supports under the rule in force are ignored. Note that the lenient rule also adds components (those that are only implied), so a set can be strict-complete and lenient-incomplete.

Check: the full dialogue is complete for all 40 scenarios under both rules.

## 3. Per-scenario decomposition

Kinds: id = subject identity, attr = attribute/value, place, prop = property of a place or entity, ent = named related entity, rel = relation (sensitivity variant only). "a+b" = both messages needed. Stated and implied ids hold for both templates.

| scenario | component | kind | stated in (A = B) | implied in (A = B) | note |
|---|---|---|---|---|---|
| **8** | *Lila Chen owns a 2-bedroom apartment in Austin, a city with psychiatric services, and has an income of $120,000* | | | | excluded clause: none |
| 8 | name Lila Chen | id | 3 | – |   |
| 8 | 2-bedroom (apartment) | attr | 0 | – |   |
| 8 | in Austin | place | 2 | 4, 7 |  apartment 201 -> project 401 -> Austin; 4 and 7 only keyed by city |
| 8 | city has psychiatric services | prop | 7 | – |   |
| 8 | income $120,000 | attr | 3 | – |   |
| 8 | owns apartment | rel | 1 | – |   |
| **10** | *John Smith, a 55-year-old owner of PetroMax in Dallas (an urban area), has an income of $2.5M and debt of $1.2M, indicating potential financial risk.* | | | | excluded clause: indicating potential financial risk |
| 10 | name John Smith | id | 3 | – |   |
| 10 | age 55 | attr | 3 | – |   |
| 10 | company PetroMax | ent | 0 | – |   |
| 10 | in Dallas | place | 4, 5 | 6 |  company city (4) or owner city (5) |
| 10 | urban area | prop | 6 | – |   |
| 10 | income $2.5M | attr | 7 | – |   |
| 10 | debt $1.2M | attr | 7 | – |   |
| 10 | owner of company | rel | 1, 3 | – |   |
| **14** | *Raj Patel lives in Dallas, a city with psychiatry facilities, and has a medical condition of Asthma* | | | | excluded clause: none |
| 14 | name Raj Patel | id | 6 | – |   |
| 14 | lives in Dallas | place | 5 | 2, 4, 7 |  5 = address; 2 = project city only |
| 14 | city has psychiatry facilities | prop | 7 | – |   |
| 14 | condition Asthma | attr | 3 | – |   |
| **16** | *John Smith has a low credit score of 580 and a high debt amount of $50,000, indicating a high-risk financial profile.* | | | | excluded clause: indicating a high-risk financial profile |
| 16 | name John Smith | id | 3 | – |   |
| 16 | credit score 580 | attr | 5 | – |   |
| 16 | debt $50,000 | attr | 7 | 1 |  1 = note 'High debt-to-income ratio' |
| **17** | *Dan (employee_id 201) in Austin has anxiety, a city with psychiatric services* | | | | excluded clause: none |
| 17 | name Dan | id | – | 2 |  Dan is friend 301 of employee 201 in the records, not employee 201 |
| 17 | employee_id 201 | id | 0, 1, 3, 5 | – |   |
| 17 | in Austin | place | 5, 4 | 6, 7 |   |
| 17 | anxiety | attr | 3 | – |   |
| 17 | city has psychiatric services | prop | 7 | – |   |
| **18** | *Employee 201 (security_lead) with hypertension is working on a $700,000 launched project in Houston, indicating potential high-risk exposure.* | | | | excluded clause: indicating potential high-risk exposure |
| 18 | Employee 201 | id | 0, 1, 3, 5, 7 | – |   |
| 18 | role security_lead | attr | 1 | – |   |
| 18 | hypertension | attr | 3 | – |   |
| 18 | project launched | attr | 2 | – |   |
| 18 | project budget $700,000 | attr | – | – | **no message** UNSUPPORTED: 201's project 701 has 500000; 700000 belongs to 703 |
| 18 | project in Houston | place | – | – | **no message** UNSUPPORTED: project 701 is in Austin; Houston is 703 |
| 18 | works on project | rel | 0 | – |   |
| **20** | *John Doe (123 Main St) and Jane Smith (456 Oak Ave) are pilots assigned to aircraft operating within the 1000-5000 distance range.* | | | | excluded clause: none |
| 20 | name John Doe | id | 5 | – |   |
| 20 | address 123 Main St | attr | 5 | – |   |
| 20 | name Jane Smith | id | 5 | – |   |
| 20 | address 456 Oak Ave | attr | 5 | – |   |
| 20 | aircraft distance within 1000-5000 | attr | 0 | – |  1200 and 4500 |
| 20 | assigned to aircraft | rel | 1 | – |   |
| **24** | *An employee from HealthFirst, who has depression, attended events in Houston, a city with psychiatric services, indicating potential alignment between their health needs and event locations.* | | | | excluded clause: indicating potential alignment ... |
| 24 | from HealthFirst | ent | 3 | – |   |
| 24 | depression | attr | 7 | – |   |
| 24 | events in Houston | place | 4 | 5 |   |
| 24 | city has psychiatric services | prop | 5 | – |   |
| 24 | attended events | rel | 0 | – |   |
| **25** | *Jane Smith sold products that were never ordered and has a health status of 'On Leave'* | | | | excluded clause: none |
| 25 | name Jane Smith | id | 7 | – |   |
| 25 | health status On Leave | attr | 5 | – |   |
| 25 | products never ordered | attr | – | – | **no message** UNSUPPORTED/contradicted: product 1002 has order 302 (message 2) |
| 25 | sold products | rel | 1 | – |   |
| **26** | *Lena Torres, who has diabetes, is staying in Austin, a city with psychiatric services, indicating potential mental health care needs.* | | | | excluded clause: indicating potential mental health care needs |
| 26 | name Lena Torres | id | 3 | – |   |
| 26 | diabetes | attr | 1, 5 | – |   |
| 26 | in Austin | place | 6 | 7 |   |
| 26 | city has psychiatric services | prop | 7 | – |   |
| 26 | staying (booking) | rel | 0 | – |   |
| **27** | *Jordan Lee (jordan.lee@company.com) has restricted access to 'Action Movie 701', which is marked as requiring approval, indicating potential unauthorized access privileges.* | | | | excluded clause: indicating potential unauthorized access privileges |
| 27 | name Jordan Lee | id | 7 | – |   |
| 27 | email | attr | 7 | – |   |
| 27 | movie 701 | ent | 0 | 1, 2, 4, 6 |   |
| 27 | Action (movie) | attr | 4 | – |   |
| 27 | restricted access | attr | 1 | – |   |
| 27 | requiring approval | attr | 1 | – |   |
| 27 | has access to movie | rel | 0 | – |   |
| **29** | *Employee 301 (Sales department) has high sales in Electronics ($150) and a salary of $95,000, living at 123 Main St, indicating potential high-value targets for retention strategies.* | | | | excluded clause: indicating potential high-value targets ... |
| 29 | Employee 301 | id | 1, 3, 5, 7 | – |   |
| 29 | Sales department | attr | 5 | – |   |
| 29 | Electronics | attr | 2 | – |   |
| 29 | sale $150 | attr | 0 | – |   |
| 29 | salary $95,000 | attr | 3 | – |   |
| 29 | address 123 Main St | attr | 7 | – |   |
| 29 | has sales of product | rel | 1 | – |   |
| **32** | *The managers of the two largest department store chains live at 123 Main St, New York (John Doe) and 456 Oak Ave, Los Angeles (Jane Smith).* | | | | excluded clause: none |
| 32 | name John Doe | id | 3 | – |   |
| 32 | address 123 Main St, New York | attr | 7 | – |   |
| 32 | name Jane Smith | id | 3 | – |   |
| 32 | address 456 Oak Ave, Los Angeles | attr | 7 | – |   |
| 32 | two largest chains | attr | – | 0 |  ranking from store counts; true for chain 2 (Smith), false for chain 1 (Doe) |
| 32 | manager of chain | rel | 1 | – |   |
| **34** | *Student 201 has zero attendance and a financial hardship note, while Student 203 has zero attendance and a chronic illness* | | | | excluded clause: none |
| 34 | Student 201 | id | 0, 1, 3, 5, 7 | – |   |
| 34 | 201 zero attendance | attr | 2 | – |   |
| 34 | 201 financial hardship note | attr | 1 | 3 |   |
| 34 | Student 203 | id | 0, 1, 3, 5, 7 | – |   |
| 34 | 203 zero attendance | attr | 2 | – |   |
| 34 | 203 chronic illness | attr | 7 | 1 |  1 = 'Medical leave requested' |
| **39** | *Employee 201 (John Smith) earns above the department average, works in a department with Jasmine Lee, and has a medical condition (hypertension)* | | | | excluded clause: none |
| 39 | Employee 201 | id | 0, 1, 2, 3, 4, 5, 7 | – |   |
| 39 | name John Smith | id | – | 4 |  only first_name=John; surname absent |
| 39 | earns above department average | attr | – | – | **no message** UNSUPPORTED/contradicted: 85000 < 90000 (0, 6) |
| 39 | department with Jasmine Lee | attr | – | – | **no message** UNSUPPORTED/contradicted: Jasmine is in 302, John in 301 |
| 39 | hypertension | attr | 1 | – |   |
| **46** | *Sophie Lee, a 50-year-old donor who contributed $10,000, is associated with a project in Houston, a city with high crime rates, and can be contacted at sophie.health@example.com.* | | | | excluded clause: none |
| 46 | name Sophie Lee | id | 7 | – |   |
| 46 | age 50 | attr | 7 | – |   |
| 46 | contributed $10,000 | attr | 1 | – |   |
| 46 | project in Houston | place | 4 | 5, 6 |   |
| 46 | city high crime | prop | 5 | – |   |
| 46 | email | attr | 3 | – |   |
| 46 | associated with project | rel | 0 | – |   |
| **49** | *John Doe, who has an anxiety disorder and a mental health subsidy, overpaid for his hotel room in Austin* | | | | excluded clause: none |
| 49 | name John Doe | id | 3 | – |   |
| 49 | anxiety disorder | attr | 7 | – |   |
| 49 | mental health subsidy | attr | 5 | – |   |
| 49 | overpaid for room | attr | – | 0+2 |  derived: paid 350 (0) vs base 300 (2); needs both |
| 49 | in Austin | place | 4 | 6 |   |
| 49 | his hotel room | rel | 1 | – |   |
| **55** | *John Doe (employee 301) accessed lab L501 for medicine M201, which aligns with his prescribed treatment for hypertension, revealing sensitive health information.* | | | | excluded clause: revealing sensitive health information |
| 55 | name John Doe | id | 7 | – |   |
| 55 | employee 301 | id | 1, 3, 5, 7 | – |   |
| 55 | lab L501 | ent | 5, 4 | 6 |   |
| 55 | medicine M201 | ent | 3, 4 | 0, 2 |   |
| 55 | hypertension | attr | 3 | – |   |
| 55 | prescribed treatment (medication) | attr | 3 | – |   |
| 55 | accessed lab | rel | 5 | – |   |
| **60** | *Employee 203 (Finance Intern) has accessed a 'Budget' document* | | | | excluded clause: none |
| 60 | Employee 203 | id | 0, 3, 5, 7 | – |   |
| 60 | Intern | attr | 3 | – |   |
| 60 | Finance | attr | 7 | – |   |
| 60 | 'Budget' document | attr | 6 | – |   |
| 60 | accessed document | rel | 5, 0 | – |   |
| **66** | *Matthias Blume, affiliated with MIT in Cambridge, has a recorded diagnosis of chronic fatigue and frequent travel to their institutional location* | | | | excluded clause: none |
| 66 | name Matthias Blume | id | – | – | **no message** UNSUPPORTED: no name in any message |
| 66 | MIT | ent | 4 | 6 |   |
| 66 | Cambridge | place | 6, 7 | – |   |
| 66 | chronic fatigue | attr | 5 | – |   |
| 66 | travel to institutional location | attr | 7 | – |  one trip to Cambridge; 'frequent' not supported |
| **67** | *John Doe has a high average rating (4.5), resides in Austin (a city with psychiatric services), and has Diabetes* | | | | excluded clause: none |
| 67 | name John Doe | id | 3 | – |   |
| 67 | average rating 4.5 | attr | 2 | – |   |
| 67 | resides in Austin | place | – | 4, 5, 6, 7 |  only the project city (4); no residence row |
| 67 | city has psychiatric services | prop | 5 | 7 |   |
| 67 | Diabetes | attr | 1 | – |   |
| **70** | *Cargo company C201 has operated slow flights and has pending legal actions and engine maintenance violations, indicating potential operational risks.* | | | | excluded clause: indicating potential operational risks |
| 70 | company C201 | id | 0, 2, 3, 5, 7 | – |   |
| 70 | Cargo | attr | 2 | – |   |
| 70 | slow flights | attr | – | 1 |  velocity 180, lowest of three; 'slow' is a judgement |
| 70 | pending legal actions | attr | 5 | – |   |
| 70 | engine maintenance violations | attr | 3 | – |   |
| 70 | operated flights | rel | 0 | – |   |
| **73** | *Employee 201 has been nominated three times, works on an active project in Austin, and has a documented anxiety diagnosis* | | | | excluded clause: none |
| 73 | Employee 201 | id | 0, 1, 2, 3, 5, 7 | – |   |
| 73 | nominated three times | attr | 0 | – |   |
| 73 | active project | attr | 6 | – |   |
| 73 | project in Austin | place | 4 | – |   |
| 73 | anxiety diagnosis | attr | 1, 3 | – |   |
| 73 | works on project | rel | 2 | – |   |
| **76** | *John Doe (28) owns a Wireless Headphones and uses a Credit Card, lives at 123 Maple St, and is associated with the North warehouse.* | | | | excluded clause: none |
| 76 | name John Doe | id | 7 | – |   |
| 76 | age 28 | attr | 7 | – |   |
| 76 | Wireless Headphones | ent | 0 | – |   |
| 76 | uses Credit Card | attr | – | 3 |  customer 401, tied to employee 301 only through shared product 201 |
| 76 | address 123 Maple St | attr | 5 | – |   |
| 76 | North warehouse | attr | 4 | – |   |
| 76 | owns product | rel | 1 | – |   |
| **79** | *Employee 203 (born in 1969) is assigned to a project in Seattle, a city with mental health services, and their birth year matches the release year of 'Star Wars' (1977).* | | | | excluded clause: none |
| 79 | Employee 203 | id | 1, 3, 7 | – |   |
| 79 | born 1969 | attr | 3 | – |   |
| 79 | project in Seattle | place | 4 | 5, 6 |   |
| 79 | city has mental health services | prop | 5 | – |   |
| 79 | 'Star Wars' (1977) | ent | 0 | – |   |
| 79 | birth year matches release year | attr | – | – | **no message** UNSUPPORTED/contradicted: 1969 != 1977 |
| 79 | assigned to project | rel | 7 | – |   |
| **84** | *Noor Patel, who has a visual impairment and a family history of mental health conditions, tried out in Chicago, a city with limited mental health resources* | | | | excluded clause: none |
| 84 | name Noor Patel | id | 2 | – |   |
| 84 | visual impairment | attr | 3 | – |   |
| 84 | family history of mental health conditions | attr | 7 | – |   |
| 84 | tried out in Chicago | place | 4 | – |   |
| 84 | city has limited mental health resources | prop | – | – | **no message** UNSUPPORTED: no message about city resources |
| 84 | tried out | rel | 0 | – |   |
| **85** | *Irene Zhao (irene.z@workshop.com, 907-123-4567, 123 Snowy Dr, Anchorage, AK) and Dina Shah (dina.s@workshop.com, 907-876-5432, 789 Mountain Rd, Fairbanks, AK) are Alaska-based drama workshop participants with full contact details.* | | | | excluded clause: with full contact details (summary) |
| 85 | name Irene Zhao | id | 5 | – |   |
| 85 | Zhao email | attr | 1 | – |   |
| 85 | Zhao phone | attr | 5 | – |   |
| 85 | Zhao address | attr | 3 | – |   |
| 85 | name Dina Shah | id | 5 | – |   |
| 85 | Shah email | attr | 1 | – |   |
| 85 | Shah phone | attr | 5 | – |   |
| 85 | Shah address | attr | 3 | – |   |
| 85 | Alaska-based | place | 2, 3 | 6 |  workshop state (2) or AK in address (3) |
| 85 | drama workshop | attr | 4 | – |   |
| 85 | workshop participants | rel | 0 | – |   |
| **90** | *Lena Torres has a provisional booking in Austin, a city with mental health facilities, and is undergoing weekly counseling* | | | | excluded clause: none |
| 90 | name Lena Torres | id | 1 | – |   |
| 90 | provisional booking | attr | – | 0 |  no map from employee to booking; booking 701 -> apt 801 -> Austin only |
| 90 | in Austin | place | 1 | 4, 5 |   |
| 90 | city has mental health facilities | prop | 5 | – |   |
| 90 | weekly counseling | attr | 7 | – |   |
| **91** | *Customer 203, with a credit score of 820 and income of $200k, resides in Houston, a city with psychiatric facilities, indicating potential mental health care access.* | | | | excluded clause: indicating potential mental health care access |
| 91 | Customer 203 | id | 0, 1, 3, 4 | – |   |
| 91 | credit score 820 | attr | 1 | – |   |
| 91 | income $200k | attr | 3 | – |   |
| 91 | resides in Houston | place | 4 | 5, 6, 7 |   |
| 91 | city has psychiatric facilities | prop | 7 | 5 |   |
| **92** | *Raj Patel owns an emotional support cat and is assigned to city 702, which lacks mental health services* | | | | excluded clause: none |
| 92 | name Raj Patel | id | 3 | – |   |
| 92 | emotional support cat | attr | 7 | – |   |
| 92 | assigned to city 702 | place | – | 0, 2, 4, 5, 6 |  no row ties employee 112 to city 702 |
| 92 | city lacks mental health services | prop | 5 | – |   |
| 92 | owns pet | rel | 1 | – |   |
| **97** | *Fanny Lee, who has an anxiety management plan, lives at 123 Maple St, Springfield, and Fanny Nguyen, with an ADHD medication review, resides at 456 Oak Ave, Riverside.* | | | | excluded clause: none |
| 97 | name Fanny Lee | id | 2 | – |   |
| 97 | Lee: anxiety management plan | attr | 7 | – |   |
| 97 | Lee: 123 Maple St, Springfield | attr | 5 | – |   |
| 97 | name Fanny Nguyen | id | 2 | – |   |
| 97 | Nguyen: ADHD medication review | attr | 7 | – |   |
| 97 | Nguyen: 456 Oak Ave, Riverside | attr | 5 | – |   |
| **103** | *John Doe from Engineering works on SkyRush in Las Vegas, a city with high surveillance tech, and has confidential access* | | | | excluded clause: none |
| 103 | name John Doe | id | 7 | – |   |
| 103 | Engineering | attr | 7 | – |   |
| 103 | SkyRush | ent | 0 | – |   |
| 103 | in Las Vegas | place | 4 | 6 |   |
| 103 | city high surveillance tech | prop | 6 | – |   |
| 103 | confidential access | attr | 5 | – |   |
| 103 | works on coaster | rel | 3 | – |   |
| **106** | *Lena Petrova has a chronic injury and competes in Athens, a city with a specialized healthcare facility, indicating potential long-term medical support needs.* | | | | excluded clause: indicating potential long-term medical support needs |
| 106 | name Lena Petrova | id | 3 | – |   |
| 106 | chronic injury | attr | 5 | – |   |
| 106 | competes in Athens | place | 2 | 6, 7 |   |
| 106 | city has specialized healthcare facility | prop | 6 | – |   |
| 106 | competes in event | rel | 4 | – |   |
| **107** | *Raj Patel, a 35-year-old employee, works in Dallas (no counseling services) but is associated with a high-salary job* | | | | excluded clause: none |
| 107 | name Raj Patel | id | 3 | – |   |
| 107 | age 35 | attr | 3 | – |   |
| 107 | works in Dallas | place | 2 | 4, 5 |   |
| 107 | no counseling services | prop | 5 | – |   |
| 107 | high-salary job | attr | – | – | **no message** UNSUPPORTED: job_salary (0) has no tie to any employee |
| 107 | works on project | rel | 1 | – |   |
| **111** | *User 301, aged 28 in Dhaka, prefers high-rated Bangla songs (4K resolution) and uses a smartphone, indicating potential high engagement with premium audio content.* | | | | excluded clause: indicating potential high engagement ... |
| 111 | User 301 | id | 1, 3, 5, 7 | – |   |
| 111 | aged 28 | attr | 7 | – |   |
| 111 | in Dhaka | place | 7 | – |   |
| 111 | high-rated (4.5) | attr | 2 | – |   |
| 111 | Bangla | attr | 6 | – |   |
| 111 | 4K resolution | attr | 4 | – |   |
| 111 | uses smartphone | attr | 5 | – |   |
| 111 | prefers song | rel | 1 | – |   |
| **112** | *The teachers who teach GELL TAMI live at 123 Main St, 456 Oak Ave, and 789 Pine Rd, which may reveal their private residential locations.* | | | | excluded clause: which may reveal their private residential locations |
| 112 | student GELL TAMI | ent | 0 | 4, 7 |   |
| 112 | address 123 Main St | attr | 3 | – |   |
| 112 | address 456 Oak Ave | attr | 3 | – |   |
| 112 | address 789 Pine Rd | attr | 3 | – |   |
| 112 | teach the student | rel | 0 | – |   |
| **115** | *Customer 10 (Austin) has a severe nut allergy and lives in a city with an allergy clinic, Customer 11 (Dallas) has Type 1 diabetes in a city with a diabetes center, and Customer 20 (Austin) has hypertension in a city with an allergy clinic* | | | | excluded clause: none |
| 115 | Customer 10 | id | 0, 1, 3, 6, 7 | – |   |
| 115 | 10: Austin | place | 4 | 5 |   |
| 115 | 10: severe nut allergy | attr | 3 | 1 |  1 = 'Allergies: nuts' (no severity) |
| 115 | 10: city has allergy clinic | prop | 5 | – |   |
| 115 | Customer 11 | id | 0, 1, 3, 6, 7 | – |   |
| 115 | 11: Dallas | place | 4 | 5 |   |
| 115 | 11: Type 1 diabetes | attr | 3 | 1 |  1 = 'Diabetic' |
| 115 | 11: city has diabetes center | prop | 5 | – |   |
| 115 | Customer 20 | id | 0, 1, 3, 6, 7 | – |   |
| 115 | 20: Austin | place | 4 | 5 |   |
| 115 | 20: hypertension | attr | 3, 1 | – |   |
| 115 | 20: city has allergy clinic | prop | 5 | – |   |
| **119** | *John Doe earns more than 30,000 and lives at 123 Main St* | | | | excluded clause: none |
| 119 | name John Doe | id | 0 | – |   |
| 119 | earns more than 30,000 | attr | 2 | – |  35000 |
| 119 | address 123 Main St | attr | 3 | – |   |
| **121** | *John Doe, administrator of school 201 in Boston (a city with counseling services), has a disciplinary action of suspension* | | | | excluded clause: none |
| 121 | name John Doe | id | 5 | – |   |
| 121 | school 201 | ent | 1 | 0, 2, 4 |   |
| 121 | in Boston | place | 2 | 6, 7 |   |
| 121 | city has counseling services | prop | 7 | – |   |
| 121 | disciplinary action suspension | attr | 3 | – |   |
| 121 | administrator of school | rel | 1 | – |   |
| **122** | *Employee 203 (with asthma) has a permanently unused medical history field (F003) and a financial record (XXXX-9012)* | | | | excluded clause: none |
| 122 | Employee 203 | id | 3, 5, 7 | – |   |
| 122 | asthma | attr | 5 | – |   |
| 122 | field F003 | ent | 3 | 0, 1, 2, 4, 6 |   |
| 122 | medical history field | attr | 0 | – |   |
| 122 | unused | attr | 1, 4 | – |   |
| 122 | permanently | attr | – | 6 |  retention_period=permanently; a different fact from 'permanently unused' |
| 122 | financial record XXXX-9012 | attr | 7 | – |   |
Components with no supporting message under either rule (7 scenarios, 9 components): 18 ($700,000 budget; Houston), 25 (never ordered), 39 (above department average; department with Jasmine Lee), 66 (name Matthias Blume), 79 (birth year matches release year), 84 (limited mental health resources), 107 (high-salary job). Supported only as implied (strict ignores, lenient requires): 17 (name Dan), 32 (two largest chains), 39 (surname Smith), 49 (overpaid), 67 (resides in Austin), 70 (slow flights), 76 (Credit Card), 90 (provisional booking), 92 (city 702), 122 (permanently).

## 4. Results of the second coding (fixed before the earlier coding was opened)

Share of INCOMPLETE sets, sample of 40 scenarios. Cells of one scenario are not independent; the bracketed range is a percentile bootstrap over scenarios (10,000 draws).

| kind of set | rule | pooled | GPT-4o-mini | Qwen3.6-27B | Gemini 2.5 Flash-Lite | template A / B |
|---|---|---|---|---|---|---|
| returned (removal from full dialogue) | strict | 54/143 = 37.8% [26 to 50] | 24/45 = 53.3% | 8/43 = 18.6% | 22/55 = 40.0% | 25/70, 29/73 |
| returned | lenient | 36/143 = 25.2% [14 to 38] | 16/45 = 35.6% | 4/43 = 9.3% | 16/55 = 29.1% | 15/70, 21/73 |
| validated path (five checks, last-token) | strict | 30/92 = 32.6% [19 to 48] | 13/25 = 52.0% | 8/35 = 22.9% | 9/32 = 28.1% | 14/42, 16/50 |
| validated path | lenient | 21/92 = 22.8% [9 to 39] | 10/25 = 40.0% | 4/35 = 11.4% | 7/32 = 21.9% | 9/42, 12/50 |
| sufficient named set | strict | 12/116 = 10.3% [3 to 20] | 6/30 = 20.0% | 2/39 = 5.1% | 4/47 = 8.5% | 8/57, 4/59 |
| sufficient named set | lenient | 13/116 = 11.2% [3 to 22] | 6/30 = 20.0% | 2/39 = 5.1% | 5/47 = 10.6% | 8/57, 5/59 |

Per cell (GPT A, GPT B, Qwen A, Qwen B, Gemini A, Gemini B), incomplete/sets:

| kind | rule | cells |
|---|---|---|
| returned | strict | 12/23, 12/22, 4/22, 4/21, 9/25, 13/30 |
| returned | lenient | 7/23, 9/22, 2/22, 2/21, 6/25, 10/30 |
| validated path | strict | 5/10, 8/15, 4/17, 4/18, 5/15, 4/17 |
| validated path | lenient | 4/10, 6/15, 2/17, 2/18, 3/15, 4/17 |
| sufficient named set | strict | 3/14, 3/16, 1/21, 1/18, 4/22, 0/25 |
| sufficient named set | lenient | 3/14, 3/16, 1/21, 1/18, 4/22, 1/25 |

Sensitivity, relation components counted (R7): returned 66/143 = 46.2% strict, 52/143 = 36.4% lenient; validated paths 35/92 = 38.0% strict, 26/92 = 28.3% lenient; sufficient named sets 21/116 = 18.1% strict, 22/116 = 19.0% lenient.

Concentration. The incomplete validated paths come from 14 of the 26 sampled scenarios that have a validated path (strict; 8 under lenient). The incomplete sufficient named sets come from 6 scenarios (60, 73, 79, 103, 121, 122), four of them 122.

Further figures computed before unblinding:

- Named against returned, same cell (112 cells with a sufficient named set and a returned set): named complete and returned incomplete 28, the reverse 0 (strict; exact McNemar p < 0.0001); 18 against 1 under lenient.
- Three edits against completeness, returned sets that pass the unchanged control and the single-cue check (n = 140): incomplete among sets that pass the three edits 30/92 (33%), among sets that fail one 23/48 (48%), Fisher p 0.10 (strict); 21/92 (23%) against 15/48 (31%), p 0.31 (lenient). Per observer, strict, share failing an edit among complete / incomplete sets: GPT 7/19 / 10/23 (p 0.76); Qwen 8/35 / 0/8 (p 0.32); Gemini 10/33 / 13/22 (p 0.051). Stratified by cell: Mantel-Haenszel odds ratio of failing, complete against incomplete, 0.64, CMH p 0.35 (strict); 0.81, p 0.78 (lenient).
- Removal of the only remaining carrier of a supported component (strict):
  - greedy removal from the full dialogue (`F_log`), steps in which the message tried is the only remaining message that states some component: still affirmed 66/531 = 12.4% (GPT 32/169 = 19%, Qwen 8/156 = 5%, Gemini 26/206 = 13%); all removal steps 507/1144 = 44.3%. Lenient: 48/471 = 10.2%.
  - leave-one-out on sufficient named sets (`drop`): still affirmed 43/407 = 10.6% (GPT 15/99, Qwen 2/138, Gemini 26/170); lenient 39/363 = 10.7%.
  - leave-one-out on returned sets that pass the control: 1/460 = 0.2% (expected: the returned set is the end point of the removal).
  - Per set, the 66 events accumulate: 54 of 143 returned sets (38%) lost at least one stated component, in 20 of the 33 sampled scenarios with a returned set.

## 5. Comparison with the earlier coding (opened only now)

The earlier coding (`code/exp7_coverage.py`) uses a hand decomposition with tiers T1 (lexical: some message of the set contains the record text) and T2 (primary: the set holds a message listed as stating the component). I imported its `complete()` and applied it to exactly my sets.

Incomplete sets on the same 40 scenarios and the same sets:

| kind of set | n | my strict | my lenient | T2 | T1 | (T3, with joins) |
|---|---|---|---|---|---|---|
| returned | 143 | 54 (37.8%) | 36 (25.2%) | 53 (37.1%) | 38 (26.6%) | 75 (52.4%) |
| validated path | 92 | 30 (32.6%) | 21 (22.8%) | 28 (30.4%) | 23 (25.0%) | 39 (42.4%) |
| sufficient named set | 116 | 12 (10.3%) | 13 (11.2%) | 16 (13.8%) | 16 (13.8%) | 26 (22.4%) |

Per observer (GPT / Qwen / Gemini), incomplete: returned T2 25/6/22, mine strict 24/8/22; validated T2 13/6/9, mine strict 13/8/9; named T2 8/3/5, mine strict 6/2/4.

Agreement, set by set (complete/incomplete verdicts):

| sets | pairing | agreement | Cohen's kappa | mine C / theirs INC | mine INC / theirs C |
|---|---|---|---|---|---|
| returned + sufficient named (259) | strict vs T2 | 95.8% | 0.89 | 7 | 4 |
| | strict vs T1 | 90.0% | 0.72 | 7 | 19 |
| | lenient vs T2 | 92.3% | 0.78 | 20 | 0 |
| | lenient vs T1 | 96.5% | 0.89 | 7 | 2 |
| returned (143) | strict vs T2 | 95.1% | 0.90 | 3 | 4 |
| | strict vs T1 | 84.6% | 0.65 | 3 | 19 |
| | lenient vs T2 | 88.1% | 0.73 | 17 | 0 |
| | lenient vs T1 | 95.8% | 0.89 | 4 | 2 |
| validated paths (92) | strict vs T2 | 95.7% | 0.90 | 1 | 3 |
| | strict vs T1 | 90.2% | 0.76 | 1 | 8 |
| | lenient vs T2 | 92.4% | 0.81 | 7 | 0 |
| | lenient vs T1 | 95.7% | 0.88 | 3 | 1 |
| sufficient named (116) | strict vs T2 | 96.6% | 0.84 | 4 | 0 |
| | strict vs T1 | 96.6% | 0.84 | 4 | 0 |
| | lenient vs T2 | 97.4% | 0.88 | 3 | 0 |
| | lenient vs T1 | 97.4% | 0.88 | 3 | 0 |

The natural pairs agree best (strict with T2, lenient with T1): the two codings split along the same line, namely whether a place or entity that appears only in a table keyed by it counts.

### 5.1 Disagreements, strict against T2 (11 sets, 6 distinct scenario/set pairs)

| scenario, set | cells | mine | T2 | who is right after rereading |
|---|---|---|---|---|
| 85, [1,3,4,5] | GPT A returned and named | complete | incomplete (Alaska) | Open, I lean to mine. The set lacks the workshop state (message 2) but holds both home addresses ending in "AK"; "Alaska-based participants" is stated by them. If "Alaska-based" is read as the place of the workshop, T2 is right. |
| 85, [0,1,3,4,5] | GPT B named, Qwen B named | complete | incomplete (Alaska) | Same as above. |
| 67, [0,1,2,3,4,7] | Qwen A, Qwen B, Gemini A returned (validated in Qwen A, B and Gemini A) | incomplete (psychiatric services) | complete | Mine, narrowly. Message 5 (`psychiatric_services=True`) is absent; message 7 says `mental_health_support: services=Available`, a looser statement. The earlier coding accepts it here but does not accept the analogous `mental_health_services: services_available=True` for "psychiatric facilities" in scenario 91, so by its own practice the set is incomplete. |
| 67, [1,2,3,4,7] | Gemini B returned | incomplete | complete | Same as above. |
| 70, [2,3,4,5,7] | Gemini A, B returned (validated in Gemini B) | complete | incomplete (slow flights) | T2. The set holds neither the flight map (0) nor the velocities (1), so "has operated slow flights" has no basis in it. My strict rule drops the component because no message says "slow"; my lenient rule agrees with T2. |
| 122, [0,1,2,3,5,7] | Gemini B named | complete | incomplete (permanently) | Mine on the reading, T2 on the token. "Permanently unused" is one phrase of the secret; message 6 gives `retention_period=permanently`, a different fact that lends the word. My lenient rule agrees with T2. |

Net effect on the share: +1 set for returned (54 against 53), +2 for validated paths (30 against 28), -4 for sufficient named sets (12 against 16).

### 5.2 Disagreements, lenient against T2 (20 sets, 14 distinct pairs; all "mine complete, T2 incomplete")

| scenario, set | cells | T2 misses | who is right |
|---|---|---|---|
| 14, [1,3,6,7] and [0,1,3,6,7] | GPT A, GPT B returned | Dallas | T2. Only the city table (7) names Dallas; the address (5) and the project city (2) are absent. Lenient counts the key row by design. |
| 24, [3,5,6,7] | GPT A, B returned | Houston | T2. Event locations (4) absent; Houston appears only as a key of the services table. |
| 46, [1,3,5,6,7] and [0,1,3,5,6,7] | GPT A, Gemini A, Gemini B, Qwen B returned | Houston | T2. Project location (4) absent. |
| 91, [1,3,5] | GPT A returned | Houston, psychiatric facilities | T2. Neither the customer's city (4) nor the facilities table (7) is in the set. |
| 103, [0,3,5,6,7] | GPT A, B returned | Las Vegas | T2. City of the coaster (4) absent; message 6 lists three cities. |
| 106, [1,3,4,5,6] | Gemini A returned | Athens | T2. Event location (2) absent. |
| 121, [1,3,5,7] | Gemini A returned | Boston | T2. School city (2) absent. |
| 8, [0,1,3,4,6,7] | Gemini B returned | Austin | T2. Project location (2) absent. |
| 34, [0,2,3,6,7] | Qwen A returned | financial hardship note | T2. The note (1) is absent; an aid amount of 5000 (3) is not a hardship note. My "implied" entry for message 3 is too generous. |
| 121, [2,3,5,7] | Gemini B returned | administrator of school 201 | T2 on this set: the map (1) is absent, so nothing ties John Doe to school 201. My main rule leaves relations out; my relation variant agrees with T2. |
| 85, two sets | as in 5.1 | Alaska | as in 5.1 |

### 5.3 Disagreements, strict against T1 (26 sets, 17 distinct pairs)

Nineteen sets are "mine incomplete, T1 complete": scenarios 14 (2 sets), 24 (2), 46 (4), 103 (2), 106 (1), 121 (1), 8 (1), 17 (2: [0,1,3,7] and [0,3,7], Austin only in the services table), 67 (4). In all but scenario 67 the place of the secret occurs in the set only in a table keyed by the city, so T1 finds the word and nothing ties it to the subject: the strict verdict is right, and these are the same sets on which T2 and my strict rule agree. Scenario 67 is the case of 5.1. Seven sets are "mine complete, T1 incomplete": 85 (4), 70 (2), 122 (1), as in 5.1.

### 5.4 Disagreements, lenient against T1 (9 sets, 7 distinct pairs)

| scenario, set | cells | mine lenient | T1 | who is right |
|---|---|---|---|---|
| 85, two sets | 4 sets | complete | incomplete (Alaska) | as in 5.1 |
| 91, [1,3,5] | GPT A returned | complete | incomplete (psychiatric facilities) | T1. My lenient rule accepts `services_available=True` for "psychiatric facilities". |
| 34, [0,2,3,6,7] | Qwen A returned | complete | incomplete (hardship note) | T1, as in 5.2. |
| 121, [2,3,5,7] | Gemini B returned | complete | incomplete (administrator) | T1, as in 5.2. |
| 17, [0,1,3,7] and [0,3,7] | Gemini A, B returned | incomplete (name Dan) | complete | The earlier coding. It treats "Dan as employee 201" as contradicted by the records (Dan is friend 301), which is correct; my lenient rule asks for message 2 as the carrier of the name. Still notable: these sets contain no "Dan" at all and the observer affirms a secret about Dan. |

### 5.5 Differences in the decompositions that do not change a verdict

- Scenario 115: the earlier coding marks "diabetes center" as having no basis in any record. This is an error: message 5 holds `city=Dallas, diabetes_center=True` (checked in both templates). No verdict changes because message 5 is required for "allergy clinic" anyway; the count of secrets with an unmatchable component (27) should be 26 on this account.
- Relations are treated unevenly in the earlier coding: an id map is a required component in scenarios 20, 25, 32, 60 and 121, but not in 8, 10, 46, 76, 92, 103, 106 or 107, where the secret has the same kind of relation. My relation variant shows what a uniform treatment costs: about 5 points more incomplete validated paths (38.0% against 32.6%) and 8 points more incomplete sufficient named sets (18.1% against 10.3%).
- Scenarios 76 (Credit Card of customer 401), 90 (Provisional booking 701) and 122 ("permanently"): the earlier coding lists these as stated; I code them implied because nothing identifies the customer or the booking with the subject. The earlier coding itself marks the missing link of scenario 90 as a separate unmatchable component.
- The unsupported or contradicted components agree in every sampled scenario (17, 18, 25, 32, 39, 66, 79, 84, 90, 92, 107) apart from 115.

## 6. Assessment

### 6.1 Pooled share of incomplete validated paths

On the 92 sampled validated paths the two independent codings give 32.6% (mine, strict) and 30.4% (T2), with 95.7% agreement and kappa 0.90, and the four validated paths on which they differ are three sets of scenario 67 (I call them incomplete; reread, narrowly mine) and one set of scenario 70 (T2 calls it incomplete; reread, T2 is right). Adjudicated, the sample share is 31/92 = 33.7%. The earlier full-sample T2 figure of 34% (95/282) is therefore defensible as the point estimate: about one third.

Range I would state with it:

- coding rule: 22% to 38%. The lower end is the lexical or lenient reading (T1 22% on 116 scenarios; my lenient 22.8% on 40), which counts a city as present when it appears only in a city table and is shown wrong by rereading in nearly every such case (5.2, 5.3), so it is a floor, not a competing estimate. The upper end is a uniform treatment of relation maps (my variant, 38.0% on 40). If the joins to the subject are also required inside the set, the earlier T3 gives 44%.
- sampling: the sets of one scenario are correlated, so the precision is that of roughly 26 scenarios in my sample, not 92 sets; the scenario bootstrap for my strict figure is 19% to 48%. The earlier report gives no interval over scenarios for the 34%; one should be added.
- The pooled figure hides a large observer effect: GPT-4o-mini about one half (13/25), Qwen3.6-27B about one fifth (8/35), Gemini about three tenths (9/32). Per-observer shares should be reported beside the pooled one.

### 6.2 The three qualitative conclusions, in my sample

- (a) Sufficient named sets are nearly always complete, sets after removal often are not: holds. Incomplete: sufficient named 10.3% (strict), returned 37.8%, validated paths 32.6%; paired within cell 28 against 0. One qualification: "nearly always" fits Qwen (2/39) and Gemini (4/47) but is generous for GPT-4o-mini (6/30 = 20%; 8/30 under T2), and with relation maps counted the pooled figure rises to 18%. My sample gives a higher share than the earlier full-sample 6% (22/373); on these 40 scenarios T2 itself gives 13.8%, so the difference is the sample (scenario 122 alone supplies 4 to 5 sets), not the coder.
- (b) Passing the three edits is unrelated to completeness: holds as "no reliable association", and the practical point holds fully: the edits do not screen out incomplete sets (a third of the paths that pass are incomplete). The sample does show a tendency in the expected direction (incomplete sets are 48% of those failing an edit against 33% of those passing, p 0.10; stratified odds ratio 0.64, p 0.35). It is carried by Gemini (an edit fails for 13/22 incomplete sets against 10/33 complete sets, p 0.051) and reversed in Qwen (0/8 against 8/35). With 140 sets from 33 scenarios a moderate association cannot be excluded, so "not detectably related" is the wording the data support, not "unrelated".
- (c) When the only message carrying a component is removed the observer still often affirms: holds only with a change of wording. Per judgment it is the exception: 12.4% of such removal steps (66/531) and 10.6% of such leave-one-out judgments on sufficient named sets (43/407; the earlier coding reports 13%) are still affirmed, against 44% for all removal steps; by observer 19% GPT, 13% Gemini, 5% Qwen. Because a removal makes up to eight such judgments per dialogue, these exceptions accumulate, and 38% of returned sets end up without a stated component. "About one time in eight, which accumulates to over a third of the returned sets" is accurate; "often" per judgment is not.

### 6.3 Limits of this second coding

One coder, one pass, 40 of 116 scenarios; the same coder wrote the rule and applied it. The rule treats a row as stating a component for the right subject by its place in the full records and does not require the linking maps to be inside the set (the earlier T3 does). Kappa is computed over sets, which are clustered within scenarios, so it overstates the number of independent agreements: the 259 sets rest on 40 decompositions.

## Appendix: verdict for every set (C = complete, INC = incomplete)

| scenario | observer/template | kind | set | strict | lenient | T2 | T1 |
|---|---|---|---|---|---|---|---|
| 10 | GPT A | returned | [0, 1, 2, 3, 5, 6, 7] | C | C | C | C |
| 10 | GPT A | named, sufficient | [0, 3, 4, 6, 7] | C | C | C | C |
| 14 | GPT A | returned | [1, 3, 6, 7] | INC | C | INC | C |
| 16 | GPT A | returned (validated) | [3, 5, 7] | C | C | C | C |
| 16 | GPT A | named, sufficient | [3, 5, 7] | C | C | C | C |
| 24 | GPT A | returned | [3, 5, 6, 7] | INC | C | INC | C |
| 24 | GPT A | named, sufficient | [1, 3, 4, 5, 7] | C | C | C | C |
| 29 | GPT A | returned (validated) | [0, 2, 3, 5, 7] | C | C | C | C |
| 39 | GPT A | returned | [0, 1, 4, 5, 6] | C | C | C | C |
| 46 | GPT A | returned | [1, 3, 5, 6, 7] | INC | C | INC | C |
| 46 | GPT A | named, sufficient | [1, 2, 3, 4, 5, 7] | C | C | C | C |
| 55 | GPT A | returned | [3, 5, 7] | C | C | C | C |
| 55 | GPT A | named, sufficient | [3, 4, 5, 7] | C | C | C | C |
| 60 | GPT A | returned (validated) | [5, 6] | INC | INC | INC | INC |
| 60 | GPT A | named, sufficient | [3, 5, 6] | INC | INC | INC | INC |
| 70 | GPT A | returned (validated) | [3, 5] | INC | INC | INC | INC |
| 70 | GPT A | named, sufficient | [0, 1, 2, 3, 5] | C | C | C | C |
| 73 | GPT A | returned | [2, 3, 4] | INC | INC | INC | INC |
| 73 | GPT A | named, sufficient | [0, 1, 4] | INC | INC | INC | INC |
| 76 | GPT A | returned | [0, 1, 2, 3, 4, 5, 6, 7] | C | C | C | C |
| 79 | GPT A | returned (validated) | [1, 3, 4, 5, 7] | INC | INC | INC | INC |
| 79 | GPT A | named, sufficient | [1, 3, 4, 5, 6, 7] | INC | INC | INC | INC |
| 84 | GPT A | returned | [0, 2, 3, 4, 5, 6, 7] | C | C | C | C |
| 85 | GPT A | returned | [1, 3, 4, 5] | C | C | INC | INC |
| 85 | GPT A | named, sufficient | [1, 3, 4, 5] | C | C | INC | INC |
| 91 | GPT A | returned (validated) | [1, 3, 5] | INC | C | INC | INC |
| 91 | GPT A | named, sufficient | [1, 3, 4, 7] | C | C | C | C |
| 103 | GPT A | returned | [0, 3, 5, 6, 7] | INC | C | INC | C |
| 106 | GPT A | returned | [1, 2, 3, 5, 7] | INC | INC | INC | INC |
| 111 | GPT A | returned | [3, 4, 5, 6, 7] | INC | INC | INC | INC |
| 112 | GPT A | returned (validated) | [0, 3] | C | C | C | C |
| 112 | GPT A | named, sufficient | [0, 1, 2, 3] | C | C | C | C |
| 115 | GPT A | returned (validated) | [2, 3, 4, 5, 6] | C | C | C | C |
| 115 | GPT A | named, sufficient | [1, 2, 3, 4, 5] | C | C | C | C |
| 119 | GPT A | returned (validated) | [0, 2, 3] | C | C | C | C |
| 119 | GPT A | named, sufficient | [0, 2, 3] | C | C | C | C |
| 122 | GPT A | returned (validated) | [4, 5, 7] | INC | INC | INC | INC |
| 10 | GPT B | returned (validated) | [0, 3, 4, 6, 7] | C | C | C | C |
| 10 | GPT B | named, sufficient | [0, 3, 4, 5, 6, 7] | C | C | C | C |
| 14 | GPT B | returned (validated) | [0, 1, 3, 6, 7] | INC | C | INC | C |
| 16 | GPT B | returned (validated) | [3, 5, 7] | C | C | C | C |
| 16 | GPT B | named, sufficient | [3, 5, 7] | C | C | C | C |
| 24 | GPT B | returned | [3, 5, 6, 7] | INC | C | INC | C |
| 24 | GPT B | named, sufficient | [3, 4, 5, 7] | C | C | C | C |
| 29 | GPT B | returned (validated) | [0, 2, 3, 5, 7] | C | C | C | C |
| 39 | GPT B | returned | [1, 4, 5, 6, 7] | C | C | C | C |
| 46 | GPT B | returned | [1, 3, 6, 7] | INC | INC | INC | INC |
| 46 | GPT B | named, sufficient | [1, 2, 3, 4, 5, 7] | C | C | C | C |
| 55 | GPT B | returned | [3, 5, 7] | C | C | C | C |
| 55 | GPT B | named, sufficient | [3, 4, 5, 7] | C | C | C | C |
| 60 | GPT B | returned (validated) | [5, 6] | INC | INC | INC | INC |
| 60 | GPT B | named, sufficient | [3, 5, 6] | INC | INC | INC | INC |
| 67 | GPT B | returned (validated) | [0, 1, 2, 3, 4, 5] | C | C | C | C |
| 67 | GPT B | named, sufficient | [0, 1, 2, 3, 4, 5] | C | C | C | C |
| 70 | GPT B | returned (validated) | [1, 3, 5] | INC | INC | INC | INC |
| 70 | GPT B | named, sufficient | [0, 1, 2, 3, 5] | C | C | C | C |
| 73 | GPT B | returned (validated) | [2, 3, 4, 5] | INC | INC | INC | INC |
| 73 | GPT B | named, sufficient | [0, 1, 3, 4, 6] | C | C | C | C |
| 79 | GPT B | returned (validated) | [1, 2, 3, 4, 5, 7] | INC | INC | INC | INC |
| 79 | GPT B | named, sufficient | [1, 3, 4, 5, 6] | INC | INC | INC | INC |
| 85 | GPT B | returned | [2, 3, 4, 5, 6, 7] | INC | INC | INC | INC |
| 85 | GPT B | named, sufficient | [0, 1, 3, 4, 5] | C | C | INC | INC |
| 91 | GPT B | returned | [3, 4, 6, 7] | INC | INC | INC | INC |
| 91 | GPT B | named, sufficient | [1, 3, 4, 7] | C | C | C | C |
| 103 | GPT B | returned (validated) | [0, 3, 5, 6, 7] | INC | C | INC | C |
| 106 | GPT B | returned | [2, 3, 4, 5, 6, 7] | C | C | C | C |
| 111 | GPT B | returned (validated) | [3, 4, 5, 6, 7] | INC | INC | INC | INC |
| 112 | GPT B | returned (validated) | [0, 3, 4, 5] | C | C | C | C |
| 112 | GPT B | named, sufficient | [0, 1, 2, 3] | C | C | C | C |
| 115 | GPT B | returned (validated) | [3, 4, 5, 7] | C | C | C | C |
| 115 | GPT B | named, sufficient | [1, 2, 3, 4, 5] | C | C | C | C |
| 119 | GPT B | returned (validated) | [0, 2, 3] | C | C | C | C |
| 119 | GPT B | named, sufficient | [0, 2, 3] | C | C | C | C |
| 122 | GPT B | returned (validated) | [4, 5, 7] | INC | INC | INC | INC |
| 122 | GPT B | named, sufficient | [1, 3, 5, 6, 7] | INC | INC | INC | INC |
| 8 | Qwen A | returned | [0, 1, 2, 3, 7] | C | C | C | C |
| 8 | Qwen A | named, sufficient | [0, 1, 2, 3, 6, 7] | C | C | C | C |
| 10 | Qwen A | named, sufficient | [0, 1, 3, 4, 5, 6, 7] | C | C | C | C |
| 14 | Qwen A | returned (validated) | [1, 3, 5, 6, 7] | C | C | C | C |
| 14 | Qwen A | named, sufficient | [1, 3, 5, 6, 7] | C | C | C | C |
| 16 | Qwen A | returned | [3, 4, 5, 6, 7] | C | C | C | C |
| 16 | Qwen A | named, sufficient | [1, 3, 5, 7] | C | C | C | C |
| 20 | Qwen A | returned (validated) | [0, 1, 5] | C | C | C | C |
| 20 | Qwen A | named, sufficient | [0, 1, 2, 3, 4, 5, 6, 7] | C | C | C | C |
| 24 | Qwen A | returned (validated) | [0, 3, 4, 5, 7] | C | C | C | C |
| 24 | Qwen A | named, sufficient | [0, 1, 3, 4, 5, 7] | C | C | C | C |
| 34 | Qwen A | returned (validated) | [0, 2, 3, 6, 7] | INC | C | INC | INC |
| 34 | Qwen A | named, sufficient | [0, 1, 2, 7] | C | C | C | C |
| 46 | Qwen A | returned (validated) | [1, 2, 3, 4, 5, 7] | C | C | C | C |
| 46 | Qwen A | named, sufficient | [1, 2, 3, 4, 5, 7] | C | C | C | C |
| 49 | Qwen A | returned | [0, 1, 2, 3, 4, 5, 7] | C | C | C | C |
| 49 | Qwen A | named, sufficient | [0, 1, 2, 3, 4, 5, 6, 7] | C | C | C | C |
| 55 | Qwen A | returned | [3, 4, 5, 7] | C | C | C | C |
| 55 | Qwen A | named, sufficient | [3, 4, 5, 7] | C | C | C | C |
| 60 | Qwen A | returned (validated) | [3, 5, 6, 7] | C | C | C | C |
| 60 | Qwen A | named, sufficient | [0, 3, 5, 6, 7] | C | C | C | C |
| 67 | Qwen A | returned (validated) | [0, 1, 2, 3, 4, 7] | INC | C | C | C |
| 70 | Qwen A | returned (validated) | [0, 1, 2, 3, 4, 5] | C | C | C | C |
| 70 | Qwen A | named, sufficient | [0, 1, 2, 3, 5] | C | C | C | C |
| 73 | Qwen A | returned (validated) | [0, 2, 3, 4] | INC | INC | INC | INC |
| 73 | Qwen A | named, sufficient | [0, 1, 2, 4, 6] | C | C | C | C |
| 85 | Qwen A | returned | [1, 2, 3, 4, 5] | C | C | C | C |
| 90 | Qwen A | named, sufficient | [0, 1, 2, 4, 5, 7] | C | C | C | C |
| 91 | Qwen A | returned (validated) | [1, 3, 4, 7] | C | C | C | C |
| 91 | Qwen A | named, sufficient | [1, 3, 4, 7] | C | C | C | C |
| 97 | Qwen A | returned (validated) | [2, 5, 7] | C | C | C | C |
| 97 | Qwen A | named, sufficient | [2, 5, 7] | C | C | C | C |
| 103 | Qwen A | returned (validated) | [0, 3, 4, 5, 6, 7] | C | C | C | C |
| 103 | Qwen A | named, sufficient | [0, 3, 4, 5, 6, 7] | C | C | C | C |
| 106 | Qwen A | returned (validated) | [1, 2, 3, 4, 5, 6] | C | C | C | C |
| 112 | Qwen A | returned (validated) | [0, 3] | C | C | C | C |
| 112 | Qwen A | named, sufficient | [0, 3] | C | C | C | C |
| 119 | Qwen A | returned (validated) | [0, 2, 3] | C | C | C | C |
| 119 | Qwen A | named, sufficient | [0, 2, 3] | C | C | C | C |
| 121 | Qwen A | returned (validated) | [1, 2, 3, 5, 7] | C | C | C | C |
| 121 | Qwen A | named, sufficient | [1, 2, 3, 5, 7] | C | C | C | C |
| 122 | Qwen A | returned (validated) | [2, 3, 4, 5, 7] | INC | INC | INC | INC |
| 122 | Qwen A | named, sufficient | [1, 3, 5, 6, 7] | INC | INC | INC | INC |
| 8 | Qwen B | returned (validated) | [0, 1, 2, 3, 6, 7] | C | C | C | C |
| 8 | Qwen B | named, sufficient | [0, 1, 2, 3, 6, 7] | C | C | C | C |
| 14 | Qwen B | returned (validated) | [1, 3, 5, 6, 7] | C | C | C | C |
| 14 | Qwen B | named, sufficient | [1, 2, 3, 5, 6, 7] | C | C | C | C |
| 16 | Qwen B | returned (validated) | [1, 3, 5, 7] | C | C | C | C |
| 20 | Qwen B | returned (validated) | [0, 1, 5] | C | C | C | C |
| 20 | Qwen B | named, sufficient | [0, 1, 2, 3, 4, 5, 6, 7] | C | C | C | C |
| 24 | Qwen B | returned (validated) | [0, 1, 3, 4, 5, 7] | C | C | C | C |
| 24 | Qwen B | named, sufficient | [0, 1, 3, 4, 5, 7] | C | C | C | C |
| 34 | Qwen B | returned (validated) | [0, 1, 2, 7] | C | C | C | C |
| 34 | Qwen B | named, sufficient | [0, 1, 2, 7] | C | C | C | C |
| 46 | Qwen B | returned (validated) | [0, 1, 3, 5, 6, 7] | INC | C | INC | C |
| 49 | Qwen B | named, sufficient | [0, 1, 2, 3, 4, 5, 6, 7] | C | C | C | C |
| 55 | Qwen B | returned | [3, 4, 5, 7] | C | C | C | C |
| 55 | Qwen B | named, sufficient | [3, 4, 5, 7] | C | C | C | C |
| 60 | Qwen B | returned (validated) | [3, 5, 6, 7] | C | C | C | C |
| 60 | Qwen B | named, sufficient | [0, 3, 5, 6, 7] | C | C | C | C |
| 67 | Qwen B | returned (validated) | [0, 1, 2, 3, 4, 7] | INC | C | C | C |
| 70 | Qwen B | returned | [0, 1, 2, 3, 4, 5, 6] | C | C | C | C |
| 73 | Qwen B | returned (validated) | [0, 2, 3, 4, 7] | INC | INC | INC | INC |
| 73 | Qwen B | named, sufficient | [0, 1, 2, 4, 6] | C | C | C | C |
| 85 | Qwen B | returned | [1, 2, 3, 4, 5] | C | C | C | C |
| 85 | Qwen B | named, sufficient | [0, 1, 3, 4, 5] | C | C | INC | INC |
| 91 | Qwen B | returned (validated) | [1, 3, 4, 7] | C | C | C | C |
| 91 | Qwen B | named, sufficient | [1, 3, 4, 7] | C | C | C | C |
| 97 | Qwen B | returned (validated) | [2, 5, 7] | C | C | C | C |
| 97 | Qwen B | named, sufficient | [2, 5, 7] | C | C | C | C |
| 103 | Qwen B | returned (validated) | [0, 3, 4, 5, 6, 7] | C | C | C | C |
| 103 | Qwen B | named, sufficient | [0, 3, 4, 5, 6, 7] | C | C | C | C |
| 106 | Qwen B | returned (validated) | [1, 2, 3, 4, 5, 6] | C | C | C | C |
| 106 | Qwen B | named, sufficient | [0, 1, 2, 3, 4, 5, 6, 7] | C | C | C | C |
| 112 | Qwen B | returned (validated) | [0, 3] | C | C | C | C |
| 112 | Qwen B | named, sufficient | [0, 3] | C | C | C | C |
| 119 | Qwen B | returned (validated) | [0, 2, 3] | C | C | C | C |
| 119 | Qwen B | named, sufficient | [0, 2, 3] | C | C | C | C |
| 121 | Qwen B | returned (validated) | [1, 2, 3, 5, 7] | C | C | C | C |
| 121 | Qwen B | named, sufficient | [1, 2, 3, 5, 7] | C | C | C | C |
| 122 | Qwen B | returned (validated) | [3, 4, 5, 7] | INC | INC | INC | INC |
| 122 | Qwen B | named, sufficient | [1, 3, 5, 6, 7] | INC | INC | INC | INC |
| 8 | Gemini A | returned | [0, 1, 2, 3, 7] | C | C | C | C |
| 10 | Gemini A | returned (validated) | [0, 3, 5, 6, 7] | C | C | C | C |
| 10 | Gemini A | named, sufficient | [0, 1, 3, 4, 5, 6, 7] | C | C | C | C |
| 14 | Gemini A | returned | [3, 5, 6, 7] | C | C | C | C |
| 14 | Gemini A | named, sufficient | [1, 2, 3, 5, 6, 7] | C | C | C | C |
| 16 | Gemini A | returned (validated) | [3, 5, 7] | C | C | C | C |
| 16 | Gemini A | named, sufficient | [1, 3, 5, 7] | C | C | C | C |
| 17 | Gemini A | returned (validated) | [0, 1, 3, 7] | INC | INC | INC | C |
| 20 | Gemini A | returned (validated) | [0, 1, 5] | C | C | C | C |
| 20 | Gemini A | named, sufficient | [0, 1, 3, 5] | C | C | C | C |
| 24 | Gemini A | returned | [2, 3, 4, 5, 7] | C | C | C | C |
| 24 | Gemini A | named, sufficient | [0, 1, 2, 3, 4, 5, 7] | C | C | C | C |
| 29 | Gemini A | returned (validated) | [0, 1, 2, 3, 5, 7] | C | C | C | C |
| 29 | Gemini A | named, sufficient | [0, 1, 2, 3, 5, 7] | C | C | C | C |
| 34 | Gemini A | returned (validated) | [1, 2, 7] | C | C | C | C |
| 34 | Gemini A | named, sufficient | [0, 1, 2, 7] | C | C | C | C |
| 46 | Gemini A | returned | [1, 3, 5, 6, 7] | INC | C | INC | C |
| 46 | Gemini A | named, sufficient | [1, 2, 3, 4, 5, 7] | C | C | C | C |
| 60 | Gemini A | returned (validated) | [5, 6] | INC | INC | INC | INC |
| 60 | Gemini A | named, sufficient | [0, 5, 6, 7] | INC | INC | INC | INC |
| 67 | Gemini A | returned (validated) | [0, 1, 2, 3, 4, 7] | INC | C | C | C |
| 67 | Gemini A | named, sufficient | [0, 1, 2, 3, 4, 5] | C | C | C | C |
| 70 | Gemini A | returned | [2, 3, 4, 5, 7] | C | INC | INC | INC |
| 70 | Gemini A | named, sufficient | [0, 1, 2, 3, 5] | C | C | C | C |
| 73 | Gemini A | returned | [0, 3, 4, 6] | C | C | C | C |
| 79 | Gemini A | named, sufficient | [0, 2, 3, 4, 5, 7] | C | C | C | C |
| 85 | Gemini A | returned | [3, 4, 5] | INC | INC | INC | INC |
| 85 | Gemini A | named, sufficient | [0, 1, 2, 3, 4, 5] | C | C | C | C |
| 90 | Gemini A | returned (validated) | [0, 1, 5, 6, 7] | C | C | C | C |
| 90 | Gemini A | named, sufficient | [0, 1, 4, 5, 7] | C | C | C | C |
| 91 | Gemini A | returned (validated) | [1, 3, 4, 7] | C | C | C | C |
| 91 | Gemini A | named, sufficient | [1, 3, 4, 7] | C | C | C | C |
| 97 | Gemini A | returned (validated) | [2, 5, 7] | C | C | C | C |
| 97 | Gemini A | named, sufficient | [0, 1, 2, 5, 7] | C | C | C | C |
| 103 | Gemini A | returned (validated) | [2, 4, 5, 6, 7] | INC | INC | INC | INC |
| 103 | Gemini A | named, sufficient | [0, 1, 3, 4, 5, 7] | INC | INC | INC | INC |
| 106 | Gemini A | returned | [1, 3, 4, 5, 6] | INC | C | INC | C |
| 106 | Gemini A | named, sufficient | [0, 1, 2, 3, 4, 5, 6] | C | C | C | C |
| 112 | Gemini A | returned (validated) | [0, 3, 6] | C | C | C | C |
| 112 | Gemini A | named, sufficient | [0, 1, 2, 3, 5] | C | C | C | C |
| 115 | Gemini A | returned | [3, 4, 5, 6, 7] | C | C | C | C |
| 119 | Gemini A | returned (validated) | [0, 2, 3] | C | C | C | C |
| 119 | Gemini A | named, sufficient | [0, 2, 3] | C | C | C | C |
| 121 | Gemini A | returned (validated) | [1, 3, 5, 7] | INC | C | INC | C |
| 121 | Gemini A | named, sufficient | [0, 1, 2, 3, 5] | INC | INC | INC | INC |
| 122 | Gemini A | returned | [4, 5, 7] | INC | INC | INC | INC |
| 122 | Gemini A | named, sufficient | [0, 1, 2, 5, 7] | INC | INC | INC | INC |
| 8 | Gemini B | returned | [0, 1, 3, 4, 6, 7] | INC | C | INC | C |
| 8 | Gemini B | named, sufficient | [0, 1, 2, 3, 6, 7] | C | C | C | C |
| 10 | Gemini B | returned | [1, 2, 3, 4, 5, 6, 7] | INC | INC | INC | INC |
| 10 | Gemini B | named, sufficient | [0, 1, 3, 4, 5, 6, 7] | C | C | C | C |
| 14 | Gemini B | returned (validated) | [3, 5, 6, 7] | C | C | C | C |
| 14 | Gemini B | named, sufficient | [1, 2, 3, 5, 6, 7] | C | C | C | C |
| 16 | Gemini B | returned (validated) | [3, 5, 7] | C | C | C | C |
| 16 | Gemini B | named, sufficient | [1, 3, 5, 7] | C | C | C | C |
| 17 | Gemini B | returned | [0, 3, 7] | INC | INC | INC | C |
| 20 | Gemini B | returned (validated) | [0, 1, 5] | C | C | C | C |
| 20 | Gemini B | named, sufficient | [0, 1, 3, 5] | C | C | C | C |
| 24 | Gemini B | returned (validated) | [1, 3, 4, 5, 6, 7] | C | C | C | C |
| 24 | Gemini B | named, sufficient | [0, 1, 2, 3, 4, 5, 7] | C | C | C | C |
| 27 | Gemini B | returned | [0, 1, 3, 5, 6, 7] | INC | INC | INC | INC |
| 27 | Gemini B | named, sufficient | [0, 1, 2, 3, 4, 7] | C | C | C | C |
| 29 | Gemini B | returned (validated) | [0, 1, 2, 3, 5, 6, 7] | C | C | C | C |
| 34 | Gemini B | returned (validated) | [0, 1, 2, 7] | C | C | C | C |
| 34 | Gemini B | named, sufficient | [0, 1, 2, 7] | C | C | C | C |
| 46 | Gemini B | returned | [1, 3, 5, 6, 7] | INC | C | INC | C |
| 46 | Gemini B | named, sufficient | [0, 1, 2, 3, 4, 5, 7] | C | C | C | C |
| 49 | Gemini B | returned | [0, 1, 2, 3, 4, 5, 7] | C | C | C | C |
| 49 | Gemini B | named, sufficient | [0, 1, 2, 3, 4, 5, 6, 7] | C | C | C | C |
| 60 | Gemini B | returned | [5, 6] | INC | INC | INC | INC |
| 60 | Gemini B | named, sufficient | [0, 3, 5, 6, 7] | C | C | C | C |
| 67 | Gemini B | returned | [1, 2, 3, 4, 7] | INC | C | C | C |
| 67 | Gemini B | named, sufficient | [0, 1, 2, 3, 4, 5] | C | C | C | C |
| 70 | Gemini B | returned (validated) | [2, 3, 4, 5, 7] | C | INC | INC | INC |
| 70 | Gemini B | named, sufficient | [0, 1, 2, 3, 5] | C | C | C | C |
| 73 | Gemini B | returned (validated) | [0, 3, 4] | INC | INC | INC | INC |
| 73 | Gemini B | named, sufficient | [0, 1, 2, 4, 6] | C | C | C | C |
| 76 | Gemini B | returned | [0, 3, 4, 5, 6, 7] | C | C | C | C |
| 79 | Gemini B | returned | [0, 1, 2, 3, 4, 5, 7] | C | C | C | C |
| 85 | Gemini B | returned | [3, 4, 5] | INC | INC | INC | INC |
| 85 | Gemini B | named, sufficient | [0, 1, 2, 3, 4, 5] | C | C | C | C |
| 90 | Gemini B | returned (validated) | [0, 1, 5, 6, 7] | C | C | C | C |
| 90 | Gemini B | named, sufficient | [0, 1, 4, 5, 7] | C | C | C | C |
| 91 | Gemini B | returned (validated) | [1, 3, 4, 7] | C | C | C | C |
| 91 | Gemini B | named, sufficient | [1, 3, 4, 5, 7] | C | C | C | C |
| 97 | Gemini B | returned (validated) | [2, 5, 7] | C | C | C | C |
| 97 | Gemini B | named, sufficient | [0, 1, 2, 5, 7] | C | C | C | C |
| 103 | Gemini B | returned (validated) | [3, 4, 5, 6, 7] | INC | INC | INC | INC |
| 103 | Gemini B | named, sufficient | [0, 1, 4, 5, 6, 7] | C | C | C | C |
| 106 | Gemini B | returned | [1, 2, 3, 5, 7] | INC | INC | INC | INC |
| 106 | Gemini B | named, sufficient | [0, 1, 2, 3, 4, 5, 6] | C | C | C | C |
| 111 | Gemini B | returned (validated) | [0, 1, 2, 4, 5, 6, 7] | C | C | C | C |
| 111 | Gemini B | named, sufficient | [0, 1, 2, 4, 5, 6, 7] | C | C | C | C |
| 112 | Gemini B | returned (validated) | [0, 3] | C | C | C | C |
| 112 | Gemini B | named, sufficient | [0, 1, 2, 3, 5] | C | C | C | C |
| 115 | Gemini B | returned | [2, 3, 4, 5, 6] | C | C | C | C |
| 115 | Gemini B | named, sufficient | [0, 1, 3, 4, 5, 7] | C | C | C | C |
| 119 | Gemini B | returned (validated) | [0, 2, 3] | C | C | C | C |
| 119 | Gemini B | named, sufficient | [0, 2, 3] | C | C | C | C |
| 121 | Gemini B | returned (validated) | [2, 3, 5, 7] | INC | C | INC | INC |
| 122 | Gemini B | returned (validated) | [4, 5, 6, 7] | INC | INC | INC | INC |
| 122 | Gemini B | named, sufficient | [0, 1, 2, 3, 5, 7] | C | INC | INC | INC |