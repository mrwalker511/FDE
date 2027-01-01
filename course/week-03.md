# Week 3: Error analysis before metrics

*[Course home](README.md) · Unit 1: Foundations · Mon, Jan 11 to Sun, Jan 17 · Previous: [Week 2](week-02.md) · Next: [Week 4](week-04.md)*

**Goal:** 100 labeled denial letters, a written list of how the classifier fails, and a case loader you wrote yourself.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson and the evals FAQ** (medium)  
  Read the [lesson](#lesson-look-at-the-data-first) below, then the [AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/).  
  **Done when:** you can explain open coding, axial coding and saturation in one sentence each.

- [ ] **2. Create the project from your starter kit** (short)  
  Use the script you tested last week:

  ```bash
  ~/code/fde-starter/scripts/new-engagement.sh ~/code/denials_eval "Specialty clinic billing"
  cd ~/code/denials_eval && make install && make check
  ```

  **Done when:** `make check` passes in `denials_eval`.

### Part 2: build

- [ ] **3. Generate 100 synthetic letters** (long)  
  Build the grid from the lesson (reason, payer type, specialty, letter style). It has 288 cells, so pick 100 combinations that use every value of every dimension several times, and have Claude write one letter per combination. Save one JSON object per line in `data/letters.jsonl`:

  ```json
  {"id": "d-001", "input": "<the letter>", "expected": "out_of_network", "tags": ["cardiology", "medicaid"], "split": "dev"}
  ```

  Mark 70 letters `"split": "dev"` and 30 `"split": "test"`, spread across reasons.  
  **Done when:** `wc -l data/letters.jsonl` prints 100 and `grep -c '"split": "test"' data/letters.jsonl` prints 30.

### Part 3: the main build

- [ ] **4. Label every letter yourself** (long)  
  Read each letter and set `expected` to the reason the letter actually gives. Tag unclear letters `"ambiguous"`.  
  **Done when:** you've read all 100 and fixed every label the generator got wrong.

- [ ] **5. Run the classifier and read the outputs** (long)  
  Copy `claude_classify` from `examples/denials/target.py` into `classifier.py` at the top of the project, and change it to return the model's whole JSON reply: the label and an explanation that quotes the letter. Run it on the dev set only:

  ```bash
  uv run fdekit eval run --dataset data/letters.jsonl --target classifier.py:claude_classify \
    --scorer json_valid --scorer field_match:label --split dev --name dev-v1
  ```

  Every output is in the newest file in `runs/`. Write a one-line note on each wrong or odd output (open coding), then group the notes into named categories with counts (axial coding) in `notes/error-analysis.md`. Keep reading past 30 until new outputs stop showing new failures.  
  **Done when:** you have a table of failure categories with counts, like the [worked example](#worked-example-from-notes-to-a-taxonomy).

- [ ] **6. Fix the obvious prompt gaps** (short)  
  For categories caused by a missing instruction, fix the prompt now.  
  **Done when:** each category is marked "fixed in prompt", "needs a check" or "question for the customer".

- [ ] **7. Write the case loader yourself** (medium)  
  Open the [load_cases exercise](../toolkit/exercises/load_cases/load_cases.py), read its docstring, and write `load_cases` until its tests pass. Then compare it with the kit's own [`load_cases`](../toolkit/src/fdekit/evals/dataset.py), which your project uses, and check your data with it:

  ```bash
  cd ~/code/FDE/toolkit && uv run pytest exercises/load_cases
  cd ~/code/denials_eval
  uv run python -c "from fdekit.evals import load_cases as l; print(len(l('data/letters.jsonl', split='dev')), len(l('data/letters.jsonl', split='test')))"
  ```

  **Done when:** all 10 tests pass, the last command prints `70 30`, and your field notes say one thing the kit's version does that yours didn't, or the other way round.

### Practice engagement

- [ ] **8. Finish the interviews and get the scope agreed** (long)  
  Run the two remaining interviews as role-plays, [Tom Okafor](../discovery/mock-customer/personas.md) (data owner) and [Janet Liu](../discovery/mock-customer/personas.md) (privacy officer), and add what you learn to map 1 and the risk log. Pick the slice with [workflow steps 7 to 10](../discovery/workflow.md#7-pick-the-slice), then draft the [metrics worksheet](../discovery/templates/metrics-worksheet.md) and a one-page [scoping doc](../toolkit/templates/engagement/scoping.md). Last, role-play Dana Whitfield reviewing the scope: paste the role-play prompt with Dana's name, and tell Claude you're there to get her sign-off on the attached scope.  
  **Done when:** the scoping doc is in `~/fde-notes/kestrel/`, with Dana's agreement or a note on what she pushed back on and how you changed the scope.

### Wrap-up

- [ ] **9. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 2](week-02.md#self-check) without looking.  
  **Done when:** you got at least 4 of 5 self-check questions right, or reread the parts you missed.

### Optional: interview rep

- [ ] **10.** [Coding problem 2: the paginated client](../interview-prep/coding/02_paginated_client/README.md). Story bank: your negotiation story. Or, for TypeScript, [drill 1](../interview-prep/coding-ts/01_parse_events/README.md) stages 3 and 4.

### Bash track

- [ ] **Module B3: variables, quoting and expansion** (medium)  
  Read [module B3](bash/b3-variables-quoting.md), try its commands, then do its exercise in `toolkit-bash`. The [Bash track](bash/README.md) runs at its own pace: it can move a week or two later, and you can skip a module whose self-check and exercise you can already do without reading it.

  ```bash
  cd ~/code/FDE/toolkit-bash && ./run-tests.sh 03_names
  ```

  **Done when:** `./run-tests.sh 03_names` prints `12 passed, 0 failed` and you've answered the module's self-check.

## Lesson: look at the data first

*Background for the steps above. Read it in step 1.*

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

Next: [Week 4: checks, judges and proof](week-04.md)
