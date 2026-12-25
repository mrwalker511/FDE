# FDE in 12 weeks

2026-12-25 · Matt Walker

Twelve weeks, about 10 hours a week outside work: six of the seven projects in trimmed form, one eval-backed deployment at work, and four public repos by Mar 21, 2027.

## How this plan works

This plan condenses [the FDE plan](fde-plan.md) and the seven [practice projects](../projects/README.md) into one schedule you can finish alongside your job. The originals stay as the long-term reference for everything after week 12.

- **Dates:** week 1 starts Monday, Dec 28, 2026 and week 12 ends Sunday, Mar 21, 2027. That lines up with the plan's 90-day goal of Mar 24.
- **Time budget:** about 10 hours a week, as two weeknight sessions of 2 hours and one 6-hour weekend block. Weeks 4, 8 and 11 are the fullest, so expect the slip rule to come into play there. The [interview prep](../interview-prep/schedule.md) adds about 90 minutes a week on top.
- **Start from the toolkit:** the [toolkit](../toolkit/README.md) already has a tested Claude client and eval harness. Port them into Mython instead of writing them again, and spend the saved hours on labeling and reading outputs.
- **Two tracks:** the side projects run on your own time. The deployment at Intermedia runs in work hours and is listed under each week as the at-work line.
- **The eval step is never cut.** Every project still ends with a baseline, a final score and a README table, because evals are the plan's definition of done.
- **Data stays synthetic or public.** No Intermedia or customer data, code or prompts in these repos.
- **Slip rule:** when a week runs over, drop polish first, then shrink the eval set, but never skip the eval or the readout. If you fall more than a week behind, cut the claims agent to its baseline and agent loop, and protect weeks 11 and 12.

## Where you are at week 12

By Mar 21, 2027 you have four repos with eval tables, three write-ups and one measured deployment at work, each one a story you can tell in an interview.

| Public work | What proves it |
|---|---|
| Mython v0.2: config, logging, LLM client and evals | Tagged release, CI green, 80% coverage, denial-letter results table |
| Provider lookup MCP server | Demo recording, 18 of 20 eval questions passing |
| Pre-visit patient summaries over FHIR | Deployed once with an eval gate in CI, architecture diagram, +15 point eval gain, audit log tests |
| Claims analytics agent | Beats a one-shot SQL baseline, blocks every write, refuses 9 of 10 out-of-scope questions |
| Three write-ups | Proving a classifier is ready; grading clinical summaries against the record; where an agent beat one-shot SQL |
| One deployment at work | Scoping doc, eval baseline and final score, exec readout |

You also finish with three discovery maps, twelve field notes entries, a re-scored self-assessment, one mock FDE interview loop, and a two-minute story for each project. Posting anything publicly is your call, after checking Intermedia's policy.

