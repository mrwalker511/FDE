# TypeScript coding drills

*Part of the [interview prep kit](../README.md)* · [Python coding set](../coding/README.md) · [TypeScript track](../../course/typescript/README.md)

Four drills with stage-by-stage tests and reference answers, for the parts of TypeScript an FDE uses most: checking untrusted data, async code against flaky APIs, and finding the bugs that only Promises cause. Two are twins of Python problems, so you can compare how the same design reads in both languages. Every dataset is synthetic.

| # | Drill | As a timed round | Skills | Python twin |
|---|---|---|---|---|
| 1 | [Parse claim events from an untrusted feed](01_parse_events/README.md) | About 40 min | `unknown`, narrowing, discriminated unions, exhaustive `switch` | |
| 2 | [A cache that keeps changing](02_cache/README.md) | About 45 min | Generics, `Map` order, injected clock, one load per key | [Problem 1](../coding/01_lru_cache/README.md) |
| 3 | [Fetch every page from a flaky API](03_paginated_client/README.md) | About 45 min | `async`/`await`, error classes, retries, async generators | [Problem 2](../coding/02_paginated_client/README.md) |
| 4 | [Debug the weekly denial report](04_debug_async/README.md) | About 30 min | `forEach` with `async`, float money, swallowed errors, races | [Problem 5](../coding/05_debug_tally/README.md) |

The times are how long the real rounds tend to run, so practice against them once you're comfortable. While you're learning, take as long as you need.

## Setup

You need Node 24.12 or newer (the course uses Node 26, see [setup](../../README.md#start-here)).

```bash
cd interview-prep/coding-ts
npm ci
npx vitest run 01_parse_events -t stage1
```

Your code goes in each drill's own file, which starts as stubs, so every test fails until you write it. To check the tests against the reference answers:

```bash
npm run test:solutions   # all 49 should pass
npm run typecheck        # the stubs and solutions both type-check
```

## How to practice

The same rules as the [Python set](../coding/README.md#how-to-practice): timer on and AI off for a mock round, read only the stage you're on, talk out loud, run the tests before you say done, then compare with the reference and redo the drill from scratch a week later. Redoing it after a gap is [spaced practice](../../course/how-this-course-teaches.md#2-spaced-review), and it's where most of the gain comes from.

Score each attempt with the [Python set's rubric](../coding/README.md#rubric).
