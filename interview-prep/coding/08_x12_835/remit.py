"""Problem 8: read a synthetic X12 835 remittance.

Read README.md in this folder one stage at a time, then run:

    pytest 08_x12_835 -k stage1

The codes, groups and dataclasses below are given. Write the functions.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

# A few claim adjustment reason codes (CARCs), worded from the X12 code list:
# https://x12.org/codes/claim-adjustment-reason-codes
CARC = {
    "1": "Deductible amount",
    "2": "Coinsurance amount",
    "3": "Co-payment amount",
    "16": "Claim lacks information needed for adjudication",
    "18": "Exact duplicate claim or service",
    "45": "Charge exceeds fee schedule or maximum allowable",
    "50": "Not deemed a medical necessity by the payer",
    "96": "Non-covered charge",
    "97": "Paid as part of another service",
    "197": "Precertification or authorization absent",
}

GROUPS = {
    "CO": "Contractual obligation",
    "OA": "Other adjustment",
    "PI": "Payer initiated reduction",
    "PR": "Patient responsibility",
}


@dataclass
class Adjustment:
    group: str
    reason: str
    amount: Decimal


@dataclass
class Service:
    code: str
    charge: Decimal
    paid: Decimal
    adjustments: list[Adjustment] = field(default_factory=list)


@dataclass
class Claim:
    claim_id: str
    status: str
    charge: Decimal
    paid: Decimal
    patient_responsibility: Decimal
    adjustments: list[Adjustment] = field(default_factory=list)
    services: list[Service] = field(default_factory=list)

    def all_adjustments(self) -> list[Adjustment]:
        return self.adjustments + [a for s in self.services for a in s.adjustments]


@dataclass(frozen=True)
class Problem:
    claim_id: str
    kind: str  # "claim_unbalanced", "service_unbalanced" or "patient_responsibility"


# Stage 1 -------------------------------------------------------------------


def delimiters(text: str) -> tuple[str, str, str]:
    """Element, component and segment separators, read from the ISA header."""
    raise NotImplementedError


def read_segments(text: str) -> list[list[str]]:
    raise NotImplementedError


# Stages 2 and 3 --------------------------------------------------------------


def parse_claims(text: str) -> list[Claim]:
    raise NotImplementedError


# Stage 4 -------------------------------------------------------------------


def check(claims: list[Claim]) -> list[Problem]:
    raise NotImplementedError


# Stage 5 -------------------------------------------------------------------


def adjustment_summary(claims: list[Claim]) -> list[tuple[str, str, Decimal, str]]:
    raise NotImplementedError
