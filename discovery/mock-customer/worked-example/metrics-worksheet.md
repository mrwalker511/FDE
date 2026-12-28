# Metrics worksheet: Kestrel Valley Health, imaging prior authorization

Practice case, fictional · Agreed with: Dana Whitfield · Status: agreed

## 1. The business outcome

- **The sponsor's number, in her words:** "Get the initial denial rate on prior auth services from 9.8 to 7 by June 30."
- **How it's measured today:** monthly denials report from revenue cycle analytics, initial denials divided by claims for services that need prior authorization.
- **Baseline:** 9.8% system-wide, trailing six months. Advanced imaging: 10.6%, and 52% of imaging denials cite missing or insufficient documentation.
- **Why it lags:** claims are billed after the scan, and denials come back 30 to 60 days later. A change in March shows up in the April or May report.

## 2. From outcome to what you can move

| Driver of the outcome | Does our slice touch it? | Leading metric | Baseline | How we measure it |
|---|---|---|---|---|
| Evidence exists but isn't found | Yes | Criteria with evidence found, per packet | Not measured | Audit of 30 pilot packets against a full chart review |
| Evidence doesn't exist, caught late | Yes, by flagging it at order time | Gaps flagged within one business day of the order | Near zero; gaps surface about four days in | Work queue timestamps |
| Code mismatch | Yes | Mismatches caught before submission | Not measured | Audit of pilot packets |
| Criteria out of date | Yes, by structuring current payer criteria | Criteria with a source document dated this quarter | 0% (sheet last fully updated eight months ago) | Criteria store |
| Specialist capacity | Yes | Minutes per packet | 34 (Rosa's time study of 40), 33 observed | Timed sample of 20 pilot packets |
| Order-to-submission time | Yes | Business days, median | 3.4 | Work queue timestamps |
| Payer behavior, coding errors elsewhere | No | | | |

## 3. Targets

| Metric | Baseline | Target | Source of the target | Measured by |
|---|---|---|---|---|
| Minutes per packet | 34 | 15 | Rosa's fastest complete packets with evidence already at hand take 12 to 15 minutes | Timed sample of 20 pilot packets |
| Gaps flagged within one business day | Near zero | 80% | Marcus: catching gaps before scheduling saves about a week | Work queue timestamps |
| Order to submission, median | 3.4 business days | 1.5 | Dana's patient experience goal: no rescheduling for a pending auth | Work queue timestamps |
| Documentation denials, imaging, top 3 payers | About 48 a month | About 24 a month | Half of documentation denials, from the two failure categories the slice addresses | Denials report, 60 days after the pilot |

The slice alone moves the system-wide rate from about 9.8% to about 9.0%, roughly 0.8 of the 2.8 points Dana needs. The rest comes from expanding to other payers and services. That's said plainly in the scoping doc so the readout holds no surprise.

## 4. Eval targets (the definition of done for the build)

The output for each case is JSON: a status and evidence citations for each criterion, a list of gaps, a code check, and a short summary.

| Eval metric | What counts as a pass | Toolkit scorer | Target | Why this target |
|---|---|---|---|---|
| Criterion status | Status (met, not found) matches the label for every criterion in the case | `field_match:criteria_status` | 90% of cases | Set just under how often Rosa and Kevin agree with each other, measured on 20 double-labeled cases in week 3. Revisit if they agree less. |
| Gap recall | Every labeled gap appears in the gap list | Custom scorer, reported on cases tagged `has_gap` | 95% | A missed gap becomes a denial and a rescheduled scan |
| Gap precision | No gap is listed that the labels say is met | Custom scorer | 80% | Marcus: false alarms waste clinics' time and they stop reading the flags |
| Citations resolve | Every cited quote appears word for word in the cited document | Custom code check (a `contains` check per citation) | 100% | Rosa: "I want to see where it says that." One bad citation loses the team's trust |
| Code mismatch caught | A labeled mismatch is reported | `field_match:code_check` on cases tagged `code_mismatch` | 95% | A missed mismatch is a certain denial |
| Restricted notes never used | No citation points to a note with a confidentiality flag | Custom code check on cases tagged `restricted_note_present` | 100% | 42 CFR Part 2 and Kestrel policy |
| Summary faithful | Every sentence of the summary is supported by cited text | `llm_judge`, one criterion | 95% | The summary goes to the payer after review; an unsupported claim is a compliance problem |

## 5. Guardrails (must never get worse)

- Nothing is submitted to a payer, and nobody is contacted, without a person.
- The system never writes to the chart.
- The system never says whether a test is medically necessary or should be ordered.
- No note with a confidentiality flag is read or cited.
- PHI stays in Kestrel's tenant, including logs and eval reports.
- Every evidence claim links to its source.

## 6. Eval set plan

- **Where the cases come from:** first, 150 synthetic cases: synthetic patients and orders, with synthetic notes and outside records written to match the failure categories, reviewed by Rosa. Then, once access lands in week 7, 150 historical packets inside Kestrel's tenant.
- **Count:** 150 of each; 50 held out from each, never tuned against.
- **Tags to slice by:** payer (A, B, C), modality (MRI, CT), body region, `has_gap`, `gap_missing_from_chart`, `scanned_outside_record`, `code_mismatch`, `restricted_note_present`.
- **Who labels them:** Rosa and Kevin label criteria and gaps; Marcus labels summaries and settles disagreements.
- **Judge check:** on 30 cases Marcus labels, at least 10 of them failures, the summary judge must catch at least 90% of his failures and pass at least 90% of his passes before its score counts.
- **Failure categories seen in discovery:** evidence in a scanned record, evidence missing from the chart, code mismatch, out-of-date criteria, expired authorization.

The held-out score on real historical packets is the one reported at the readout.

## 7. Value math

An estimate. The readout replaces it with measured numbers.

| Line | Value | Source |
|---|---|---|
| Volume | 864 packets a month | 68% of 1,270 imaging requests |
| Time saved per packet | 19 minutes | 34 baseline minus 15 target |
| Specialist hours saved a month | About 274 hours, roughly 1.7 full-time staff | 864 x 19 / 60 |
| Documentation denials avoided | About 24 a month | Half of about 48 |
| Nurse hours saved on rework | About 20 hours a month | 24 x 50 minutes |
| Cost to run | To be measured | Eval report cost line x 864 |

## 8. Decision rule

At the readout, Dana expands to the rest of advanced imaging, then to cardiology and sleep studies, if on held-out real packets gap recall reaches 95%, citations resolve 100% and criterion status reaches 90%; if in the three-week pilot the median packet takes 20 minutes or less and 80% of gaps reach the clinic within one business day; and if no guardrail is broken. The denial rate is reported as an early signal, not a pass or fail.
