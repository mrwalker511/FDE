/**
 * An MCP server with one example tool, built on the official TypeScript SDK (v2, which
 * implements the 2026-07-28 MCP spec). The TypeScript twin of fdekit.mcp_server.
 *
 * To start a customer server, copy this file, rename the server, and replace the example
 * tool. Write each tool description for the model: say when to use the tool, what each
 * argument means, and what comes back.
 */
import { McpServer } from "@modelcontextprotocol/server";
import * as z from "zod";
import { validateNpi } from "./npi.ts";

export const SERVER_NAME = process.env["FDEKIT_MCP_NAME"] ?? "fde-toolkit-ts";
export const SERVER_VERSION = "0.1.0";

export const ValidateNpiOutput = z.object({ npi: z.string(), valid: z.boolean(), reason: z.string() });

/** Build a fresh server. The HTTP handler calls this once per request, so keep it cheap. */
export function createServer(): McpServer {
  const server = new McpServer({ name: SERVER_NAME, version: SERVER_VERSION });

  server.registerTool(
    "validate_npi",
    {
      title: "Validate an NPI",
      description:
        "Check whether a US National Provider Identifier (NPI) is well formed. Use this before " +
        "looking a provider up, or when a user gives you an NPI and asks whether it is valid. " +
        "It checks length, the leading digit and the check digit locally, without calling the " +
        "NPI Registry, so a valid result means the number is well formed, not that a provider " +
        "with that NPI exists. Returns the input, valid (true or false) and a one-sentence reason.",
      inputSchema: z.object({
        npi: z.string().describe('The 10-digit NPI as a string, for example "1234567893".'),
      }),
      outputSchema: ValidateNpiOutput,
      annotations: { readOnlyHint: true, openWorldHint: false },
    },
    async ({ npi }) => {
      const output = { npi, ...validateNpi(npi) };
      return { content: [{ type: "text", text: JSON.stringify(output) }], structuredContent: output };
    },
  );

  return server;
}
