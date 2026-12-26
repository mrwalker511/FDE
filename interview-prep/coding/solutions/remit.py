"""Reference solution: read a synthetic X12 835 remittance."""

from __future__ import annotations

from collections import defaultdict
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
    """Element, component and segment separators, read from the fixed-width ISA."""
    text = text.lstrip()
    if not text.startswith("ISA") or len(text) < 106:
        raise ValueError("not an X12 interchange: it must start with a 106-character ISA")
    return text[3], text[104], text[105]


def read_segments(text: str) -> list[list[str]]:
    element, _, terminator = delimiters(text)
    out = []
    for raw in text.strip().split(terminator):
        raw = raw.strip()
        if raw:
            out.append(raw.split(element))
    return out


# Stages 2 and 3 --------------------------------------------------------------


def _money(value: str) -> Decimal:
    return Decimal(value) if value else Decimal(0)


def _cas(seg: list[str]) -> list[Adjustment]:
    """CAS*group*reason*amount*quantity*reason*amount*quantity... (up to six)."""
    group = seg[1]
    out = []
    for i in range(2, len(seg), 3):
        reason = seg[i]
        amount = seg[i + 1] if i + 1 < len(seg) else ""
        if reason:
            out.append(Adjustment(group, reason, _money(amount)))
    return out


def parse_claims(text: str) -> list[Claim]:
    _, component, _ = delimiters(text)
    claims: list[Claim] = []
    service: Service | None = None
    for seg in read_segments(text):
        tag = seg[0]
        if tag == "CLP":
            claims.append(
                Claim(
                    claim_id=seg[1],
                    status=seg[2],
                    charge=_money(seg[3]),
                    paid=_money(seg[4]),
                    patient_responsibility=_money(seg[5] if len(seg) > 5 else ""),
                )
            )
            service = None
        elif tag == "SVC" and claims:
            code = seg[1].split(component)
            service = Service(
                code=code[1] if len(code) > 1 else code[0],
                charge=_money(seg[2]),
                paid=_money(seg[3]),
            )
            claims[-1].services.append(service)
        elif tag == "CAS" and claims:
            target = service.adjustments if service else claims[-1].adjustments
            target.extend(_cas(seg))
        elif tag in ("SE", "LX"):
            service = None
    return claims


# Stage 4 -------------------------------------------------------------------


def check(claims: list[Claim]) -> list[Problem]:
    problems = []
    for c in claims:
        if c.charge - c.paid != sum((a.amount for a in c.all_adjustments()), Decimal(0)):
            problems.append(Problem(c.claim_id, "claim_unbalanced"))
        if any(
            s.charge - s.paid != sum((a.amount for a in s.adjustments), Decimal(0))
            for s in c.services
        ):
            problems.append(Problem(c.claim_id, "service_unbalanced"))
        patient = sum((a.amount for a in c.all_adjustments() if a.group == "PR"), Decimal(0))
        if patient != c.patient_responsibility:
            problems.append(Problem(c.claim_id, "patient_responsibility"))
    return problems


# Stage 5 -------------------------------------------------------------------


def adjustment_summary(claims: list[Claim]) -> list[tuple[str, str, Decimal, str]]:
    totals: dict[tuple[str, str], Decimal] = defaultdict(Decimal)
    for c in claims:
        for a in c.all_adjustments():
            totals[(a.group, a.reason)] += a.amount
    rows = [
        (
            group,
            reason,
            total,
            f"{GROUPS.get(group, 'Unknown group')}: {CARC.get(reason, 'unknown reason code')}",
        )
        for (group, reason), total in totals.items()
    ]
    return sorted(rows, key=lambda r: (-r[2], r[0], int(r[1]) if r[1].isdigit() else 0))
