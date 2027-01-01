# FDE in 18 weeks: the syllabus

*[Course home](../course/README.md) · [Week 1](../course/week-01.md) · [The FDE plan](fde-plan.md)*

Twelve core weeks at your own pace: six of the seven projects in trimmed form, a TypeScript track alongside them, a role-played practice engagement with a fictional health system, and four public repos, planned for Mar 21, 2027. Then six depth weeks, one skill each, planned to end May 2, 2027.

## How this plan works

This syllabus condenses [the FDE plan](fde-plan.md) and the seven [practice projects](../projects/README.md) into one schedule you can finish alongside a job. Each week's lesson, worked example, checklist and self-check live on its [lesson page](../course/README.md); this page holds the dates, the outcomes, and what was trimmed. The originals stay as the long-term reference for everything after week 12.

- **Dates:** week 1 starts Monday, Dec 28, 2026 and week 12 ends Sunday, Mar 21, 2027. That lines up with the plan's 90-day goal of Mar 24. The depth unit, weeks 13 to 18, runs from Monday, Mar 22 to Sunday, May 2, 2027.
- **Pace, not a time budget:** there are no hour caps. Each step is tagged short, medium or long so you can plan, and the dates are a plan you can move. Weeks 4, 5, 8 and 11 have the most steps. The [interview prep](../interview-prep/schedule.md) adds one optional exercise a week.
- **TypeScript alongside Python:** six [TypeScript modules](../course/typescript/README.md) sit inside weeks 1, 2, 4, 5, 8 and 11, each pairing with that week's Python work: a typed Claude client, project 2's eval in TypeScript, project 3's tool in TypeScript, and a review screen for project 4 that ships in week 11. [Four TypeScript drills](../interview-prep/coding-ts/README.md) fill the weeks between.
- **A Bash track alongside both:** nine [Bash modules](../course/bash/README.md), one each in weeks 1, 2, 3, 4, 6, 7, 9, 10 and 13, take you from your first command to production shell scripts, each with a tested exercise. It ends with a capstone in week 13: a preflight check for customer machines, with tests and ShellCheck in your starter kit's CI.
- **Start from what exists, and write the core pieces once:** the course [toolkit](../toolkit/README.md) has an eval harness, a Claude client, an MCP server and deploy pieces. In week 2 you copy it into your own starter kit and add settings and logging; in weeks 3 and 4 you write the case loader, a label check and judge alignment yourself from tests, then use the kit's versions and spend the rest of the effort on labeling and reading outputs.
- **Two tracks:** the projects are the builds. The practice engagement with [Kestrel Valley Health](../discovery/mock-customer/README.md) is the customer half, one role-played step a week: discovery and a signed scope in weeks 1 to 4, the pilot's eval plan, security review, rollback plan and readout in weeks 5 to 12, and one depth interview a week after that. If you have a real deployment at work, you can run the same steps there instead.
- **The eval step is never cut.** Every project still ends with a baseline, a final score and a README table, because evals are the plan's definition of done.
- **Data stays synthetic or public.** No employer or customer data, code or prompts in these repos.
- **Slip rule:** if you fall behind the dates, drop polish first, then shrink the eval set, but never skip the eval or the readout. If you fall more than a week behind, cut the claims agent to its baseline and agent loop, and protect weeks 11 and 12.

## Where you are at week 12

By Mar 21, 2027 you have your own starter kit, four repos with eval tables, three write-ups and a practice engagement from first call to readout, each one a story you can tell in an interview.

| Public work | What proves it |
|---|---|
| Denial-letter evals, built on your starter kit | The kit tagged and installable from a fresh clone, the denial-letter results table, and a TypeScript eval that agrees with it case by case |
| Provider lookup MCP server | Demo recording, 18 of 20 eval questions passing, and `get_provider` ported to TypeScript with fixture tests |
| Pre-visit patient summaries over FHIR | Deployed once with an eval gate in CI, architecture diagram, +15 point eval gain, audit log tests, and a TypeScript review screen deployed privately beside it |
| Claims analytics agent | Beats a one-shot SQL baseline, blocks every write, refuses 9 of 10 out-of-scope questions |
| Three write-ups | Proving a classifier is ready; grading clinical summaries against the record; where an agent beat one-shot SQL |
| The practice engagement (private notes) | Three discovery maps, a risk log, a signed scope, an eval plan, a security review pack, a rollback plan and an exec readout |

You also finish with three discovery maps, twelve field notes entries, a re-scored self-assessment, one mock FDE interview loop, and a two-minute story for each project. Posting anything publicly is your call; if you have an employer, check its policy first.

