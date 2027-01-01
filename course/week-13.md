# Week 13: SQL in depth

*[Course home](README.md) · Unit 5: Depth · Mon, Mar 22 to Sun, Mar 28 · Previous: [Week 12](week-12.md) · Next: [Week 14](week-14.md)*

**Goal:** window functions you can write without looking them up, and query plans you can read, applied to the claims agent from project 5.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-window-functions-and-query-plans) below.  
  **Done when:** you can say what a window's partition, order and frame each do, and what `EXPLAIN ANALYZE` adds to `EXPLAIN`.

- [ ] **2. Do coding problem 7** (medium)  
  Work through [problem 7: window functions and a query plan](../interview-prep/coding/07_sql_windows/README.md), one question at a time:

  ```bash
  cd ~/code/FDE/interview-prep/coding
  uv run --with pytest pytest 07_sql_windows
  ```

  **Done when:** all five tests pass, and you can explain why `RANK()` and `DENSE_RANK()` differ on Riverside's three $150 claims.

### Part 2: build

- [ ] **3. Read the plans of the claims agent's slowest questions** (medium)  
  In your [project 5](../projects/05-claims-analytics-agent/README.md) repo, time each gold question's reference SQL and pick the three slowest. Run each under `EXPLAIN ANALYZE` and save the plans to `docs/plans/`. In Postgres 17 or older, write `EXPLAIN (ANALYZE, BUFFERS)`; Postgres 18 and later include buffers with `ANALYZE` on their own. Write one line per plan: the step that took the most time, and whether its estimated rows were close to the actual rows.  
  **Done when:** three plans are saved, each with its one-line reading.

### Part 3: the main build

