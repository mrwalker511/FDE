"""Reference solution: check a bearer token, decide, and write an audit record."""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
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


def _b64url_decode(part: str) -> bytes:
    try:
        return base64.urlsafe_b64decode(part + "=" * (-len(part) % 4))
    except ValueError as exc:  # binascii.Error is a ValueError
        raise TokenError("malformed") from exc


def decode(token: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """Split and decode a JWT without trusting it. Returns (header, claims)."""
    parts = token.split(".")
    if len(parts) != 3:
        raise TokenError("malformed")
    try:
        header = json.loads(_b64url_decode(parts[0]))
        claims = json.loads(_b64url_decode(parts[1]))
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise TokenError("malformed") from exc
    if not isinstance(header, dict) or not isinstance(claims, dict):
        raise TokenError("malformed")
    return header, claims


# Stage 2 -------------------------------------------------------------------


def verify_signature(
    token: str, key: bytes, allowed_algs: frozenset[str] = frozenset({"HS256"})
) -> dict[str, Any]:
    header, claims = decode(token)
    alg = header.get("alg")
    if alg not in allowed_algs:  # also rejects "none", whatever its case
        raise TokenError("algorithm not allowed")
    if alg != "HS256":
        raise TokenError("algorithm not supported")
    signing_input, _, signature = token.rpartition(".")
    expected = hmac.new(key, signing_input.encode(), hashlib.sha256).digest()
    if not hmac.compare_digest(expected, _b64url_decode(signature)):
        raise TokenError("bad signature")
    return claims


# Stage 3 -------------------------------------------------------------------


def validate_claims(
    claims: dict[str, Any], *, issuer: str, audience: str, now: int, leeway: int = 60
) -> None:
    exp = claims.get("exp")
    if not isinstance(exp, (int, float)):
        raise TokenError("no expiry")
    if now >= exp + leeway:
        raise TokenError("expired")
    nbf = claims.get("nbf")
    if isinstance(nbf, (int, float)) and now < nbf - leeway:
        raise TokenError("not yet valid")
    if claims.get("iss") != issuer:
        raise TokenError("wrong issuer")
    aud = claims.get("aud")
    audiences = aud if isinstance(aud, list) else [aud]
    if audience not in audiences:
        raise TokenError("wrong audience")


# Stage 4 -------------------------------------------------------------------


def has_scope(claims: dict[str, Any], required: str) -> bool:
    scope = claims.get("scope", "")
    return isinstance(scope, str) and required in scope.split()


def authorize(
    authorization_header: str | None,
    required_scope: str,
    *,
    key: bytes,
    issuer: str,
    audience: str,
    now: int,
) -> tuple[Decision, dict[str, Any] | None]:
    if not authorization_header or not authorization_header.startswith("Bearer "):
        return Decision(False, 401, "missing token"), None
    token = authorization_header[len("Bearer ") :].strip()
    try:
        claims = verify_signature(token, key)
        validate_claims(claims, issuer=issuer, audience=audience, now=now)
    except TokenError as err:
        return Decision(False, 401, err.reason), None
    if not has_scope(claims, required_scope):
        return Decision(False, 403, "insufficient scope"), claims
    return Decision(True, 200, "ok"), claims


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
    decision, claims = authorize(
        authorization_header, required_scope, key=key, issuer=issuer, audience=audience, now=now
    )
    audit_log.append(
        {
            "time": now,
            "subject": claims.get("sub") if claims else None,
            "client": claims.get("client_id") if claims else None,
            "action": action,
            "allowed": decision.allowed,
            "status": decision.status,
            "reason": decision.reason,
        }
    )
    return decision
