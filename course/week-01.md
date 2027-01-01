# Week 1: Baseline and a tour of the toolkit

*[Course home](README.md) · Unit 1: Foundations · Mon, Dec 28 to Sun, Jan 3 · [Setup details](00-before-you-start.md) · Next: [Week 2](week-02.md)*

**Goal:** know where you stand, and know the course toolkit well enough to explain it to a new teammate. Next week it becomes your own starter kit.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-what-the-job-is-and-how-to-read-code-you-didnt-just-write) below.  
  **Done when:** you can say in one sentence what an FDE does, and name the four steps for reading a codebase.

- [ ] **2. Fill in your self-assessment** (medium)  
  Copy the table from the [FDE plan's self-assessment](../docs/fde-plan.md#self-assessment) into `~/fde-notes/self-assessment.md`. Score each row 1 to 5 and write one line of evidence. No evidence means a score of 2 at most.  
  **Done when:** every row has a score and evidence, and your two lowest areas are written at the top as your focus areas.

- [ ] **3. Start your field notes** (short)  
  Paste this into `~/fde-notes/field-notes.md`. You'll add one entry at the end of every week.

  ```markdown
  ## Week 1, Friday Jan 1
  - What broke:
  - What the customer really needed:
  - What I could reuse:
  ```

  **Done when:** the file exists with this week's heading.

### Part 2: build

- [ ] **4. Record the toolkit's baseline from a fresh copy** (medium)  
  Copy the toolkit into a new folder, the way a teammate would get it, and save the output:

  ```bash
  mkdir -p ~/code/toolkit-fresh
  git -C ~/code/FDE archive HEAD:toolkit | tar -x -C ~/code/toolkit-fresh
  cd ~/code/toolkit-fresh && make install
  make check 2>&1 | tee ~/fde-notes/toolkit-baseline.txt
  ```

  `git archive` copies only the files in Git, so nothing from your own setup comes along.  
  **Done when:** `toolkit-baseline.txt` holds the test count, any failures, and the `TOTAL` coverage line, and you've written at the top of it any step that needed a manual fix.

- [ ] **5. Read the tests for the Claude client, the dataset and the scorers** (medium)  
  Open `tests/test_llm.py`, `tests/test_dataset.py` and `tests/test_scorers.py` in `toolkit-fresh`.  
  **Done when:** you've written three things the tests taught you about how each module is meant to be used.

### Part 3: the main build

- [ ] **6. Trace `fdekit eval run` through the code** (medium)  
  Follow the [worked example](#worked-example-tracing-fdekit-eval-run-through-the-toolkit) with each file open.  
  **Done when:** you can draw the five steps (command, cases, run, scoring, gate) from memory.

- [ ] **7. Trace one Claude call and one MCP tool call** (long)  
  Claude: `src/fdekit/llm.py`, starting at `ClaudeClient.complete()`. MCP: `src/fdekit/mcp_server/server.py`, from `main()` to the `validate_npi` tool in `npi.py`.  
  **Done when:** your notes say, for each path, which files and functions it touches and in what order, and where the cost of a Claude call is worked out.

- [ ] **8. Write "how the toolkit works"** (long)  
  In `~/fde-notes/how-the-toolkit-works.md`, write one short paragraph per piece (evals, the Claude client, the MCP server, deploy, the engagement templates): what it does, how to run it, and one thing you'd change.  
  **Done when:** it fits on one page, and a teammate could copy the toolkit and run its tests using only this note.

### TypeScript track

The [TypeScript track](typescript/README.md) runs alongside the Python work. This week: set up, and learn where TypeScript differs from Python.

- [ ] **9. Read module TS1** (medium)  
  Read [TS1: TypeScript for Python developers](typescript/ts1-for-python-developers.md), including its worked example.  
  **Done when:** you can name the four differences it covers (types are erased, `unknown` over `any`, structural typing, Promises start at once) and answer its self-check.

- [ ] **10. Check that the TypeScript toolkit runs** (short)  
  This is [setup step 4](../README.md#start-here); if it passed this week, tick this box. Otherwise run:

  ```bash
  cd ~/code/FDE/toolkit-ts && npm ci && npm run check && npm run eval
  ```

  **Done when:** the tests pass and the eval prints `93.8% (15/16) (PASS)`, the same number as the Python toolkit.

- [ ] **11. Drill 1, stages 1 and 2** (medium)  
  Do [drill 1](../interview-prep/coding-ts/01_parse_events/README.md) without a timer, with AI off:

  ```bash
  cd ~/code/FDE/interview-prep/coding-ts && npm ci && npx vitest run 01_parse_events -t "stage1|stage2"
  ```

  **Done when:** both stages pass and `npm run typecheck` is clean.

### Practice engagement

Every week has one step of a practice engagement with [Kestrel Valley Health](../discovery/mock-customer/README.md), a fictional health system, so you rehearse the customer half of the job alongside the builds. You play the forward deployed engineer; Claude, or a friend, plays the customer. Keep your engagement notes in `~/fde-notes/kestrel/`. If you have a real deployment at work, you can run these steps there instead, keeping its details out of every repo.

- [ ] **12. Read the brief and the first three conversations** (medium)  
  Read the [brief and the cast](../discovery/mock-customer/README.md), write your one-sentence hypothesis (the problem, what it costs, the fix) in `~/fde-notes/kestrel/hypothesis.md`, then read the [session notes](../discovery/mock-customer/session-notes.md) from Dana, Rosa and Kevin, and Priya. Don't open the worked example yet.  
  **Done when:** your hypothesis is saved, with one line under it on what the session notes changed.

### Wrap-up

- [ ] **13. Review the week:** answer the [self-check](#self-check), write this week's field note, and tick the boxes above.  
  **Done when:** you got at least 4 of 5 self-check questions right, or reread the parts you missed.

### Optional: interview rep

- [ ] **14.** Read the [loop overview](../interview-prep/loop-overview.md), then do [coding problem 1](../interview-prep/coding/01_lru_cache/README.md), stages 1 and 2, timed:

  ```bash
  cd ~/code/FDE/interview-prep/coding && uv run --with pytest pytest 01_lru_cache -k "stage1 or stage2"
  ```

  Then write version 1 of your [two-minute story](../interview-prep/behavioral/story-bank.md#your-two-minute-story).  
  **Done when:** stages 1 and 2 pass and the story is written.

### Bash track

- [ ] **Module B1: the terminal, files and help** (short to medium)  
  Read [module B1](bash/b1-terminal-files-help.md), try its commands, then do its exercise in `toolkit-bash`. It starts from zero, so if the terminal is new to you, do it before the rest of this week. The [Bash track](bash/README.md) runs at its own pace: it can move a week or two later, and you can skip a module whose self-check and exercise you can already do without reading it.

  ```bash
  cd ~/code/FDE/toolkit-bash && ./run-tests.sh 01_explore
  ```

  **Done when:** `./run-tests.sh 01_explore` prints `7 passed, 0 failed` and you've answered the module's self-check.

## Lesson: what the job is, and how to read code you didn't just write

*Background for the steps above. Read it in step 1.*

### The job in one sentence

Top FDE teams want a production-grade engineer who can run discovery, ship an LLM system on the customer's own infrastructure, prove it works with evals, and turn the one-off into something reusable. That sentence, from the [FDE plan](../docs/fde-plan.md#what-the-best-fde-teams-expect-right-now), is the spine of this course. Each unit trains one part of it:

| Part of the job | Where the course trains it |
|---|---|
| Run discovery | The practice engagement, every week, with the [discovery kit](../discovery/README.md) |
| Ship an LLM system | Every project, ending with a deploy in week 11 |
| Prove it works with evals | Weeks 3 and 4, then every project after |
| Make the one-off reusable | Your starter kit, which every project starts from and grows |

The Pragmatic Engineer's report on FDE teams puts the evals point bluntly: OpenAI's head of forward deployed engineering counts a project as delivered when it's in production and holding its eval scores ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)). Keep that definition of done in mind all 12 weeks.

### Evidence, not feelings

A self-assessment is only useful if it's honest. The plan's rule is simple: no evidence means the score is a 2 at most. "I know SQL" is a feeling. "I built the claims dashboard my VP uses every Monday" is evidence. Write the evidence first, then pick the score that it supports.

You'll re-score your two lowest areas at each checkpoint (Jan 24, Feb 21, Mar 21 and May 2). Picking two areas, not five, keeps your effort focused.

### Reading an unfamiliar codebase

On a customer engagement, your first week is mostly reading: their pipelines, their APIs, their half-finished scripts. The course [toolkit](../toolkit/README.md) is a safe place to practice, because it's small, tested and someone else wrote it. It has an eval harness, a Claude client, an MCP server skeleton, deploy pieces, engagement templates and a worked example. Next week you copy it into a repo of your own, and every project after that starts from your copy.

Use the same four steps on any codebase:

1. **Run it before you read it.** Install it and run the tests. What passes tells you what the authors trusted; what fails tells you where to look first. Record the numbers, because they're your baseline.
2. **Read the tests before the code.** Tests are executable examples. They show how each module is meant to be called and which edge cases someone cared about.
3. **Trace one real path end to end.** Pick one command and follow it through every file it touches. You'll learn more from one full path than from skimming twenty files.
4. **Write it down for someone else.** If you can't explain a module in three sentences, you don't understand it yet. The note you write this week is also the start of your starter kit's onboarding docs.

### Worked example: tracing `fdekit eval run` through the toolkit

Here is step 3 done once, on the path that matters most for weeks 3 and 4. Open these files in `toolkit-fresh` as you read.

1. **The command.** `pyproject.toml` maps the `fdekit` command to `main` in `src/fdekit/cli.py`. For `fdekit eval run --dataset ... --target file.py:func --scorer exact_match --threshold 0.8`, `main` hands the arguments to `_eval_run`, which loads the cases, the target and the scorers. A bad argument stops here with exit code 2.
2. **The cases.** `load_cases` in `src/fdekit/evals/dataset.py` reads a JSONL file, one case per line, into `Case` objects (an ID, an input, an expected output, tags and a split). `--split test` keeps only the held-out cases. The target is any Python function that takes a case's input and returns an output; `load_target` in `cli.py` imports it from the file.
3. **The run.** `run_eval` in `src/fdekit/evals/runner.py` calls the target on every case, four at a time by default, and times each call. A target that raises becomes a failed case with its error saved, not a crashed run. Every result is written to `runs/<timestamp>-<name>.jsonl`.
4. **The scoring.** Each scorer in `src/fdekit/evals/scorers.py` returns a `Score`: a name, pass or fail, and a short reason. A case passes only when the target ran and every scorer passed.
5. **The gate.** `build_report` in `src/fdekit/evals/report.py` counts the pass rate, the pass rate per scorer and per tag, cost and median latency. The CLI prints the table and exits with code 1 when the pass rate is below the threshold, which is what lets CI block a bad change.

Three things to notice for later, because weeks 3 and 4 build on them:

- Scores are pass or fail, never averaged, so the report can say which check failed and how often.
- `llm_judge` asks a model for PASS or FAIL on one criterion, and counts a reply it can't read as a fail.
- `judge_alignment` exists to check a judge against your own labels, but nothing yet makes a confusion matrix or checks that a label is one of the allowed values.

In week 3 you write `load_cases` yourself from its tests, and in week 4 you write a label check and `judge_alignment`, then add the confusion matrix. Writing each piece once is how you'll know what to change when a customer's data doesn't fit it.

## Self-check

Try each question before you open the answer.

1. Your self-assessment says "SQL: 4" with the evidence "comfortable with joins". What's wrong with it?

    <details><summary>Answer</summary>

    The evidence is a feeling, not something someone could check. A 4 means you do it routinely and others ask you for help. Evidence would be a query or dashboard people rely on. Without it, the plan caps the score at 2.

    </details>

2. Why run the toolkit's tests before reading its code?

    <details><summary>Answer</summary>

    The results tell you what works today and where to look first, and they give you a baseline to compare against after you change things. Reading first gives you opinions; running first gives you facts.

    </details>

3. A case has two scorers: `field_match:label` passes and `llm_judge` fails. Does the case pass, and what does the report show?

    <details><summary>Answer</summary>

    No. A case passes only when every scorer passes. The report still shows each scorer's own pass rate, so you can see that the label was right and the explanation failed the judge. An average would have hidden which one broke.

    </details>

4. What makes `fdekit eval run` usable as a CI gate?

    <details><summary>Answer</summary>

    It exits with code 1 when the pass rate is below the threshold. CI treats a non-zero exit as a failure, so a change that drops the score can't merge.

    </details>

5. Name the four parts of the FDE job this course trains, and the one that defines "done".

    <details><summary>Answer</summary>

    Run discovery, ship an LLM system on the customer's infrastructure, prove it works with evals, and make the one-off reusable. Evals define done: in production and holding its eval scores.

    </details>

Next: [Week 2: your own starter kit, installable by someone else](week-02.md)
