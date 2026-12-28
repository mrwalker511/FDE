# FDE in 18 weeks: the syllabus

2026-12-25 · Matt Walker · Updated 2026-12-26

*[Course home](../course/README.md) · [Week 1](../course/week-01.md) · [The FDE plan](fde-plan.md)*

Twelve core weeks at your own pace outside work: six of the seven projects in trimmed form, a TypeScript track alongside them, one eval-backed deployment at work, and four public repos, planned for Mar 21, 2027. Then six depth weeks, one skill each, planned to end May 2, 2027.

## How this plan works

This syllabus condenses [the FDE plan](fde-plan.md) and the seven [practice projects](../projects/README.md) into one schedule you can finish alongside your job. Each week's lesson, worked example, checklist and self-check live on its [lesson page](../course/README.md); this page holds the dates, the outcomes, and what was trimmed. The originals stay as the long-term reference for everything after week 12.

- **Dates:** week 1 starts Monday, Dec 28, 2026 and week 12 ends Sunday, Mar 21, 2027. That lines up with the plan's 90-day goal of Mar 24. The depth unit, weeks 13 to 18, runs from Monday, Mar 22 to Sunday, May 2, 2027.
- **Pace, not a time budget:** there are no hour caps. Each step is tagged short, medium or long so you can plan, and the dates are a plan you can move. Weeks 4, 5, 8 and 11 have the most steps. The [interview prep](../interview-prep/schedule.md) adds one optional exercise a week.
- **TypeScript alongside Python:** six [TypeScript modules](../course/typescript/README.md) sit inside weeks 1, 2, 4, 5, 8 and 11, each pairing with that week's Python work: a typed Claude client, project 2's eval in TypeScript, project 3's tool in TypeScript, and a review screen for project 4 that ships in week 11. [Four TypeScript drills](../interview-prep/coding-ts/README.md) fill the weeks between.
- **Start from what exists:** Mython already has config, logging, an LLM client and an evals module (cases, a runner, code scorers, an LLM judge and a CLI gate). The [toolkit](../toolkit/README.md) has the eval pieces Mython lacks: JSONL datasets with splits, a pass or fail judge, judge alignment and run traces. Port those into Mython instead of writing them again, and spend the saved effort on labeling and reading outputs.
- **Two tracks:** the side projects run on your own time. The deployment at Intermedia runs in work hours and is listed under each week as the at-work line.
- **The eval step is never cut.** Every project still ends with a baseline, a final score and a README table, because evals are the plan's definition of done.
- **Data stays synthetic or public.** No Intermedia or customer data, code or prompts in these repos.
- **Slip rule:** if you fall behind the dates, drop polish first, then shrink the eval set, but never skip the eval or the readout. If you fall more than a week behind, cut the claims agent to its baseline and agent loop, and protect weeks 11 and 12.

## Where you are at week 12

By Mar 21, 2027 you have four repos with eval tables, three write-ups and one measured deployment at work, each one a story you can tell in an interview.

| Public work | What proves it |
|---|---|
| Mython, released and with its evals proven | Tagged release, `make check` green from a fresh clone, a teammate can install it, denial-letter results table, and a TypeScript eval that agrees with it case by case |
| Provider lookup MCP server | Demo recording, 18 of 20 eval questions passing, and `get_provider` ported to TypeScript with fixture tests |
| Pre-visit patient summaries over FHIR | Deployed once with an eval gate in CI, architecture diagram, +15 point eval gain, audit log tests, and a TypeScript review screen deployed privately beside it |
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
| Mython modules reused in your projects | 4 |
| Write-ups ready to publish | 3 |
| Self-assessment areas rated 4 or higher | Baseline +1 |
| TypeScript pieces shipped in your projects | 3 (the eval port, the MCP tool, the review screen) |

## What was cut, trimmed or moved

Five projects stay in a smaller form, the production project shrinks to one week, and the capstone moves to after week 18. The rule was simple: keep whatever closes the plan's four gaps (shipped Python, evals, agents and MCP, public work), and move whatever depends on having that record first.

