# Drill 4: debug the weekly denial report

*Part of the [TypeScript drills](../README.md)* · About 30 minutes as a timed round · Skills: Promises, `forEach` and `async`, floating-point money, swallowed errors ([TS1](../../../course/typescript/ts1-for-python-developers.md#promises-start-at-once)) · The TypeScript twin of [Python problem 5](../../coding/05_debug_tally/README.md)

The billing team says this week's report shows zero denials, and last week's, when it showed anything, had totals off by a cent. A teammate wrote `report.ts`. The tests describe what it should do.

```bash
npx vitest run 04_debug_async
```

## The task

1. **Read before you run.** Spend five minutes on `report.ts` and say out loud where you expect trouble.
2. **Run the tests** and read the failures.
3. **Fix the bugs** with the smallest change that makes each test pass. There are four. One only shows up after you fix another.
4. **For each fix, say in one sentence** what was wrong and what number in the billing team's report it changed.
5. **Name one line that looks odd but is fine**, and why you left it.

Don't rewrite the module.

## What the interviewer is watching

- Did you spot from reading that `forEach` doesn't wait for an `async` callback?
- Did you explain the cent errors in terms of floating point, and fix them by rounding to whole cents, not by formatting?
- Did you notice that an empty `catch` turned a failed load into a silently smaller total?
- After fixing the first bug, did you see why the `seen` check now lets duplicates through (both copies pass it before either finishes loading)?

Reference answer, with each fix marked: `../solutions/report.ts`.
