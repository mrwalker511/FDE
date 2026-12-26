# Week 4: Checks, judges and proof

*[Course home](README.md) · Unit 1: Foundations · Mon, Jan 18 to Sun, Jan 24 · Previous: [Week 3](week-03.md) · Next: [Week 5](week-05.md)*

## This week

You turn last week's failure categories into checks, prove that your LLM judge agrees with you, record a baseline, and improve the classifier until the score stops rising. At the end you can show a billing manager a before-and-after table and say exactly how you measured it. This is one of the fullest weeks; use the slip rule if you need it, but don't cut the judge check.

By Sunday you'll have:

- Binary code checks and a binary LLM judge in Mython's evals.
- The judge's true positive and true negative rates, measured on your own labels.
- A held-out baseline, a final score, and a tagged Mython release.
- A first draft of write-up 1.

Checkpoint on Sunday, Jan 24: re-score your two focus areas with evidence.

## Lesson: binary checks, judges you can trust, and numbers that hold up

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

## Build

Project page: [2. Mython evals](../projects/02-mython-evals/README.md)

- [ ] Add binary code checks (valid JSON, an allowed label, the label matches) and a binary LLM judge for "the explanation quotes the denial reason from the letter", then record the held-out baseline.
- [ ] Hand-grade 30 explanations, at least 10 of them failures, add a judge alignment function to `fde.evals` (port the toolkit's `judge_alignment`), and confirm the judge catches at least 90% of your failures and passes at least 90% of your passes.
- [ ] Improve the prompt until the score stops rising, make one command rebuild every number, and tag a Mython release.
- [ ] Draft write-up 1: how you'd prove a classifier is ready for a billing team.

## At work

Get the prototype in front of users within a week of scoping, and start its eval set.

Use what you learned this week on the real thing: read outputs before writing checks. The toolkit's [success metrics template](../toolkit/templates/engagement/success-metrics.md) records the targets you agreed.

## Practice rep

[Coding problem 5: the debugging round](../interview-prep/coding/05_debug_tally/README.md) (30 minutes), then [design drill 3: evals for clinical summaries](../interview-prep/system-design/03-evals-clinical-summaries.md), cold. Story bank: your project 2 story.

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

## Done when

- Baseline and final test-set scores are in project 2's README, with the confusion matrix and cost per 100 letters.
- The judge's TPR and TNR are each at least 90% on labels you didn't use while writing its prompt.
- One command rebuilds every number, and Mython has a new tag.
- Write-up 1 has a draft.

Next: [Week 5: tools, agents and MCP](week-05.md)
