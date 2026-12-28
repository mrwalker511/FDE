# 7. Denied-claim appeal assistant

*Capstone, months 7 to 12 · In the course, this comes after the depth unit ([after week 18](../../docs/3-month-plan.md#after-week-18))* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer's problem:** A hospital revenue cycle team wins back denied claims by writing appeal letters that cite the patient record and the payer's coverage policy. Staff can only work the largest denials, so smaller ones are written off. The CFO wants agents that draft appeals for staff to review, and a clear case for whether it pays off.

**Reinforces:** multi-agent design, human review, agent skills, end-to-end evals, ROI framing and turning field work into product feedback. **Closes the gaps:** all four, plus the plan's reuse and visibility goals.

**Spec**

- An orchestrator with four sub-agents:
    - Triage, which reuses the project 2 classifier.
    - Evidence, which reads the record through a FHIR MCP server over your project 4 Synthea data.
    - Policy, which finds the relevant rule in public Medicare coverage policies.
    - Writer, which drafts the letter with every claim cited.
- Claims context from your project 5 data and agent.
- A review queue where a person approves, edits or rejects each draft, and every edit is saved as a new eval case.
- The appeal workflow packaged as an agent skill others could install.
- Evals at two levels: a check per sub-agent, and an end-to-end suite of synthetic denials graded for correct reason, citations that resolve, and a letter quality judge you validate against your own labels.
- Engagement artifacts: a discovery map from a role-played interview with a friend in revenue cycle, a scoping doc, weekly status notes, a risk log sequenced riskiest first, an exec readout with an ROI model, and a product feedback memo naming three workarounds and the platform change each points to.

**Milestones**

- [ ] Run the role-played discovery and write the nouns and verbs map
- [ ] Scope it, with the risk log and the eval you'll hold it to
- [ ] Ship one working path end to end with a single agent, and record a baseline
- [ ] Split it into sub-agents only where the evals show it helps
- [ ] Add the review queue and feed edits back into the evals
- [ ] Deploy with the project 6 stack
- [ ] Write the exec readout and the product feedback memo
- [ ] Pull two pieces into your starter kit and get one teammate or peer using them

**Done when**

- Your suites hold 300 or more eval cases in total, matching the plan's 365-day scorecard.
- Every citation in every letter resolves to a record or policy.
- You and one peer reviewer accept most drafts with light edits, and you report the exact share.
- The readout states cost per appeal, staff time saved per appeal, and the break-even volume.
- The sub-agent split is justified by a measured gain over the single-agent baseline.

**Stretch goals:** let the system learn which payers deny which reasons and flag patterns for the team, open-source the agent skill, and give the case study as a talk at an Austin AI or Python meetup.

Previous: [6. Production deploy](../06-patient-summaries-production/README.md)
