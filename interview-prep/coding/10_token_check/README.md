# Problem 10: check a bearer token and log the decision

*Part of the [coding set](../README.md)* · 45 minutes · The check every protected API runs before it does anything, and the one an MCP server needs before it exposes a tool over HTTP. Used in [week 17](../../../course/week-17.md).

Write your code in `tokens.py` with the standard library only, one stage at a time:

```bash
pytest 10_token_check -k stage1
```

In real code you'd use a maintained library to check tokens, not your own. Writing it once is how you learn what that library does for you and which of its settings matter. The tokens here are signed with a shared secret (HS256) to keep the problem small. Most identity providers sign with a private key (RS256 or ES256), and you check with their published public key; the checks after the signature are the same.

## What a JWT is

Three base64url parts joined by dots: a header (`{"alg": "HS256", ...}`), the claims (`{"sub": ..., "exp": ...}`), and a signature over the first two. Base64url drops the `=` padding, so add it back before decoding. Anyone can read the first two parts. The signature is the only thing that makes them trustworthy.

## Stages

1. **`decode(token)`** returns `(header, claims)` without checking anything. Raise `TokenError("malformed")` for anything that isn't three parts of base64url JSON objects.
2. **`verify_signature(token, key, allowed_algs={"HS256"})`** returns the claims if the HMAC-SHA256 signature matches. Raise `TokenError` with a reason containing "algorithm" if `alg` isn't on the allowlist, and "bad signature" if it doesn't match. Compare with `hmac.compare_digest`, not `==`.
3. **`validate_claims(claims, issuer=, audience=, now=, leeway=60)`** raises `TokenError` with the reason `no expiry`, `expired`, `not yet valid`, `wrong issuer` or `wrong audience`. `aud` can be a string or a list.
4. **`has_scope(claims, required)`** checks a space-separated `scope` claim. **`authorize(header, required_scope, ...)`** takes the raw `Authorization` header and returns `(Decision, claims or None)`: 200 if allowed, 401 for a missing or bad token, 403 for a good token without the scope.
5. **`handle(header, action, required_scope, audit_log, ...)`** authorizes and appends one audit record for every request, allowed or not: time, subject, client, action, allowed, status and reason. The token itself never goes in the log.

## Where each rule comes from

- **Allowlist the algorithm and reject `none`.** The JWT best practices RFC says to use an allowlist of algorithms and to reject tokens that use `none` when a signature is expected ([RFC 8725, sections 3.1 and 3.2](https://www.rfc-editor.org/rfc/rfc8725)). Attacks have swapped the header's algorithm to get a token accepted.
- **Check issuer and audience.** RFC 8725 says to validate the issuer and the audience (sections 3.8 and 3.9). The OAuth JWT access token profile says a resource server must reject a token whose `aud` doesn't include it, and that `iss` must match exactly ([RFC 9068, section 4](https://rfc-editor.org/rfc/rfc9068)). The MCP authorization spec requires the same audience check, so a token minted for another service can't be replayed against yours ([MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)).
- **Expiry, with a small leeway.** The current time must be before `exp`, with a small allowance for clock skew (RFC 9068, section 4).
- **Space-separated scopes.** RFC 9068 section 2.2.3 points to the `scope` claim in RFC 8693, which defines it as a space-separated list ([RFC 8693, section 4.2](https://www.rfc-editor.org/rfc/rfc8693#section-4.2)). Split on spaces; never test with `in` on the raw string, or `claims:readonly` grants `claims:read`.
- **401 versus 403.** A missing or bad token is `401` (with `error="invalid_token"` only when a token was sent and failed a check; a request with no token should carry no error code); a good token without the scope is `403` with `insufficient_scope` ([RFC 6750, section 3.1](https://www.rfc-editor.org/rfc/rfc6750#section-3.1)).
- **What to log.** OWASP says to always log authentication successes and failures and authorization failures, and not to log access tokens or passwords ([Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)). HIPAA's security rule requires audit controls that "record and examine activity" in systems holding health data ([45 CFR 164.312(b)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.312)).

## What the interviewer is watching

- Did you check the algorithm before trusting the signature, instead of using whatever the header said?
- Did you treat a missing `exp` as a failure, not a pass?
- Could you explain why `compare_digest` matters? (A plain comparison can stop at the first different byte, which can leak timing.)
- Is your 401 versus 403 split the one a client can act on?
- Would your audit log let someone answer "who read this claim, and when?" without holding anything secret?

Reference answer: `../solutions/tokens.py`.
