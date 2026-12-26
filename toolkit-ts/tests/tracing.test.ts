import { mkdtempSync, readFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import Anthropic from "@anthropic-ai/sdk";
import { InMemorySpanExporter } from "@opentelemetry/sdk-trace";
import { beforeAll, describe, expect, it } from "vitest";
import { JsonlSpanExporter, startTracing, toRecord, traced } from "../src/tracing.ts";

const memory = new InMemorySpanExporter();
beforeAll(() => {
  startTracing(memory);
});

// A canned API reply, so the real SDK runs and emits its real span with no network.
const fakeFetch = async () =>
  new Response(
    JSON.stringify({
      id: "msg_test",
      type: "message",
      role: "assistant",
      model: "claude-haiku-5-5",
      stop_reason: "end_turn",
      stop_sequence: null,
      content: [{ type: "text", text: "missing_documentation" }],
      usage: { input_tokens: 200, output_tokens: 5, cache_read_input_tokens: 1000, cache_creation_input_tokens: 0 },
    }),
    { status: 200, headers: { "content-type": "application/json", "request-id": "req_test" } },
  );

const client = new Anthropic({ apiKey: "test-key", fetch: fakeFetch as typeof fetch, maxRetries: 0 });

const handler = traced(async () => {
  await client.messages.create({
    model: "claude-haiku-5-5",
    max_tokens: 16,
    messages: [{ role: "user", content: "Classify this synthetic letter." }],
  });
  return new Response("{}", { status: 200 });
});

describe("tracing", () => {
  it("nests the SDK's span under the request span, in one trace", async () => {
    memory.reset();
    await handler(new Request("http://localhost/api/classify", { method: "POST" }));
    const [sdk, root] = memory.getFinishedSpans().map(toRecord);
    expect(root?.name).toBe("POST /api/classify");
    expect(root?.status).toBe("OK");
    expect(sdk?.name).toBe("anthropic.messages.create");
    expect(sdk?.trace_id).toBe(root?.trace_id);
    expect(sdk?.parent_span_id).toBe(root?.span_id);
  });

  it("records token usage, with cache reads inside input_tokens", async () => {
    memory.reset();
    await handler(new Request("http://localhost/api/classify", { method: "POST" }));
    const sdk = memory.getFinishedSpans().map(toRecord).find((s) => s.name === "anthropic.messages.create");
    expect(sdk?.attributes).toMatchObject({
      "gen_ai.response.model": "claude-haiku-5-5",
      "gen_ai.usage.input_tokens": 1200,
      "gen_ai.usage.cache_read.input_tokens": 1000,
      "gen_ai.usage.output_tokens": 5,
    });
    // Metadata only by default: the prompt itself is not on the span.
    expect(JSON.stringify(sdk)).not.toContain("synthetic letter");
  });

  it("marks a server error and writes JSON lines", async () => {
    memory.reset();
    await traced(async () => new Response("", { status: 502 }))(new Request("http://localhost/api/classify"));
    const spans = memory.getFinishedSpans();
    expect(toRecord(spans[0]!).status).toBe("ERROR");

    const file = path.join(mkdtempSync(path.join(tmpdir(), "spans-")), "traces.jsonl");
    const exporter = new JsonlSpanExporter(file);
    let code = -1;
    exporter.export(spans, (result) => (code = result.code));
    expect(code).toBe(0);
    const line = JSON.parse(readFileSync(file, "utf8").trim());
    expect(line).toMatchObject({ name: "GET /api/classify", status: "ERROR", parent_span_id: null });
    expect(line.end_time_unix_nano).toBeGreaterThan(line.start_time_unix_nano);
  });
});
