import { describe, expect, it } from "vitest";
import { keywordClassify, makeClaudeTargets } from "../examples/denials/target.ts";
import { serve, keywordClassifier } from "../src/demo/api.ts";
import { FakeClient } from "../src/llm.ts";

describe("denial targets", () => {
  it("keyword baseline falls back to other", () => {
    expect(keywordClassify("Thanks for your letter.")).toBe("other");
  });
  it("Claude target reads a valid reply and keeps a bad one visible", async () => {
    const fake = new FakeClient({ replies: ['{"label": "eligibility", "quote": "Coverage ended."}', "Sure! It's eligibility."] });
    const { classify } = makeClaudeTargets(fake);
    expect(await classify("letter")).toMatchObject({ output: "eligibility" });
    expect(await classify("letter")).toMatchObject({ output: "Sure! It's eligibility." });
    expect(fake.calls[0]).toContain("<letter>");
  });
  it("demo target throws when the reply breaks the contract", async () => {
    const { classifyWithQuote } = makeClaudeTargets(new FakeClient({ replies: ['{"label": "wrong_code", "quote": "Q"}', '{"label": "nope"}'] }));
    expect(await classifyWithQuote("x")).toEqual({ label: "wrong_code", quote: "Q", source: "claude" });
    await expect(classifyWithQuote("x")).rejects.toThrow(/schema/);
  });
});

describe("demo server", () => {
  it("serves the API over real HTTP and refuses paths outside the web root", async () => {
    const server = serve(0, "127.0.0.1", keywordClassifier);
    await new Promise((r) => server.once("listening", r));
    const { port } = server.address() as { port: number };
    try {
      const ok = await fetch(`http://127.0.0.1:${port}/api/classify`, {
        method: "POST",
        body: JSON.stringify({ letter: "Coverage terminated before the date of service, eligibility denied." }),
      });
      expect(await ok.json()).toMatchObject({ label: "eligibility" });
      const escape = await fetch(`http://127.0.0.1:${port}/..%2f..%2fpackage.json`);
      expect(await escape.text()).not.toContain("fdekit-ts");
    } finally {
      server.close();
    }
  });
});
