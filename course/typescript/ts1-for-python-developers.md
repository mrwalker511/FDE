# TS1. TypeScript for Python developers

*[TypeScript track](README.md) · Week 1 · Steps: [week 1, TypeScript track](../week-01.md#typescript-track) · Next: [TS2](ts2-typed-claude-client.md)*

**Goal:** read and write everyday TypeScript, and know the four places it behaves differently from Python.

## Lesson

### Types are checked before the code runs, then thrown away

TypeScript is JavaScript with type annotations. A checker (`tsc`) reads the annotations and reports mistakes before anything runs. Then the annotations are removed, and what runs is plain JavaScript ([TypeScript for the New Programmer](https://www.typescriptlang.org/docs/handbook/typescript-from-scratch.html)). That's the same deal as mypy and Python: the types help you, and the program never sees them.

Node.js can now run a `.ts` file directly. It strips the types and runs the rest, and that's stable since Node 24.12 ([Running TypeScript natively](https://nodejs.org/api/typescript.html)). Stripping is not checking: `node file.ts` runs a file full of type errors without a word. So the toolkit runs `tsc --noEmit` in `npm run check`, the same way the Python toolkit runs `mypy --strict` in `make check`.

Because the types are gone at runtime, **a type can't protect you from data you didn't write**: a JSON file, an API response, a model's reply. For those you need a runtime check, which is module [TS3](ts3-boundary-and-evals.md).

### The map from Python

| Python | TypeScript | Note |
|---|---|---|
| `uv`, `pyproject.toml`, `uv.lock` | `npm`, `package.json`, `package-lock.json` | `npm ci` installs exactly the lockfile and fails if it's out of date, like `uv sync --locked` |
| `mypy --strict` | `"strict": true` in `tsconfig.json`, checked by `tsc --noEmit` | Strict mode turns on a family of stricter checks, such as null checks ([TSConfig: strict](https://www.typescriptlang.org/tsconfig/#strict)) |
| `pytest` | `vitest` | Tests are `it(...)` blocks grouped in `describe(...)`, and `expect(x).toBe(y)` takes the place of `assert` |
| `@dataclass(frozen=True)` | `interface` or `type` with `readonly` fields | Only a type, no class needed |
| `typing.Protocol` | `interface` | Both are structural: anything with the right shape fits |
| `str \| None` | `string \| undefined` (or `\| null`) | Strict mode makes you handle the missing case |
| `Literal["a", "b"]` | `"a" \| "b"` | A union of literal types |
| `typing.Any` | `any` (avoid) and `unknown` (use) | See below |
| `async def` and `await` | `async function` and `await` | A Promise starts at once; a coroutine doesn't. See below |

### Structural typing

TypeScript checks shapes, not names. If a type needs `{ complete(prompt): Promise<LLMResponse> }`, any object with that method fits, whatever its class ([Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html)). It's how Python's `Protocol` works, and the toolkit uses it the same way: `ClaudeClient` and `FakeClient` both satisfy the `LLMClient` interface, so tests swap one for the other.

### `unknown`, not `any`

`any` turns the checker off for that value: you can call anything on it and nothing is reported. `unknown` means "I don't know yet": you can't use it until you've checked what it is ([The unknown type](https://www.typescriptlang.org/docs/handbook/2/functions.html#unknown)). Data from outside your code should start as `unknown`. `JSON.parse` returns `any`, so the toolkit puts its result straight into an `unknown` variable.

### Narrowing and unions

A union such as `string | number` or `{ kind: "ok" } | { kind: "error" }` says a value is one of several things. You narrow it with an ordinary check, `typeof x === "string"` or `if (result.kind === "ok")`, and inside that branch the checker knows which one you have ([Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)). A union whose members share a literal field like `kind` is a **discriminated union**, and it's how the toolkit models results, errors and the Claude API's content blocks.

### Promises start at once

In Python, calling an `async def` function only creates a coroutine; it doesn't run until you await it or schedule it ([Coroutines and Tasks](https://docs.python.org/3/library/asyncio-task.html#coroutines)). In JavaScript, calling an `async` function starts it right away and returns a Promise ([Using promises, MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)). Two things follow:

- `const a = fetchA(); const b = fetchB(); await a; await b;` runs both at the same time. Often that's what you want.
- A Promise you never await can fail with nobody listening. Drill [ts-04](../../interview-prep/coding-ts/04_debug_async/README.md) has four bugs, and three of them come from how Promises behave.

## Worked example: turning untrusted JSON into a typed value

A webhook sends events about claims. You want a typed value, and you want a clear error for anything else. Here's the whole thing with no library, the way drill [ts-01](../../interview-prep/coding-ts/01_parse_events/README.md) asks you to do it.

```ts
type ClaimEvent =
  | { kind: "submitted"; claimId: string; amountCents: number }
  | { kind: "denied"; claimId: string; reason: string };

function parseEvent(raw: unknown): ClaimEvent {
  // 1. Start from unknown and prove the outer shape.
  if (typeof raw !== "object" || raw === null) throw new Error("event must be an object");
  const obj = raw as Record<string, unknown>;
  // 2. Check the shared fields.
  if (typeof obj.claimId !== "string") throw new Error("claimId must be a string");
  // 3. Switch on the discriminant, and check each member's own fields.
  switch (obj.kind) {
    case "submitted":
      if (typeof obj.amountCents !== "number" || !Number.isInteger(obj.amountCents)) {
        throw new Error("amountCents must be an integer");
      }
      return { kind: "submitted", claimId: obj.claimId, amountCents: obj.amountCents };
    case "denied":
      if (typeof obj.reason !== "string") throw new Error("reason must be a string");
      return { kind: "denied", claimId: obj.claimId, reason: obj.reason };
    default:
      throw new Error(`unknown kind: ${String(obj.kind)}`);
  }
}
```

Three things to notice:

1. **The only cast is `as Record<string, unknown>`,** and it's safe, because step 1 proved `raw` is a non-null object. Every field is still `unknown` until it's checked. `Number.isInteger` alone doesn't narrow the type, which is why the `typeof` check comes first.
2. **The return type does the rest.** If you return `{ kind: "denied", claimId }` and forget `reason`, `tsc` reports it.
3. **Money is in integer cents.** JavaScript's `number` is a 64-bit float, so `0.1 + 0.2` isn't `0.3`. Keep money as integer cents, as the drill does.

By TS3 you'll write this with zod in five lines. Doing it by hand once shows you what zod does for you.

## Self-check

1. `node app.ts` runs fine, but `npm run typecheck` reports an error. Which one do you believe, and why?

    <details><summary>Answer</summary>

    The type check. Node only strips the types and runs what's left; it never checks them. Treat the error as real: it marks code that can misbehave at runtime, and Node won't warn you.

    </details>

2. A function takes `data: any` and calls `data.items.map(...)`. What changes if you make it `data: unknown`?

    <details><summary>Answer</summary>

    The call stops compiling. With `unknown` you have to prove `data` is an object with an `items` array first, which is exactly the check that stops a crash on bad input. `any` hides the problem until it fails at runtime.

    </details>

3. Why can a `FakeClient` stand in for a `ClaudeClient` without inheriting from it?

    <details><summary>Answer</summary>

    TypeScript is structurally typed. Both have a `complete` method that fits the `LLMClient` signature (`FakeClient`'s ignores the options argument, and a method with fewer parameters still fits), so both satisfy the interface. It's the same idea as Python's `Protocol`.

    </details>

4. In Python, `t = asyncio_func()` does nothing until awaited. What does `const p = asyncFunc()` do in TypeScript, and what's the risk?

    <details><summary>Answer</summary>

    It starts the work at once and returns a Promise. If you never await it, or never attach a `.catch`, a failure has nobody to report to, and the code that depends on it runs before it has finished.

    </details>

5. In the worked example, what does the `switch` on `obj.kind` give you that a chain of `if (obj.reason)` checks doesn't?

    <details><summary>Answer</summary>

    It checks the discriminant first, so each branch checks only the fields that member needs, and an unknown kind fails loudly instead of being guessed from which fields happen to be present. It also matches the discriminated union in the type, so the checker narrows the value in each branch.

    </details>
