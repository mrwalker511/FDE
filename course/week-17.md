# Week 17: Auth, security and audit

*[Course home](README.md) · Unit 5: Depth · Mon, Apr 19 to Sun, Apr 25 · Previous: [Week 16](week-16.md) · Next: [Week 18](week-18.md)*

**Goal:** the provider lookup MCP server served over HTTP behind real token checks, with one audit record per request, and a one-page threat model you could hand a customer's security team.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-who-is-calling-what-may-they-do-and-who-can-tell-later) below.  
  **Done when:** you can say what an access token's audience is, why an MCP server must check it, and when to answer 401 instead of 403.

- [ ] **2. Do coding problem 10** (medium)  
  Work through [problem 10: check a bearer token and log the decision](../interview-prep/coding/10_token_check/README.md), one stage at a time:

  ```bash
  cd ~/code/FDE/interview-prep/coding
  uv run --with pytest pytest 10_token_check -k stage1
  ```

  **Done when:** all five stages pass, and you can say which RFC each check comes from.

### Part 2: build

- [ ] **3. See it working in the worked example** (short)  
  The TypeScript toolkit's MCP server can require a token. Start it with auth on, then call it with and without one, as in the [worked example](#worked-example-one-request-with-and-without-a-token).  
  **Done when:** you've seen a 401 with a `WWW-Authenticate` header, a 200 with a token, and one audit line for each.

- [ ] **4. Put project 3 behind token checks** (long)  
  This is project 3's stretch goal, "serve it over HTTP with auth". In your [provider lookup server](../projects/03-provider-lookup-mcp-server/README.md), write a `TokenVerifier` from your problem 10 code that returns an `AccessToken` with the token's scopes, expiry, subject and resource. Pass it to `MCPServer` with `AuthSettings`, setting `issuer_url`, `resource_server_url`, `required_scopes=["npi:read"]` and `validate_token_resource=True`, and serve it with `transport="streamable-http"`. The `mcp` package (version 2.4) defines these in `mcp.server.auth.provider` and `mcp.server.auth.settings`.  
  **Done when:** tests show a missing token, an expired token, another service's token and a forged token each get 401, a token without `npi:read` gets 403, and a good token gets the tool's answer.

### Part 3: the main build

- [ ] **5. Log every decision, and answer a question from the log** (medium)  
  Write one audit record per request, allowed or refused: time, subject, client, tool, decision and status, and never the token. Then answer "who looked up NPI 1234567893 in the last day, and was anyone refused?" from the log alone.  
  **Done when:** a test proves the token never reaches the log, and the README shows the question and the answer.

