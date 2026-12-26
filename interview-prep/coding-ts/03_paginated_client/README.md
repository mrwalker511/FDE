# Drill 3: fetch every page from a flaky API

*Part of the [TypeScript drills](../README.md)* · About 45 minutes as a timed round · Skills: `async`/`await`, error classes, injected sleep, async generators ([TS2](../../../course/typescript/ts2-typed-claude-client.md)) · The TypeScript twin of [Python problem 2](../../coding/02_paginated_client/README.md)

Every FDE writes this in the first week of an engagement. Here `fetchPage(cursor)` returns a Promise of `{ items, nextCursor }`; the first call uses `null`.

Edit `client.ts`. Run one stage at a time:

```bash
npx vitest run 03_paginated_client -t stage1
```

## Stage 1: follow the cursor (about 10 minutes)

`fetchAll(fetchPage)` resolves to every item from every page, in order, stopping when `nextCursor` is `null`.

## Stage 2: retry what's worth retrying (about 15 minutes)

When `fetchPage` rejects with `TransientError`, wait and retry the same cursor. Waits double: `baseDelayMs`, then twice that, and so on. Give up after `maxRetries` retries on one page and throw the last error. The count starts fresh for each page. Any other error isn't retried. Always wait with the `sleep` option, so tests run instantly.

## Stage 3: rate limits (about 5 minutes)

When it rejects with `RateLimited`, wait exactly `retryAfterMs` and retry. Rate limits don't count against `maxRetries`.

## Stage 4: duplicates, resuming and stopping early (about 15 minutes)

- Return each `id` once, keeping the first.
- After each page call `onPage(nextCursor)` if given, and start at `startCursor` if given.
- Write `items(fetchPage, options)` as an `async function*` that yields items as pages arrive. A caller that `break`s out of `for await` must stop the fetching: no more pages are requested. Then rewrite `fetchAll` on top of it.

## What the interviewer is watching

- Did you separate "get one page reliably" from "walk the pages"?
- Did you use `instanceof` on error classes, not string matching on messages?
- Could you explain why `break` in `for await` stops an async generator (it calls the generator's `return`), and why a `Promise`-returning `fetchAll` can't stop early?
- Did you say what happens to de-duplication across a resume?

Reference answer: `../solutions/client.ts`.