| Original | In the 12 weeks | Why |
|---|---|---|
| [1. Mython](../projects/01-mython-v0.1/README.md) | Kept as a two-week hardening project: Mython already has the modules, `fde new` and pre-commit, so the time goes to Claude as the provider, a clean install for a teammate, and a release. No PyPI release | Every other project imports it |
| [2. Mython evals](../projects/02-mython-evals/README.md) | Kept. Extends Mython's existing evals module. 100 letters instead of 150, 30 held out, judge checked on 30 instead of 50 | Evals are the definition of done, and 100 letters still shows a clear before and after |
| [3. Provider lookup MCP server](../projects/03-provider-lookup-mcp-server/README.md) | Kept. 20 eval questions instead of 30, no HTTP or uvx packaging | MCP servers are core work in Anthropic's post, and this size fits one week |
| [4. FHIR patient summaries](../projects/04-fhir-patient-summaries/README.md) | Kept. 300 patients instead of 1,000, 100 held out instead of 200, judge checked on 20, no stretch goals | Your healthcare showpiece and clearest edge, so it gets the most time |
| [5. Claims analytics agent](../projects/05-claims-analytics-agent/README.md) | Kept. 30 gold questions instead of 60, no MCP wrapper or charts | It is the only true tool-using agent before the capstone |
| [6. Production deploy](../projects/06-patient-summaries-production/README.md) | Cut to one week in the core: Docker, one managed cloud service, and the eval gate in CI. Weeks 16 and 18 add infrastructure as code and tracing | Dashboards, alerts and the game day need weeks of their own, so they come after week 18. The TypeScript review screen is built in week 8 and deployed in week 11 |
| [7. Appeal assistant capstone](../projects/07-denied-claim-appeal-assistant/README.md) | Moved to after week 18 (May to July) | It assembles projects 2 to 6 and runs a full engagement, which can't be done well in what's left |

**From the plan itself**

- **Kept:** the self-assessment, three observed discovery sessions and their maps, the Mom Test rules, the weekly field notes, one deployment at work with a scoping doc, evals and a readout, and the core reading.
- **Moved past week 12:** the second and third deployments, one cloud end to end (week 16 starts it), the product feedback memo, the playbook, mentoring, the meetup talk, the rest of the 6 to 10 write-ups, and getting a teammate using your Mython modules in their own work. These are leverage and visibility goals, and they land better once the first record exists.

## Week by week

Each week has three or four side-project tasks, a TypeScript module in six of them, and one line for the deployment at work. The checklists are on the lesson pages linked below; tick the boxes there.

