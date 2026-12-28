# FDE interview prep kit

*[Course home](../course/README.md) · One rep a week, weeks 1 to 12, then the take-home · Start with the [schedule](schedule.md)*

Practice for every round of a forward deployed engineer interview loop: how the loops at Anthropic, OpenAI and Palantir are reported to run, LLM system design drills with worked answers, customer role-plays with rubrics, Python and TypeScript coding sets with tests, a sample take-home with a grader, and a story bank built from your own projects.

It builds on the rest of this repo. The role-plays continue the [discovery kit's](../discovery/README.md) Kestrel Valley Health case, the drills reuse your [practice projects](../projects/README.md), and the [schedule](schedule.md) fits the prep into the [course syllabus](../docs/3-month-plan.md).

## What's here

| Piece | What it gives you |
|---|---|
| [How FDE loops work](loop-overview.md) | The rounds, what each one really scores, what's reported for Anthropic, OpenAI and Palantir, each source marked official or reported, and where you likely stand |
| [LLM system design drills](system-design/README.md) | Six 45-minute drills with clarifying answers, worked answers, follow-ups and a rubric: payer policy retrieval, an appeal agent, evals for clinical summaries, Claude in a hospital's cloud tenant, 10x traffic, and a long-running task over a huge document. Plus four [decomposition drills](system-design/decomposition.md) in Palantir's reported style |
| [Customer role-plays](role-plays/README.md) | Six conversations with briefs, hidden-fact cards for the other person, a rubric and a Claude prompt: scope creep, an incident, a security review, a skeptical nurse, a CFO readout, and a CTO who wants to fine-tune |
| [Python coding set](coding/README.md) | Eleven timed, multi-stage problems with pytest tests and reference answers: an LRU cache, a flaky paginated API, HL7 messages, a citation-safe chunker, a debugging round, SQL over claims, and five for the depth weeks (window functions, an 835 remittance, hybrid search, token checks, trace costs) |
| [TypeScript drills](coding-ts/README.md) | Four multi-stage drills with vitest tests and reference answers: parsing an untrusted event feed, a cache with one load per key, a flaky paginated API with an async generator, and an async debugging round |
| [Sample take-home](take-home/README.md) | A four-hour prior auth criteria checker with synthetic data, a grader script, a scoring [rubric](take-home/rubric.md) with the traps listed, and a live review script |
| [Story bank](behavioral/story-bank.md) | A template, the questions it must cover, a slot for each story your plan will give you, your two-minute story, and questions to ask them |
| [Schedule](schedule.md) | One rep a week across the 18 weeks, matched to what you're building, with a full mock loop in week 12 |

## How to use it

1. **Read the [loop overview](loop-overview.md)** once, in week 1.
2. **Follow the [schedule](schedule.md):** one rep a week, coding first, design and role-plays once you have projects to draw on.
3. **Practice the way the round runs:** timed, out loud, and without AI. Anthropic [asks candidates](https://www.anthropic.com/candidate-ai-guidance) not to use AI in live interviews or take-homes unless told otherwise, and encourages it for preparation. So use Claude to run the mock interviews here, never to answer for you.
4. **Score every attempt** on the rubric for that round, and write down the one thing to change next time.
5. **Fill in the story bank as you build.** The best time to capture a story is the Friday it happens.

Each drill and role-play page has a ready-to-paste prompt that makes Claude the interviewer or the customer.

## Quick start

```bash
cd interview-prep/coding
uv run --with pytest pytest --solutions     # check the tests: 129 pass on the reference answers
uv run --with pytest pytest 01_lru_cache -k stage1    # then start problem 1

cd ../coding-ts && npm ci
npm run test:solutions                     # TypeScript drills: 49 pass on the reference answers
```

## How it maps to the course

| When | Plan item | What to use |
|---|---|---|
| Weeks 1 to 5 | Shipped Python, the plan's first gap | [Coding problems 1, 2, 3 and 5](coding/README.md) |
| Week 4 | The classifier's evals, proven | [Design drill 3: evals for clinical summaries](system-design/03-evals-clinical-summaries.md) |
| Weeks 6 to 8 | Patient summaries over FHIR | [Design drills 1 and 4](system-design/README.md), [role-plays 3 and 4](role-plays/README.md) |
| Weeks 9 and 10 | Claims analytics agent | [Coding problem 6: SQL](coding/06_claims_sql/README.md), [design drill 2: appeal agent](system-design/02-appeal-agent.md) |
| Week 11 | Practice engagement: prepare the readout | [Role-play 5: the CFO readout](role-plays/scenarios.md#5-the-cfo-readout) |
| Week 12 | "Run one mock FDE interview loop with a peer" | The [mock loop](schedule.md#the-week-12-mock-loop) |
| Weeks 13 to 18 | The depth unit | [Coding problems 7 to 11](coding/README.md), one a week except week 16 |
| After week 18 | The capstone months | The [take-home](take-home/README.md), the rest of the decomposition drills, redo your weakest round |

## Rules

- Everything here is fictional or synthetic: Kestrel Valley Health, Alder Creek Primary Care, Larkspur Outfitters, their people, payers, patients and numbers, and the payer criteria in the take-home.
- The prompts and problems were written for this kit. Where one resembles a reported interview question, the page says so and links the source; none is a copy of a real question.
- Interview formats change and differ by team. Confirm the rounds and the AI rules with your recruiter before every loop.
- Keep employer and customer data out of this repo, including in story bank entries. Write the real details in your own notes and keep only what's safe to share here.
