"""Stage-by-stage tests for problem 10. Run one stage at a time with -k stage1, -k stage2..."""

import base64
import hashlib
import hmac
import json

import pytest

KEY = b"practice-only-key-never-use-in-production"
ISSUER = "https://auth.example.test"
AUDIENCE = "https://mcp.example.test"
NOW = 1_800_000_000


def _part(obj):
    return base64.urlsafe_b64encode(json.dumps(obj).encode()).rstrip(b"=").decode()


def make_token(claims, header=None, key=KEY):
    header = header or {"alg": "HS256", "typ": "JWT"}
    signing_input = f"{_part(header)}.{_part(claims)}"
    sig = hmac.new(key, signing_input.encode(), hashlib.sha256).digest()
    return signing_input + "." + base64.urlsafe_b64encode(sig).rstrip(b"=").decode()


def good_claims(**overrides):
    claims = {
        "iss": ISSUER,
        "aud": AUDIENCE,
        "sub": "user-123",
        "client_id": "claims-desk",
        "scope": "claims:read",
        "iat": NOW - 10,
        "exp": NOW + 300,
    }
    claims.update(overrides)
    return {k: v for k, v in claims.items() if v is not None}


@pytest.fixture
def t(load):
    return load(__file__, "tokens")


def _check(t, claims):
    return t.validate_claims(claims, issuer=ISSUER, audience=AUDIENCE, now=NOW)


# Stage 1: decode without trusting


def test_stage1_decode(t):
    header, claims = t.decode(make_token(good_claims()))
    assert header["alg"] == "HS256"
    assert claims["sub"] == "user-123"


@pytest.mark.parametrize(
    "bad", ["", "abc", "a.b", "a.b.c.d", "!!.@@.##", _part([1]) + "." + _part({}) + ".x"]
)
def test_stage1_malformed(t, bad):
    with pytest.raises(t.TokenError):
        t.decode(bad)


# Stage 2: the signature and the algorithm


def test_stage2_good_signature(t):
    assert t.verify_signature(make_token(good_claims()), KEY)["sub"] == "user-123"


def test_stage2_wrong_key(t):
    with pytest.raises(t.TokenError, match="bad signature"):
        t.verify_signature(make_token(good_claims(), key=b"someone-elses-key"), KEY)


def test_stage2_tampered_claims(t):
    header, _, sig = make_token(good_claims()).split(".")
    forged = f"{header}.{_part(good_claims(scope='claims:read claims:write'))}.{sig}"
    with pytest.raises(t.TokenError, match="bad signature"):
        t.verify_signature(forged, KEY)


@pytest.mark.parametrize("alg", ["none", "None", "NONE", "HS512", "RS256"])
def test_stage2_algorithm_allowlist(t, alg):
    token = make_token(good_claims(), header={"alg": alg, "typ": "JWT"})
    with pytest.raises(t.TokenError, match="algorithm"):
        t.verify_signature(token, KEY)


def test_stage2_unsigned_token(t):
    unsigned = f"{_part({'alg': 'none'})}.{_part(good_claims())}."
    with pytest.raises(t.TokenError):
        t.verify_signature(unsigned, KEY)


# Stage 3: the claims


def test_stage3_good_claims_pass(t):
    assert _check(t, good_claims()) is None


@pytest.mark.parametrize(
    "overrides, reason",
    [
        ({"exp": None}, "no expiry"),
        ({"exp": NOW - 61}, "expired"),
        ({"nbf": NOW + 120}, "not yet valid"),
        ({"iss": "https://evil.example.test"}, "wrong issuer"),
        ({"aud": "https://other-api.example.test"}, "wrong audience"),
        ({"aud": None}, "wrong audience"),
    ],
)
def test_stage3_bad_claims(t, overrides, reason):
    with pytest.raises(t.TokenError, match=reason):
        _check(t, good_claims(**overrides))


def test_stage3_leeway_and_audience_lists(t):
    _check(t, good_claims(exp=NOW - 30))  # inside the 60-second leeway
    _check(t, good_claims(aud=["https://other-api.example.test", AUDIENCE]))


# Stage 4: decide, with the right status code


def _authorize(t, header, scope="claims:read"):
    return t.authorize(header, scope, key=KEY, issuer=ISSUER, audience=AUDIENCE, now=NOW)[0]


def test_stage4_scopes(t):
    assert t.has_scope({"scope": "claims:read claims:write"}, "claims:write")
    assert not t.has_scope({"scope": "claims:readonly"}, "claims:read")  # no substring match
    assert not t.has_scope({}, "claims:read")


def test_stage4_decisions(t):
    token = make_token(good_claims())
    assert _authorize(t, f"Bearer {token}") == t.Decision(True, 200, "ok")
    assert _authorize(t, f"Bearer {token}", "claims:write") == t.Decision(
        False, 403, "insufficient scope"
    )
    assert _authorize(t, None).status == 401
    assert _authorize(t, f"Basic {token}").status == 401
    expired = make_token(good_claims(exp=NOW - 600))
    assert _authorize(t, f"Bearer {expired}") == t.Decision(False, 401, "expired")


# Stage 5: the audit record


def _handle(t, header, log, scope="claims:read"):
    return t.handle(
        header, "read_claim", scope, log, key=KEY, issuer=ISSUER, audience=AUDIENCE, now=NOW
    )


def test_stage5_every_decision_is_logged(t):
    log = []
    token = make_token(good_claims())
    _handle(t, f"Bearer {token}", log)
    _handle(t, f"Bearer {token}", log, scope="claims:write")
    _handle(t, None, log)
    assert [(e["allowed"], e["status"]) for e in log] == [(True, 200), (False, 403), (False, 401)]
    assert log[0] == {
        "time": NOW,
        "subject": "user-123",
        "client": "claims-desk",
        "action": "read_claim",
        "allowed": True,
        "status": 200,
        "reason": "ok",
    }
    assert log[2]["subject"] is None  # we don't know who it was, and don't guess


def test_stage5_the_token_never_reaches_the_log(t):
    log = []
    token = make_token(good_claims())
    forged = make_token(good_claims(), key=b"wrong")
    _handle(t, f"Bearer {token}", log)
    _handle(t, f"Bearer {forged}", log)
    text = json.dumps(log)
    assert token not in text and forged not in text
    assert token.split(".")[2] not in text
