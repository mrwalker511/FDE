# FDE

A 12-week schedule, a 12-month plan to become a top forward deployed engineer, and seven practice projects that build the skills it calls for.

## What's here

- **[FDE in 12 weeks](docs/3-month-plan.md):** start here. The plan and projects condensed into a week-by-week schedule from Dec 28, 2026 to Mar 21, 2027, at about 10 hours a week, with what was trimmed and why.
- **[The FDE plan](docs/fde-plan.md):** what the best FDE teams expect right now, a five-area skills map, a self-assessment, a 30, 90 and 365 day plan, a scorecard, and a reading list.
- **[The FDE toolkit](toolkit/README.md):** a tested starter kit to copy for every engagement: an eval harness with a CI gate, a Claude client, an MCP server skeleton, Docker and deploy scripts, and scoping, metrics and readout templates.
- **[The discovery kit](discovery/README.md):** an interview guide for each stakeholder, a ten-day path from first call to signed scope, a metrics and eval-target worksheet, a risks and data access checklist with HIPAA and BAA concerns, and a fictional health system to practice on.
- **[The interview prep kit](interview-prep/README.md):** how FDE interview loops at Anthropic, OpenAI and Palantir are reported to run, LLM system design drills with worked answers, customer role-plays, a Python coding set with tests, a sample take-home with a grader, a story bank, and a weekly prep schedule.
- **[The practice projects](projects/README.md):** seven simulated customer engagements, from Mython v0.1 to a multi-agent capstone, each with its spec, milestones, done criteria and stretch goals.

## The projects

| # | Project | Phase |
|---|---|---|
| 1 | [Mython v0.1: a starter kit a team can install](projects/01-mython-v0.1/README.md) | Phase 1, by Jan 23, 2027 |
| 2 | [Mython evals: prove a denial-letter classifier is ready](projects/02-mython-evals/README.md) | Phase 1, by Jan 23, 2027 |
| 3 | [Provider lookup MCP server](projects/03-provider-lookup-mcp-server/README.md) | Phase 1, by Jan 23, 2027 |
| 4 | [Pre-visit patient summaries over FHIR records](projects/04-fhir-patient-summaries/README.md) | Phase 2, by Mar 24, 2027 |
| 5 | [Claims analytics agent over synthetic Medicare claims](projects/05-claims-analytics-agent/README.md) | Phase 2, by Mar 24, 2027 |
| 6 | [Ship the patient summaries to production](projects/06-patient-summaries-production/README.md) | Phase 3, months 4 to 6 |
| 7 | [Denied-claim appeal assistant](projects/07-denied-claim-appeal-assistant/README.md) | Capstone, months 7 to 12 |

## How to use this repo

1. Score yourself in the plan's self-assessment and pick your two lowest areas.
2. Build the projects in order. Each one reuses code from the ones before it.
3. Tick off milestones in each project's README as you go, and count a project done only when every "Done when" line is true.
4. Review the plan's scorecard monthly.

All project data is synthetic or public. Keep employer and customer data, code and prompts out of this repo.
