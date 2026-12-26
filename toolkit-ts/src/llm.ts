/**
 * A small typed Claude client with cost logging, plus a fake client for tests.
 *
 * The TypeScript twin of toolkit/src/fdekit/llm.py. Every engagement needs the same few
 * things from an LLM call: a model name from config, timeouts and retries, token counts and
 * an estimated cost for the eval report, and a fake that tests can use without a network or
 * an API key.
 *
 * Credentials come from the environment, never from code: run `ant auth login` or set
 * ANTHROPIC_API_KEY. The model comes from FDEKIT_MODEL.
 */
import Anthropic from "@anthropic-ai/sdk";

export const DEFAULT_MODEL = "claude-opus-5-6";

/** USD per million tokens [input, output]. Check current prices before quoting a customer. */
export const PRICES_PER_MTOK: Readonly<Record<string, readonly [number, number]>> = {
  "claude-opus-5-6": [4.0, 20.0],
  "claude-opus-5-5": [4.0, 20.0],
  "claude-sonnet-5-6": [2.0, 10.0],
  "claude-haiku-5-5": [0.1, 0.5],
};

export type Effort = "low" | "medium" | "high" | "xhigh" | "max";

export interface LLMResponse {
  readonly text: string;
  readonly model: string;
  readonly inputTokens: number;
  readonly outputTokens: number;
  readonly costUsd: number;
  readonly stopReason: string | null;
}

/** Anything that can complete a prompt. ClaudeClient and FakeClient both satisfy it. */
export interface LLMClient {
  complete(prompt: string, options?: { system?: string }): Promise<LLMResponse>;
}

/** Raised when the model (and any fallback) declined the request. */
export class LLMRefusalError extends Error {
  override name = "LLMRefusalError";
}

/** Estimated USD cost, or 0 when the model is not in the price table. */
export function estimateCost(model: string, inputTokens: number, outputTokens: number): number {
  const price = PRICES_PER_MTOK[model];
  if (price === undefined) return 0;
  return (inputTokens * price[0] + outputTokens * price[1]) / 1_000_000;
}

/** The slice of a Messages API response this client reads. Lets tests pass a plain object. */
export interface MessageLike {
  readonly model: string;
  readonly stop_reason: string | null;
  readonly content: ReadonlyArray<{ readonly type: string; readonly text?: string }>;
  readonly usage: { readonly input_tokens: number; readonly output_tokens: number };
}

/** The two SDK calls this client makes. The real Anthropic client satisfies it. */
export interface MessagesApi {
  messages: { create(params: Anthropic.MessageCreateParamsNonStreaming): Promise<MessageLike> };
  beta: {
    messages: { create(params: Anthropic.Beta.MessageCreateParamsNonStreaming): Promise<MessageLike> };
  };
}

export interface ClaudeClientOptions {
  model?: string;
  maxTokens?: number;
  effort?: Effort;
  /** Milliseconds. The TypeScript SDK measures timeouts in ms, the Python SDK in seconds. */
  timeoutMs?: number;
  maxRetries?: number;
  /**
   * Server-side refusal fallbacks, on by default. Turn them off on platforms that don't
   * support them (Claude Platform on AWS, Bedrock, Vertex, Foundry). They are a beta and
   * Anthropic's HIPAA eligibility table doesn't list them, so for PHI confirm your BAA
   * covers them or turn them off.
   */
  fallbacks?: boolean;
  /** Inject a fake SDK in tests. */
  sdk?: MessagesApi;
}

/**
 * Thin wrapper over the official Anthropic SDK. The SDK already retries rate limits and
 * transient errors (`maxRetries`), so this class adds no retry loop of its own.
 */
export class ClaudeClient implements LLMClient {
  readonly model: string;
  readonly maxTokens: number;
  readonly effort: Effort;
  readonly fallbacks: boolean;
  private readonly sdk: MessagesApi;

  constructor(options: ClaudeClientOptions = {}) {
    this.model = options.model ?? process.env["FDEKIT_MODEL"] ?? DEFAULT_MODEL;
    this.maxTokens = options.maxTokens ?? 16000;
    this.effort = options.effort ?? "medium";
    this.fallbacks = options.fallbacks ?? true;
    this.sdk =
      options.sdk ??
      new Anthropic({ timeout: options.timeoutMs ?? 120_000, maxRetries: options.maxRetries ?? 3 });
  }

  async complete(prompt: string, options: { system?: string } = {}): Promise<LLMResponse> {
    const base = {
      model: this.model,
      max_tokens: this.maxTokens,
      output_config: { effort: this.effort },
      messages: [{ role: "user" as const, content: prompt }],
      ...(options.system ? { system: options.system } : {}),
    };
    const response = this.fallbacks
      ? await this.sdk.beta.messages.create({
          ...base,
          betas: ["server-side-fallback-2026-07-01"],
          fallbacks: "default",
        })
      : await this.sdk.messages.create(base);

    if (response.stop_reason === "refusal") {
      throw new LLMRefusalError(`Model declined the request (${response.model})`);
    }
    // content is a discriminated union: narrow on .type before reading .text.
    const text = response.content
      .filter((block) => block.type === "text")
      .map((block) => block.text ?? "")
      .join("");
    const { input_tokens, output_tokens } = response.usage;
    return {
      text,
      model: response.model,
      inputTokens: input_tokens,
      outputTokens: output_tokens,
      costUsd: estimateCost(response.model, input_tokens, output_tokens),
      stopReason: response.stop_reason,
    };
  }
}

/**
 * Returns canned replies so tests and CI never call the API. `replies` is cycled in order;
 * `responder` (if given) builds a reply from the prompt. Every prompt is kept in `calls`.
 */
export class FakeClient implements LLMClient {
  readonly calls: string[] = [];
  private readonly replies: readonly string[];
  private readonly responder: ((prompt: string) => string) | undefined;
  readonly model: string;

  constructor(
    options: { replies?: readonly string[]; responder?: (prompt: string) => string; model?: string } = {},
  ) {
    this.replies = options.replies ?? ["ok"];
    this.responder = options.responder;
    this.model = options.model ?? "fake-model";
  }

  async complete(prompt: string): Promise<LLMResponse> {
    this.calls.push(prompt);
    const text = this.responder
      ? this.responder(prompt)
      : (this.replies[(this.calls.length - 1) % this.replies.length] ?? "");
    return {
      text,
      model: this.model,
      inputTokens: prompt.split(/\s+/).filter(Boolean).length,
      outputTokens: text.split(/\s+/).filter(Boolean).length,
      costUsd: 0,
      stopReason: "end_turn",
    };
  }
}
