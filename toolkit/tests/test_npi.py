from __future__ import annotations

import pytest

from fdekit.mcp_server.npi import npi_check_digit, validate_npi


def test_known_valid_npi() -> None:
    # The example NPI from the CMS check-digit documentation.
    assert npi_check_digit("123456789") == 3
    assert validate_npi("1234567893") == (True, "Valid NPI check digit.")
    assert validate_npi(" 1234567893 ")[0]


@pytest.mark.parametrize(
    ("npi", "reason"),
    [
        ("1234567890", "Check digit should be 3, not 0."),
        ("123456789", "An NPI has 10 digits; this one has 9."),
        ("12345678931", "this one has 11"),
        ("12345-6789", "only digits"),
        ("", "only digits"),
        ("3234567893", "starts with 1"),
    ],
)
def test_bad_npis_explain_why(npi: str, reason: str) -> None:
    valid, why = validate_npi(npi)
    assert not valid
    assert reason in why


def test_check_digit_needs_nine_digits() -> None:
    with pytest.raises(ValueError):
        npi_check_digit("12345")
