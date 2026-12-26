import { createHmac } from "node:crypto";
import { createMcpHandler } from "@modelcontextprotocol/server";
import { describe, expect, it } from "vitest";
import { type AuditEvent, hs256Verifier, withBearerAuth } from "../src/mcp/auth.ts";
import { createServer } from "../src/mcp/server.ts";

const SECRET = "practice-only-secret-never-use-in-production";
const ISSUER = "https://auth.example.test";
const RESOURCE = "https://mcp.example.test/mcp";
const NOW = 1_800_000_000;

const b64 = (value: unknown) => Buffer.from(JSON.stringify(value)).toString("base64url");

function token(claims: Record<string, unknown>, header: Record<string, unknown> = { alg: "HS256", typ: "JWT" }, secret = SECRET) {
  const input = `${b64(header)}.${b64(claims)}`;
  return `${input}.${createHmac("sha256", secret).update(input).digest("base64url")}`;
}

const good = (overrides: Record<string, unknown> = {}) => ({
  iss: ISSUER,
  aud: RESOURCE,
  sub: "user-123",
  client_id: "claims-desk",
  scope: "npi:read",
  exp: NOW + 300,
  ...overrides,
});

function setup(requiredScopes = ["npi:read"]) {
  const audit: AuditEvent[] = [];
  const handler = withBearerAuth(
    createMcpHandler(() => createServer()),
    {
      verifier: hs256Verifier({ secret: SECRET, issuer: ISSUER, audience: RESOURCE, now: () => NOW }),
      resourceUrl: new URL(RESOURCE),
      authorizationServer: ISSUER,
      requiredScopes,
      audit: (e) => audit.push(e),
    },
  );
  return { handler, audit };
}

function listTools(authorization?: string): Request {
  return new Request(RESOURCE, {
    method: "POST",
    headers: {
      "content-type": "application/json",
      accept: "application/json, text/event-stream",
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tools/list",
      ...(authorization ? { authorization } : {}),
    },
    body: JSON.stringify({
      jsonrpc: "2.0",
      id: 1,
      method: "tools/list",
      params: {
        _meta: {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientCapabilities": {},
        },
      },
    }),
  });
}

describe("bearer auth on the MCP server", () => {
  it("lets a valid token through", async () => {
    const { handler, audit } = setup();
    const response = await handler.fetch(listTools(`Bearer ${token(good())}`));
    expect(response.status).toBe(200);
    expect(await response.text()).toContain("validate_npi");
    expect(audit).toEqual([
      expect.objectContaining({ subject: "user-123", client: "claims-desk", method: "tools/list", allowed: true, status: 200 }),
    ]);
  });

  it("answers 401 with a challenge that points to the metadata", async () => {
    const { handler, audit } = setup();
    const response = await handler.fetch(listTools());
    expect(response.status).toBe(401);
    expect(response.headers.get("www-authenticate")).toContain(
      "https://mcp.example.test/.well-known/oauth-protected-resource/mcp",
    );
    expect(audit[0]).toMatchObject({ subject: null, allowed: false, status: 401 });
  });

  it.each([
    ["another service's token", good({ aud: "https://other.example.test/mcp" })],
    ["an expired token", good({ exp: NOW - 120 })],
    ["a token with no expiry", good({ exp: undefined })],
    ["another issuer", good({ iss: "https://evil.example.test" })],
  ])("refuses %s", async (_label, claims) => {
    const { handler } = setup();
    expect((await handler.fetch(listTools(`Bearer ${token(claims)}`))).status).toBe(401);
  });

  it("refuses a forged or unsigned token", async () => {
    const { handler } = setup();
    const forged = token(good(), undefined, "someone-elses-secret");
    const unsigned = `${b64({ alg: "none" })}.${b64(good())}.`;
    expect((await handler.fetch(listTools(`Bearer ${forged}`))).status).toBe(401);
    expect((await handler.fetch(listTools(`Bearer ${unsigned}`))).status).toBe(401);
  });

  it("answers 403 when the token lacks the scope", async () => {
    const { handler, audit } = setup(["npi:admin"]);
    const response = await handler.fetch(listTools(`Bearer ${token(good())}`));
    expect(response.status).toBe(403);
    expect(response.headers.get("www-authenticate")).toContain("insufficient_scope");
    expect(audit[0]).toMatchObject({ allowed: false, status: 403 });
  });

  it("never writes the token to the audit log", async () => {
    const { handler, audit } = setup();
    const t = token(good());
    await handler.fetch(listTools(`Bearer ${t}`));
    await handler.fetch(listTools(`Bearer ${token(good(), undefined, "wrong")}`));
    const logged = JSON.stringify(audit);
    expect(logged).not.toContain(t.split(".")[2]);
    expect(logged).not.toContain(SECRET);
  });

  it("publishes protected resource metadata", async () => {
    const { handler } = setup();
    const response = await handler.fetch(
      new Request("https://mcp.example.test/.well-known/oauth-protected-resource/mcp"),
    );
    expect(await response.json()).toEqual({
      resource: RESOURCE,
      authorization_servers: [ISSUER],
      scopes_supported: ["npi:read"],
      bearer_methods_supported: ["header"],
    });
  });
});
