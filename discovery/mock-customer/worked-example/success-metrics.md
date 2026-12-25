# Success metrics: Kestrel Valley Health, imaging prior authorization packet prep

Practice case, fictional · Agreed with Dana Whitfield in week 2.

Built from the toolkit's [success metrics template](../../../toolkit/templates/engagement/success-metrics.md). The reasoning behind each number is in the [metrics worksheet](metrics-worksheet.md).

| Metric | Why it matters to them | Baseline | Target | How we measure it |
|---|---|---|---|---|
| Gap recall on held-out cases | A missed gap becomes a denial and a rescheduled scan | n/a | 95% | `make eval` on the test split, cases tagged `has_gap` |
| Criterion status on held-out cases | Specialists act on it | n/a | 90% | `make eval` on the test split |
| Citations that resolve | The team only trusts what it can check | n/a | 100% | `make eval`, code check on every citation |
| Minutes per packet | Specialist capacity | 34 | 15 | Timed sample of 20 pilot packets |
| Gaps flagged within one business day | Clinics fix them before the scan is scheduled | Near zero | 80% | Work queue timestamps |
| Order to submission, median | Patients aren't rescheduled for a pending auth | 3.4 business days | 1.5 | Work queue timestamps |
| Cost per 100 packets | Their budget | n/a | To be set from the first eval report | Eval report cost line |
| Documentation denials, imaging, top 3 payers | The board's denial goal | About 48 a month | About 24 a month | Denials report, 60 days after the pilot (early signal only) |

## Guardrails (must never get worse)

- Nothing goes to a payer, clinic or patient without a person.
- The system never writes to the chart or judges medical necessity.
- No note with a confidentiality flag, including 42 CFR Part 2 records, is read or cited.
- PHI stays in Kestrel's tenant, including logs, traces and eval reports.

## Eval set

- **Cases:** 150 synthetic, then 150 historical packets inside Kestrel's tenant; 50 of each held out and never tuned against.
- **Labels by:** Rosa Delgado and Kevin Park label criteria and gaps; Marcus Bell labels summaries and settles disagreements.
- **Judge check:** on 30 cases Marcus labels, at least 10 of them failures, the summary judge must catch at least 90% of his failures and pass at least 90% of his passes.

## Decision rule

At the readout, Dana expands to the rest of advanced imaging if gap recall reaches 95%, citations resolve 100% and criterion status reaches 90% on held-out real packets, the pilot's median packet takes 20 minutes or less with 80% of gaps flagged within a business day, and no guardrail is broken.
