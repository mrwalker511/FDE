import { describe, expect, it } from "vitest";
import { ClaudeClient, estimateCost, FakeClient, LLMRefusalError, type MessageLike, type MessagesApi } from "../src/llm.ts";

function fakeSdk(reply: Partial<MessageLike> = {}) {
  const sent: { beta: boolean; params: Record<string, unknown> }[] = [];
  const message: MessageLike = {
    model: "claude-opus-5-6",
    stop_reason: "end_turn",
    content: [{ type: "thinking" }, { type: "text", text: "hello " }, { type: "text", text: "world" }],
    usage: { input_tokens: 1000, output_tokens: 500 },
    ...reply,
  };
  const sdk: MessagesApi = {
    messages: { create: async (params) => (sent.push({ beta: false, params: { ...params } }), message) },
    beta: { messages: { create: async (params) => (sent.push({ beta: true, params: { ...params } }), message) } },
  };
  return { sdk, sent };
}

describe("estimateCost", () => {
  it("prices known models per million tokens", () => {
    expect(estimateCost("claude-opus-5-6", 1_000_000, 1_000_000)).toBeCloseTo(24);
  });
  it("returns 0 for unknown models", () => {
    expect(estimateCost("unknown", 10, 10)).toBe(0);
  });
});

describe("ClaudeClient", () => {
  it("sends effort and fallbacks on the beta endpoint by default", async () => {
    const { sdk, sent } = fakeSdk();
    const client = new ClaudeClient({ sdk, model: "claude-opus-5-6", effort: "low" });
    const response = await client.complete("hi", { system: "be brief" });
    expect(response.text).toBe("hello world");
    expect(response.costUsd).toBeCloseTo(0.004 + 0.01);
    expect(sent[0]?.beta).toBe(true);
    expect(sent[0]?.params).toMatchObject({
      output_config: { effort: "low" },
      fallbacks: "default",
      betas: ["server-side-fallback-2026-07-01"],
      system: "be brief",
    });
  });
  it("uses the plain endpoint when fallbacks are off, with no system key when none is given", async () => {
    const { sdk, sent } = fakeSdk();
    await new ClaudeClient({ sdk, fallbacks: false }).complete("hi");
    expect(sent[0]?.beta).toBe(false);
    expect(sent[0]?.params).not.toHaveProperty("system");
    expect(sent[0]?.params).not.toHaveProperty("fallbacks");
  });
  it("throws a typed error on a refusal", async () => {
    const { sdk } = fakeSdk({ stop_reason: "refusal" });
    await expect(new ClaudeClient({ sdk }).complete("hi")).rejects.toBeInstanceOf(LLMRefusalError);
  });
  it("reads the model from FDEKIT_MODEL", () => {
    process.env["FDEKIT_MODEL"] = "claude-haiku-5-5";
    try {
      expect(new ClaudeClient({ sdk: fakeSdk().sdk }).model).toBe("claude-haiku-5-5");
    } finally {
      delete process.env["FDEKIT_MODEL"];
    }
  });
});

describe("FakeClient", () => {
  it("cycles replies and records calls", async () => {
    const fake = new FakeClient({ replies: ["a", "b"] });
    expect((await fake.complete("one")).text).toBe("a");
    expect((await fake.complete("two")).text).toBe("b");
    expect((await fake.complete("three")).text).toBe("a");
    expect(fake.calls).toEqual(["one", "two", "three"]);
  });
  it("uses a responder when given", async () => {
    const fake = new FakeClient({ responder: (p) => p.toUpperCase() });
    expect((await fake.complete("x y")).text).toBe("X Y");
  });
});
