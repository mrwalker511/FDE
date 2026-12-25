# Problem 6: a billing team's questions in SQL

*Part of the [coding set](../README.md)* · 45 minutes · Resembles the reported Palantir technical screen ("a SQL query that joins and aggregates tables to answer a business question"), and warms you up for the claims agent in [project 5](../../../projects/05-claims-analytics-agent/README.md).

The data is 30 synthetic claims and 4 fictional providers in SQLite. The schema and rows are in `claims_data.py`. Write each query as a string in `queries.py`, then:

```bash
pytest 06_claims_sql
```

The tests work out each answer in plain Python from the same rows, so you can read them to check what's expected after you've tried.

## The tables

**providers:** `npi`, `name`, `specialty`

**claims:** `claim_id`, `patient_id`, `provider_npi`, `payer`, `service_date` (text, `YYYY-MM-DD`), `status` (`paid` or `denied`), `denial_reason` (null when paid), `amount`, `original_claim_id` (set when the claim resubmits an earlier one)

## The questions

Do them in order. Each takes 5 to 10 minutes.

1. **`DENIAL_RATE_BY_PAYER`:** for each payer, `payer`, `claims`, `denied` and `denial_rate` (denied over claims, rounded to 3 places). Highest rate first; ties by payer.
2. **`TOP_REASON_PER_PAYER`:** for each payer, its most common denial reason: `payer`, `denial_reason`, `n`. Ties go to the reason that comes first alphabetically. One row per payer, ordered by payer.
3. **`OVERTURNED_WITHIN_30_DAYS`:** denied claims that were resubmitted and paid within 30 days of the original service date: `original_claim_id`, `resubmission_claim_id`, `days`. Ordered by the original claim.
4. **`MONTHLY_VOLUME_CHANGE`:** `month` (`YYYY-MM`), `claims`, and `change_from_prior` (this month's count minus last month's, null for the first month). Ordered by month.
5. **`PROVIDER_OUTLIERS`:** providers with at least 5 claims whose denial rate is more than twice the overall denial rate: `name`, `claims`, `denial_rate` (rounded to 3 places). Highest rate first.

## What the interviewer is watching

- Did you look at the data before writing queries? (A quick `SELECT * ... LIMIT 5` counts.)
- Did you ask what counts as a denial rate: per claim, per line, per dollar? Here it's per claim.
- For question 3, did you notice a resubmission can itself be denied, and that one in this data was resubmitted after more than 30 days?
- For question 5, could you explain why a minimum of 5 claims matters?
- Could you say how you'd check the query is right if there were no tests?

Reference answer: `../solutions/queries.py`. SQLite supports window functions such as `ROW_NUMBER()` and `LAG()`.