```mermaid
gantt
  title Six builds in 12 weeks, with the work deployment alongside
  dateFormat YYYY-MM-DD
  axisFormat %b %d
  section Side projects
  Mython hardening     :p1, 2026-12-28, 14d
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

### Week 1, Dec 28: baseline and a tour of Mython

Self-assessment with evidence, Mython's baseline from a fresh clone, a "how Mython works" note, and the first field note. TypeScript: setup, module TS1 and drill 1. At work: pick the workflow and book observed session 1. Lesson and checklist: [week 1](../course/week-01.md).

### Week 2, Jan 4: make Mython installable by someone else

Mython calling Claude with cost visible, a clean install and `fde new` that work for a teammate, a 10-line example, and a tagged release. TypeScript: the typed Claude client and `completeJson`. At work: observed session 1, its map, a scoping draft, and the data access and security requests. Lesson and checklist: [week 2](../course/week-02.md).

### Week 3, Jan 11: denial letters and error analysis

100 labeled synthetic letters with 30 held out, failure categories from reading outputs, and a JSONL loader in Mython's evals. TypeScript: drill 1 as the interview rep. At work: scoping doc agreed, prototype started. Lesson and checklist: [week 3](../course/week-03.md).

### Week 4, Jan 18: Mython's evals, proven

Binary checks and a binary judge, the judge's true positive and true negative rates, a held-out baseline and final score, a release, and write-up 1. TypeScript: the same checks in TypeScript, agreeing with Python case by case. At work: prototype in front of users, eval set started. Lesson and checklist: [week 4](../course/week-04.md).

### Week 5, Jan 25: provider lookup MCP server

Three tools tested against recorded responses, 18 of 20 eval questions passing, and a demo. TypeScript: `get_provider` on the official MCP TypeScript SDK. At work: the deployment's eval baseline. Lesson and checklist: [week 5](../course/week-05.md).

### Week 6, Feb 1: patient summaries, scope and data

A scoping doc for the clinic, 300 Synthea patients in Postgres, and SQL ground truth on 100 held-out patients. At work: observed session 2 and its map. Lesson and checklist: [week 6](../course/week-06.md).

### Week 7, Feb 8: summaries v1 and the baseline

A cited summary writer, recall, precision and citation checks against SQL, and the baseline. At work: improve against the eval and send the first weekly status note. Lesson and checklist: [week 7](../course/week-07.md).

### Week 8, Feb 15: trust and access control

15 points over baseline, roles with minimum necessary fields and an audit log, the judge checked on 20 summaries, the exec readout, and write-up 2. TypeScript: a review screen that shows each summary line's source. At work: confirm the deploy path and approvals. Lesson and checklist: [week 8](../course/week-08.md).

### Week 9, Feb 22: claims agent, data and baseline

DE-SynPUF in DuckDB with a data dictionary, 30 gold questions and 10 refusal cases, and a one-shot baseline. At work: deploy with logs, cost tracking and a rollback plan. Lesson and checklist: [week 9](../course/week-09.md).

### Week 10, Mar 1: claims agent, done

An agent loop with a step limit, at least 85% matching result sets, injection and refusal tests, and write-up 3. At work: observed session 3 and its map. Lesson and checklist: [week 10](../course/week-10.md).

### Week 11, Mar 8: deploy the patient summaries

A multi-stage image, one managed cloud deploy with secrets, an eval gate that blocks a worse prompt, and teardown. TypeScript: the review screen in a container, deployed privately. At work: the deployment's final eval score. Lesson and checklist: [week 11](../course/week-11.md).

### Week 12, Mar 15: publish and prove it

Four finished READMEs, three write-ups, the re-scored self-assessment and scorecard, and a mock interview loop. At work: the exec readout. Lesson and checklist: [week 12](../course/week-12.md).

### Unit 5: depth, weeks 13 to 18

Each week takes one skill further, with a lesson that cites its sources, a tested coding problem, and a build on a project you already have.

- **Week 13, Mar 22: SQL in depth.** Coding problem 7, query plans for the claims agent's slowest questions, one proven speed-up, and three window-function gold questions. Lesson and checklist: [week 13](../course/week-13.md).
- **Week 14, Mar 29: healthcare data standards.** Coding problem 8 (an 835 parser that checks balancing), five FHIR searches, a standards map for the capstone, and synthetic remittances loaded into the claims agent. Lesson and checklist: [week 14](../course/week-14.md).
- **Week 15, Apr 5: retrieval you can measure.** Coding problem 9, a policy library for Kestrel Valley Health, 30 hand-labeled questions, and hybrid search with contextual chunks, measured on a held-out set. Lesson and checklist: [week 15](../course/week-15.md).
- **Week 16, Apr 12: cloud and infrastructure as code.** The week 11 deploy as Terraform with its own service account, pinned secrets and named callers, tested offline, then applied and torn down. Lesson and checklist: [week 16](../course/week-16.md).
- **Week 17, Apr 19: auth, security and audit.** Coding problem 10, project 3 over HTTP behind token checks, an audit log you can answer questions from, and a one-page threat model. Lesson and checklist: [week 17](../course/week-17.md).
- **Week 18, Apr 26: observability for LLM calls.** Coding problem 11, traces for the TypeScript demo and the patient summaries, and a weekly ops report with a target and its error budget. Lesson and checklist: [week 18](../course/week-18.md).

**Where you are at week 18:** five more coding problems passing, a faster claims agent with remittance data, a measured policy search, a tested Terraform deploy, an MCP server with token checks and an audit log, and traces with cost per request. The checkpoint on Sun, May 2 re-scores your two focus areas with that evidence.

## Weekly rhythm and checkpoints

The same shape every week, and three checkpoints to catch a slip before it compounds.

- **Parts 1 to 3:** the lesson, then the smaller tasks, then the week's hardest milestone, such as a baseline or a deploy.
- **TypeScript track, in six weeks:** that week's module and its build.
- **Wrap-up:** the self-check, one spaced-review question each from earlier weeks, one field notes entry (what broke, what the customer really needed, what could be reused), tick the boxes, and glance at the scorecard.
- **Checkpoints on Jan 24, Feb 21, Mar 21 and May 2:** re-score your two focus areas with evidence, and use the slip rule if you're behind the dates.
- **Every discovery call:** the three Mom Test rules. Ask about their life, not your idea; ask for past specifics, not future opinions; listen more than you talk.
- **Keep it separate:** build on your own time and equipment, and keep anything from your job out of these repos.

## After week 18

The capstone and the full production build come next, because by then you have every part they reuse.

- **May to July:** the appeal assistant capstone (project 7), which reuses week 14's remittance parsing and week 15's policy search; the rest of project 6 (dashboards and alerts, and the game day), on top of week 16's Terraform and week 18's traces; and a second deployment at work.
- **Then:** the [take-home](../interview-prep/take-home/README.md), the first weekend after week 18.
- **Months 7 to 12:** the plan's leverage and visibility goals: the product feedback memo, a playbook from your best Mython modules, mentoring, a meetup talk, and the rest of the write-ups.

The [FDE plan](fde-plan.md) and the [practice project pages](../projects/README.md) keep the full versions of everything trimmed here.
