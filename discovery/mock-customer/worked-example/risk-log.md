# Risk log: Kestrel Valley Health, imaging prior authorization

Practice case, fictional · Reviewed with: Rosa Delgado

Riskiest first. The first three set the critical path, so they're worked in week 1.

| # | Risk | Likelihood | Impact | What we do about it | Owner | Next step | By | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | Our company's BAA isn't signed in time, so engineers can't see PHI | M | H | Build on synthetic data until it's signed. Start legal review in week 1, since it usually takes four to six weeks | Janet Liu, our legal team | Send Kestrel's BAA template to our legal team | Week 1 | Open |
| 2 | Security review becomes a full 13-week vendor review | M | H | Run entirely in Kestrel's tenant on services already under their BAA, which needs an architecture review of three to four weeks | Priya Raman | Submit the architecture diagram and data flow | Week 2 | Open |
| 3 | Data governance approval for notes and outside records takes five weeks or more | H | H | File the request in week 1, ask only for the fields the criteria need, and build on synthetic data meanwhile | Tom Okafor | File the governance request | Week 1 | Open |
| 4 | Part 2 or behavioral health notes reach the model | M | H | Filter on the confidentiality flags before anything is read; an eval check fails the build if a restricted note is ever cited | Tom Okafor, Janet Liu | Confirm the flag values and test them on synthetic records | Week 3 | Open |
| 5 | Scanned outside records are too poor to read reliably | M | M | Measure text quality on a sample; tag poor scans in the eval set; when a scan can't be read, flag it to the person instead of guessing | Me | Sample 50 outside records once access lands | Week 7 | Open |
| 6 | Gap flags have low precision, so clinics get pointless messages and stop reading them | M | M | Precision target of 80% on held-out cases; nurse reviews flags before they go during the pilot | Marcus Bell | Agree the flag message wording with two clinics | Week 5 | Open |
| 7 | The system implies a clinical judgment | L | H | Output says "criterion met / not found, with source", never "medically necessary"; Janet reviews the output format | Janet Liu | Review the output format | Week 4 | Open |
| 8 | The team doesn't trust it after the 2025 bot | M | M | Rosa and Kevin label the eval set and shape the screen; nothing is submitted by the tool | Rosa Delgado | First design review with the team | Week 3 | Open |
| 9 | Payer criteria change mid-engagement | M | M | Criteria stored with a source document and a date; Rosa reviews changes monthly | Rosa Delgado | Load the three payers' current policy documents | Week 2 | Open |
| 10 | The denial rate doesn't move before the readout, since it lags 30 to 60 days | H | M | Decision rule rests on leading metrics; report denials as an early signal only | Dana Whitfield | Agree the decision rule | Week 2 | Open |
| 11 | Document access through the FHIR API isn't available | H | L | Use the nightly reporting extract, which is a day old; that's fine for prior authorization | Tom Okafor | Confirm the extract includes scanned-record text | Week 2 | Open |

## Closed

| # | Risk | How it closed | Date |
|---|---|---|---|
| | | | |
