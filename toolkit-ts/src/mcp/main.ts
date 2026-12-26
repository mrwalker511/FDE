/**
 * Run the MCP server.
 *
 *   node src/mcp/main.ts                                   # stdio, for Claude Desktop or Claude Code
 *   FDEKIT_MCP_TRANSPORT=http PORT=8000 node src/mcp/main.ts  # HTTP at POST /mcp
 *
 * Over HTTP the handler is stateless: a fresh server per request, so any instance behind a
 * load balancer (Cloud Run scales out) can answer any request.
 */
import { createServer as createHttpServer } from "node:http";
import { createMcpHandler } from "@modelcontextprotocol/server";
import { StdioServerTransport } from "@modelcontextprotocol/server/stdio";
import { localhostHostValidation, localhostOriginValidation, toNodeHandler } from "@modelcontextprotocol/node";
import { createServer } from "./server.ts";

const transport = process.env["FDEKIT_MCP_TRANSPORT"] ?? "stdio";

if (transport === "stdio") {
  await createServer().connect(new StdioServerTransport());
} else if (transport === "http") {
  const host = process.env["HOST"] ?? "127.0.0.1";
  const port = Number(process.env["PORT"] ?? "8000");
  const handle = toNodeHandler(createMcpHandler(() => createServer()));
  // DNS rebinding protection only makes sense when bound to localhost. In a container
  // (HOST=0.0.0.0) the platform's ingress and auth sit in front instead.
  const local = host === "127.0.0.1" || host === "localhost";
  const validateHost = localhostHostValidation();
  const validateOrigin = localhostOriginValidation();
  const server = createHttpServer((req, res) => {
    if (local && (!validateHost(req, res) || !validateOrigin(req, res))) return;
    void handle(req, res);
  }).listen(port, host, () => console.error(`MCP server on http://${host}:${port}/mcp`));
  // In a container, Node runs as PID 1, which gets no default signal handling, so stop
  // cleanly on SIGTERM ourselves: finish in-flight requests, then exit.
  process.once("SIGTERM", () => server.close(() => process.exit(0)));
} else {
  console.error(`unknown FDEKIT_MCP_TRANSPORT "${transport}"; use stdio or http`);
  process.exit(2);
}
