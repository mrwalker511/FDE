"""Each test checks the SQL against answers worked out in plain Python from the same data."""

import importlib.util
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "_claims_data", Path(__file__).parent / "claims_data.py"
)
data = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = data
_spec.loader.exec_module(data)

FIELDS = [
    "claim_id",
    "patient_id",
    "provider_npi",
    "payer",
    "service_date",
    "status",
    "denial_reason",
    "amount",
    "original_claim_id",
]
ROWS = [dict(zip(FIELDS, row)) for row in data.CLAIMS]


@pytest.fixture
def q(load):
    return load(__file__, "queries")


@pytest.fixture
def run():
    conn = sqlite3.connect(":memory:")
    conn.executescript(data.SCHEMA)
    conn.executemany("INSERT INTO providers VALUES (?, ?, ?)", data.PROVIDERS)
    conn.executemany(
        "INSERT INTO claims VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", data.CLAIMS
    )

    def _run(sql):
        if not sql.strip():
            pytest.fail("query not written yet")
        return [tuple(r) for r in conn.execute(sql).fetchall()]

    yield _run
    conn.close()


def test_denial_rate_by_payer(q, run):
    totals, denied = Counter(), Counter()
    for r in ROWS:
        totals[r["payer"]] += 1
        denied[r["payer"]] += r["status"] == "denied"
    expected = sorted(
        ((p, totals[p], denied[p], round(denied[p] / totals[p], 3)) for p in totals),
        key=lambda t: (-t[3], t[0]),
    )
    assert run(q.DENIAL_RATE_BY_PAYER) == expected


def test_top_reason_per_payer(q, run):
    counts = defaultdict(Counter)
    for r in ROWS:
        if r["status"] == "denied":
            counts[r["payer"]][r["denial_reason"]] += 1
    expected = []
    for payer in sorted(counts):
        reason, n = min(counts[payer].items(), key=lambda kv: (-kv[1], kv[0]))
        expected.append((payer, reason, n))
    assert run(q.TOP_REASON_PER_PAYER) == expected


def test_overturned_within_30_days(q, run):
    by_id = {r["claim_id"]: r for r in ROWS}
    expected = []
    for r in ROWS:
        original = by_id.get(r["original_claim_id"])
        if not original or original["status"] != "denied" or r["status"] != "paid":
            continue
        days = (
            date.fromisoformat(r["service_date"])
            - date.fromisoformat(original["service_date"])
        ).days
        if days <= 30:
            expected.append((original["claim_id"], r["claim_id"], days))
    expected.sort()
    assert run(q.OVERTURNED_WITHIN_30_DAYS) == expected
    assert expected  # the data has at least one, so an empty result is wrong


def test_monthly_volume_change(q, run):
    months = Counter(r["service_date"][:7] for r in ROWS)
    expected, prior = [], None
    for month in sorted(months):
        expected.append(
            (month, months[month], None if prior is None else months[month] - prior)
        )
        prior = months[month]
    assert run(q.MONTHLY_VOLUME_CHANGE) == expected


def test_provider_outliers(q, run):
    names = {npi: name for npi, name, _ in data.PROVIDERS}
    overall = sum(r["status"] == "denied" for r in ROWS) / len(ROWS)
    totals, denied = Counter(), Counter()
    for r in ROWS:
        totals[r["provider_npi"]] += 1
        denied[r["provider_npi"]] += r["status"] == "denied"
    expected = sorted(
        (
            (names[npi], totals[npi], round(denied[npi] / totals[npi], 3))
            for npi in totals
            if totals[npi] >= 5 and denied[npi] / totals[npi] > 2 * overall
        ),
        key=lambda t: (-t[2], t[0]),
    )
    assert run(q.PROVIDER_OUTLIERS) == expected
    assert expected
