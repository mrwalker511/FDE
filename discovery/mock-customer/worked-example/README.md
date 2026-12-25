# Worked example: Kestrel Valley Health

*Part of the [practice case](../README.md)* · Fictional. Open this only after you've written your own artifacts.

One good answer to the practice case, built with the kit's templates. It isn't the only right answer. If your slice or your numbers differ, check that you can say why.

## The answer in one paragraph

Dana asked how AI could automate prior authorization, and believed the time went to typing into payer portals. Watching the work showed that 58% of the time goes to searching the chart for evidence, and portal entry is 15%. The nurse reviewer showed that about half of documentation gaps aren't hard to find, they're missing from the chart, so the best fix is to flag them to the ordering clinic at order time, before the scan is scheduled. After the 2025 portal bot, nobody wants portal automation. The scope is a packet prep assistant for advanced imaging with the top three payers: it checks each payer criterion against the chart, cites the evidence, flags gaps to the clinic the same day, and leaves review and submission to the specialist. It runs in Kestrel's own cloud tenant on its already-approved model service, which turns a 13-week vendor review into a three-to-four-week architecture review. The build starts on synthetic data while the BAA and data access are signed.

## The artifacts

| Artifact | Template it uses |
|---|---|
| [Discovery map](discovery-map.md) | [Discovery map template](../../templates/discovery-map.md) |
| [Risk log](risk-log.md) | [Risk log template](../../templates/risk-log.md) |
| [Metrics worksheet](metrics-worksheet.md) | [Metrics worksheet template](../../templates/metrics-worksheet.md) |
| [Scoping doc](scoping.md) | Toolkit [scoping template](../../../toolkit/templates/engagement/scoping.md) |
| [Success metrics](success-metrics.md) | Toolkit [success metrics template](../../../toolkit/templates/engagement/success-metrics.md) |

## What the three interviews you run should have found

**Marcus Bell (nurse reviewer):**
- About half the time a gap is flagged, the documentation doesn't exist in the chart at all.
- Catching gaps at order time, before scheduling, would save about a week and lets the clinic fix it while the patient is still there.
- Clinics respond better to a same-day in-basket message than to a phone call a week later.
- A denial takes about 50 minutes to rework.
- He'd label examples to check a summary, and wants every sentence linked to the chart.
- No tool decides medical necessity or tells a clinic what to order.

**Tom Okafor (data owner):**
- Orders are structured; notes are free text; outside records are scanned faxes with uneven machine-read text.
- The reporting database refreshes nightly, about a day behind.
- The FHIR API is on for patients, conditions, medication orders and observations, but not documents. Turning on document access took another team six weeks or more.
- Data governance meets every two weeks; the last request took five weeks.
- The ordered code often differs from the scheduled code, and the reason field often says "see note".
- Addiction medicine and behavioral health notes carry confidentiality flags.

**Janet Liu (privacy officer):**
- The cloud BAA covers the managed model service; she wants the services confirmed in writing.
- The FDE's company needs its own BAA before its engineers see PHI. Legal review takes four to six weeks.
- Synthetic data first, then real data only inside Kestrel's tenant. No exports of de-identified notes.
- Addiction medicine notes are 42 CFR Part 2 records and must be excluded; behavioral health notes are restricted.
- A person reviews every packet before submission, and the system's chart access is logged like any user's.
- She treats it as administrative, as long as it doesn't recommend whether a test should be ordered.

## Slices considered

| Slice | Value (x3) | Measurable (x2) | Data access (x2) | Risk (x2) | Feasible (x1) | Total |
|---|---|---|---|---|---|---|
| **Imaging packet prep with gap flags, top 3 payers** | 4 | 5 | 3 | 4 | 4 | **40** |
| Payer criteria kept current from policy documents | 2 | 4 | 5 | 5 | 4 | 38 |
| Denial appeal drafting | 3 | 4 | 3 | 3 | 4 | 33 |
| All services, all payers | 5 | 2 | 1 | 3 | 2 | 29 |
| Portal submission automation | 2 | 3 | 3 | 2 | 2 | 24 |

The criteria work scores nearly as high and needs no PHI, so it's folded in as the first build step: the packet prep needs structured criteria anyway. Appeal drafting is the expansion story, and it's [project 7](../../../projects/07-denied-claim-appeal-assistant/README.md) in this repo. Portal automation is out, for the reasons the sponsor and security both gave.

## Where people usually go wrong on this case

- Scoping portal automation because the sponsor asked for it, without watching the work.
- Treating every gap as a search problem, and missing that half of them need the clinic.
- Leaving security and privacy until after the prototype, and losing a quarter to review.
- Picking only the board's denial rate as the metric, when it lags 30 to 60 days behind any change.
- Setting eval targets without a reason, or without recall on gaps, the error that causes denials.
