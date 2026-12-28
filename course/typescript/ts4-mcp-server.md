# TS4. An MCP server in TypeScript

*[TypeScript track](README.md) · Week 5 · Steps: [week 5, TypeScript track](../week-05.md#typescript-track) · Previous: [TS3](ts3-boundary-and-evals.md) · Next: [TS5](ts5-customer-front-end.md)*

**Goal:** build an MCP server with the official TypeScript SDK, call a real API safely from a tool, and test it without the network.

## Lesson

### The SDK and the spec

The official MCP TypeScript SDK's v2 line is "the stable release line implementing the 2026-07-28 spec", and it runs on Node.js, Bun and Deno ([MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/)). It replaces v1's single `@modelcontextprotocol/sdk` package with smaller ones: `@modelcontextprotocol/server` for servers, `@modelcontextprotocol/client` for clients, and adapters such as `@modelcontextprotocol/node` for Node's `http` server. A server registers tools on an `McpServer`, each with a zod input schema, and optionally an output schema:

```ts
server.registerTool(
  "validate_npi",
  {
    description: "...written for the model...",
    inputSchema: z.object({ npi: z.string().describe("The 10-digit NPI") }),
    outputSchema: z.object({ npi: z.string(), valid: z.boolean(), reason: z.string() }),
    annotations: { readOnlyHint: true },
  },
  async ({ npi }) => {
    const output = { npi, ...validateNpi(npi) };
    return { content: [{ type: "text", text: JSON.stringify(output) }], structuredContent: output };
  },
);
```

The handler's argument is typed from the input schema, so `npi` is a `string` with no cast. When a tool declares an `outputSchema`, the spec says servers "MUST provide structured results that conform to this schema", and a tool that returns structured content "SHOULD also return the serialized JSON in a TextContent block" ([MCP spec, Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). `readOnlyHint` describes the tool as one that changes nothing. It is only a hint: clients "MUST consider tool annotations to be untrusted unless they come from trusted servers".

### Two ways to run it

- **stdio**, for Claude Desktop or Claude Code on your own machine: `createServer().connect(new StdioServerTransport())`.
- **HTTP**, for a container or a remote client: `createMcpHandler(() => createServer())` gives a web-standard handler (a `Request` in, a `Response` out), and `toNodeHandler` mounts it on Node's `http` server. The factory "runs once per HTTP request", so each request gets a fresh server and the handler holds no state between requests ([Serving over HTTP](https://ts.sdk.modelcontextprotocol.io/v2/serving/http)). That's what lets Cloud Run run several copies behind one address. Keep the factory cheap, and create connection pools once, outside it.

When you bind to `127.0.0.1` for local testing, the SDK's `localhostHostValidation` and `localhostOriginValidation` guard against DNS rebinding, where a web page in your browser tries to talk to your local server. [`src/mcp/main.ts`](../../toolkit-ts/src/mcp/main.ts) turns them on only for localhost, because in a container the platform's ingress and authentication sit in front instead.

### Calling a real API from a tool

A tool that calls an outside API, like project 3's NPI Registry lookup, has three jobs beyond the call itself:

1. **A timeout.** Node's `fetch` has no overall timeout, and its built-in waits for headers and between body chunks are 5 minutes each ([undici](https://undici.nodejs.org/GettingStarted)). Pass `signal: AbortSignal.timeout(10_000)`, so a slow registry fails in 10 seconds instead of hanging the model's turn.
2. **A schema for the response.** The registry is outside data, so parse it (TS3). Describe only the fields you use: zod drops the rest, and a new field the registry adds won't break you.
3. **Errors the model can act on.** The NPI Registry answers some bad requests with HTTP 200 and an `Errors` list, for example `{"Errors":[{"description":"Field state requires additional search criteria",...}]}`. The spec separates protocol errors (an unknown tool, a malformed request) from tool execution errors, which go back as a normal result with `isError: true` so "language models can use [them] to self-correct and retry" ([MCP spec, Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). So the tool handler catches the error from the call and returns it as text with `isError: true`, rather than letting it escape.

### Test without the network

Make the network call injectable (`fetchFn: typeof fetch = fetch`), and test with the fixtures you recorded in [week 5 step 4](../week-05.md). For the whole server, call the HTTP handler directly with `new Request(...)`, as [`tests/mcp.test.ts`](../../toolkit-ts/tests/mcp.test.ts) does: it sends `server/discover`, `tools/list` and `tools/call` exactly as a client would, using the 2026-07-28 protocol, with no port and no process to clean up.

## Worked example: `get_provider` against the NPI Registry

This is the core of the tool you'll port. Read it, close it, then write your own version.

```ts
import * as z from "zod";

// Only the fields the tool returns. Zod drops the rest, so extra fields in a response are fine.
const Address = z.object({
  address_purpose: z.string(),
  city: z.string(),
  state: z.string(),
  telephone_number: z.string().optional(),
});
const Provider = z.object({
  number: z.coerce.string(),
  enumeration_type: z.string(),
  basic: z.object({
    first_name: z.string().optional(),
    last_name: z.string().optional(),
    organization_name: z.string().optional(),
  }),
  addresses: z.array(Address),
  taxonomies: z.array(z.object({ desc: z.string(), primary: z.boolean() })),
});
// The registry answers either with results or with an Errors list.
const NppesResponse = z.union([
  z.object({ result_count: z.number(), results: z.array(Provider) }),
  z.object({ Errors: z.array(z.object({ description: z.string() })) }),
]);

export type ProviderSummary = {
  npi: string;
  name: string;
  specialty: string | null;
  city: string | null;
  state: string | null;
};

const BASE = "https://npiregistry.cms.hhs.gov/api/";

export async function getProvider(npi: string, fetchFn: typeof fetch = fetch): Promise<ProviderSummary | null> {
  const url = `${BASE}?version=2.1&number=${encodeURIComponent(npi)}`;
  const response = await fetchFn(url, { signal: AbortSignal.timeout(10_000) });
  if (!response.ok) throw new Error(`NPI Registry answered ${response.status}`);
  const body = NppesResponse.parse(await response.json());
  if ("Errors" in body) throw new Error(body.Errors.map((e) => e.description).join("; "));
  const p = body.results[0];
  if (!p) return null;
  const location = p.addresses.find((a) => a.address_purpose === "LOCATION");
  const name = p.basic.organization_name ?? [p.basic.first_name, p.basic.last_name].filter(Boolean).join(" ");
  return {
    npi: p.number,
    name,
    specialty: p.taxonomies.find((t) => t.primary)?.desc ?? null,
    city: location?.city ?? null,
    state: location?.state ?? null,
  };
}
```

Four things to notice:

1. **`"Errors" in body`** narrows the union: after it, TypeScript knows `body` has `results`.
2. **`null` means "no such provider"**, which is a normal answer, not an error. The tool should say so plainly to the model.
3. **The practice location, not the mailing address,** is what a referral coordinator needs. The registry returns both, marked by `address_purpose`.
4. **`encodeURIComponent`** on the argument, because the model chose it, and a model's argument is outside data too.

`getProvider` throws on a registry error. The tool handler around it catches that and returns `{ content: [{ type: "text", text: error.message }], isError: true }`, so the model sees the reason and can retry.

Check every field name against your own recorded fixtures, not against this page: the fixtures are what the registry actually sent you.

## Self-check

1. Why does `createMcpHandler` take a function that builds a server, instead of a server?

    <details><summary>Answer</summary>

    It calls the function once per HTTP request, so each request gets a fresh server and nothing is shared between requests. That makes the handler stateless, so any copy behind a load balancer can answer any request.

    </details>

2. What happens to `get_provider` when the registry is slow, with and without `AbortSignal.timeout`?

    <details><summary>Answer</summary>

    Without it, `fetch` can wait minutes for a registry that's slow to answer, and the model's turn hangs. With it, the call fails after the timeout with an error the tool can report, and the model can tell the user or try again.

    </details>

3. The registry adds a new field to every result next month. Does your tool break?

    <details><summary>Answer</summary>

    No. The schema describes only the fields the tool uses, and zod drops unknown keys by default. It would break only if a field you use changed type or disappeared, and then the parse error says which one.

    </details>

4. How do you test the whole MCP server without starting it on a port?

    <details><summary>Answer</summary>

    Call the web-standard handler's `fetch` with a `new Request(...)` that carries a JSON-RPC body and the protocol headers, and read the `Response`. It's the same path a real client uses, minus the socket.

    </details>

5. Why mark `validate_npi` with `readOnlyHint: true`, and can a client rely on it?

    <details><summary>Answer</summary>

    It describes the tool as changing nothing, which helps a client decide how much to ask the user. But the spec says clients must treat annotations as untrusted unless the server is trusted, so it's a description, not a guarantee. `get_provider` only reads the public registry, so it can carry the hint too; a tool that writes, sends or deletes must not.

    </details>
