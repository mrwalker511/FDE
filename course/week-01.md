# Week 1: Baseline and a tour of Mython

*[Course home](README.md) · Unit 1: Foundations · Mon, Dec 28 to Sun, Jan 3 · [Before you start](00-before-you-start.md) · Next: [Week 2](week-02.md)*

## This week

You find out where you really stand, and you learn Mython, your own Python toolkit, well enough to explain it to a new teammate. Every later project imports Mython, so an honest baseline of it now saves you from building on something you haven't checked.

By Sunday you'll have:

- A self-assessment with one line of evidence per skill, and your two focus areas.
- Mython's baseline: what passes, what fails, and its test coverage, recorded from a fresh clone.
- A one-page "how Mython works" note for a teammate.

## Lesson: what the job is, and how to read code you didn't just write

### The job in one sentence

Top FDE teams want a production-grade engineer who can run discovery, ship an LLM system on the customer's own infrastructure, prove it works with evals, and turn the one-off into something reusable. That sentence, from the [FDE plan](../docs/fde-plan.md#what-the-best-fde-teams-expect-right-now), is the spine of this course. Each unit trains one part of it:

| Part of the job | Where the course trains it |
|---|---|
| Run discovery | Your deployment at work, every week, with the [discovery kit](../discovery/README.md) |
| Ship an LLM system | Every project, ending with a deploy in week 11 |
| Prove it works with evals | Weeks 3 and 4, then every project after |
| Make the one-off reusable | Mython, which every project imports and grows |

The Pragmatic Engineer's report on FDE teams puts the evals point bluntly: OpenAI calls a project successful when it's in production and holding its eval scores ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)). Keep that definition of done in mind all 12 weeks.

### Evidence, not feelings

A self-assessment is only useful if it's honest. The plan's rule is simple: no evidence means the score is a 2 at most. "I know SQL" is a feeling. "I built the claims dashboard my VP uses every Monday" is evidence. Write the evidence first, then pick the score that it supports.

You'll re-score your two lowest areas at each checkpoint (Jan 24, Feb 21, Mar 21). Picking two areas, not five, keeps the 10 hours focused.

### Reading an unfamiliar codebase

On a customer engagement, your first week is mostly reading: their pipelines, their APIs, their half-finished scripts. Mython is a safe place to practice, because it's yours and because it's grown since you last looked at it closely. As of its last update on Nov 18, 2026, it has configuration, logging and tracing, a multi-provider LLM client, an evals module, an MCP server, data connectors, a pipeline engine, an API framework and the `fde new` project generator.

Use the same four steps on any codebase:

1. **Run it before you read it.** Install it and run the tests. What passes tells you what the authors trusted; what fails tells you where to look first. Record the numbers, because they're your baseline.
2. **Read the tests before the code.** Tests are executable examples. They show how each module is meant to be called and which edge cases someone cared about.
3. **Trace one real path end to end.** Pick one command and follow it through every file it touches. You'll learn more from one full path than from skimming twenty files.
4. **Write it down for someone else.** If you can't explain a module in three sentences, you don't understand it yet. The note you write this week is also the start of Mython's onboarding docs.

### Worked example: tracing `fde eval run` through Mython

Here is step 3 done once, on the path that matters most for weeks 3 and 4. Open these files in Mython as you read.

1. **The command.** `fde eval run myproject.evals:SUITE --threshold 0.8` is defined in `src/fde/utils/cli.py` as `eval_run`. It splits the argument on the colon, imports `myproject.evals`, and checks that `SUITE` is an `EvalSuite`.
2. **The suite.** `src/fde/evals/case.py` defines `EvalCase` (an input, an optional expected output, metadata and an ID) and `EvalSuite` (a name, a list of cases and an optional system prompt). Cases live in Python code, not in a data file.
3. **The run.** `EvalRunner.run` in `src/fde/evals/runner.py` sends every case to the LLM client, at most five at a time, and times each call.
4. **The scoring.** Each scorer in `src/fde/evals/scorers.py` returns a number from 0.0 to 1.0. The built-in ones are `ExactMatch`, `Contains`, `Regex` and `LLMJudge`. A case passes when the average of its scores is at or above the threshold.
5. **The gate.** The CLI prints a table and exits with code 1 when the pass rate is below the threshold, which is what lets CI block a bad change.