**Scorecard at week 12** (this replaces the plan's Day 90 column)

| Signal | Week 12 target |
|---|---|
| Deployments at work with an eval suite | 1 |
| Eval cases in your largest suite | 100 |
| Measured eval gain on one project | +15 points |
| MCP servers or agents working | 2 |
| Discovery maps written | 3 |
| Mython modules with tests and CI | 4 |
| Write-ups ready to publish | 3 |
| Self-assessment areas rated 4 or higher | Baseline +1 |

## What was cut, trimmed or moved

Five projects stay in a smaller form, the production project shrinks to one week, and the capstone moves to months 4 to 6. The rule was simple: keep whatever closes the plan's four gaps (shipped Python, evals, agents and MCP, public work), and move whatever depends on having that record first.

| Original | In the 12 weeks | Why |
|---|---|---|
| [1. Mython v0.1](../projects/01-mython-v0.1/README.md) | Kept. No cookiecutter, pre-commit or TestPyPI release | Every other project imports it |
| [2. Mython evals](../projects/02-mython-evals/README.md) | Kept. 100 letters instead of 150, 30 held out, judge checked on 30 instead of 50 | Evals are the definition of done, and 100 letters still shows a clear before and after |
| [3. Provider lookup MCP server](../projects/03-provider-lookup-mcp-server/README.md) | Kept. 20 eval questions instead of 30, no HTTP or uvx packaging | MCP servers are core work in Anthropic's post, and this size fits one week |
| [4. FHIR patient summaries](../projects/04-fhir-patient-summaries/README.md) | Kept. 300 patients instead of 1,000, 100 held out instead of 200, judge checked on 20, no stretch goals | Your healthcare showpiece and clearest edge, so it gets the most time |
| [5. Claims analytics agent](../projects/05-claims-analytics-agent/README.md) | Kept. 30 gold questions instead of 60, no MCP wrapper or charts | It is the only true tool-using agent before the capstone |
| [6. Production deploy](../projects/06-patient-summaries-production/README.md) | Cut to one week: Docker, one managed cloud service, and the eval gate in CI | Infrastructure as code, dashboards, alerts, the TypeScript screen and the game day need six weeks or more on their own |
| [7. Appeal assistant capstone](../projects/07-denied-claim-appeal-assistant/README.md) | Moved to months 4 to 6 | It assembles projects 2 to 6 and runs a full engagement, which can't be done well in what's left |

**From the plan itself**

- **Kept:** the self-assessment, three observed discovery sessions and their maps, the Mom Test rules, the weekly field notes, one deployment at work with a scoping doc, evals and a readout, and the core reading.
- **Moved past week 12:** the second and third deployments, the TypeScript UI, one cloud end to end, the product feedback memo, the playbook, mentoring, the meetup talk, the rest of the 6 to 10 write-ups, and getting a teammate onto your Mython modules. These are leverage and visibility goals, and they land better once the first record exists.

## Week by week

Each week has three or four side-project tasks sized for about 10 hours, plus one line for the deployment at work. Tick the boxes as you go.

```mermaid
gantt
  title Six builds in 12 weeks, with the work deployment alongside
  dateFormat YYYY-MM-DD
  axisFormat %b %d
  section Side projects
  Mython v0.1          :p1, 2026-12-28, 14d
  Evals                :p2, after p1, 14d
  MCP server           :p3, after p2, 7d
  Patient summaries    :crit, p4, after p3, 21d
  Claims agent         :p5, after p4, 14d
  Deploy               :p6, after p5, 7d
  Publish              :p7, after p6, 7d
  section At work
  Scope                :w1, 2026-12-28, 14d
  Prototype            :w2, after w1, 14d
  Evals and improve    :w3, after w2, 28d
  Deploy and measure   :w4, after w3, 21d
  Readout              :w5, after w4, 7d
  section Discovery
  Map 1                :milestone, 2027-01-08, 0d
  Map 2                :milestone, 2027-02-05, 0d
  Map 3                :milestone, 2027-03-05, 0d
  section Checkpoints
  Jan 24               :milestone, 2027-01-24, 0d
  Feb 21               :milestone, 2027-02-21, 0d
  Mar 21               :milestone, 2027-03-21, 0d
```

*The side projects run in order, each reusing the last, while the work deployment moves from scope to readout on its own track. The patient summaries are the healthcare showpiece and get the most time.*

### Week 1, Dec 28: baseline and the Mython scaffold

- [ ] Fill in the plan's self-assessment with evidence and pick your two lowest areas.
- [ ] Scaffold Mython with uv, the src layout, ruff, mypy in strict mode and pytest, and get CI green on the empty package.
- [ ] Ship `fde.config` with tests.
- [ ] Start the field notes log: one entry every Friday from now on.
- [ ] At work: pick the workflow for your deployment and book the first observed session.

### Week 2, Jan 4: ship Mython v0.1

- [ ] Ship `fde.observability` (JSON logs with a correlation ID) with tests.
- [ ] Ship `fde.llm` with timeouts, retries, cost logging and a fake client for tests, ported from the toolkit's `llm.py`.
- [ ] Write the quickstart and a 10-line example, then tag v0.1.0 once a fresh clone passes `make check` at 80% coverage.
- [ ] At work: run observed session 1, write its nouns and verbs map, and draft a one-page scoping doc. File the data access and security review requests now, because they usually take the longest.

### Week 3, Jan 11: denial letters and error analysis

- [ ] Read the [AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/).
- [ ] Generate and label 100 synthetic denial letters, and hold out 30.
- [ ] Read at least 30 raw outputs and write down failure categories before writing any checks. Keep reading until new outputs stop showing new kinds of failure.
- [ ] Port the toolkit's eval harness (dataset loader, trace store, scorers) into `fde.evals`.
- [ ] At work: get the scoping doc agreed and start the prototype.

### Week 4, Jan 18: the evals module, done

- [ ] Add code checks and an LLM judge, and record the held-out baseline.
- [ ] Hand-grade 30 explanations, at least 10 of them failures, and confirm the judge catches at least 90% of your failures and passes at least 90% of your passes (its true positive and true negative rates).
- [ ] Improve the prompt until the score stops rising, make one command rebuild every number, and tag Mython v0.2.
- [ ] Draft write-up 1: how you'd prove a classifier is ready for a billing team.
- [ ] At work: get the prototype in front of users within a week of scoping, and start its eval set.

### Week 5, Jan 25: provider lookup MCP server

- [ ] Read [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) and get the tutorial server running in Claude Desktop.
- [ ] Ship `search_providers`, `get_provider` and `validate_npi`, tested against recorded API responses.
- [ ] Write 20 eval questions and rewrite tool descriptions until at least 18 pass.
- [ ] Record a two-minute demo for the README.
- [ ] At work: record the deployment's eval baseline.

### Week 6, Feb 1: patient summaries, scope and data

- [ ] Write a one-page scoping doc as if for the clinic.
- [ ] Generate 300 Synthea patients and load the five core resources into Postgres.
- [ ] Build SQL ground truth for active medications and problems on 100 held-out patients.
- [ ] At work: run observed session 2 and write its map.

### Week 7, Feb 8: summaries v1 and the baseline

- [ ] Ship the summary writer, with FHIR resource IDs on every line.
- [ ] Add checks for medication recall and precision against SQL, and for citations that resolve.
- [ ] Record the baseline and start improving.
- [ ] At work: improve against the eval and send the first weekly status note.

### Week 8, Feb 15: trust and access control

- [ ] Keep improving until the score stops rising, aiming for 15 points over baseline.
- [ ] Add clinician and front desk roles, minimum necessary fields and an audit log, with tests.
- [ ] Check the usefulness judge against 20 summaries you grade yourself, and report its true positive and true negative rates.
- [ ] Write the one-page exec readout and draft write-up 2: grading clinical summaries against the record.
- [ ] At work: keep improving against the eval, and confirm the deploy path and its approvals for week 9.

### Week 9, Feb 22: claims agent, data and baseline

- [ ] Load one DE-SynPUF sample into DuckDB, with documented views and a data dictionary.
- [ ] Write 30 gold questions with SQL, and 10 questions the agent should refuse.
- [ ] Record a one-shot text-to-SQL baseline with no tools.
- [ ] At work: deploy with logs, cost tracking and a rollback plan.

### Week 10, Mar 1: claims agent, done

- [ ] Build the agent loop with `list_tables`, `describe_table`, a read-only `run_sql` and a step limit.
- [ ] Reach at least 85% matching result sets on held-out questions, ahead of the baseline.
- [ ] Show that injection tests can't write data and that 9 of 10 refusal cases are refused.
- [ ] Draft write-up 3: where the agent beat one-shot SQL.
- [ ] At work: run observed session 3 and write its map.

### Week 11, Mar 8: deploy the patient summaries

- [ ] Build a multi-stage Docker image that runs locally with Postgres.
- [ ] Deploy to one managed container service with managed Postgres and a secrets manager.
- [ ] Add the eval gate to CI, and show that a worse prompt in a pull request is blocked.
- [ ] Record a demo, note the cost, and tear the stack down.
- [ ] At work: record the deployment's final eval score.

### Week 12, Mar 15: publish and prove it

- [ ] Finish the four READMEs with eval tables, how to run, limits, and the synthetic data banner.
- [ ] Finish the three write-ups.
- [ ] Re-score the self-assessment and fill in the week 12 scorecard.
- [ ] Run one mock FDE interview loop with a peer, using a two-minute story for each project.
- [ ] At work: give the one-page exec readout.

## Weekly rhythm and checkpoints

The same three blocks every week keep the 10 hours steady, and three checkpoints catch a slip before it compounds.

- **Two weeknights, 2 hours each:** the smaller tasks for the week, like tests, a module or labeling.
- **One weekend block, 6 hours:** the week's hardest milestone, such as a baseline or a deploy.
- **Friday, 15 minutes:** one field notes entry (what broke, what the customer really needed, what could be reused), tick the boxes, and glance at the scorecard.
- **Checkpoints on Jan 24, Feb 21 and Mar 21:** re-score your two focus areas with evidence, and use the slip rule if you are behind.
- **Every discovery call:** the three Mom Test rules. Ask about their life, not your idea; ask for past specifics, not future opinions; listen more than you talk.
- **Keep it separate:** build on your own time and equipment, and keep anything from your job out of these repos.

## After week 12

The capstone and the full production build come next, because by then you have every part they reuse.

- **Months 4 to 6:** the appeal assistant capstone (project 7), the full version of project 6 (infrastructure as code, dashboards and alerts, the TypeScript screen, the game day), and a second deployment at work.
- **Months 7 to 12:** the plan's leverage and visibility goals: the product feedback memo, a playbook from your best Mython modules, mentoring, a meetup talk, and the rest of the write-ups.

The [FDE plan](fde-plan.md) and the [practice project pages](../projects/README.md) keep the full versions of everything trimmed here.