**Scorecard at week 12** (this replaces the plan's Day 90 column)

| Signal | Week 12 target |
|---|---|
| Practice engagement artifacts finished (scope, eval plan, security pack, rollback plan, readout) | 5 |
| Eval cases in your largest suite | 100 |
| Measured eval gain on one project | +15 points |
| MCP servers or agents working | 2 |
| Discovery maps written | 3 |
| Starter kit modules reused in your projects | 4 |
| Write-ups ready to publish | 3 |
| Self-assessment areas rated 4 or higher | Baseline +1 |
| TypeScript pieces shipped in your projects | 3 (the eval port, the MCP tool, the review screen) |

## What was cut, trimmed or moved

Five projects stay in a smaller form, the production project shrinks to one week, and the capstone moves to after week 18. The rule was simple: keep whatever closes the plan's four gaps (shipped Python, evals, agents and MCP, public work), and move whatever depends on having that record first.

| Original | In the 12 weeks | Why |
|---|---|---|
| [1. Your starter kit](../projects/01-starter-kit/README.md) | Kept as a two-week project: a tour of the toolkit, your own copy with settings and logs written from tests, a check on every push, a clean install for a teammate, and a release. No PyPI release | Every other project starts from it |
| [2. Denial-letter evals](../projects/02-denial-letter-evals/README.md) | Kept, on your kit's eval harness, with three pieces written from tests. 100 letters instead of 150, 30 held out, judge checked on 30 instead of 50 | Evals are the definition of done, and 100 letters still shows a clear before and after |
| [3. Provider lookup MCP server](../projects/03-provider-lookup-mcp-server/README.md) | Kept. 20 eval questions instead of 30, no HTTP or uvx packaging | MCP servers are core work in Anthropic's post, and this size fits one week |
| [4. FHIR patient summaries](../projects/04-fhir-patient-summaries/README.md) | Kept. 300 patients instead of 1,000, 100 held out instead of 200, judge checked on 20, no stretch goals | The healthcare showpiece, so it gets the most time |
| [5. Claims analytics agent](../projects/05-claims-analytics-agent/README.md) | Kept. 30 gold questions instead of 60, no MCP wrapper or charts | It is the only true tool-using agent before the capstone |
| [6. Production deploy](../projects/06-patient-summaries-production/README.md) | Cut to one week in the core: Docker, one managed cloud service, and the eval gate in CI. Weeks 16 and 18 add infrastructure as code and tracing | Dashboards, alerts and the game day need weeks of their own, so they come after week 18. The TypeScript review screen is built in week 8 and deployed in week 11 |
| [7. Appeal assistant capstone](../projects/07-denied-claim-appeal-assistant/README.md) | Moved to after week 18 (May to July) | It assembles projects 2 to 6 and runs a full engagement, which can't be done well in what's left |

**From the plan itself**

- **Kept:** the self-assessment, three observed discovery sessions and their maps (role-played), the Mom Test rules, the weekly field notes, a scoping doc, an eval plan and a readout for one engagement, and the core reading.
- **Moved past week 12:** the first real deployment, then the second and third, one cloud end to end (week 16 starts it), the product feedback memo, the playbook, mentoring, the meetup talk, the rest of the 6 to 10 write-ups, and getting a teammate using your starter kit in their own work. These are leverage and visibility goals, and they land better once the first record exists.

## Week by week

Each week has three or four project tasks, a TypeScript module in six of them, a Bash module in nine weeks, and one practice engagement step. The checklists are on the lesson pages linked below; tick the boxes there.

```mermaid
gantt
  title Six builds in 12 weeks, with the practice engagement alongside
  dateFormat YYYY-MM-DD
  axisFormat %b %d
  section Projects
  Starter kit          :p1, 2026-12-28, 14d
  Evals                :p2, after p1, 14d
  MCP server           :p3, after p2, 7d
  Patient summaries    :crit, p4, after p3, 21d
  Claims agent         :p5, after p4, 14d
  Deploy               :p6, after p5, 7d
  Publish              :p7, after p6, 7d
  section Practice engagement
  Discovery and scope  :w1, 2026-12-28, 28d
  Eval plan            :w2, after w1, 7d
  Pilot plan and review:w3, after w2, 35d
  Readout              :w4, after w3, 14d
  section Discovery
  Map 1                :milestone, 2027-01-08, 0d
  Map 2                :milestone, 2027-02-05, 0d
  Map 3                :milestone, 2027-03-05, 0d
  section Checkpoints
  Jan 24               :milestone, 2027-01-24, 0d
  Feb 21               :milestone, 2027-02-21, 0d
  Mar 21               :milestone, 2027-03-21, 0d
```

*The projects run in order, each reusing the last, while the practice engagement moves from first call to readout on its own track. The patient summaries are the healthcare showpiece and get the most time.*

### Week 1, Dec 28: baseline and a tour of the toolkit

Self-assessment with evidence, the toolkit's baseline from a fresh copy, a "how the toolkit works" note, and the first field note. TypeScript: setup, module TS1 and drill 1. Engagement: the Kestrel brief, your hypothesis and the first three session notes. Bash: module B1, the terminal, files and help. Lesson and checklist: [week 1](../course/week-01.md).

### Week 2, Jan 4: your own starter kit, installable by someone else

A first Claude call with cost visible, your own copy of the toolkit with settings and logs written from tests, a check on every push, a clean install and `new-engagement.sh` that work for a teammate, a 10-line example, and a tagged release. TypeScript: the typed Claude client and `completeJson`. Engagement: the observed session with Marcus, map 1 and the risk log. Bash: module B2, pipes and the text tools. Lesson and checklist: [week 2](../course/week-02.md).

### Week 3, Jan 11: denial letters and error analysis

100 labeled synthetic letters with 30 held out, failure categories from reading outputs, and a case loader you wrote from its tests. TypeScript: drill 1 as the interview rep. Engagement: the last two interviews, the slice, and a scope Dana has agreed. Bash: module B3, variables and quoting. Lesson and checklist: [week 3](../course/week-03.md).

### Week 4, Jan 18: the classifier's evals, proven

A label check and judge alignment written from tests, a binary judge, the judge's true positive and true negative rates, a held-out baseline and final score, a release, and write-up 1. TypeScript: the same checks in TypeScript, agreeing with Python case by case. Engagement: compare with the worked example and score yourself. Bash: module B4, tests, loops and exit status. Lesson and checklist: [week 4](../course/week-04.md).

### Week 5, Jan 25: provider lookup MCP server

Three tools tested against recorded responses, 18 of 20 eval questions passing, and a demo. TypeScript: `get_provider` on the official MCP TypeScript SDK. Engagement: the first 10 eval cases for the slice. Lesson and checklist: [week 5](../course/week-05.md).

### Week 6, Feb 1: patient summaries, scope and data

A scoping doc for the clinic, 300 Synthea patients in Postgres, and SQL ground truth on 100 held-out patients. Engagement: observed session 2 with Rosa and map 2. Bash: module B5, functions and options. Lesson and checklist: [week 6](../course/week-06.md).

### Week 7, Feb 8: summaries v1 and the baseline

A cited summary writer, recall, precision and citation checks against SQL, and the baseline. Engagement: the first weekly status note to Dana. Bash: module B6, grep, sed, awk and jq. Lesson and checklist: [week 7](../course/week-07.md).

### Week 8, Feb 15: trust and access control

15 points over baseline, roles with minimum necessary fields and an audit log, the judge checked on 20 summaries, the exec readout, and write-up 2. TypeScript: a review screen that shows each summary line's source. Engagement: the security review pack for Priya. Lesson and checklist: [week 8](../course/week-08.md).

### Week 9, Feb 22: claims agent, data and baseline

DE-SynPUF in DuckDB with a data dictionary, 30 gold questions and 10 refusal cases, and a one-shot baseline. Engagement: the pilot's rollout and rollback plan. Bash: module B7, production scripts. Lesson and checklist: [week 9](../course/week-09.md).

### Week 10, Mar 1: claims agent, done

An agent loop with a step limit, at least 85% matching result sets, injection and refusal tests, and write-up 3. Engagement: observed session 3 with Kevin and map 3. Bash: module B8, processes and portability. Lesson and checklist: [week 10](../course/week-10.md).

### Week 11, Mar 8: deploy the patient summaries

A multi-stage image, one managed cloud deploy with secrets, an eval gate that blocks a worse prompt, and teardown. TypeScript: the review screen in a container, deployed privately. Engagement: the one-page exec readout. Lesson and checklist: [week 11](../course/week-11.md).

### Week 12, Mar 15: publish and prove it

Four finished READMEs, three write-ups, the re-scored self-assessment and scorecard, and a mock interview loop. Engagement: the readout, given to Dana. Lesson and checklist: [week 12](../course/week-12.md).

### Unit 5: depth, weeks 13 to 18

Each week takes one skill further, with a lesson that cites its sources, a tested coding problem, and a build on a project you already have.

- **Week 13, Mar 22: SQL in depth.** Coding problem 7, query plans for the claims agent's slowest questions, one proven speed-up, and three window-function gold questions. Bash: module B9, the preflight capstone. Lesson and checklist: [week 13](../course/week-13.md).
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
- **Bash track, in nine weeks:** one module and its tested exercise, at its own pace.
- **Wrap-up:** the self-check, one spaced-review question each from earlier weeks, one field notes entry (what broke, what the customer really needed, what could be reused), tick the boxes, and glance at the scorecard.
- **Checkpoints on Jan 24, Feb 21, Mar 21 and May 2:** re-score your two focus areas with evidence, and use the slip rule if you're behind the dates.
- **Every discovery call:** the three Mom Test rules. Ask about their life, not your idea; ask for past specifics, not future opinions; listen more than you talk.
- **Keep it separate:** if you have a job, build on your own time and equipment, and keep anything from it out of these repos.

## After week 18

The capstone and the full production build come next, because by then you have every part they reuse.

- **May to July:** the appeal assistant capstone (project 7), which reuses week 14's remittance parsing and week 15's policy search; the rest of project 6 (dashboards and alerts, and the game day), on top of week 16's Terraform and week 18's traces; and a first real deployment for real users, as the [FDE plan](fde-plan.md#days-31-to-90-one-deployment-measured) describes.
- **Then:** the [take-home](../interview-prep/take-home/README.md), the first weekend after week 18.
- **Months 7 to 12:** the plan's leverage and visibility goals: the product feedback memo, a playbook from your best starter kit modules, mentoring, a meetup talk, and the rest of the write-ups.

The [FDE plan](fde-plan.md) and the [practice project pages](../projects/README.md) keep the full versions of everything trimmed here.
