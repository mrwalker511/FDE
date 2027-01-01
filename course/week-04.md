# Week 4: Checks, judges and proof

*[Course home](README.md) · Unit 1: Foundations · Mon, Jan 18 to Sun, Jan 24 · Previous: [Week 3](week-03.md) · Next: [Week 5](week-05.md)*

**Goal:** a before-and-after score for the classifier, measured with checks and a judge you've proven agrees with you. This is one of the fullest weeks.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-binary-checks-judges-you-can-trust-and-numbers-that-hold-up) below.  
  **Done when:** you can compute TPR and TNR from a 2-by-2 table without looking.

- [ ] **2. Write the label check and add it to the project** (medium)  
  You need three code checks: the output is valid JSON, the label is one of the six allowed values, and the label matches `expected`. The kit's [scorers](../toolkit/src/fdekit/evals/scorers.py) already have `json_valid` and `field_match`. Write the third in the [checks exercise](../toolkit/exercises/checks/checks.py):

  ```bash
  cd ~/code/FDE/toolkit && uv run pytest exercises/checks -k label
  ```

  Then add your `label_allowed` to `src/fdekit/evals/scorers.py` in `~/code/denials_eval`, register it under the name `label_allowed` by adding `"label_allowed": label_allowed(REASONS)` to `_SIMPLE`, with `REASONS` the six labels, and copy its tests into `tests/`.  
  **Done when:** the 10 label tests pass, and `make check` passes in `denials_eval` with the check and its tests.

### Part 2: build

- [ ] **3. Write a pass or fail judge** (long)  
  The kit's `llm_judge` takes a client and one criterion, and puts the criterion straight into its prompt. Write the criterion for "the explanation quotes the denial reason from the letter": define pass and fail, and include one example of each. Save it as `CRITERION` in `judge.py` at the top of the project, then try it:

  ```python
  from fdekit.evals import llm_judge
  from fdekit.llm import ClaudeClient
  from judge import CRITERION

  judge = llm_judge(ClaudeClient(effort="low"), CRITERION, name="quotes_reason")
  # judge(case, output) returns a Score with passed and a one-sentence reason
  ```

  **Done when:** the judge returns pass or fail, with a reason, on five sample outputs.

### Part 3: the main build

