# Week 9: Text-to-SQL and a fair baseline

*[Course home](README.md) · Unit 3: Agents · Mon, Feb 22 to Sun, Feb 28 · Previous: [Week 8](week-08.md) · Next: [Week 10](week-10.md)*

## This week

A health plan's revenue cycle director waits a week for an analyst to answer one-off questions. Over the next two weeks you build an agent that writes and runs SQL, shows its work, and says plainly when the data can't answer. This week you build everything the agent will be judged against: the data, the documentation it reads, the gold questions, and a simple baseline it has to beat.

By Sunday you'll have:

- One DE-SynPUF sample in DuckDB, with documented views and a data dictionary.
- 30 gold questions with SQL you wrote, and 10 questions the agent should refuse.
- A one-shot text-to-SQL baseline with no tools.

## Lesson: the agent is only as good as what it's measured against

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
def normalize(rows, ordered=False, places=2):
    """Turn a result set into something comparable."""
    out = [
        tuple(round(v, places) if isinstance(v, float) else v for v in row)
        for row in rows
    ]
    return out if ordered else sorted(out, key=repr)

def results_match(expected, actual, ordered=False):
    return normalize(expected, ordered) == normalize(actual, ordered)
```

For question 12, pass `ordered=True`, because "top five" has an order. For "how many beneficiaries had a stroke diagnosis in 2009?", the result is one number and order doesn't matter.

Say the baseline scores 17 of 30 (57%). Read its 13 failures before building anything: if most use the wrong date column, that's a dictionary fix that will help the agent too. Write down which failures a loop could fix (it could see a SQL error and retry; it could look at a column's values first) and which it couldn't (an ambiguous question). That list is your prediction for next week.

## Build

Project page: [5. Claims agent](../projects/05-claims-analytics-agent/README.md)

- [ ] Load one DE-SynPUF sample into DuckDB, with documented views and a data dictionary.
- [ ] Write 30 gold questions with SQL, and 10 questions the agent should refuse.
- [ ] Record a one-shot text-to-SQL baseline with no tools.

## At work

Deploy with logs, cost tracking and a rollback plan. Write the rollback steps down and try them once before you need them.

## Practice rep

[Coding problem 6: SQL over claims](../interview-prep/coding/06_claims_sql/README.md), then [design drill 2: the appeal agent](../interview-prep/system-design/02-appeal-agent.md). Story bank: your dashboard story.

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

## Done when

- The views and data dictionary exist, and two gold answers are checked by hand against raw files.
- 30 gold questions and 10 refusal cases are saved with their expected results.
- The baseline score is recorded, with its failures read and grouped.

Next: [Week 10: agent loops and guardrails](week-10.md)
