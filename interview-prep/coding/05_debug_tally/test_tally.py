"""Tests for the denial statistics module. All claims are synthetic."""

import pytest


@pytest.fixture
def m(load):
    return load(__file__, "tally")


def line(status, reason=None, code="72148"):
    return {"code": code, "status": status, "reason": reason}


CLAIMS = [
    {
        "claim_id": "C1",
        "payer": "A",
        "service_date": "2027-01-04",
        "lines": [
            line("denied", "missing_documentation"),
            line("denied", "missing_documentation", "72158"),
        ],
    },
    {
        "claim_id": "C2",
        "payer": "A",
        "service_date": "2027-01-05",
        "lines": [line("paid")],
    },
    {
        "claim_id": "C3",
        "payer": "A",
        "service_date": "2027-01-10",
        "lines": [line("paid"), line("denied", "wrong_code")],
    },
    {
        "claim_id": "C4",
        "payer": "B",
        "service_date": "2027-01-03",
        "lines": [line("paid")],
    },
    {
        "claim_id": "C5",
        "payer": "B",
        "service_date": "2027-01-11",
        "lines": [line("denied", "expired_auth")],
    },
    {
        "claim_id": "C6",
        "payer": "C",
        "service_date": "2027-01-07",
        "lines": [line("denied", "not_medically_necessary")],
    },
]


def test_window_includes_both_ends(m):
    assert m.in_window("2027-01-10", "2027-01-04", "2027-01-10")
    assert m.in_window("2027-01-04", "2027-01-04", "2027-01-10")
    assert not m.in_window("2027-01-11", "2027-01-04", "2027-01-10")


def test_denial_rate_counts_claims_not_lines(m):
    rates = m.denial_rate_by_payer(CLAIMS, "2027-01-01", "2027-01-31")
    assert rates["A"] == pytest.approx(2 / 3)
    assert rates["B"] == pytest.approx(1 / 2)
    assert rates["C"] == pytest.approx(1.0)


def test_denial_rate_respects_the_window(m):
    rates = m.denial_rate_by_payer(CLAIMS, "2027-01-04", "2027-01-10")
    assert rates == {"A": pytest.approx(2 / 3), "C": pytest.approx(1.0)}


def test_rates_are_never_above_one(m):
    rates = m.denial_rate_by_payer(CLAIMS, "2027-01-01", "2027-01-31")
    assert all(0 <= r <= 1 for r in rates.values())


def test_top_reasons_only_count_denied_lines(m):
    top = m.top_denial_reasons(CLAIMS, n=5)
    assert top[0] == ("missing_documentation", 2)
    assert all(reason is not None for reason, _ in top)
    assert [reason for reason, _ in top[1:]] == [
        "expired_auth",
        "not_medically_necessary",
        "wrong_code",
    ]


def test_new_denials_with_a_seen_set(m):
    seen = {"C1"}
    assert m.new_denials(CLAIMS, seen) == ["C3", "C5", "C6"]
    assert seen == {"C1", "C3", "C5", "C6"}


def test_new_denials_calls_do_not_leak_into_each_other(m):
    assert m.new_denials(CLAIMS) == ["C1", "C3", "C5", "C6"]
    assert m.new_denials(CLAIMS) == ["C1", "C3", "C5", "C6"]
