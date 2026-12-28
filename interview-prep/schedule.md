# Interview prep across the course

*Part of the [interview prep kit](README.md)* · [Course syllabus](../docs/3-month-plan.md)

One optional rep a week, matched to what you're building that week, so every rep doubles as practice for the project. The mock loop the plan already has comes in week 12, the depth weeks add one coding problem each, and the take-home comes after week 18.

## How it fits your weeks

- **One rep a week, at your own pace.** There's no time limit on the course. The round lengths on the drill pages (45 minutes for a coding round, for example) are how long the real rounds tend to run, so time yourself against them for a mock round once you know the material.
- **The lighter option:** do the coding and story columns every week, and the design and role-play columns every other week.
- **TypeScript:** weeks 3, 6, 7, 9 and 10 offer a [TypeScript drill](coding-ts/README.md) as an alternative coding rep. If the roles you're aiming at list TypeScript, alternate the two languages.
- **Slip rule:** in a heavy week, skip the rep, but never two weeks in a row. Coding reps in weeks 1 to 5 come first, because coding takes the most reps to improve and the design rounds need projects you build later (see [where the course trains each round](loop-overview.md#where-the-course-trains-each-round)).
- **AI off for the reps.** Use Claude to run role-plays and mock interviews, never to answer for you.

## Week by week

| Week | The plan that week | Rep | Story bank |
|---|---|---|---|
| 1, Dec 28 | Baseline, a tour of the toolkit | Read the [loop overview](loop-overview.md). [Coding 1](coding/01_lru_cache/README.md), stages 1 and 2, timed | Write your [two-minute story](behavioral/story-bank.md#your-two-minute-story), version 1 |
| 2, Jan 4 | Your own starter kit | [Coding 1](coding/01_lru_cache/README.md), all stages, timed and recorded | Calm under pressure story |
| 3, Jan 11 | Denial letters, error analysis | [Coding 2](coding/02_paginated_client/README.md), or TypeScript [drill 1](coding-ts/01_parse_events/README.md) | Negotiation story |
| 4, Jan 18 | The classifier's evals, proven | [Coding 5](coding/05_debug_tally/README.md) (30 min), then [design drill 3: evals](system-design/03-evals-clinical-summaries.md) cold | Project 2 story |
| 5, Jan 25 | MCP server | [Coding 3](coding/03_hl7_timeline/README.md), as a learning round with a friend answering questions if you can | MCP server story |
| 6, Feb 1 | Patient summaries: scope and data | [Design drill 1: payer policy retrieval](system-design/01-payer-policy-rag.md), or TypeScript [drill 2](coding-ts/02_cache/README.md) | Changing a senior person's mind story |
| 7, Feb 8 | Summaries v1, baseline | [Coding 4](coding/04_chunker/README.md), then [role-play 4: the skeptical nurse](role-plays/scenarios.md#4-the-skeptical-nurse). Or TypeScript [drill 3](coding-ts/03_paginated_client/README.md) | First draft of the practice engagement story |
| 8, Feb 15 | Trust and access control | [Design drill 4: Claude in the customer's tenant](system-design/04-deploy-in-customer-tenant.md), then [role-play 3: the architecture review](role-plays/scenarios.md#3-the-architecture-review) | Project 4 story. Rewrite the two-minute story with numbers |
| 9, Feb 22 | Claims agent: data and baseline | [Coding 6: SQL](coding/06_claims_sql/README.md), then [design drill 2: appeal agent](system-design/02-appeal-agent.md). Or TypeScript [drill 4](coding-ts/04_debug_async/README.md) | Dashboard story |
| 10, Mar 1 | Claims agent done | [Decomposition drill A or B](system-design/decomposition.md), then [role-play 2: the bad week](role-plays/scenarios.md#2-the-bad-week). Or redo a TypeScript drill from three or more weeks ago | Project 5 story |
| 11, Mar 8 | Deploy the summaries | [Role-play 5: the CFO readout](role-plays/scenarios.md#5-the-cfo-readout), as practice for your Kestrel readout next week | Deploy story, and a failure story from your field notes |
| 12, Mar 15 | Publish and prove it | The [mock loop](#the-week-12-mock-loop) below, which is the plan's week 12 mock interview | Final two-minute story; check every theme in the [question table](behavioral/story-bank.md#the-questions-it-has-to-cover) has a story |
| 13, Mar 22 | SQL in depth | [Coding 7: window functions](coding/07_sql_windows/README.md) in the week's steps; redo [coding 6](coding/06_claims_sql/README.md) as the rep | Rewrite the dashboard story with a query plan in it |
| 14, Mar 29 | Healthcare data standards | [Coding 8: an 835 remittance](coding/08_x12_835/README.md) in the steps; redo [coding 3](coding/03_hl7_timeline/README.md) as the rep | A story where you explained a domain rule to engineers |
| 15, Apr 5 | Retrieval you can measure | [Coding 9: hybrid search](coding/09_hybrid_search/README.md) in the steps; redo [design drill 1](system-design/01-payer-policy-rag.md) as the rep | None new; practice the project 4 story |
| 16, Apr 12 | Cloud and Terraform | Redo [design drill 4](system-design/04-deploy-in-customer-tenant.md), with the IAM drawn out | The deploy story, now with least privilege |
| 17, Apr 19 | Auth, security and audit | [Coding 10: token checks](coding/10_token_check/README.md) in the steps; redo [role-play 3](role-plays/scenarios.md#3-the-architecture-review) as the rep | A security or compliance story from your work, safe to tell |
| 18, Apr 26 | Observability | [Coding 11: trace costs](coding/11_trace_costs/README.md) in the steps; redo [design drill 5](system-design/05-scale-latency-cost.md) as the rep | A story with a number you measured in production |

## The week 12 mock loop

The plan's week 12 says to run one mock FDE interview loop with a peer. Here's a loop that matches the rounds in the [loop overview](loop-overview.md), in about four hours with breaks:

| Round | Time | Use | Interviewer scores with |
|---|---|---|---|
| Recruiter screen | 20 min | Your two-minute story, then "why FDE, why here" | Story bank checks |
| Coding | 45 min | A coding problem you haven't redone recently, or one the interviewer brings | [Coding rubric](coding/README.md#rubric) |
| LLM system design | 45 min | [Design drill 5](system-design/05-scale-latency-cost.md) or [6](system-design/06-long-running-context.md), which you haven't seen yet | [Design rubric](system-design/README.md#rubric) |
| Customer scenario | 20 min | [Role-play 1](role-plays/scenarios.md#1-expand-before-weve-proven-it) or [6](role-plays/scenarios.md#6-why-not-just-fine-tune) | [Role-play rubric](role-plays/README.md#rubric) |
| Project deep dive | 30 min | Your project 4, with follow-ups until you hit an edge | Story bank checks |
| Behavioral | 30 min | Three questions from the [question table](behavioral/story-bank.md#the-questions-it-has-to-cover), chosen by the interviewer | Story bank checks |

Save design drills 5 and 6 and role-plays 1 and 6 for this day so they're new to you. Afterward, write down your lowest-scoring round. That's the focus for the depth weeks and after.

## After week 18

- **The first weekend after week 18:** the [take-home](take-home/README.md), 4 hours, no AI, then the live review in its rubric.
- **The capstone months:** the [decomposition drills](system-design/decomposition.md) you haven't done, one a fortnight. Redo the coding problems you scored lowest on. Redo the take-home with AI allowed, and practice explaining every line.
- **Before any real loop:** ask the recruiter which rounds you'll have and what AI use is allowed in each, as [OpenAI's guide](https://openai.com/interview-guide/) suggests. Then redo the matching drills from this kit in the week before.
