# 5. Claims analytics agent over synthetic Medicare claims

*Phase 2: measured builds, by Mar 24, 2027 · Course weeks [9](../../course/week-09.md) and [10](../../course/week-10.md); query plans in week [13](../../course/week-13.md) and remittances in week [14](../../course/week-14.md)* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer's problem:** A health plan's revenue cycle director asks one-off questions, such as which inpatient diagnosis groups drove cost growth from 2009 to 2010, and waits a week for an analyst. They want an agent that writes and runs SQL, shows its work, and says plainly when the data can't answer.

**Reinforces:** tool-using agents, SQL guardrails, refusal behavior and agent evals. **Closes the gap:** agents and MCP servers, built on your SQL and data modeling strength.

**Spec**

- Load one sample of CMS [DE-SynPUF](https://cms.gov/data-research/statistics-trends-and-reports/medicare-claims-synthetic-public-use-files/cms-2008-2010-data-entrepreneurs-synthetic-public-use-file-de-synpuf) (beneficiary summary, inpatient, outpatient, carrier and prescription drug files, 2008 to 2010) into DuckDB or Postgres.
- A semantic layer: documented views and a data dictionary the agent can read.
- Agent tools: `list_tables`, `describe_table`, `run_sql` (read-only role, row limit, timeout) and `make_chart`. Expose the same tools as an MCP server, reusing your project 3 patterns.
- An agent loop with a step limit that fixes its own SQL errors and refuses questions outside the data.
- Evals: 60 questions with gold SQL you write, scored by whether the result sets match; 10 questions it should refuse; and prompt-injection tests that try to make it write or drop data.

**Milestones**

- [ ] Load the data and build the views
- [ ] Write the 60 gold questions and the 10 refusal cases
- [ ] Record a one-shot text-to-SQL baseline with no tools
- [ ] Ship the agent and compare it with the baseline
- [ ] Add guardrails and run the injection tests
- [ ] Write a one-page readout for the director

**Done when**

- The agent beats the one-shot baseline on held-out questions and reaches at least 85% matching result sets.
- Every write or delete attempt is blocked.
- At least 9 of the 10 refusal cases are refused.
- Cost and number of steps per question are in the README.

**Stretch goals:** let the agent propose a new view that a human approves before it exists, cache common questions, or add a chat front end.

**Publish it:** the repo and a write-up on where the agent beat one-shot SQL and where it still fails. Say in it that DE-SynPUF is synthetic and, as CMS warns, has very limited value for conclusions about real Medicare beneficiaries, so the findings show the agent works, not what drove real costs.

The 12-week course trims this to 30 gold questions with 10 held out, and leaves out the MCP wrapper and `make_chart`; see the [syllabus](../../docs/3-month-plan.md#what-was-cut-trimmed-or-moved).

Previous: [4. Patient summaries](../04-fhir-patient-summaries/README.md) · Next: [6. Production deploy](../06-patient-summaries-production/README.md)