- [ ] **6. Write the threat model** (medium)  
  One page in project 3's `docs/threat-model.md`. For each risk, say what could happen, what you did about it, and what's left: tokens issued for another service, token passthrough, a token that leaks into logs, a tool result that carries instructions (prompt injection through a provider's name or notes field), and a scope that's broader than the tool needs. Use the [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) as your checklist.  
  **Done when:** every risk has a mitigation or an honest "not yet", and the page fits on one screen.

### TypeScript track

- [ ] **7. Read the TypeScript version** (short)  
  Read [`toolkit-ts/src/mcp/auth.ts`](../toolkit-ts/src/mcp/auth.ts) and its tests, and compare it with your Python verifier. In both languages the SDK does the HTTP side (`requireBearerAuth` in TypeScript, `AuthSettings` and your `TokenVerifier` in Python); you only write the check.  
  **Done when:** you can name one check your Python version does that the TypeScript one doesn't, or the other way round.

### Practice engagement

- [ ] **8. Ask Priya how people and services sign in** (short)  
  Role-play [Priya Raman](../discovery/mock-customer/personas.md) and ask which identity provider Kestrel uses, whether apps sign people in with OpenID Connect or SAML, how services get credentials, and who approves a new app.  
  **Done when:** your field note answers each question, and says which of this week's token checks would change for Kestrel.

### Wrap-up

- [ ] **9. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 16](week-16.md#self-check) and [week 14](week-14.md#self-check) without looking.

### Optional: interview rep

- [ ] **10.** Redo [role-play 3: the architecture review](../interview-prep/role-plays/scenarios.md#3-the-architecture-review), and use your threat model to answer the security questions.

## Lesson: who is calling, what may they do, and who can tell later?

*Background for the steps above. Read it in step 1.*

### Three questions, three words

- **Authentication** answers "who is this?" On the web that's usually a signed token from an identity provider.
- **Authorization** answers "may they do this?" With OAuth, that's the scopes in the token, checked against what each operation needs.
- **Audit** answers "who did what, and when?" after the fact, from records nobody can edit.

Single sign-on (SSO) means a person signs in once with their company's identity provider and every app trusts that sign-in. OpenID Connect describes itself as "a simple identity layer on top of the OAuth 2.0 protocol"; its ID token says who signed in, and must carry the issuer, subject, audience, expiry and issue time ([OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)). Many enterprises also use SAML, an older XML-based standard. Either way, the app checks a signed statement from the identity provider instead of keeping its own passwords.

### What an MCP server must check

The MCP authorization spec treats an HTTP MCP server as an OAuth resource server. It must check each request's access token, must check that the token was issued for this server (its audience, per RFC 8707), answers 401 with a `WWW-Authenticate` header that points to its protected resource metadata (RFC 9728), and answers 403 for missing scope. It must never pass a client's token through to another service ([MCP authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)). The security best practices page explains why: a server that accepts tokens meant for other services lets an attacker reuse a legitimate token somewhere it was never meant to work, and a server that forwards tokens hides who really made each call ([security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)).

For a server over stdio, the spec says to take credentials from the environment instead, since there's no HTTP request to carry a token.

### Checking a JWT

Most access tokens you'll meet are JWTs. The JWT best practices RFC lists the checks that matter ([RFC 8725](https://www.rfc-editor.org/rfc/rfc8725)):

1. **Allowlist the algorithm**, and reject `none` when a signature is expected (sections 3.1 and 3.2).
2. **Verify the signature** with the key you expect, never one named inside the token.
3. **Validate the issuer and the audience** (sections 3.8 and 3.9). The OAuth JWT access token profile adds that a resource server must reject a token whose `aud` doesn't include it ([RFC 9068](https://rfc-editor.org/rfc/rfc9068)).
4. **Check expiry,** with a small allowance for clock skew.
5. **Check the scope** for this operation, split on spaces.

A missing or bad token gets 401: a token that fails a check gets the error code `invalid_token`, while for a request with no token at all the RFC says to leave the error code out. A good token without the scope gets 403 `insufficient_scope` ([RFC 6750](https://www.rfc-editor.org/rfc/rfc6750#section-3.1)). The difference tells the client what to do next: sign in again, or ask for more access.

### Least privilege, in scopes

Give each tool the narrowest scope that fits, and grant tokens only the scopes they need. The MCP best practices page lists the usual mistakes: publishing every scope, wildcard scopes such as `*` or `full-access`, and bundling unrelated privileges to avoid a later prompt. A stolen narrow token does less harm.

### Audit records

OWASP's logging guidance says to always log authentication successes and failures and authorization failures, and not to log access tokens or passwords ([Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)). HIPAA's security rule requires audit controls that "record and examine activity" in systems holding health data, alongside access control and person or entity authentication ([45 CFR 164.312](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.312)). In practice, one record per request: who, which client, which operation, allowed or not, and when. [Week 8](week-08.md#access-control-the-auditors-will-accept) built the same thing for patient reads.

### Worked example: one request, with and without a token

Start the TypeScript toolkit's MCP server with auth on. The secret here is a practice value for your own machine only:

```bash
cd ~/code/FDE/toolkit-ts
FDEKIT_MCP_TRANSPORT=http PORT=8765 FDEKIT_MCP_AUTH=hs256 \
  FDEKIT_AUTH_SECRET=local-test-secret FDEKIT_AUTH_ISSUER=https://auth.example.test \
  FDEKIT_MCP_RESOURCE=http://127.0.0.1:8765/mcp FDEKIT_MCP_SCOPES=npi:read \
  node src/mcp/main.ts
```

In a second terminal, make a practice token and a small function that sends one `validate_npi` call, with the same headers the toolkit's CI smoke test uses:

```bash
TOKEN=$(node -e '
const { createHmac } = require("node:crypto");
const b64 = (v) => Buffer.from(JSON.stringify(v)).toString("base64url");
const body = `${b64({ alg: "HS256", typ: "JWT" })}.${b64({ iss: "https://auth.example.test",
  aud: "http://127.0.0.1:8765/mcp", sub: "learner-test", scope: "npi:read",
  exp: Math.floor(Date.now() / 1000) + 600 })}`;
console.log(`${body}.${createHmac("sha256", "local-test-secret").update(body).digest("base64url")}`);
')
call() {
  curl -s -i -X POST http://127.0.0.1:8765/mcp \
    -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' \
    -H 'mcp-protocol-version: 2026-07-28' -H 'mcp-method: tools/call' -H 'mcp-name: validate_npi' \
    "$@" -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"validate_npi","arguments":{"npi":"1234567893"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}'
}
call                                      # no token
call -H "Authorization: Bearer $TOKEN"    # with the token
```

Without a token, the server refuses and says where to find out how to get one:

```text
401
www-authenticate: Bearer error="invalid_token", error_description="Missing Authorization header",
  scope="npi:read", resource_metadata="http://127.0.0.1:8765/.well-known/oauth-protected-resource/mcp"
```

The SDK adds `invalid_token` even when no token was sent; RFC 6750 says it should leave the code out there, but doesn't forbid it.

That metadata URL returns the server's protected resource metadata, which names the authorization server a client should ask:

```json
{"resource":"http://127.0.0.1:8765/mcp","authorization_servers":["https://auth.example.test"],
 "scopes_supported":["npi:read"],"bearer_methods_supported":["header"]}
```

With the token, which is signed by the same secret, for audience `http://127.0.0.1:8765/mcp` and scope `npi:read`, the same `validate_npi` call returns the tool's answer. The server's log (stderr) has one line per request, and neither line holds the token. The token has no `client_id` claim, so the client falls back to the subject:

```json
{"audit":{"time":"2027-04-19T15:02:11.204Z","method":"tools/call","name":"validate_npi","subject":null,"client":null,"allowed":false,"status":401}}
{"audit":{"time":"2027-04-19T15:02:14.871Z","method":"tools/call","name":"validate_npi","subject":"learner-test","client":"learner-test","allowed":true,"status":200}}
```

The tests in `toolkit-ts/tests/auth.test.ts` make the other refusals: another service's token, an expired one, one with no expiry, another issuer, a forged signature, an unsigned token, and a token without the scope.

## Self-check

1. A client sends a valid, unexpired token that your identity provider issued for the billing API. Your MCP server's signature check passes. What should happen, and why?

    <details><summary>Answer</summary>

    Refuse it with 401. The token's audience is the billing API, not your server, and the MCP spec requires servers to accept only tokens issued for them. Otherwise any token for any service in the company works on yours.

    </details>

2. When do you answer 401, and when 403?

    <details><summary>Answer</summary>

    401 when the token is missing or can't be trusted (bad signature, expired, wrong issuer or audience), so the client should sign in again. 403 when the token is good but lacks the scope this operation needs, so the client should ask for more access.

    </details>

3. Why does the token check use an allowlist of algorithms instead of reading `alg` from the header?

    <details><summary>Answer</summary>

    The header is written by whoever made the token, including an attacker. An allowlist means a token claiming `none` or a different algorithm is refused before its signature is trusted, as RFC 8725 recommends.

    </details>

4. Your MCP server calls the NPPES API on the user's behalf. Can it forward the user's token to NPPES?

    <details><summary>Answer</summary>

    No. Token passthrough is forbidden by the MCP authorization spec: the token was issued for your server, and forwarding it breaks the audience boundary and hides who really made the call. Use the server's own credentials for the downstream call, or a token issued for that service.

    </details>

5. What goes in an audit record, and what must never go in it?

    <details><summary>Answer</summary>

    Who (subject and client), what (the operation and its target), the decision and status, and when, for every request including refused ones. Never the token, a password or a secret, since anyone who can read the log could reuse it.

    </details>

Next: [Week 18: observability for LLM calls](week-18.md)
