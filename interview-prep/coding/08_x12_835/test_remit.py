"""Stage-by-stage tests for problem 8. Run one stage at a time with -k stage1, -k stage2..."""

from decimal import Decimal
from pathlib import Path

import pytest

SAMPLE = (Path(__file__).parent / "sample.835").read_text()


@pytest.fixture
def r(load):
    return load(__file__, "remit")


def _claim(claims, claim_id):
    return next(c for c in claims if c.claim_id == claim_id)


# Stage 1: delimiters and segments


def test_stage1_delimiters_come_from_the_isa(r):
    assert r.delimiters(SAMPLE) == ("*", ":", "~")


def test_stage1_segments(r):
    segs = r.read_segments(SAMPLE)
    assert segs[0][0] == "ISA" and segs[-1][0] == "IEA"
    assert ["CLP", "C1", "1", "405", "0", "183.66", "13", "PCN0001"] in segs
    assert not any(s == [""] or s[0].startswith("\n") for s in segs)  # line breaks trimmed


def test_stage1_other_delimiters(r):
    # Same file with | between elements, > between components and ! ending segments.
    other = SAMPLE.replace("*", "|").replace(":", ">").replace("~", "!")
    assert r.delimiters(other) == ("|", ">", "!")
    assert ["CAS", "CO", "45", "221.34"] in r.read_segments(other)


def test_stage1_rejects_a_file_without_an_isa(r):
    with pytest.raises(ValueError):
        r.delimiters("ST*835*0001~")


# Stage 2: claims and service lines


def test_stage2_claims(r):
    claims = r.parse_claims(SAMPLE)
    assert [c.claim_id for c in claims] == ["C1", "C2", "C3", "C4", "C5", "C6"]
    c1 = claims[0]
    assert (c1.status, c1.charge, c1.paid, c1.patient_responsibility) == (
        "1",
        Decimal(405),
        Decimal(0),
        Decimal("183.66"),
    )
    assert isinstance(c1.charge, Decimal)  # money is never a float


def test_stage2_service_lines(r):
    claims = r.parse_claims(SAMPLE)
    c4 = _claim(claims, "C4")
    assert [(s.code, s.charge, s.paid) for s in c4.services] == [
        ("99213", Decimal(200), Decimal(100)),
        ("81002", Decimal(100), Decimal(50)),
    ]
    assert _claim(claims, "C2").services == []  # adjusted at claim level only


# Stage 3: adjustments, at the right level


def test_stage3_service_level_adjustments(r):
    c1 = _claim(r.parse_claims(SAMPLE), "C1")
    assert c1.adjustments == []
    assert [(a.group, a.reason, a.amount) for a in c1.services[0].adjustments] == [
        ("CO", "45", Decimal("221.34")),
        ("PR", "1", Decimal("183.66")),
    ]


def test_stage3_claim_level_adjustments(r):
    c2 = _claim(r.parse_claims(SAMPLE), "C2")
    assert [(a.group, a.reason, a.amount) for a in c2.adjustments] == [
        ("PR", "1", Decimal(500)),
        ("CO", "45", Decimal(700)),
    ]


def test_stage3_several_reasons_in_one_cas(r):
    c4 = _claim(r.parse_claims(SAMPLE), "C4")
    first = c4.services[0].adjustments
    assert [(a.group, a.reason, a.amount) for a in first] == [
        ("PR", "1", Decimal(20)),
        ("PR", "2", Decimal(10)),
        ("CO", "45", Decimal(70)),
    ]


# Stage 4: does the remittance add up?


def test_stage4_balancing(r):
    problems = r.check(r.parse_claims(SAMPLE))
    assert set(problems) == {
        r.Problem("C5", "claim_unbalanced"),
        r.Problem("C5", "service_unbalanced"),
        r.Problem("C6", "patient_responsibility"),
    }


def test_stage4_a_zero_paid_denial_still_balances(r):
    c3 = _claim(r.parse_claims(SAMPLE), "C3")
    assert c3.paid == 0 and c3.status == "1"  # denied, but status 4 is not for this
    assert r.check([c3]) == []


# Stage 5: what the adjustments add up to


def test_stage5_summary(r):
    summary = r.adjustment_summary(r.parse_claims(SAMPLE))
    assert [row[:3] for row in summary] == [
        ("CO", "45", Decimal("1641.34")),
        ("CO", "50", Decimal(870)),
        ("PR", "1", Decimal("703.66")),
        ("PR", "2", Decimal(50)),
    ]
    assert summary[1][3] == "Contractual obligation: Not deemed a medical necessity by the payer"


def test_stage5_unknown_codes_are_named_not_dropped(r):
    claim = r.Claim("X1", "1", Decimal(10), Decimal(0), Decimal(0))
    claim.adjustments.append(r.Adjustment("OA", "999", Decimal(10)))
    assert r.adjustment_summary([claim]) == [
        ("OA", "999", Decimal(10), "Other adjustment: unknown reason code")
    ]
