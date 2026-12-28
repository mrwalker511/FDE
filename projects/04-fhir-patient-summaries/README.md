# 4. Pre-visit patient summaries over FHIR records

*Phase 2: measured builds, by Mar 24, 2027 · Course weeks [6](../../course/week-06.md), [7](../../course/week-07.md) and [8](../../course/week-08.md)* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer's problem:** A primary care clinic gives doctors about three minutes before each visit. They want a one-page summary of each patient's active problems, medications, recent labs and open care gaps, with every line linked to its source record. A wrong medication on that page is a safety issue, so trust matters more than polish.

**Reinforces:** data pipelines, retrieval, grounded generation, access control and evals that grade against the record. **Closes the gaps:** production Python, evals, and public proof in your vertical.

**Spec**

- Generate about 1,000 synthetic patients as FHIR R4 bundles with [Synthea](https://github.com/synthetichealth/synthea/wiki).
- A Mython pipeline that flattens Patient, Condition, MedicationRequest, Observation and Encounter resources into Postgres, so your SQL strength does the heavy lifting.
- Retrieval that pulls each patient's facts with SQL, plus search over resource text for anything SQL can't reach.
- A summary writer where every line carries the FHIR resource IDs it came from.
- HIPAA-style controls: roles (clinician sees everything, front desk sees demographics only), minimum necessary fields per role, and an audit table that logs every read.
- Evals graded against the data itself: SQL computes each patient's true active medications and problems, so recall and precision are measured, not guessed. Add a check that every cited ID exists and supports its line, and an LLM judge for clinical usefulness that you validate on 30 hand-graded summaries by its true positive and true negative rates.

**Milestones**

- [ ] Write a one-page scoping doc as if for the clinic, including what "done" means and the eval you'll hold it to
- [ ] Generate the data and load it
- [ ] Build SQL ground truth for 200 held-out patients
- [ ] Ship v1 summaries and record a baseline
- [ ] Hill-climb until the score stops rising
- [ ] Add roles, minimum necessary fields and the audit log, with tests
- [ ] Write a one-page exec readout

**Done when**

- Active medication recall is at least 98% and precision at least 95% on the held-out patients. These targets are starting points; set your own after the baseline.
- 100% of citations resolve to a real resource.
- Tests prove the front desk role can't read clinical fields, and every read lands in the audit log.
- The overall pass rate rose at least 15 points from baseline, matching the plan's scorecard.
- Cost per summary and p95 latency are in the README.

**Stretch goals:** a "what changed since the last visit" view, a SMART on FHIR launch, or a small TypeScript screen that shows the source when you hover a line (the course builds a first version in [week 8](../../course/week-08.md#typescript-track), module [TS5](../../course/typescript/ts5-customer-front-end.md)).

**Publish it:** the repo, an architecture diagram, and a write-up on grading clinical summaries against the record. Put a banner at the top: synthetic data, not for clinical use.

The 12-week course trims this to 300 patients with 100 held out, a judge checked on 20 summaries, and no stretch goals beyond the week 8 review screen; see the [syllabus](../../docs/3-month-plan.md#what-was-cut-trimmed-or-moved).

Previous: [3. Provider lookup MCP server](../03-provider-lookup-mcp-server/README.md) · Next: [5. Claims agent](../05-claims-analytics-agent/README.md)
