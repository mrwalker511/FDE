"""Reference solution: SQL over synthetic claims (SQLite)."""

DENIAL_RATE_BY_PAYER = """
SELECT
    payer,
    COUNT(*) AS claims,
    SUM(status = 'denied') AS denied,
    ROUND(1.0 * SUM(status = 'denied') / COUNT(*), 3) AS denial_rate
FROM claims
GROUP BY payer
ORDER BY denial_rate DESC, payer
"""

TOP_REASON_PER_PAYER = """
WITH counts AS (
    SELECT payer, denial_reason, COUNT(*) AS n
    FROM claims
    WHERE status = 'denied'
    GROUP BY payer, denial_reason
),
ranked AS (
    SELECT payer, denial_reason, n,
           ROW_NUMBER() OVER (PARTITION BY payer ORDER BY n DESC, denial_reason) AS rn
    FROM counts
)
SELECT payer, denial_reason, n
FROM ranked
WHERE rn = 1
ORDER BY payer
"""

OVERTURNED_WITHIN_30_DAYS = """
SELECT
    o.claim_id AS original_claim_id,
    r.claim_id AS resubmission_claim_id,
    CAST(julianday(r.service_date) - julianday(o.service_date) AS INTEGER) AS days
FROM claims AS o
JOIN claims AS r ON r.original_claim_id = o.claim_id
WHERE o.status = 'denied'
  AND r.status = 'paid'
  AND julianday(r.service_date) - julianday(o.service_date) <= 30
ORDER BY o.claim_id
"""

MONTHLY_VOLUME_CHANGE = """
WITH monthly AS (
    SELECT substr(service_date, 1, 7) AS month, COUNT(*) AS claims
    FROM claims
    GROUP BY month
)
SELECT month, claims, claims - LAG(claims) OVER (ORDER BY month) AS change_from_prior
FROM monthly
ORDER BY month
"""

PROVIDER_OUTLIERS = """
WITH overall AS (
    SELECT 1.0 * SUM(status = 'denied') / COUNT(*) AS rate FROM claims
),
by_provider AS (
    SELECT p.name, COUNT(*) AS claims, 1.0 * SUM(c.status = 'denied') / COUNT(*) AS rate
    FROM claims AS c
    JOIN providers AS p ON p.npi = c.provider_npi
    GROUP BY p.npi, p.name
)
SELECT name, claims, ROUND(by_provider.rate, 3) AS denial_rate
FROM by_provider, overall
WHERE claims >= 5 AND by_provider.rate > 2 * overall.rate
ORDER BY denial_rate DESC, name
"""
