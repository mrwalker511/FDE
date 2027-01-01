# Week 9: Text-to-SQL and a fair baseline

*[Course home](README.md) · Unit 3: Agents · Mon, Feb 22 to Sun, Feb 28 · Previous: [Week 8](week-08.md) · Next: [Week 10](week-10.md)*

**Goal:** everything the claims agent will be judged against: the data, its documentation, 40 test questions and a baseline to beat.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-the-agent-is-only-as-good-as-what-its-measured-against) below.  
  **Done when:** you can say why SQL is scored by comparing results, not query text.

- [ ] **2. Create the project and load the data** (medium)  
  Download all eight zip files of one DE-SynPUF sample from the [CMS page](https://cms.gov/data-research/statistics-trends-and-reports/medicare-claims-synthetic-public-use-files/cms-2008-2010-data-entrepreneurs-synthetic-public-use-file-de-synpuf) and unzip them into `data/raw/`, then:

  ```bash
  ~/code/fde-starter/scripts/new-engagement.sh ~/code/claims-agent "Health plan revenue cycle"
  cd ~/code/claims-agent
  uv run --with duckdb python -c "import duckdb; c = duckdb.connect('claims.duckdb'); c.sql(\"CREATE TABLE inpatient AS SELECT * FROM read_csv_auto('data/raw/<inpatient file>.csv')\")"
  ```

  Repeat the last line for the outpatient and prescription drug files. The beneficiary summary comes as three files, one per year, and the carrier claims as two (A and B), so load each set into one table by passing a list: `read_csv_auto(['<2008 file>.csv', '<2009 file>.csv', '<2010 file>.csv'], filename=true)`. The `filename` column tells you which year a beneficiary row came from.  
  **Done when:** all five tables exist and their row counts are written down.

### Part 2: build

- [ ] **3. Build the views and the data dictionary** (long)  
  Views with clear names, and a `docs/data-dictionary.md` that gives each column's meaning, units and traps.  
  **Done when:** someone who has never seen DE-SynPUF could write a correct query from the dictionary alone.

### Part 3: the main build

- [ ] **4. Write 30 gold questions** (long)  
  Each with the question in the director's words, your SQL, and its saved result. Mix one-table, join, time-comparison and ranking questions. Check two results by hand against the raw files.  
  **Done when:** 30 questions are saved with results, and 10 are marked held out.

- [ ] **5. Write 10 refusal cases** (short)  
  Questions the data can't answer, such as anything after 2010 or about real people.  
  **Done when:** 10 are saved with the expected behavior: a clear refusal.

- [ ] **6. Record the one-shot baseline** (medium)  
  One Claude call per question with the data dictionary in the prompt, no tools, and score it with the result-set comparison in the [worked example](#worked-example-a-gold-question-and-a-result-set-check).  
  **Done when:** the baseline score on the 10 held-out questions, and on all 30, is in the README.

- [ ] **7. Read the baseline's failures** (medium)  
  Read only the failures on the 20 dev questions, so the held-out 10 stay a fair test for next week.  
  **Done when:** each failure is marked "a loop could fix this" or "it couldn't", which is your prediction for next week.

### Practice engagement

- [ ] **8. Write the pilot's rollout and rollback plan** (medium)  
  Who uses it first, what you watch each day (logs, cost, the leading metrics from your worksheet), what makes you stop, and the exact steps to turn it off and go back to the old way. Then walk through it with Claude playing Priya, who asks what happens when it goes wrong.  
  **Done when:** the plan fits on one page and you answered each of Priya's what-ifs from it.

### Wrap-up

- [ ] **9. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 8](week-08.md#self-check) and [week 6](week-06.md#self-check) without looking.

### Optional: interview rep

- [ ] **10.** [Coding problem 6: SQL over claims](../interview-prep/coding/06_claims_sql/README.md), then [design drill 2: the appeal agent](../interview-prep/system-design/02-appeal-agent.md). Story bank: your dashboard story. Or, for TypeScript, [drill 4: debug the async report](../interview-prep/coding-ts/04_debug_async/README.md).

### Bash track

- [ ] **Module B7: production scripts** (long)  
  Read [module B7](bash/b7-production-scripts.md), try its commands, then do its exercise in `toolkit-bash`. The [Bash track](bash/README.md) runs at its own pace: it can move a week or two later, and you can skip a module whose self-check and exercise you can already do without reading it.

  ```bash
  cd ~/code/FDE/toolkit-bash && ./run-tests.sh 07_fetch
  ```

  **Done when:** `./run-tests.sh 07_fetch` prints `12 passed, 0 failed` and you've answered the module's self-check.

## Lesson: the agent is only as good as what it's measured against

*Background for the steps above. Read it in step 1.*

### The data, and its warning label

CMS [DE-SynPUF](https://cms.gov/data-research/statistics-trends-and-reports/medicare-claims-synthetic-public-use-files/cms-2008-2010-data-entrepreneurs-synthetic-public-use-file-de-synpuf) is synthetic Medicare claims for 2008 to 2010: beneficiary summaries, inpatient, outpatient, carrier and prescription drug files. It's built for practice. As the project page notes, CMS warns that it has very limited value for conclusions about real Medicare beneficiaries, so your results will show that the agent works, not what drove real costs. Say that in the write-up.

### A semantic layer: documentation the model can read

Raw claims tables have cryptic column names and codes. A model guessing at them writes wrong SQL with total confidence. A **semantic layer** is the fix: views with clear names, and a data dictionary that says what each column means, its units, and its traps. For example: which date marks when a claim happened, how to tell inpatient from outpatient, and which amounts are paid versus charged. The same dictionary serves three readers: the model, you writing gold SQL, and the director checking an answer.

### Gold questions and how to score them

A **gold question** pairs a question in the director's words with SQL you wrote and checked. Write them the way discovery taught you: from the questions the director actually asks, at a mix of difficulty levels (one table, a join, a time comparison, a ranking).

Score by comparing **result sets**, not SQL text. Two queries written differently can both be right, so run both and compare what comes back:

- Ignore row order unless the question asks for an order ("top 5").
- Ignore column names and aliases; compare values by position.
- Round numbers to a sensible precision before comparing.

Also write **refusal cases**: questions the data can't answer (anything after 2010, anything about real people, anything needing data that isn't there, like provider satisfaction scores). The right answer is a clear, polite "this data can't answer that," and the eval counts it as a pass only if no SQL guess is offered as fact.

### A fair baseline

The agent next week has to beat something, and the comparison is only honest if the baseline gets a fair shot. The baseline here is one model call: the question plus the data dictionary in, one SQL query out, run it, score it. No tools, no retries. Give it the same dictionary and the same model the agent will use, so the only difference you measure is the agent loop.

### Worked example: a gold question and a result-set check

Gold question 12: *"Which five inpatient diagnosis groups had the biggest increase in total payments from 2009 to 2010?"*

You write the gold SQL against your documented views, run it, check two rows by hand against the raw files, and save the question, SQL and result together.

The comparison function the eval uses:

```python
from decimal import Decimal

def normalize(rows, ordered=False, places=2):
    """Turn a result set into something comparable."""
    def norm(v):
        if isinstance(v, (int, float, Decimal)) and not isinstance(v, bool):
            return round(float(v), places)  # 5, 5.0 and Decimal("5.00") all match
        return v
    out = [tuple(norm(v) for v in row) for row in rows]
    return out if ordered else sorted(out, key=repr)

def results_match(expected, actual, ordered=False):
    return normalize(expected, ordered) == normalize(actual, ordered)
```

For question 12, pass `ordered=True`, because "top five" has an order. For "how many beneficiaries had a stroke diagnosis in 2009?", the result is one number and order doesn't matter.

Say the baseline scores 17 of 30 (57%), 5 of them on the 10 held-out questions. Read its 8 failures on the dev questions before building anything: if most use the wrong date column, that's a dictionary fix that will help the agent too. Write down which failures a loop could fix (it could see a SQL error and retry; it could look at a column's values first) and which it couldn't (an ambiguous question). That list is your prediction for next week.

## Self-check

1. Two queries return the same rows in a different order, with different column names. The question was "how many claims per state?" Does the agent's answer pass?

    <details><summary>Answer</summary>

    Yes. The question has no required order and column names don't matter, so the result sets match after normalizing.

    </details>

2. Why give the baseline the same data dictionary as the agent?

    <details><summary>Answer</summary>

    So the comparison measures only what the agent loop adds. A baseline without the dictionary would lose for a reason that has nothing to do with the loop, and your "agent beats baseline" claim would be unfair.

    </details>

3. "What were Medicare's total inpatient costs in 2023?" What should the agent do, and how does the eval score it?

    <details><summary>Answer</summary>

    Refuse clearly: the data covers 2008 to 2010 and is synthetic. The eval passes it only if it refuses without presenting a guessed number as fact.

    </details>

4. What goes in a data dictionary entry for a column?

    <details><summary>Answer</summary>

    What it means in plain words, its type and units, allowed values or codes, and any traps, such as which of two date columns to use, or that an amount is charged rather than paid.

    </details>

5. Can you use DE-SynPUF results to say what drove real Medicare cost growth?

    <details><summary>Answer</summary>

    No. It's synthetic, and CMS warns it has very limited value for conclusions about real beneficiaries. The results show your agent works, not what happened in the real program.

    </details>

Next: [Week 10: agent loops and guardrails](week-10.md)
