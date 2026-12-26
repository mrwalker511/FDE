"""Reference solution: window functions and a query plan (SQLite 3.25 or newer)."""

RUNNING_DENIED_BY_PAYER = """
SELECT
    payer,
    claim_id,
    service_date,
    SUM(CASE WHEN status = 'denied' THEN amount ELSE 0 END) OVER (
        PARTITION BY payer
        ORDER BY service_date, claim_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS denied_to_date
FROM claims
ORDER BY payer, service_date, claim_id
"""

AMOUNT_RANKS = """
SELECT
    provider_npi,
    claim_id,
    amount,
    RANK() OVER w AS amount_rank,
    DENSE_RANK() OVER w AS amount_dense_rank
FROM claims
WINDOW w AS (PARTITION BY provider_npi ORDER BY amount DESC)
ORDER BY provider_npi, amount DESC, claim_id
"""

PAYER_SHARE_OF_DENIED_DOLLARS = """
SELECT
    payer,
    SUM(amount) AS denied_dollars,
    ROUND(SUM(amount) / SUM(SUM(amount)) OVER (), 3) AS share
FROM claims
WHERE status = 'denied'
GROUP BY payer
ORDER BY share DESC, payer
"""

MOVING_AVERAGE_LAST_3 = """
SELECT
    provider_npi,
    claim_id,
    service_date,
    ROUND(AVG(amount) OVER (
        PARTITION BY provider_npi
        ORDER BY service_date, claim_id
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS avg_last_3
FROM claims
ORDER BY provider_npi, service_date, claim_id
"""

# Equality column first, then the range column, so one index walk answers the
# WHERE clause and already returns rows in service_date order.
INDEX_FOR_PAYER_SEARCH = """
CREATE INDEX claims_payer_date ON claims (payer, service_date)
"""