Three things to notice for later, because week 4 builds on them:

- The CLI only offers the `contains` and `exact` scorers; `Regex` and `LLMJudge` are used from Python.
- `LLMJudge` asks for a graded score from 0.0 to 1.0, and returns 0.5 when it can't read the reply.
- There's no loader for a JSONL file of cases, and no check of the judge against your own labels.

None of these are bugs. They're the gaps between a general eval framework and the proof a billing manager will want, and closing them is project 2.

## Build

Project page: [1. Mython](../projects/01-mython-v0.1/README.md)

- [ ] Fill in the plan's [self-assessment](../docs/fde-plan.md#self-assessment) with evidence and pick your two lowest areas.
- [ ] Clone Mython into a fresh folder, run `make dev` and `make check`, and record the baseline in your notes: tests passed and failed, coverage, ruff and mypy results, and anything that needed a manual step.
- [ ] Trace two more paths the way the worked example does: loading config (`fde.config`) and one LLM call (`fde.llm`). Then write a one-page "how Mython works" note for a new teammate: what each core module does, how to run it, and one thing you'd change.
- [ ] Start the field notes log: one entry every Friday from now on.

## At work

Pick the workflow for your deployment and book the first observed session.

Use the discovery kit's [observed session questions](../discovery/interview-guide.md#2-end-users-the-people-who-do-the-work) to prepare, and skim the ten-day [workflow](../discovery/workflow.md) so you know what the next two weeks look like.

## Practice rep

Read the [loop overview](../interview-prep/loop-overview.md), then do [coding problem 1](../interview-prep/coding/01_lru_cache/README.md), stages 1 and 2, timed. Write version 1 of your [two-minute story](../interview-prep/behavioral/story-bank.md#your-two-minute-story). Details are in the [interview prep schedule](../interview-prep/schedule.md).

## Self-check

Try each question before you open the answer.

1. Your self-assessment says "SQL: 4" with the evidence "comfortable with joins". What's wrong with it?

    <details><summary>Answer</summary>

    The evidence is a feeling, not something someone could check. A 4 means you do it routinely and others ask you for help. Evidence would be a query or dashboard people rely on. Without it, the plan caps the score at 2.

    </details>

2. Why run Mython's tests before reading its code?

    <details><summary>Answer</summary>

    The results tell you what works today and where to look first, and they give you a baseline to compare against after you change things. Reading first gives you opinions; running first gives you facts.

    </details>

3. In Mython's evals, a case has two scorers: `Contains` returns 1.0 and `LLMJudge` returns 0.5. With a threshold of 0.8, does the case pass?

    <details><summary>Answer</summary>

    No. The runner averages the scores: (1.0 + 0.5) / 2 = 0.75, which is below 0.8. Notice that 0.5 is also what the judge returns when it can't parse its own reply, which is one reason week 4 moves to binary checks reported one by one.

    </details>

4. What makes `fde eval run` usable as a CI gate?

    <details><summary>Answer</summary>

    It exits with code 1 when the pass rate is below the threshold. CI treats a non-zero exit as a failure, so a change that drops the score can't merge.

    </details>

5. Name the four parts of the FDE job this course trains, and the one that defines "done".

    <details><summary>Answer</summary>

    Run discovery, ship an LLM system on the customer's infrastructure, prove it works with evals, and make the one-off reusable. Evals define done: in production and holding its eval scores.

    </details>

## Done when

- Your self-assessment has evidence on every line and two focus areas circled.
- Mython's baseline is written down, including anything that failed.
- Your "how Mython works" note exists, and a teammate could follow it.
- Your first field note is written.

Next: [Week 2: make Mython installable by someone else](week-02.md)
