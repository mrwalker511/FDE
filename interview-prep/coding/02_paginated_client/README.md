# Problem 2: fetch every page from a flaky API

*Part of the [coding set](../README.md)* · 45 minutes · Resembles the reported Palantir technical screen ("fetch paginated data from a REST API") and the reliability questions in OpenAI's loop (retries, idempotency, recovery).

Every FDE writes this code in the first week of an engagement: pull everything from a customer's system that's slower and flakier than its docs say. Think of `fetch` as a provider directory API like the one in [project 3](../../../projects/03-provider-lookup-mcp-server/README.md).

Edit `client.py`. Run one stage at a time:

```bash
pytest 02_paginated_client -k stage1
```

`fetch(cursor)` returns a page: `{"items": [{"id": ..., ...}, ...], "next_cursor": "..." or None}`. The first call uses `cursor=None`.

## Stage 1: follow the cursor (10 minutes)

`fetch_all(fetch)` returns every item from every page, in order, and stops when `next_cursor` is `None`.

## Stage 2: retry what's worth retrying (15 minutes)

- When `fetch` raises `TransientError`, wait and retry the same cursor. Waits double: `base_delay`, then `2 * base_delay`, then `4 * base_delay`, and so on.
- Give up after `max_retries` retries on the same page and raise the last error.
- The retry count starts fresh for each page.
- Any other exception isn't retried.
- Always wait with the `sleep` argument, never `time.sleep` directly, so tests run instantly.

## Stage 3: rate limits (5 minutes)

When `fetch` raises `RateLimited`, wait exactly `retry_after` seconds and retry. Rate limits don't count against `max_retries`.

## Stage 4: duplicates and resuming (15 minutes)

- The API sometimes repeats an item on the next page. Return each `id` once, keeping the first.
- After each page, call `on_page(next_cursor)` if it was given, so a caller can save progress.
- If `start_cursor` is given, start there instead of at `None`.

## What the interviewer is watching

- Did you separate "get one page reliably" from "walk all the pages"? That split makes stages 2 to 4 easy.
- Did you avoid retrying errors that will never succeed?
- In stage 4, did you notice that de-duplicating across a resume would need the seen IDs saved too, and say so?
- Could you explain what happens if two copies of this job run at once?

Reference answer: `../solutions/client.py`.
