# Week 4: Checks, judges and proof

*[Course home](README.md) · Unit 1: Foundations · Mon, Jan 18 to Sun, Jan 24 · Previous: [Week 3](week-03.md) · Next: [Week 5](week-05.md)*

**Goal:** a before-and-after score for the classifier, measured with checks and a judge you've proven agrees with you. This is one of the fullest weeks.

**Time:** about 10 hours (two 2-hour weeknights and one 6-hour weekend block), plus an optional 90-minute interview rep.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here-about-1-hour): `~/code/FDE`, `~/code/Mython` and `~/fde-notes`.

### Weeknight 1 (2 hours)

- [ ] **1. Read the lesson** (30 min)  
  Read the [lesson](#lesson-binary-checks-judges-you-can-trust-and-numbers-that-hold-up) below.  
  **Done when:** you can compute TPR and TNR from a 2-by-2 table without looking.

- [ ] **2. Add the code checks to Mython's evals** (90 min)  
  Add three binary checks, with tests: the output is valid JSON, the label is one of the six allowed values, and the label matches `expected`. Port from the toolkit's `json_valid` and `field_match` [scorers](../toolkit/src/fdekit/evals/scorers.py).  
  **Done when:** `make check` passes in Mython with the new tests.

### Weeknight 2 (2 hours)

- [ ] **3. Add a pass or fail judge** (2 hours)  
  Port the toolkit's `llm_judge` into Mython and write a judge prompt for one criterion: "the explanation quotes the denial reason from the letter." Define pass and fail, and include one example of each.  
  **Done when:** the judge returns pass or fail on five sample outputs.

### Weekend (6 hours)

- [ ] **4. Grade 30 explanations yourself** (60 min)  
  Mark each pass or fail in `data/judge_labels.jsonl`. Include at least 10 failures. Use 10 to tune the judge prompt and keep 20 aside.  
  **Done when:** 30 labels saved, 20 of them untouched.

- [ ] **5. Measure the judge** (60 min)  
  Port the toolkit's `judge_alignment` into Mython and run it on the 20 labels you kept aside.  
  **Done when:** TPR and TNR are both at least 90%. If not, read the misses, tighten the prompt using the 10 tuning labels, and measure again.

- [ ] **6. Record the baseline** (30 min)  
  Run all checks and the judge on the 30 test letters once.  
  **Done when:** the baseline scores are in the project README.

- [ ] **7. Improve the prompt** (2 hours)  
  Change one thing at a time and rerun the dev set. Keep a change only if the score goes up. Stop after several changes in a row don't help.  
  **Done when:** your last few changes stopped helping.

- [ ] **8. Final score, one command, release** (30 min)  
  Score the test set once, make one command (such as `make eval`) rebuild every number, and tag a Mython release.  
  **Done when:** the README shows baseline and final scores, the confusion matrix and cost per 100 letters, all rebuilt by one command.

- [ ] **9. Draft write-up 1** (60 min): how you'd prove a classifier is ready for a billing team. Move this to next week if you're over time.

### At work

- [ ] **10. Get the prototype in front of users and start its eval set.** Read outputs before writing checks, as you did this week.

### Friday and Sunday (30 minutes)

- [ ] **11. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes.
- [ ] **12. Checkpoint, Sunday Jan 24:** re-score your two focus areas in `~/fde-notes/self-assessment.md` with evidence.

### Optional: interview rep (90 minutes)

- [ ] **13.** [Coding problem 5](../interview-prep/coding/05_debug_tally/README.md) (30 min), then [design drill 3: evals for clinical summaries](../interview-prep/system-design/03-evals-clinical-summaries.md), cold. Story bank: your project 2 story.

## Lesson: binary checks, judges you can trust, and numbers that hold up

*Background for the steps above. Read it in step 1.*

### One check per failure, pass or fail

Each failure category from week 3 becomes one check that returns pass or fail. The [AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/) argues for binary labels because they "force clearer thinking and more consistent labeling," while the middle points of a 1 to 5 scale are subjective and drift between graders. A pass rate per check also tells you what to fix; an average of mixed scores doesn't.

Write **code checks** first, for anything a program can decide: the output is valid JSON, the label is one of the six allowed values, the label matches the expected one. They're free, fast and never wrong about what they test.

Use an **LLM judge** only for what code can't decide, such as "the explanation quotes the denial reason from the letter." Give the judge one criterion, a definition of pass and fail, and a few labeled examples, and ask for a pass or fail answer. Mython's existing `LLMJudge` asks for a graded score from 0.0 to 1.0; this week you add a one-criterion pass or fail judge next to it, ported from the toolkit's [`llm_judge`](../toolkit/src/fdekit/evals/scorers.py).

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
