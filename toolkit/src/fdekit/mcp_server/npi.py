"""NPI check-digit validation (the Luhn formula with the 80840 prefix, per CMS).

Pure functions with no network, so they are easy to test and safe to expose as a tool.
"""

from __future__ import annotations


def _luhn_sum(digits: str) -> int:
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2 == 0:  # double every second digit, starting from the rightmost payload digit
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total


def npi_check_digit(first_nine: str) -> int:
    """Check digit for the first nine digits of an NPI."""
    if len(first_nine) != 9 or not first_nine.isdigit():
        raise ValueError("need exactly nine digits")
    # The 80840 prefix contributes a constant 24 to the Luhn sum.
    total = 24 + _luhn_sum(first_nine)
    return (10 - total % 10) % 10


def validate_npi(npi: str) -> tuple[bool, str]:
    """Return (is_valid, reason) for a 10-digit NPI."""
    cleaned = npi.strip()
    if not cleaned.isdigit():
        return False, "An NPI contains only digits."
    if len(cleaned) != 10:
        return False, f"An NPI has 10 digits; this one has {len(cleaned)}."
    if cleaned[0] not in "12":
        return False, "An NPI starts with 1 (individual) or 2 (organization)."
    expected = npi_check_digit(cleaned[:9])
    if int(cleaned[9]) != expected:
        return False, f"Check digit should be {expected}, not {cleaned[9]}."
    return True, "Valid NPI check digit."
