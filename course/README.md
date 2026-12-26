# Course home

*[Repo home](../README.md) · [Before you start](00-before-you-start.md) · [Glossary](glossary.md) · [Syllabus](../docs/3-month-plan.md)*

Twelve weekly lessons, from Dec 28, 2026 to Mar 21, 2027. Each lesson is the starting point for its week: it teaches the idea, works an example, gives the build checklist, and ends with a self-check. Everything else in the repo is material the lessons send you to.

## The 12 weeks

| Week | Starts | Lesson | Build (project) | Practice rep |
|---|---|---|---|---|
| 0 | Before Dec 28 | [Before you start](00-before-you-start.md) | Set up and check your tools | None |
| 1 | Dec 28 | [Baseline and a tour of Mython](week-01.md) | [1. Mython](../projects/01-mython-v0.1/README.md) | Coding 1, stages 1 and 2 |
| 2 | Jan 4 | [Make Mython installable by someone else](week-02.md) | [1. Mython](../projects/01-mython-v0.1/README.md) | Coding 1, all stages |
| 3 | Jan 11 | [Error analysis before metrics](week-03.md) | [2. Mython evals](../projects/02-mython-evals/README.md) | Coding 2 |
| 4 | Jan 18 | [Checks, judges and proof](week-04.md) | [2. Mython evals](../projects/02-mython-evals/README.md) | Coding 5, design drill 3 |
| 5 | Jan 25 | [Tools, agents and MCP](week-05.md) | [3. Provider lookup MCP server](../projects/03-provider-lookup-mcp-server/README.md) | Coding 3 |
| 6 | Feb 1 | [Clinical data and scoping](week-06.md) | [4. Patient summaries](../projects/04-fhir-patient-summaries/README.md) | Design drill 1 |
| 7 | Feb 8 | [Grounded generation and ground truth](week-07.md) | [4. Patient summaries](../projects/04-fhir-patient-summaries/README.md) | Coding 4, role-play 4 |
| 8 | Feb 15 | [Trust, access control and the readout](week-08.md) | [4. Patient summaries](../projects/04-fhir-patient-summaries/README.md) | Design drill 4, role-play 3 |
| 9 | Feb 22 | [Text-to-SQL and a fair baseline](week-09.md) | [5. Claims agent](../projects/05-claims-analytics-agent/README.md) | Coding 6, design drill 2 |
| 10 | Mar 1 | [Agent loops and guardrails](week-10.md) | [5. Claims agent](../projects/05-claims-analytics-agent/README.md) | Decomposition drill, role-play 2 |
| 11 | Mar 8 | [Shipping with an eval gate](week-11.md) | [6. Production deploy, one-week version](../projects/06-patient-summaries-production/README.md) | Role-play 5 |
| 12 | Mar 15 | [Publish and prove it](week-12.md) | All four repos and three write-ups | The mock loop |

Practice reps come from the [interview prep schedule](../interview-prep/schedule.md). Discovery work at your job uses the [discovery kit](../discovery/README.md); each lesson's "At work" section names the page.

## Units and checkpoints

| Unit | Weeks | Ends with | Checkpoint |
|---|---|---|---|
| 1. Foundations | 1 to 5 | Mython released with proven evals, and a working MCP server | Jan 24: re-score your two focus areas |
| 2. Clinical data, measured | 6 to 8 | Patient summaries 15 points over baseline, with roles and an audit log | Feb 21: re-score, and use the slip rule if you're behind |
| 3. Agents | 9 to 10 | A claims agent that beats one-shot SQL and refuses safely | None |
| 4. Ship and prove it | 11 to 12 | A deploy with an eval gate, four repos, three write-ups, a mock loop | Mar 21: fill in the week 12 scorecard |

At each checkpoint, re-score your two focus areas in the [self-assessment](../docs/fde-plan.md#self-assessment) with evidence, and compare against the [week 12 scorecard](../docs/3-month-plan.md#where-you-are-at-week-12).

## How each week runs

| Block | Time | What goes in it |
|---|---|---|
| Weeknight 1 | 2 hours | The lesson (about 30 minutes), then the week's first small task |
| Weeknight 2 | 2 hours | Tests, a module, labeling, or reading outputs |
| Weekend block | 6 hours | The week's hardest milestone, such as a baseline or a deploy |
| Friday | 15 minutes | Self-check, field note, tick the boxes, glance at the scorecard |
| Practice rep | 90 minutes, extra | The week's interview rep, if you're preparing for interviews |

**Slip rule:** when a week runs over, drop polish first, then shrink the eval set, but never skip the eval or the readout. If you fall more than a week behind, cut the claims agent to its baseline and agent loop, and protect weeks 11 and 12.

## How you're graded

There's no instructor, so the course grades itself in three ways:

1. **Done when:** every project page ends with "Done when" lines. A project counts only when each line is true, with the number in its README.
2. **Self-checks:** five questions at the end of each lesson. Missing two or more means reread before the weekend block.
3. **Scorecard:** the [week 12 scorecard](../docs/3-month-plan.md#where-you-are-at-week-12) turns the course into numbers you can show.

## After week 12

The [syllabus](../docs/3-month-plan.md#after-week-12) covers months 4 to 12: the appeal assistant capstone, the full production build, and the leverage and visibility goals in the [FDE plan](../docs/fde-plan.md). The [take-home](../interview-prep/take-home/README.md) comes right after week 12.
