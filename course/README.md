# Course home

*[Repo home](../README.md) · [Setup details](00-before-you-start.md) · [TypeScript track](typescript/README.md) · [Bash track](bash/README.md) · [How this course teaches](how-this-course-teaches.md) · [Glossary](glossary.md) · [Syllabus](../docs/3-month-plan.md)*

Eighteen weekly pages, planned from Dec 28, 2026 to May 2, 2027: a 12-week core, then a six-week depth unit. Each one opens with numbered steps: do them in order, and tick each box when its **Done when** line is true. The dates are a plan, not a limit: there are no time caps, and a week takes as long as it needs.

## How to use this course

1. Finish the [setup steps](../README.md#start-here) once, before Dec 28.
2. Open the week's page from the table below.
3. Do its steps in order. Step 1 is always the lesson; most weeks have a **TypeScript track** block after the main build, then one **practice engagement** step; the last regular step is always the wrap-up. Nine weeks end with a **Bash track** step, one module of the [Bash track](bash/README.md).
4. Click **Next** at the bottom when the week is done.

## The core: weeks 1 to 12

| Week | Starts | Page | Project | TypeScript track | Bash track | Interview rep (optional) |
|---|---|---|---|---|---|---|
| 1 | Dec 28 | [Baseline and a tour of the toolkit](week-01.md) | [1. Your starter kit](../projects/01-starter-kit/README.md) | [TS1](typescript/ts1-for-python-developers.md), drill 1 | [B1](bash/b1-terminal-files-help.md) | Coding 1, stages 1 and 2 |
| 2 | Jan 4 | [Your own starter kit, installable by someone else](week-02.md) | [1. Your starter kit](../projects/01-starter-kit/README.md) | [TS2](typescript/ts2-typed-claude-client.md): `completeJson` | [B2](bash/b2-pipes-redirection.md) | Coding 1, all stages |
| 3 | Jan 11 | [Error analysis before metrics](week-03.md) | [2. Denial-letter evals](../projects/02-denial-letter-evals/README.md) | Drill 1, stages 3 and 4 (rep) | [B3](bash/b3-variables-quoting.md) | Coding 2 |
| 4 | Jan 18 | [Checks, judges and proof](week-04.md) | [2. Denial-letter evals](../projects/02-denial-letter-evals/README.md) | [TS3](typescript/ts3-boundary-and-evals.md): project 2's eval in TypeScript | [B4](bash/b4-tests-loops-exit-status.md) | Coding 5, design drill 3 |
| 5 | Jan 25 | [Tools, agents and MCP](week-05.md) | [3. Provider lookup MCP server](../projects/03-provider-lookup-mcp-server/README.md) | [TS4](typescript/ts4-mcp-server.md): `get_provider` in TypeScript | None | Coding 3 |
| 6 | Feb 1 | [Clinical data and scoping](week-06.md) | [4. Patient summaries](../projects/04-fhir-patient-summaries/README.md) | Drill 2 (rep) | [B5](bash/b5-functions-arguments.md) | Design drill 1 |
| 7 | Feb 8 | [Grounded generation and ground truth](week-07.md) | [4. Patient summaries](../projects/04-fhir-patient-summaries/README.md) | Drill 3 (rep) | [B6](bash/b6-data-tools.md) | Coding 4, role-play 4 |
| 8 | Feb 15 | [Trust, access control and the readout](week-08.md) | [4. Patient summaries](../projects/04-fhir-patient-summaries/README.md) | [TS5](typescript/ts5-customer-front-end.md): the review screen | None | Design drill 4, role-play 3 |
| 9 | Feb 22 | [Text-to-SQL and a fair baseline](week-09.md) | [5. Claims agent](../projects/05-claims-analytics-agent/README.md) | Drill 4 (rep) | [B7](bash/b7-production-scripts.md) | Coding 6, design drill 2 |
| 10 | Mar 1 | [Agent loops and guardrails](week-10.md) | [5. Claims agent](../projects/05-claims-analytics-agent/README.md) | Redo a drill (rep) | [B8](bash/b8-processes-portability.md) | Decomposition drill, role-play 2 |
| 11 | Mar 8 | [Shipping with an eval gate](week-11.md) | [6. Production deploy, one-week version](../projects/06-patient-summaries-production/README.md) | [TS6](typescript/ts6-shipping-typescript.md): ship the review screen | None | Role-play 5 |
| 12 | Mar 15 | [Publish and prove it](week-12.md) | All four repos and three write-ups | TypeScript sections in the READMEs | None | The mock loop |

## Unit 5: depth

Six weeks after the core, one skill each. The [skills map](../docs/fde-plan.md#skills-map) asks for RAG and for deploys on a customer's cloud with observability, Palantir's reported technical screen includes SQL ([loop overview](../interview-prep/loop-overview.md#palantir)), healthcare standards set healthcare FDE work apart, and in healthcare the security review is one of the longest lead items in an engagement ([risks checklist](../discovery/risks-and-data-access.md#4-security-review)). Each week has a lesson with sources, a tested coding problem or test suite, and a build on a project you already have.

| Week | Starts | Page | Builds on | TypeScript track | Bash track | Interview rep (optional) |
|---|---|---|---|---|---|---|
| 13 | Mar 22 | [SQL in depth](week-13.md) | [5. Claims agent](../projects/05-claims-analytics-agent/README.md) | None | [B9](bash/b9-capstone-preflight.md): the capstone | Redo coding 6 |
| 14 | Mar 29 | [Healthcare data standards](week-14.md) | [5. Claims agent](../projects/05-claims-analytics-agent/README.md), [7. Appeal assistant](../projects/07-denied-claim-appeal-assistant/README.md) prep | None | None | Redo coding 3 |
| 15 | Apr 5 | [Retrieval you can measure](week-15.md) | A new policy search for Kestrel Valley Health | None | None | Redo design drill 1 |
| 16 | Apr 12 | [Cloud and infrastructure as code](week-16.md) | [6. Production deploy](../projects/06-patient-summaries-production/README.md) | The review screen, same module | None | Redo design drill 4 |
| 17 | Apr 19 | [Auth, security and audit](week-17.md) | [3. Provider lookup MCP server](../projects/03-provider-lookup-mcp-server/README.md) | Read the TypeScript token check | None | Redo role-play 3 |
| 18 | Apr 26 | [Observability for LLM calls](week-18.md) | [4. Patient summaries](../projects/04-fhir-patient-summaries/README.md), the TypeScript demo | Read the demo's tracing | None | Redo design drill 5 |

Coding problems [7 to 11](../interview-prep/coding/README.md) go with weeks 13, 14, 15, 17 and 18. Week 16's tests are the Terraform module's own.

**Checkpoints:** on Sun, Jan 24; Sun, Feb 21; Sun, Mar 21; and Sun, May 2, re-score your two focus areas in the [self-assessment](../docs/fde-plan.md#self-assessment). Weeks 4, 8, 12 and 18 include this as a step.

## How each week runs

| Part | Effort | What goes in it |
|---|---|---|
| Part 1: learn and start | Short to medium | The lesson, then the first small task |
| Part 2: build | Medium to long | Tests, a module, labeling or reading outputs |
| Part 3: the main build | Long | The week's hardest milestone, such as a baseline or a deploy |
| TypeScript track | Short to long | The week's TypeScript module and its build, in weeks 1, 2, 4, 5, 8, 11 and 12, and a short reading in weeks 16 to 18 |
| Bash track | Short to long | One module of the [Bash track](bash/README.md) and its tested exercise, in weeks 1, 2, 3, 4, 6, 7, 9, 10 and 13 |
| Practice engagement | Short to long | One step of a role-played engagement with [Kestrel Valley Health](../discovery/mock-customer/README.md), a fictional health system: discovery in weeks 1 to 4, a pilot's eval plan, security review and readout in weeks 5 to 12, and one depth question a week after that |
| Wrap-up | Short | Self-check, a spaced-review question, field note, tick the boxes |
| Interview rep | Optional | The week's exercise from the [interview prep schedule](../interview-prep/schedule.md) |

Short, medium and long are rough guides to plan by, not limits. Why the wrap-up asks questions from earlier weeks, and why lessons lead with worked examples, is on [how this course teaches](how-this-course-teaches.md).

**If you fall behind the dates:** drop polish first, then shrink the eval set, but never skip the eval or the readout. If you're more than a week behind, cut the claims agent to its baseline and agent loop, and protect weeks 11 and 12. The TypeScript track can move a week later without breaking anything, since each module only needs the Python work from its own week, and the Bash track can move too.

<details>
<summary><strong>How the course grades itself, and what comes after week 18</strong></summary>

There's no instructor, so the course grades itself three ways:

1. **Done when:** every main step and every project page has "Done when" lines. Count something done only when its line is true.
2. **Self-checks:** five questions at the end of each week page. If you miss two or more, reread that part of the lesson.
3. **Scorecard:** the [week 12 scorecard](../docs/3-month-plan.md#where-you-are-at-week-12) turns the course into numbers you can show.

After week 18, the [syllabus](../docs/3-month-plan.md#after-week-18) covers the rest of the year: the appeal assistant capstone, the full production build, and the long-term goals in the [FDE plan](../docs/fde-plan.md). The [take-home](../interview-prep/take-home/README.md) comes right after week 18.

</details>
