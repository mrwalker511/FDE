# Drill 5: 10x traffic overnight

*Part of the [system design drills](README.md)* · 45 minutes · Customer: Larkspur Outfitters (fictional online retailer)

Resembles two reported OpenAI prompts: "design a batching system for LLM queries" and "a customer's traffic jumps 10x overnight; how do you stay within latency and cost targets?" It's set outside healthcare on purpose.

## The prompt

> Larkspur Outfitters uses an LLM system you deployed to triage customer emails: it reads each email, tags the intent, drafts a reply for an agent, and flags anything urgent, like a safety complaint. It handles about 8,000 emails a day. A product recall was just announced, and tomorrow they expect 80,000. Their budget can't go up 10x. Keep it working.

## Answers to clarifying questions

| If you ask | The interviewer says |
|---|---|
| What's the latency target today? | Urgent flags within 5 minutes of arrival. Drafts within 2 hours. |
| How are requests made now? | One synchronous call per email to a large model, with a long system prompt and 12 examples. |
| What's in the new traffic? | Mostly recall questions: "Is my item affected? How do I get a refund?" Same few intents, many times. |
| Rate limits? | The current account limit would be hit at about 3x today's peak. |
| Budget? | They can spend about 2x today, not 10x. |
| Who answers? | Forty human agents today; they're adding temporary staff. |
| Anything that must not slip? | Safety complaints. A missed one is a legal and customer safety problem. |

## Worked answer

### 1. Restate

Two things must hold: urgent safety flags in 5 minutes, and total cost at about 2x. Drafts can wait. That separation is the whole design: split the work by urgency, make the urgent path small and cheap, and push everything else into slower, cheaper processing.

### 2. Numbers

- 80,000 emails a day is about 1 a second on average, with peaks maybe 3 to 4 a second right after the announcement.
- If one call today is "C" in cost, 80,000 calls the same way is 10x the budget. I need to get the average cost per email to about a fifth of today's.

### 3. The design

```mermaid
flowchart LR
  IN["Incoming email"] --> Q["Durable queue (idempotency key = message ID)"]
  Q --> T["Fast triage: small model, short prompt"]
  T --> U{"Urgent or safety?"}
  U -- yes --> H["Urgent path: large model, immediate"]
  U -- no --> R{"Known recall intent?"}
  R -- yes --> TPL["Template reply with order lookup, no model draft"]
  R -- no --> B["Batch drafting: large model via batch API"]
  H --> AG["Agent queue, top priority"]
  TPL --> AG
  B --> AG
```

| Change | Effect on cost | Effect on latency | Risk |
|---|---|---|---|
| Triage with a small model and a short prompt | Large drop: most emails never see the large model | Faster | Small model misses some urgent emails; measured below |
| Templates for the top recall intents | Removes model drafting for the biggest share of new traffic | Instant | Template is wrong for edge cases; agents can edit |
| Batch API for non-urgent drafts | Anthropic's Message Batches API is priced 50% lower, and most batches finish within an hour, with a 24-hour limit | Fits the 2-hour target most of the time; need a fallback | A slow batch misses the 2-hour target; fall back to synchronous calls past a time limit |
| Prompt caching for the long shared system prompt | Cuts the cost of repeated input on every call | Faster | Only helps if the prefix is identical; keep variable parts at the end |
| Durable queue with idempotency keys | None directly | Absorbs spikes | Without it, retries double-process emails and double-send drafts |
| Rate limits | Ask the provider for a temporary increase now; meanwhile, the queue and batch path keep you under it | Smooths peaks | An increase may not arrive in time |

### 4. Evals before turning it on

- **Urgent recall for the small model:** on 500 historical emails including every past safety complaint, recall on urgent must be 99% or better. If it falls short, route anything the small model is unsure about to the large model, and measure what share that is.
- **Intent accuracy** on the new recall intents: label 200 emails from the first hours after the announcement. Target 95%, because a wrong template annoys a customer but an agent sees it first.
- **Cost per email** in a dry run on yesterday's traffic, replayed at 10x.

### 5. Failure modes

| Failure | Mitigation |
|---|---|
| Small model misses a safety complaint | Keyword backstop for safety terms runs on every email in parallel; anything it catches goes urgent regardless |
| Batch is slow | Watchdog moves any draft older than 90 minutes to synchronous calls |
| Duplicate processing on retry | Idempotency key on message ID at every step |
| Queue grows faster than agents can work it | Dashboard with queue age by priority; tell the customer's ops lead early so they can add staff |
| Templates give wrong refund info | Recall template text is approved by Larkspur's legal and support leads; the model fills in only the order lookup |

### 6. What I'd tell the customer tonight

"Safety complaints will still be flagged within 5 minutes. Recall questions will get template replies agents can send in one click. Other drafts may take up to two hours. Spend should land near 2x today. Here's the dashboard to watch."

## Follow-ups the interviewer adds

1. **"Latency on the urgent path jumped to 40 seconds."** Check where the time goes: queue wait, model time to first token, output length, or retries. Shorten the urgent prompt, cap output tokens (it only needs a flag and a reason), and move it to its own rate limit pool.
2. **"Can you just fine-tune the small model?"** Not tonight. Fine-tuning takes labeled data and time, and the intents are new. Prompts and templates now; consider it later if the small model is the bottleneck.
3. **"Traffic drops back to normal in a week."** Keep the triage split and templates. They were cheaper all along. Retire the temporary rate limit request.

## Common mistakes

- Treating every email as equally urgent.
- Scaling the same expensive call 10x.
- No idempotency, so retries create duplicate drafts.
- Not checking that the cheap path still catches the dangerous cases.

Score yourself with the [rubric](README.md#rubric).

## Read more

- [Claude docs: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)