- [ ] **4. Grade 30 explanations yourself** (medium)  
  Mark each pass or fail in `data/judge_labels.jsonl`. Use 10 to tune the judge prompt (your train and dev labels, in the lesson's terms) and keep 20 aside as test labels. Put at least 10 failures in those 20, since TPR is measured on them; grade outputs from a weaker prompt if you need more failures.  
  **Done when:** 30 labels saved, 20 of them untouched.

- [ ] **5. Measure the judge** (medium)  
  Write `judge_alignment` in the [checks exercise](../toolkit/exercises/checks/checks.py) (`uv run pytest exercises/checks -k alignment`), compare it with the kit's, then run the kit's `fdekit.evals.judge_alignment` on the 20 labels you kept aside.  
  **Done when:** the 4 alignment tests pass, and TPR and TNR are both at least 90%. If not, tighten the prompt using only the 10 tuning labels and measure again. If you read the judge's misses among the 20, those labels are no longer unseen: move them to tuning and grade replacements.

- [ ] **6. Record the baseline** (short)  
  Run all checks and the judge on the 30 test letters once.  
  **Done when:** the baseline scores are in the project README.

- [ ] **7. Improve the prompt** (long)  
  Change one thing at a time and rerun the dev set. Keep a change only if the score goes up. Stop after several changes in a row don't help.  
  **Done when:** your last few changes stopped helping.

- [ ] **8. Final score, one command, release** (short)  
  Score the test set once, make one command (such as `make eval`) rebuild every number, add the confusion matrix to the report, and tag a release of the project. If you improved a piece of the kit along the way, such as `label_allowed`, copy it back to `~/code/fde-starter` and tag a new kit release too.  
  **Done when:** the README shows baseline and final scores, the confusion matrix and cost per 100 letters, all rebuilt by one command.

- [ ] **9. Draft write-up 1** (medium): how you'd prove a classifier is ready for a billing team.

### TypeScript track

This week's module checks data at the boundary and runs project 2's eval in TypeScript, so you can show both harnesses give the same answer.

- [ ] **10. Read module TS3 and run its worked example** (medium)  
  Read [TS3: data at the boundary, and the eval gate](typescript/ts3-boundary-and-evals.md), then replay the Python toolkit's trace in TypeScript as its worked example shows.  
  **Done when:** both harnesses print `93.8% (15/16)` and list the same failing case.

- [ ] **11. Add a TypeScript folder to project 2** (short)

  ```bash
  ~/code/FDE/toolkit-ts/scripts/new-ts-project.sh ~/code/denials_eval/ts
  cd ~/code/denials_eval/ts && npm ci && npm run check
  ```

  **Done when:** `npm run check` passes in the new folder.

- [ ] **12. Port your label check** (medium)  
  In `ts/src/evals/scorers.ts`, add `labelAllowed`: the output's `label` field is one of the six allowed values. Register it in `getScorer` as `label_allowed`, and add tests for an allowed label, a made-up one and output that isn't JSON. `json_valid` and `field_match` are already there.  
  **Done when:** `npm run check` passes with the new tests.

- [ ] **13. Prove the two evals agree** (medium)  
  Save your step 8 test-set run as JSONL with `case_id` and `output` on each line (the format the toolkit's traces use), then rescore it in TypeScript with the same three checks:

  ```bash
  cd ~/code/denials_eval/ts
  node src/evals/cli.ts --dataset ../data/letters.jsonl --split test --replay ../runs/<your trace>.jsonl \
    --scorer json_valid --scorer label_allowed --scorer field_match:label
  ```

  Use your own paths for the dataset and the trace.  
  **Done when:** every case passes or fails the same way in both reports, and the README says so. If one differs, find the scorer bug and add that case to its tests.

### Practice engagement

- [ ] **14. Compare with the worked example and score yourself** (medium)  
  Now open the [worked example](../discovery/mock-customer/worked-example/README.md) and set it beside your map, risk log, metrics worksheet and scoping doc. Score the [self-check](../discovery/mock-customer/README.md#self-check).  
  **Done when:** your score is written in `~/fde-notes/kestrel/`, with one fix to your scoping doc for each point you missed.

### Wrap-up and checkpoint

- [ ] **15. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 3](week-03.md#self-check) and one from [week 1](week-01.md#self-check) without looking.  
  **Done when:** you got at least 4 of 5 self-check questions right, or reread the parts you missed.
- [ ] **16. Checkpoint, Sunday Jan 24:** re-score your two focus areas in `~/fde-notes/self-assessment.md` with evidence.

### Optional: interview rep

- [ ] **17.** [Coding problem 5](../interview-prep/coding/05_debug_tally/README.md), then [design drill 3: evals for clinical summaries](../interview-prep/system-design/03-evals-clinical-summaries.md), cold. Story bank: your project 2 story.

### Bash track

- [ ] **Module B4: tests, branches, loops and exit status** (medium)  
  Read [module B4](bash/b4-tests-loops-exit-status.md), try its commands, then do its exercise in `toolkit-bash`. The [Bash track](bash/README.md) runs at its own pace: it can move a week or two later, and you can skip a module whose self-check and exercise you can already do without reading it.

  ```bash
  cd ~/code/FDE/toolkit-bash && ./run-tests.sh 04_gate
  ```

  **Done when:** `./run-tests.sh 04_gate` prints `12 passed, 0 failed` and you've answered the module's self-check.

## Lesson: binary checks, judges you can trust, and numbers that hold up

*Background for the steps above. Read it in step 1.*

### One check per failure, pass or fail

Each failure category from week 3 becomes one check that returns pass or fail. The [AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/) argues for binary labels because they "force clearer thinking and more consistent labeling," while the middle points of a 1 to 5 scale are subjective and drift between graders. A pass rate per check also tells you what to fix; an average of mixed scores doesn't.

Write **code checks** first, for anything a program can decide: the output is valid JSON, the label is one of the six allowed values, the label matches the expected one. They're free, fast and never wrong about what they test.

Use an **LLM judge** only for what code can't decide, such as "the explanation quotes the denial reason from the letter." Give the judge one criterion, a definition of pass and fail, and a few labeled examples, and ask for a pass or fail answer. The kit's [`llm_judge`](../toolkit/src/fdekit/evals/scorers.py) does exactly this: it asks for PASS or FAIL on the first line, then one sentence of reasoning, and counts any other reply as a fail, so a broken judge can't quietly pass outputs.

### A judge is a model, so test it

A judge you haven't checked is just a second model you're trusting blindly. Check it against labels you wrote yourself, and report two numbers, not one:

- **True positive rate (TPR):** of the outputs you marked as failures, the share the judge also failed. The FAQ notes this is also called recall: it's how many real failures the judge catches.
- **True negative rate (TNR):** of the outputs you marked as passes, the share the judge also passed.

Why not just percent agreement? Because when most outputs are good, a judge that passes everything agrees with you most of the time and catches nothing.

Treat your labels like any dataset. The FAQ suggests splitting them into train, dev and test sets: draw the judge prompt's few-shot examples from train, tune the prompt against dev, and score test once at the end. Labels you looked at while writing the prompt can't tell you how the judge does on new outputs.

### Hill-climbing, and when to stop

With checks and a baseline in place, improve the prompt one change at a time and rerun the dev set after each change. Keep a change only if the score goes up. Stop when several changes in a row don't help; that's the point of diminishing returns. Then score the test set once and report it.

Make one command rebuild every number in your README: the dataset load, every check, the judge, and the report. If a number can't be rebuilt, a skeptical customer is right not to trust it.

### What the report shows

A billing manager wants to know three things: how often it's right, where it's wrong, and what it costs. So the report has:

- **Pass rate per check** on the test set, baseline and final.
- **A confusion matrix:** rows are the true labels, columns are the predicted labels, and each cell counts letters. The off-diagonal cells show which reasons get mixed up.
- **Cost per 100 letters**, from the token counts your LLM client already logs.

### Worked example: is this judge good enough?

You hand-grade 30 explanations for "quotes the denial reason from the letter" and run the judge on the same 30. Fail is the positive class, because catching failures is the judge's job.

| | You: fail | You: pass |
|---|---|---|
| **Judge: fail** | 9 | 2 |
| **Judge: pass** | 3 | 16 |

- You marked 12 failures (9 + 3). The judge caught 9. **TPR = 9 / 12 = 75%.**
- You marked 18 passes (2 + 16). The judge passed 16. **TNR = 16 / 18 = 89%.**
- Percent agreement is (9 + 16) / 30 = 83%, which sounds fine and hides the problem.

The target in project 2 is at least 90% on both, so this judge isn't ready. Read the three failures it passed. Say all three paraphrase the letter accurately without quoting it. The criterion is ambiguous: does an accurate paraphrase count as quoting? Decide with the "customer" (here: quoting means at least one phrase copied word for word), rewrite the judge prompt with that definition and one example of each, rerun on your dev labels, and only then score the test labels again.

Now a confusion matrix for the classifier itself, on 30 test letters (only the busy rows shown):

| True \ Predicted | Out of network | Eligibility | Other columns |
|---|---|---|---|
| **Out of network** | 3 | 2 | 0 |
| **Eligibility** | 0 | 5 | 0 |

Two of five out-of-network letters were called eligibility. That's the same confusion you found in week 3, still there after your prompt fix, so it earns a place in your write-up's "what's next" section.

## Self-check

1. A judge has 95% agreement with your 40 labels. Your labels contain 2 failures. Is it a good judge?

    <details><summary>Answer</summary>

    You can't tell. A judge that passes everything would score 38 / 40 = 95% agreement here. Compute TPR on the 2 failures and TNR on the 38 passes. You also need more failures: 2 is far too few to measure TPR. Label more failing outputs until you have at least 10.

    </details>

2. Which of these should be a code check, and which a judge: label is one of six values; explanation is polite; output is valid JSON; explanation quotes the letter?

    <details><summary>Answer</summary>

    Code: the allowed label and valid JSON. Judge: quoting the letter, unless you define it as an exact substring match, in which case code can check it. Politeness probably isn't a failure category for this customer at all; only check what your error analysis found.

    </details>

3. Your judge's TPR is 75%. What do you do first?

    <details><summary>Answer</summary>

    Read the failures it missed and look for a pattern, often an ambiguous criterion. Tighten the definition with the customer, update the prompt with examples, rerun on dev labels, then re-measure on test labels you haven't used.

    </details>

4. Why report a confusion matrix instead of only overall accuracy?

    <details><summary>Answer</summary>

    It shows which labels get confused with which, so you know what to fix and the customer knows which mistakes to expect. Overall accuracy can look fine while one important reason is mostly wrong.

    </details>

5. Five prompt changes in a row haven't raised the dev score. What now?

    <details><summary>Answer</summary>

    Stop tuning, score the test set once, and report it. Further gains need a different approach (more examples, a better model, a rule for ambiguous letters), which belongs in "what's next."

    </details>

Next: [Week 5: tools, agents and MCP](week-05.md)
