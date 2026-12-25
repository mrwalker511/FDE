# Problem 5: debug the weekly denial report

*Part of the [coding set](../README.md)* · 30 minutes · Resembles the reported Palantir re-engineering round (a double-counting bug in a tally) and the debugging part of OpenAI's coding rounds.

A billing team says this week's denial numbers look wrong: Payer A's denial rate came out at 100%, and "None" showed up as a top denial reason. A teammate wrote `tally.py`. The tests in this folder describe what it should do.

```bash
pytest 05_debug_tally
```

## The task

1. **Read before you run.** Spend five minutes reading `tally.py` and say out loud what each function does and where you'd expect trouble.
2. **Run the tests** and read the failures.
3. **Fix the bugs** with the smallest change that makes each test pass. There's more than one bug.
4. **For each fix, say in one sentence** what was wrong, how you know your fix is right, and what number in the billing team's report it would have changed.
5. **Name anything that looked wrong but wasn't**, and why you left it.

Don't rewrite the module. In a real engagement, a rewrite of someone else's code during an incident creates new bugs and a hard review.

## What the interviewer is watching

- Did you form a guess from reading before running anything?
- Did you separate real bugs from code that's just unusual?
- Did you check each fix against the test, not just "it runs"?
- Could you explain the impact in the customer's terms: "Payer A's rate was overstated because claims with two denied lines counted twice"?

Reference answer and the list of bugs: `../solutions/tally.py`. Don't open it until you've written your own list.
