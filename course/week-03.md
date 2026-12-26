# Week 3: Error analysis before metrics

*[Course home](README.md) · Unit 1: Foundations · Mon, Jan 11 to Sun, Jan 17 · Previous: [Week 2](week-02.md) · Next: [Week 4](week-04.md)*

## This week

You start project 2: proving that a denial-letter classifier is ready for a billing team. You build the dataset, run the classifier, and read its outputs until you know how it fails, before you write a single check. This is the step most teams skip and the one that decides whether their evals mean anything.

By Sunday you'll have:

- 100 synthetic denial letters you've labeled yourself, with 30 held out.
- A written list of failure categories, drawn from at least 30 raw outputs.
- Mython's evals reading cases from a JSONL file with dev and test splits.

## Lesson: look at the data first

### Why not start with a metric?

It's tempting to pick a score, such as accuracy or a "helpfulness" rating, and start improving it. The [AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/) by Hamel Husain and Shreya Shankar answers whether generic, off-the-shelf metrics are enough with a flat "No": they "create false confidence", and good scores on them "don't mean your system works." A metric only helps once you know which failures matter for this customer. You find that out by reading outputs.

### The method: open coding, then axial coding

The FAQ borrows two terms from qualitative research:

1. **Open coding:** read each output (a "trace": the input, the output, and anything in between) and write a short, free-form note about anything wrong. Don't sort yet. "Called it eligibility, letter says out of network." "Explanation invents a policy number."
2. **Axial coding:** group the notes into a **failure taxonomy**, a short list of named categories with a count for each. The FAQ calls this "the most important step," because the categories become your checks.

**How many to read:** the FAQ suggests annotating at least 30 traces yourself and reviewing at least 100, and stopping when "new traces stop revealing failure modes or changing existing ones." That stopping point is called saturation. This week you read at least 30 and keep going until you hit it.

### Fix the obvious before you measure it

Some failures are just a missing instruction: the prompt never listed "out of network" as a reason, so the model never picks it. Fix those in the prompt right away. The FAQ's advice is to focus automated evaluators on failures that persist after fixing your prompts, and to build expensive evaluators only for problems you'll iterate on repeatedly. Checks are for the failures you can't fix with one sentence.

### Synthetic data that covers the space

You can't use real denial letters, so you'll generate them. Random generation gives you 100 letters that all look alike. Instead, build a grid of **dimensions** and generate across it:

| Dimension | Values |
|---|---|
| Denial reason (the label) | missing documentation, not medically necessary, wrong code, out of network, eligibility, other |
| Payer type | commercial, Medicare Advantage, Medicaid |
| Specialty | orthopedics, cardiology, imaging, behavioral health |
| Letter style | terse form letter, long narrative, two reasons mentioned, reason buried at the end |

Then **read and label every letter yourself.** The generator's intended label is a guess; the letter it wrote is the truth. Letters that turn out ambiguous are valuable: they're the cases a billing team argues about.

### Hold out a test set, and don't peek

Split the letters into a **dev set** (70) that you look at while improving the prompt, and a **test set** (30) that you score only to report results. If you read the test set while tuning, its score stops measuring how the classifier does on letters it hasn't seen. Mark the split in the data file so the code enforces it.

### Worked example: from notes to a taxonomy

Here are open codes from eight dev-set outputs (fictional letters):

| Letter | True label | Model said | Open code |
|---|---|---|---|
| d-004 | out of network | eligibility | Confused "not covered under this plan" with eligibility |
| d-011 | wrong code | wrong code | Right label; explanation quotes a CPT code not in the letter |
| d-017 | missing documentation | not medically necessary | Letter mentions both; picked the second one mentioned |
| d-023 | other | missing documentation | Letter is a duplicate-claim denial; no "duplicate" option |
| d-031 | eligibility | eligibility | Correct |
| d-038 | not medically necessary | not medically necessary | Explanation paraphrases instead of quoting |
| d-042 | out of network | eligibility | Same confusion as d-004 |
| d-049 | wrong code | wrong code | Output wrapped JSON in a sentence; parser failed |

Grouped into categories:

| Category | Count | What you'll do |
|---|---|---|
| Out of network read as eligibility | 2 | Prompt fix first: define both reasons with an example of each. Check again after. |
| Two reasons in one letter | 1 | Decide the rule with the "customer" (first-listed? primary?), add it to the prompt and to your labels |
| Explanation not grounded in the letter (invented or paraphrased quote) | 2 | Persistent and subjective: a candidate for an LLM judge next week |
| Output format broken | 1 | Code check: valid JSON, label from the allowed list |
| Missing category ("duplicate") | 1 | A scoping question, not a model bug: ask whether "other" is acceptable |

Notice that only some categories become automated checks, and one is a question for the customer. Error analysis finds scoping gaps as often as model bugs.

## Build

Project page: [2. Mython evals](../projects/02-mython-evals/README.md)

- [ ] Read the [AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/).
- [ ] Generate and label 100 synthetic denial letters, and hold out 30.
- [ ] Read at least 30 raw outputs and write down failure categories before writing any checks. Keep reading until new outputs stop showing new kinds of failure.
- [ ] Add a JSONL case loader with dev and test splits to Mython's `fde.evals`, porting the toolkit's [`load_cases`](../toolkit/src/fdekit/evals/dataset.py), so the letters live in a data file instead of in Python code.

## At work

Get the scoping doc agreed and start the prototype.

The discovery [workflow, steps 7 to 10](../discovery/workflow.md#7-pick-the-slice), covers picking the slice and getting sign-off. Use the [metrics worksheet](../discovery/templates/metrics-worksheet.md) to agree what "done" means before you build.

## Practice rep

[Coding problem 2: the paginated client](../interview-prep/coding/02_paginated_client/README.md). Story bank: your negotiation story.

## Self-check

1. Your teammate wants to start by scoring every output 1 to 5 for "quality". What do you suggest instead, and why?

    <details><summary>Answer</summary>

    Read outputs first and build a failure taxonomy, then write a binary check for each failure that matters. A general quality score doesn't tell you what's broken, and generic metrics give false confidence.

    </details>

2. What's the difference between open coding and axial coding?

    <details><summary>Answer</summary>

    Open coding is writing a free-form note about each trace without sorting. Axial coding is grouping those notes into named failure categories with counts. The categories become your checks.

    </details>

3. You've read 45 outputs. The last 15 showed no new kinds of failure. Keep going or stop?

    <details><summary>Answer</summary>

    You've likely reached saturation for now, so you can move on to building checks. Come back to reading whenever you change the prompt or the model, because new failures can appear.

    </details>

4. Why label the generated letters yourself instead of trusting the generator's intended label?

    <details><summary>Answer</summary>

    The generator may not write what it was asked to. The letter as written is the truth. Reading also surfaces ambiguous letters, which are the cases the customer cares about most.

    </details>

5. Halfway through tuning, you look at five test-set failures to get ideas. What did that cost you?

    <details><summary>Answer</summary>

    The test set is no longer unseen, so its score now overstates how the classifier does on new letters. Either set those five aside as dev cases and report on the remaining 25, or create a fresh test set.

    </details>

## Done when

- 100 letters are labeled, and the 30 test letters are marked in the data file.
- Your failure taxonomy has names and counts, and you've fixed the obvious prompt gaps.
- `fde.evals` loads the letters from JSONL and can run on the dev or test split alone.

Next: [Week 4: checks, judges and proof](week-04.md)
