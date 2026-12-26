/** Reference solution for the TS2 exercise. Read it after your own version passes. */
import type * as z from "zod";
import type { LLMClient } from "../../src/llm.ts";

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
  const { text } = await client.complete(prompt, options);
  // Models sometimes wrap JSON in a ```json fence; accept that and nothing else.
  const body = /^```(?:json)?\s*([\s\S]*?)```\s*$/.exec(text.trim())?.[1] ?? text;
  let data: unknown;
  try {
    data = JSON.parse(body);
  } catch {
    throw new LLMSchemaError("reply is not JSON", text);
  }
  const parsed = schema.safeParse(data);
  if (!parsed.success) {
    const where = parsed.error.issues.map((i) => `${i.path.join(".") || "(root)"}: ${i.message}`).join("; ");
    throw new LLMSchemaError(`reply does not match the schema: ${where}`, text);
  }
  return parsed.data;
}
