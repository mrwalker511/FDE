"""Problem 10: check a bearer token, decide, and write an audit record.

Read README.md in this folder one stage at a time, then run:

    pytest 10_token_check -k stage1

TokenError and Decision are given. Write the functions. Use only the standard library.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


class TokenError(Exception):
    """The token can't be trusted. `reason` is safe to log; the token never is."""

    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


@dataclass(frozen=True)
class Decision:
    allowed: bool
    status: int  # 200, 401 (bad or missing token) or 403 (good token, not enough scope)
    reason: str


# Stage 1 -------------------------------------------------------------------


def decode(token: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """Split and decode a JWT without trusting it. Returns (header, claims)."""
    raise NotImplementedError


# Stage 2 -------------------------------------------------------------------


def verify_signature(
    token: str, key: bytes, allowed_algs: frozenset[str] = frozenset({"HS256"})
) -> dict[str, Any]:
    raise NotImplementedError


# Stage 3 -------------------------------------------------------------------


def validate_claims(
    claims: dict[str, Any], *, issuer: str, audience: str, now: int, leeway: int = 60
) -> None:
    raise NotImplementedError


# Stage 4 -------------------------------------------------------------------


def has_scope(claims: dict[str, Any], required: str) -> bool:
    raise NotImplementedError


def authorize(
    authorization_header: str | None,
    required_scope: str,
    *,
    key: bytes,
    issuer: str,
    audience: str,
    now: int,
) -> tuple[Decision, dict[str, Any] | None]:
    raise NotImplementedError


# Stage 5 -------------------------------------------------------------------


def handle(
    authorization_header: str | None,
    action: str,
    required_scope: str,
    audit_log: list[dict[str, Any]],
    *,
    key: bytes,
    issuer: str,
    audience: str,
    now: int,
) -> Decision:
    raise NotImplementedError
