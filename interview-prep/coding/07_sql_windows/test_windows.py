"""Each test checks the SQL against answers worked out in plain Python from the same data."""

import importlib.util
import sqlite3
import sys
from collections import defaultdict
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "_claims_data_07", Path(__file__).parent.parent / "06_claims_sql" / "claims_data.py"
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

# The query the index has to speed up (question 5).
SEARCH = (
    "SELECT claim_id, amount FROM claims "
    "WHERE payer = 'A' AND service_date BETWEEN '2027-02-01' AND '2027-02-28' "
    "ORDER BY service_date"
)


@pytest.fixture
def q(load):
    return load(__file__, "windows")


@pytest.fixture
def conn():
    c = sqlite3.connect(":memory:")
    c.executescript(data.SCHEMA)
    c.executemany("INSERT INTO providers VALUES (?, ?, ?)", data.PROVIDERS)
    c.executemany("INSERT INTO claims VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", data.CLAIMS)
    yield c
    c.close()


@pytest.fixture
def run(conn):
    def _run(sql):
        if not sql.strip():
            pytest.fail("query not written yet")
        return [tuple(r) for r in conn.execute(sql).fetchall()]

    return _run


def _in_date_order(rows):
    return sorted(rows, key=lambda r: (r["service_date"], r["claim_id"]))


def test_running_denied_by_payer(q, run):
    expected = []
    for payer in sorted({r["payer"] for r in ROWS}):
        total = 0.0
        for r in _in_date_order(x for x in ROWS if x["payer"] == payer):
            total += r["amount"] if r["status"] == "denied" else 0
            expected.append((payer, r["claim_id"], r["service_date"], total))
    assert run(q.RUNNING_DENIED_BY_PAYER) == expected


def test_amount_ranks(q, run):
    expected = []
    by_provider = defaultdict(list)
    for r in ROWS:
        by_provider[r["provider_npi"]].append(r)
    for npi in sorted(by_provider):
        rows = sorted(by_provider[npi], key=lambda r: (-r["amount"], r["claim_id"]))
        amounts = [r["amount"] for r in rows]
        distinct = sorted(set(amounts), reverse=True)
        for r in rows:
            rank = 1 + sum(a > r["amount"] for a in amounts)
            dense = 1 + distinct.index(r["amount"])
            expected.append((npi, r["claim_id"], r["amount"], rank, dense))
    result = run(q.AMOUNT_RANKS)
    assert result == expected
    # Riverside has three $150 claims, so the two ranks must differ after them.
    assert any(row[3] != row[4] for row in result)


def test_payer_share_of_denied_dollars(q, run):
    denied = defaultdict(float)
    for r in ROWS:
        if r["status"] == "denied":
            denied[r["payer"]] += r["amount"]
    total = sum(denied.values())
    expected = sorted(
        ((p, d, round(d / total, 3)) for p, d in denied.items()),
        key=lambda t: (-t[2], t[0]),
    )
    result = run(q.PAYER_SHARE_OF_DENIED_DOLLARS)
    assert result == expected
    assert sum(row[2] for row in result) == pytest.approx(1.0, abs=0.002)


def test_moving_average_last_3(q, run):
    expected = []
    for npi in sorted({r["provider_npi"] for r in ROWS}):
        window = []
        for r in _in_date_order(x for x in ROWS if x["provider_npi"] == npi):
            window = (window + [r["amount"]])[-3:]
            expected.append(
                (npi, r["claim_id"], r["service_date"], round(sum(window) / len(window), 2))
            )
    assert run(q.MOVING_AVERAGE_LAST_3) == expected


def _plan(conn):
    return [row[3] for row in conn.execute("EXPLAIN QUERY PLAN " + SEARCH)]


def test_index_for_payer_search(q, conn):
    before = _plan(conn)
    assert any(step.startswith("SCAN claims") for step in before)  # no index yet
    if not q.INDEX_FOR_PAYER_SEARCH.strip():
        pytest.fail("index not written yet")
    conn.execute(q.INDEX_FOR_PAYER_SEARCH)
    after = _plan(conn)
    # The index must answer both conditions, and hand back rows already sorted.
    assert any("payer=? AND service_date" in step for step in after), after
    assert not any("TEMP B-TREE" in step for step in after), after
    # Same rows either way: an index changes speed, never the answer.
    assert conn.execute(SEARCH).fetchall() == [
        (r["claim_id"], r["amount"])
        for r in _in_date_order(ROWS)
        if r["payer"] == "A" and "2027-02-01" <= r["service_date"] <= "2027-02-28"
    ]