- [ ] **4. Speed one up, and prove it** (long)  
  For the slowest question, make one change the plan points to: an index whose leading column is the one tested for equality, a rewrite that filters before a join, or a `WHERE` the planner can use. Re-run `EXPLAIN ANALYZE` three times before and after, and keep the median.  
  If project 5 runs on DuckDB, read its [indexing guide](https://duckdb.org/docs/1.5/guides/performance/indexing) first: DuckDB keeps min-max zonemaps on its own, and its explicit indexes only help highly selective lookups, so a rewrite or a sort order is the likelier fix.  
  **Done when:** project 5's README has a before-and-after row for that question, the result set is unchanged, and the eval still passes.

- [ ] **5. Add three window-function questions to the gold set** (medium)  
  Write three new gold questions that need a window function, such as "each payer's denied dollars by month, with the change from the month before", "the top two denial reasons per provider, ties included", and "each payer's share of all denied dollars". Write the reference SQL yourself, check five rows of each answer by hand, then run the agent on them.  
  **Done when:** the three questions are in the gold set, and the README's eval table counts them, pass or fail.

### Practice engagement

- [ ] **6. Ask Tom about the slow reports** (short)  
  Role-play [Tom Okafor](../discovery/mock-customer/personas.md) with the [role-play prompt](../discovery/mock-customer/README.md#role-play-with-claude): ask how fresh the reporting data is, which report people complain about, and what it runs on. Use this week's lesson to plan what you'd look for in that query's plan.  
  **Done when:** your field note names the slow report and the first thing you'd check in its plan, in a sentence each.

### Wrap-up

- [ ] **7. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 12](week-12.md#self-check) and [week 10](week-10.md#self-check) without looking.

### Optional: interview rep

- [ ] **8.** Redo [coding problem 6](../interview-prep/coding/06_claims_sql/README.md) from scratch, timed at 45 minutes, without looking at your first answer.

### Bash track

- [ ] **Module B9: the capstone preflight** (long)  
  Read [module B9](bash/b9-capstone-preflight.md), try its commands, then do its exercise in `toolkit-bash`. It has its own steps, including one practice engagement step with Priya. The [Bash track](bash/README.md) runs at its own pace: it can move a week or two later, and you can skip a module whose self-check and exercise you can already do without reading it.

  ```bash
  cd ~/code/FDE/toolkit-bash && ./run-tests.sh 09_preflight
  ```

  **Done when:** `./run-tests.sh 09_preflight` prints `13 passed, 0 failed` and every **Done when** on the module page is true.

## Lesson: window functions and query plans

*Background for the steps above. Read it in step 1.*

### What a window function is

A window function computes a value for each row from a set of related rows, without collapsing them the way `GROUP BY` does. Every window has three parts, written inside `OVER (...)`:

- **`PARTITION BY`** splits the rows into groups. The function starts over in each one.
- **`ORDER BY`** sorts the rows inside each partition. Ranking functions and running totals need it.
- **The frame** says which rows around the current one the function can see, such as `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW` for a three-row moving window.

The trap is the default frame. With an `ORDER BY` and no frame clause, SQLite and Postgres both use `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` ([SQLite](https://www.sqlite.org/windowfunctions.html), [Postgres](https://www.postgresql.org/docs/current/sql-expressions.html#SYNTAX-WINDOW-FUNCTIONS)). `RANGE` treats rows that tie on the order key as one step, so two claims on the same day get the same running total. When you mean "this row and every row before it", write `ROWS` and say so.

### The four shapes interviewers ask for

| Ask | Shape |
|---|---|
| Running total | `SUM(x) OVER (PARTITION BY g ORDER BY t ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)` |
| Top N per group | `ROW_NUMBER()`, `RANK()` or `DENSE_RANK()` in a CTE, then filter on it |
| Change from the last period | `x - LAG(x) OVER (ORDER BY period)` |
| Share of the total | `SUM(x) / SUM(SUM(x)) OVER ()`, because windows run after `GROUP BY` |

"Top N per group" hides a question you should ask out loud: what happens with ties? `ROW_NUMBER()` breaks them arbitrarily unless you add a tiebreaker, `RANK()` leaves a gap after a tie (1, 2, 2, 4), and `DENSE_RANK()` doesn't (1, 2, 2, 3). Which one is right is a business decision.

### Reading a plan

A query plan is the database's recipe for your query. `EXPLAIN` shows the plan it would use, with the planner's estimates: in Postgres, the estimated cost, the estimated number of rows, and their average width ([Postgres: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)). `EXPLAIN ANALYZE` runs the query and adds what really happened: actual time, actual rows and the number of loops. Because it runs the statement, wrap an `INSERT`, `UPDATE` or `DELETE` in `BEGIN` and `ROLLBACK` before you analyze it, as the same page says. `BUFFERS` adds how many data blocks were found in Postgres's cache (hit) and how many had to be read from outside it; since Postgres 18 it comes with `ANALYZE` by default ([Postgres: EXPLAIN](https://www.postgresql.org/docs/current/sql-explain.html)). DuckDB's `EXPLAIN ANALYZE` also runs the query, and shows each operator's time with its estimated and actual row counts ([DuckDB](https://duckdb.org/docs/1.5/guides/meta/explain_analyze)).

Three things to look for, in order:

1. **Where the time went.** Find the step with the largest actual time. That's the only step worth changing.
2. **Estimates against actuals.** When the estimated rows are far from the actual rows, the planner chose its plan for a table that doesn't exist. Stale statistics (fixed with `ANALYZE` in Postgres) are a common cause.
3. **Full scans and sorts.** A full scan of a big table to find a few rows, or a sort the index could have avoided, are the usual fixes.

### Index column order

An index on two columns is sorted by the first, then the second. The Postgres docs give the rule: a multicolumn index is most efficient with conditions on its leading columns, and equality conditions on the leading columns plus a range condition on the next one are what narrow the scan ([Postgres](https://www.postgresql.org/docs/current/indexes-multicolumn.html)). So for `WHERE payer = ? AND service_date BETWEEN ? AND ?`, index `(payer, service_date)`, not `(service_date, payer)`. Every index also slows every write to the table, so add one only when a plan shows it pays.

### Worked example: proving an index helps

This is question 5 of coding problem 7, run on Python's built-in SQLite. The query finds payer A's February claims, in date order:

```sql
SELECT claim_id, amount FROM claims
WHERE payer = 'A' AND service_date BETWEEN '2027-02-01' AND '2027-02-28'
ORDER BY service_date;
```

With no index, `EXPLAIN QUERY PLAN` reads every row and then sorts:

```text
SCAN claims
USE TEMP B-TREE FOR ORDER BY
```

An index on `payer` alone finds payer A's rows but still sorts them:

```text
SEARCH claims USING INDEX i (payer=?)
USE TEMP B-TREE FOR ORDER BY
```

An index on `(service_date, payer)` uses only the date range. An index on `(payer, service_date)` answers both conditions and returns rows already in order, so the sort step is gone:

```text
SEARCH claims USING INDEX i (payer=? AND service_date>? AND service_date<?)
```

SQLite's docs explain the words: `SCAN` reads the whole table, `SEARCH` visits only some rows, and `USE TEMP B-TREE` means a separate sort ([SQLite](https://www.sqlite.org/eqp.html)). On 30 rows none of this changes the time. On project 5's millions, it can, and the plan tells you before the stopwatch does. The last check is the most important one: the index must not change the answer, only how fast it arrives.

## Self-check

1. A running total by payer, ordered by service date, gives two claims on the same day the same value. Why, and what fixes it?

    <details><summary>Answer</summary>

    With `ORDER BY` and no frame clause, the default frame is `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, which treats rows tied on the order key as one step. Write `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, and add a tiebreaker such as the claim ID to the `ORDER BY` so the order is stable.

    </details>

2. A billing lead asks for "the top two denial reasons per provider". What do you ask before writing it?

    <details><summary>Answer</summary>

    What should happen with ties. If two reasons tie for second, do they want both (`RANK()` or `DENSE_RANK()`) or exactly two (`ROW_NUMBER()` with a tiebreaker)? The answer changes the SQL and the numbers.

    </details>

3. Why can you write `SUM(SUM(amount)) OVER ()` in a grouped query?

    <details><summary>Answer</summary>

    Window functions run after `GROUP BY`, so the inner `SUM` is the per-group aggregate and the outer windowed `SUM` adds up those grouped values across all groups.

    </details>

4. A plan shows the planner expected 40 rows from a step that returned 400,000. What does that tell you, and what's a first thing to try?

    <details><summary>Answer</summary>

    The planner chose its plan for the wrong data, so every choice after that step may be wrong too. Refresh the statistics (`ANALYZE` in Postgres) and read the plan again before changing indexes or the query.

    </details>

5. You add an index and the query gets faster. What two more things do you check before keeping it?

    <details><summary>Answer</summary>

    That the result set is exactly the same as before, and that the slower writes are worth it, since every insert and update now writes to the index too.

    </details>

Next: [Week 14: healthcare data standards](week-14.md)
