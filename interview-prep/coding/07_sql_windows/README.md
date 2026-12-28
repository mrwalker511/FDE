# Problem 7: window functions and a query plan

*Part of the [coding set](../README.md)* · 45 minutes · Goes one level past [problem 6](../06_claims_sql/README.md): window frames, ranking with ties, a total inside a grouped query, and an index you prove with the query plan. Used in [week 13](../../../course/week-13.md).

Same 30 synthetic claims as problem 6 (`../06_claims_sql/claims_data.py`). Write each answer as a string in `windows.py`, then:

```bash
pytest 07_sql_windows
```

## The questions

1. **`RUNNING_DENIED_BY_PAYER`:** every claim, with the denied dollars for its payer so far: `payer`, `claim_id`, `service_date`, `denied_to_date`. Paid claims add 0. Order by payer, then service date, then claim id, and use that same order inside the window.
2. **`AMOUNT_RANKS`:** every claim with two ranks by amount, highest first, within its provider: `provider_npi`, `claim_id`, `amount`, `amount_rank` (`RANK()`), `amount_dense_rank` (`DENSE_RANK()`). Order by provider, amount (highest first), claim id.
3. **`PAYER_SHARE_OF_DENIED_DOLLARS`:** for each payer, `payer`, `denied_dollars`, and `share` of all denied dollars (rounded to 3 places). Largest share first. Do it in one `SELECT` with `GROUP BY`, no subquery.
4. **`MOVING_AVERAGE_LAST_3`:** every claim with the average amount of that claim and the provider's two claims before it: `provider_npi`, `claim_id`, `service_date`, `avg_last_3` (rounded to 2). The first claim averages over one, the second over two. Same order as question 1, by provider.
5. **`INDEX_FOR_PAYER_SEARCH`:** a `CREATE INDEX` statement. The test runs `EXPLAIN QUERY PLAN` on this query before and after your index:

   ```sql
   SELECT claim_id, amount FROM claims
   WHERE payer = 'A' AND service_date BETWEEN '2027-02-01' AND '2027-02-28'
   ORDER BY service_date
   ```

   It passes when the plan searches one index on both conditions and needs no separate sort step.

## What each question teaches

- **Question 1 is about the frame.** With `ORDER BY` and no frame clause, the default frame is `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` ([SQLite](https://www.sqlite.org/windowfunctions.html)), so rows that tie on the order key are added together. Here the order key ends with the unique `claim_id`, so no rows tie and the default happens to work, but say `ROWS` out loud and explain why.
- **Question 2 is about ties.** Riverside Family Medicine has three $150 claims. `RANK()` leaves a gap after a tie and `DENSE_RANK()` doesn't. Interviewers ask which one a "top 2 per group" question wants, and the answer depends on what the business means.
- **Question 3 is the classic "window over an aggregate."** Window functions run after `GROUP BY`, so `SUM(SUM(amount)) OVER ()` is the total of the grouped sums.
- **Question 4 is a moving window:** `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`.
- **Question 5 is about column order in an index.** Put the column tested for equality first and the range column second. An index on `(payer)` alone finds the rows but still has to sort them. An index on `(service_date, payer)` can only use the date range. The Postgres docs explain the same rule: a multicolumn index works best with conditions on its leading columns ([Postgres](https://www.postgresql.org/docs/current/indexes-multicolumn.html)). Read the plan with `EXPLAIN QUERY PLAN` ([SQLite](https://www.sqlite.org/eqp.html)) here, and `EXPLAIN` or `EXPLAIN ANALYZE` in Postgres.

## What the interviewer is watching

- Could you say what the window's partition, order and frame are before writing it?
- For question 2, did you ask what should happen with ties?
- For question 5, did you check the plan before and after, instead of assuming the index helped?
- Could you say what the index costs? (Every insert and update now writes to it too.)

Reference answer: `../solutions/windows.py`. SQLite has had window functions since 3.25.0. Check yours with `python3 -c "import sqlite3; print(sqlite3.sqlite_version)"`. The test reads the plan's text, which SQLite says can change between versions, so if question 5 fails on a very different SQLite version, read the plan it printed.
