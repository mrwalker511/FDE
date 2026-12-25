"""Reference solution: the denial statistics module with its four bugs fixed.

1. in_window excluded the end date (`<` instead of `<=`).
2. denial_rate_by_payer counted every denied line, so a claim with two denied
   lines counted twice. It now counts claims.
3. top_denial_reasons counted the reasons on paid lines too (their reason is None).
4. new_denials used a mutable default argument, so `seen` leaked between calls.

The sort key in top_denial_reasons and the string comparison of ISO dates
looked suspicious but were correct.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any

Claim = dict[str, Any]


def in_window(service_date: str, start: str, end: str) -> bool:
    """True when service_date falls between start and end, inclusive. Dates are YYYY-MM-DD."""
    return start <= service_date <= end


def denial_rate_by_payer(claims: list[Claim], start: str, end: str) -> dict[str, float]:
    """Share of claims with at least one denied line, per payer, for claims in the window."""
    totals: dict[str, int] = defaultdict(int)
    denied: dict[str, int] = defaultdict(int)
    for claim in claims:
        if not in_window(claim["service_date"], start, end):
            continue
        payer = claim["payer"]
        totals[payer] += 1
        if any(line["status"] == "denied" for line in claim["lines"]):
            denied[payer] += 1
    return {payer: denied[payer] / totals[payer] for payer in totals}


def top_denial_reasons(claims: list[Claim], n: int = 3) -> list[tuple[str, int]]:
    """The n most common reasons on denied lines. Ties go in alphabetical order."""
    counts: Counter[str] = Counter()
    for claim in claims:
        for line in claim["lines"]:
            if line["status"] == "denied":
                counts[line["reason"]] += 1
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0] or ""))
    return ranked[:n]


def new_denials(claims: list[Claim], seen: set[str] | None = None) -> list[str]:
    """Claim IDs with a denied line that aren't in `seen`. Adds them to `seen`.

    Callers pass the set of claim IDs already reported. When no set is passed,
    every denied claim in this batch counts as new.
    """
    if seen is None:
        seen = set()
    fresh = []
    for claim in claims:
        if claim["claim_id"] in seen:
            continue
        if any(line["status"] == "denied" for line in claim["lines"]):
            seen.add(claim["claim_id"])
            fresh.append(claim["claim_id"])
    return fresh
