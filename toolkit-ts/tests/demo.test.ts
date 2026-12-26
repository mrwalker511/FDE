import { describe, expect, it, vi } from "vitest";
import { firstSentence, keywordClassifier, makeHandler } from "../src/demo/api.ts";
import { classify } from "../web/src/api.ts";

const LETTER =
  "Thank you for your claim. Claim 4471 is denied. The records do not include the operative report.";

const post = (body: unknown, path = "/api/classify") =>
  new Request(`http://localhost${path}`, { method: "POST", body: typeof body === "string" ? body : JSON.stringify(body) });

describe("demo API", () => {
  const handle = makeHandler(keywordClassifier);

  it("classifies a letter and quotes the reason", async () => {
    const response = await handle(post({ letter: LETTER }));
    expect(response.status).toBe(200);
    expect(await response.json()).toEqual({
      label: "missing_documentation",
      quote: "Claim 4471 is denied.",
      source: "keyword",
    });
  });
  it("rejects bad input with a readable message", async () => {
    expect((await handle(post("not json"))).status).toBe(400);
    const short = await handle(post({ letter: "too short" }));
    expect(short.status).toBe(400);
    expect((await short.json()).error).toContain("whole letter");
    expect((await handle(post({ letter: LETTER }, "/api/other"))).status).toBe(404);
    expect((await handle(new Request("http://localhost/api/classify"))).status).toBe(405);
  });
  it("turns a classifier that breaks the contract into a 502", async () => {
    vi.spyOn(console, "error").mockImplementation(() => {});
    const broken = makeHandler(async () => ({ label: "made_up" }) as never);
    expect((await broken(post({ letter: LETTER }))).status).toBe(502);
    vi.restoreAllMocks();
  });
  it("finds the sentence that names the reason", () => {
    expect(firstSentence("Hello. Your MRI is not medically necessary. Bye.")).toBe("Your MRI is not medically necessary.");
    expect(firstSentence("No reason here")).toBe("No reason here");
  });
});

describe("front-end API client", () => {
  const handle = makeHandler(keywordClassifier);
  // Route the browser client's fetch straight into the server handler: one contract, both ends.
  const fetchFn = (async (input: string | URL | Request, init?: RequestInit) =>
    handle(new Request(new URL(String(input), "http://localhost"), init))) as typeof fetch;

  it("returns ok with validated data", async () => {
    const result = await classify(LETTER, fetchFn);
    expect(result).toMatchObject({ kind: "ok", data: { label: "missing_documentation" } });
  });
  it("passes the server's error message through", async () => {
    expect(await classify("short", fetchFn)).toEqual({ kind: "error", message: "Paste the whole letter (at least 20 characters)." });
  });
  it("handles a network failure and an unexpected body", async () => {
    const down = (async () => { throw new TypeError("fetch failed"); }) as typeof fetch;
    expect((await classify(LETTER, down)).kind).toBe("error");
    const odd = (async () => new Response(JSON.stringify({ label: 1 }), { status: 200 })) as typeof fetch;
    expect(await classify(LETTER, odd)).toMatchObject({ kind: "error", message: expect.stringContaining("doesn't understand") });
  });
});
