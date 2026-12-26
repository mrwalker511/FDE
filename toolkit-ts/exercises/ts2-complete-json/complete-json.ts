/**
 * Exercise for module TS2: write `completeJson`.
 *
 * It asks a model for JSON, checks the reply against a zod schema, and returns a typed value.
 * Run the tests with:  npm run test:exercises -- ts2   (from toolkit-ts/)
 * They fail until you've written it. Compare with solution.ts only after they pass.
 */
import type * as z from "zod";
import type { LLMClient } from "../../src/llm.ts";

/** Raised when the reply isn't JSON or doesn't match the schema. Keeps the raw text. */
export class LLMSchemaError extends Error {
  override name = "LLMSchemaError";
  readonly raw: string;
  constructor(message: string, raw: string) {
    super(message);
    this.raw = raw;
  }
}

export async function completeJson<T extends z.ZodType>(
  client: LLMClient,
  prompt: string,
  schema: T,
  options: { system?: string } = {},
): Promise<z.infer<T>> {
  void client;
  void prompt;
  void schema;
  void options;
  throw new Error("not implemented yet");
}
