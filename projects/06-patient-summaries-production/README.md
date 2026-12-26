# 6. Ship the patient summaries to production

*Phase 3: depth, months 4 to 6 · One-week version in course week [11](../../course/week-11.md); Terraform in week [16](../../course/week-16.md) and traces in week [18](../../course/week-18.md); the rest after week 18* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer's problem:** The clinic from project 4 says yes. Now it has to run in their own cloud account, behind their login, with alerts, a cost ceiling and a rollback plan, and their nurses need a screen they can use without training.

**Reinforces:** Docker, infrastructure as code, IAM, CI/CD with an eval gate, observability, incident response and a small TypeScript UI. **Closes the gap:** production track record.

**Spec**

- A multi-stage Docker image and infrastructure as code (Terraform or Pulumi) for one cloud: a container service, managed Postgres, a secrets manager, least-privilege IAM and private networking.
- CI/CD where the eval suite gates every deploy: a release whose score drops below the last one does not ship.
- Observability: structured logs, a trace per request with a span for each LLM call, and dashboards for latency, cost, error rate and a nightly eval score.
- Alerts on errors and latency, a monthly budget alert, and rollback to the previous image in one command.
- A TypeScript web screen (React is fine) for patient search and the summary, showing the source record when you hover a line.
- A runbook, and a game day where you break something on purpose and write the postmortem.

**Milestones**

- [ ] Containerize the app and run it locally with Postgres
- [ ] Write the infrastructure code and deploy to a clean account
- [ ] Add the eval gate to CI/CD
- [ ] Add logs, traces, dashboards and alerts
- [ ] Ship the TypeScript screen (start from the review screen built in course weeks 8 and 11)
- [ ] Run the game day and write the postmortem
- [ ] Tear the stack down so it stops costing money

**Done when**

- One command deploys from a clean account, and one command rolls back.
- A deliberately worse prompt in a pull request is blocked by the eval gate.
- The postmortem names the cause, how long it took to detect, and the fix.
- Three people outside tech used the screen in a short test, and you wrote down what confused them.
- The README states the monthly cost estimate at a stated volume.

**Stretch goals:** blue and green deploys, a load test with results, and a second tenant with its data kept separate.

**Publish it:** the infrastructure code and a write-up of the game day. Postmortems are rare in public portfolios and read as senior work.

Previous: [5. Claims agent](../05-claims-analytics-agent/README.md) · Next: [7. Appeal assistant](../07-denied-claim-appeal-assistant/README.md)
