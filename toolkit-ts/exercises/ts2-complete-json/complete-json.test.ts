import { describe, expect, it } from "vitest";
import * as z from "zod";
import { FakeClient } from "../../src/llm.ts";

// SOLUTIONS=1 runs these tests against solution.ts, so the reference stays correct.
const mod: typeof import("./complete-json.ts") = process.env["SOLUTIONS"]
  ? await import("./solution.ts")
  : await import("./complete-json.ts");
const { completeJson, LLMSchemaError } = mod;

const Denial = z.object({ label: z.enum(["eligibility", "wrong_code"]), quote: z.string().min(1) });

describe("completeJson", () => {
  it("returns typed data when the reply matches", async () => {
    const fake = new FakeClient({ replies: ['{"label": "eligibility", "quote": "Coverage ended."}'] });
    const result = await completeJson(fake, "classify", Denial, { system: "json only" });
    expect(result).toEqual({ label: "eligibility", quote: "Coverage ended." });
    // The type is inferred from the schema: result.label is "eligibility" | "wrong_code".
    const label: "eligibility" | "wrong_code" = result.label;
    expect(label).toBe("eligibility");
  });

  it("accepts a fenced json block", async () => {
    const fake = new FakeClient({ replies: ['```json\n{"label": "wrong_code", "quote": "Q"}\n```'] });
    expect((await completeJson(fake, "p", Denial)).label).toBe("wrong_code");
  });

  it("throws LLMSchemaError with the raw text when the reply isn't JSON", async () => {
    const fake = new FakeClient({ replies: ["Sure! It's eligibility."] });
    const error = await completeJson(fake, "p", Denial).catch((e: unknown) => e);
    expect(error).toBeInstanceOf(LLMSchemaError);
    expect((error as InstanceType<typeof LLMSchemaError>).raw).toBe("Sure! It's eligibility.");
  });

  it("names the failing field when the JSON has the wrong shape", async () => {
    const fake = new FakeClient({ replies: ['{"label": "made_up", "quote": ""}'] });
    const error = await completeJson(fake, "p", Denial).catch((e: unknown) => e);
    expect(error).toBeInstanceOf(LLMSchemaError);
    expect((error as Error).message).toMatch(/label/);
    expect((error as Error).message).toMatch(/quote/);
  });

  it("sends the prompt to the client", async () => {
    const fake = new FakeClient({ replies: ['{"label": "eligibility", "quote": "q"}'] });
    await completeJson(fake, "the prompt", Denial);
    expect(fake.calls).toEqual(["the prompt"]);
  });
});
