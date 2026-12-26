import { createMcpHandler } from "@modelcontextprotocol/server";
import { describe, expect, it } from "vitest";
import { npiCheckDigit, validateNpi } from "../src/mcp/npi.ts";
import { createServer } from "../src/mcp/server.ts";

describe("validateNpi", () => {
  it("accepts the CMS example NPI", () => {
    expect(validateNpi("1234567893")).toEqual({ valid: true, reason: "Valid NPI check digit." });
  });
  it("computes the check digit", () => {
    expect(npiCheckDigit("123456789")).toBe(3);
    expect(() => npiCheckDigit("12345")).toThrow("nine digits");
  });
  it.each([
    ["12345678", "this one has 8"],
    ["123456789a", "only digits"],
    ["3234567893", "starts with 1"],
    ["1234567890", "should be 3, not 0"],
  ])("rejects %s", (npi, reason) => {
    const result = validateNpi(npi);
    expect(result.valid).toBe(false);
    expect(result.reason).toContain(reason);
  });
});

// Calls the real HTTP handler with web-standard Requests, using the 2026-07-28 protocol:
// no initialize handshake, one self-contained POST per request.
const META = {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {},
};

async function call(method: string, params: Record<string, unknown>, name?: string): Promise<any> {
  const handler = createMcpHandler(() => createServer());
  const response = await handler.fetch(
    new Request("http://localhost/mcp", {
      method: "POST",
      headers: {
        "content-type": "application/json",
        accept: "application/json, text/event-stream",
        "mcp-protocol-version": "2026-07-28",
        "mcp-method": method,
        ...(name ? { "mcp-name": name } : {}),
      },
      body: JSON.stringify({ jsonrpc: "2.0", id: 1, method, params: { ...params, _meta: META } }),
    }),
  );
  expect(response.status).toBe(200);
  const body = await response.text();
  // The response is either one JSON body or an SSE stream with one data line.
  const json = body.trimStart().startsWith("{") ? body : (/^data: (.*)$/m.exec(body)?.[1] ?? "");
  return JSON.parse(json);
}

describe("MCP server over HTTP", () => {
  it("answers server/discover", async () => {
    const reply = await call("server/discover", {});
    expect(JSON.stringify(reply.result)).toContain("supportedVersions");
  });
  it("lists validate_npi with a read-only hint", async () => {
    const reply = await call("tools/list", {});
    const tool = reply.result.tools.find((t: { name: string }) => t.name === "validate_npi");
    expect(tool.annotations.readOnlyHint).toBe(true);
    expect(tool.description).toContain("not that a provider");
  });
  it("calls validate_npi and returns structured content", async () => {
    const reply = await call("tools/call", { name: "validate_npi", arguments: { npi: "1234567893" } }, "validate_npi");
    expect(reply.result.structuredContent).toEqual({ npi: "1234567893", valid: true, reason: "Valid NPI check digit." });
  });
});
