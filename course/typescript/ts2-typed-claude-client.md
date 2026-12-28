# TS2. A typed Claude client

*[TypeScript track](README.md) · Week 2 · Steps: [week 2, TypeScript track](../week-02.md#typescript-track) · Previous: [TS1](ts1-for-python-developers.md) · Next: [TS3](ts3-boundary-and-evals.md)*

**Goal:** read a production Claude client in TypeScript, and add a method that only returns data when it matches a schema.

## Lesson

This week you call Claude from the Python toolkit. The TypeScript client in [`toolkit-ts/src/llm.ts`](../../toolkit-ts/src/llm.ts) does the same job, on the official SDK, `@anthropic-ai/sdk`. Read it next to [`toolkit/src/fdekit/llm.py`](../../toolkit/src/fdekit/llm.py): the two are written to match, so the differences you see are differences in the languages.

### One interface, two implementations

`LLMClient` is an interface with one method, `complete`. `ClaudeClient` calls the API; `FakeClient` returns canned replies and records every prompt. Everything else in the toolkit (the eval runner, the LLM judge, the demo) takes an `LLMClient`, so tests never need a network or a key. It's the same pattern as Python's `Protocol` and the [structural typing](ts1-for-python-developers.md#structural-typing) from TS1.

The client also takes its SDK as an option (`sdk?: MessagesApi`). `MessagesApi` describes only the two calls the client makes, so a test can pass a plain object, and `tsc` checks that the real `Anthropic` client fits the same shape. If the SDK ever changed those calls, the type check would fail before any test ran.

### What the SDK already does

The SDK retries connection errors, timeouts, 429 rate limits and 5xx server errors on its own, "up to two times (three attempts in all)" by default, and its `timeout` option is in **milliseconds**, where Python's is in seconds ([TypeScript SDK docs](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript)). So the client sets `maxRetries` and `timeoutMs` and adds no retry loop of its own. Writing your own on top would multiply the retries.

### Read the response by type, not by position

`response.content` is an array of blocks, and each block is one member of a discriminated union: `text`, `thinking`, `tool_use` and others. On current models with thinking on, the first block is often not text. So the client filters on `block.type === "text"` and joins those, rather than reading `content[0].text`. TypeScript won't let you read `.text` on a block until you've checked its type, which is the narrowing from TS1 doing its job.

### Refusals are a stop reason, not an exception

When a model declines, the API still answers with HTTP 200 and `stop_reason: "refusal"` ([Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons)). The client turns that into a typed `LLMRefusalError`, so callers can't mistake a refusal for an empty answer. Server-side fallbacks, on by default here as in Python, let the API retry a declined request on a fallback model inside the same call. They're a beta, and not on every platform, which is why there's a switch.

### Errors you can catch by type

The SDK throws classes such as `Anthropic.RateLimitError` and `Anthropic.AuthenticationError`, all extending `Anthropic.APIError` with a `status` field. Catch them with `instanceof`, most specific first, never by matching the message text. The toolkit's own errors follow the same rule: `LLMRefusalError`, `DatasetError`, and this week's `LLMSchemaError`.

### Asking for JSON

The model can return JSON that doesn't match what you asked for. Two layers protect you:

1. **Ask the API to enforce a schema.** With `output_config.format` set from a zod schema (`zodOutputFormat` from `@anthropic-ai/sdk/helpers/zod`) and `client.messages.parse()`, the API constrains the reply to the schema ([Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)). Still check `stop_reason` first: a reply cut short by a refusal or the token limit is not a complete object, and on the newest models a reply that missed the schema says so with `stop_reason: "schema_enforcement_failed"`.
2. **Check it yourself anyway.** A fake client, another provider or a cached reply doesn't go through the API's enforcement, and a schema can encode rules the API can't, such as "the quote must be a sentence from the letter". So `completeJson`, this week's build, parses and validates the reply on your side whatever produced it.

## Worked example: one call through `ClaudeClient.complete`

Follow it in [`src/llm.ts`](../../toolkit-ts/src/llm.ts) with the file open.

1. **Build the request.** `base` holds the model, `max_tokens`, `output_config: { effort }` and the user message. `system` is spread in only when given, so the request never sends `system: undefined`.
2. **Pick the endpoint.** With fallbacks on, it calls `sdk.beta.messages.create` with `betas: ["server-side-fallback-2026-07-01"]` and `fallbacks: "default"`. Off, it calls the plain `sdk.messages.create`.
3. **Check the stop reason** before reading anything: a refusal throws `LLMRefusalError`.
4. **Collect the text** from blocks whose `type` is `"text"`.
5. **Count the cost** from `usage.input_tokens` and `usage.output_tokens` with the price table, and return an `LLMResponse`.

Now look at [`tests/llm.test.ts`](../../toolkit-ts/tests/llm.test.ts). The `fakeSdk` helper records each request, so the first test can assert exactly what was sent: the effort, the beta flag and the system prompt. That's how you test a client without calling the API: check what you send and how you read what comes back.

## Build: `completeJson`

Write `completeJson(client, prompt, schema)` in [`toolkit-ts/exercises/ts2-complete-json/complete-json.ts`](../../toolkit-ts/exercises/ts2-complete-json/complete-json.ts). It calls `client.complete`, accepts a reply wrapped in a ` ```json ` fence, parses it, validates it with the zod schema, and returns the parsed value with the type inferred from the schema. When the reply isn't JSON or doesn't match, it throws `LLMSchemaError` with the raw text and a message that names each failing field. The tests next to it say exactly what's required. Compare with [`solution.ts`](../../toolkit-ts/exercises/ts2-complete-json/solution.ts) only after yours passes.

Hints, in the order you'll need them:

- The return type `Promise<z.infer<T>>` is what makes the result typed. `schema.safeParse(data)` returns `{ success: true, data }` or `{ success: false, error }`, a discriminated union.
- Each issue in `error.issues` has a `path` and a `message`.

## Self-check

1. Why does `ClaudeClient` take an optional `sdk` instead of always creating `new Anthropic()`?

    <details><summary>Answer</summary>

    So tests can pass a fake that records requests and returns fixed replies, with no network or key. The `MessagesApi` type keeps the fake and the real SDK the same shape, so the type check catches drift.

    </details>

2. A teammate wraps `client.complete` in a loop that retries five times on any error. What's wrong with that?

    <details><summary>Answer</summary>

    The SDK already retries rate limits and transient errors, so retries multiply: each of their attempts already makes up to four inside the SDK, because the client sets `maxRetries: 3`. It also retries errors that will never succeed, such as a bad key or a refusal. Set `maxRetries` on the client instead, and handle refusals by type.

    </details>

3. Why is `response.content[0].text` a bug on current models, and how does TypeScript help you avoid it?

    <details><summary>Answer</summary>

    With thinking on, the first block is often a `thinking` block, not text. `content` is a discriminated union, so TypeScript won't let you read `.text` until you've checked `block.type === "text"`.

    </details>

4. If the API can enforce a JSON schema, why does `completeJson` validate the reply again?

    <details><summary>Answer</summary>

    Not every reply goes through that enforcement: fakes, other providers and cached replies don't, and a reply can stop early. Your schema can also hold rules the API doesn't enforce. Checking at your own boundary is the one guarantee that holds whatever produced the text.

    </details>

5. `completeJson` throws `LLMSchemaError` with the raw text. Why keep the raw text?

    <details><summary>Answer</summary>

    So the failure can be read. In an eval, the trace should show what the model actually said, which is how you find the failure mode (week 3's open coding). A bare "invalid output" teaches you nothing.

    </details>
