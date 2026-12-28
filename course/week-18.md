# Week 18: Observability for LLM calls

*[Course home](README.md) · Unit 5: Depth · Mon, Apr 26 to Sun, May 2 · Previous: [Week 17](week-17.md) · Next: [After week 18](../docs/3-month-plan.md#after-week-18)*

**Goal:** a trace for every request, with the Claude call inside it, and a weekly report a customer would ask for: cost per request, tail latency, error rate, and whether you met your target.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-traces-cost-and-the-number-you-promise) below.  
  **Done when:** you can say what a span is, why cache tokens can be counted twice, and what an error budget is.

- [ ] **2. Do coding problem 11** (medium)  
  Work through [problem 11: what each request cost, and how slow it was](../interview-prep/coding/11_trace_costs/README.md), one stage at a time:

  ```bash
  cd ~/code/FDE/interview-prep/coding
  uv run --with pytest pytest 11_trace_costs -k stage1
  ```

  **Done when:** all five stages pass, and you can explain why request t07 cost half of t06.

### Part 2: build

- [ ] **3. Trace the demo and read the traces with your code** (short)  
  The TypeScript demo writes spans when `FDEKIT_TRACE_FILE` is set. Run it with the keyword classifier, which needs no API key, send it a few letters, and summarize the file with your problem 11 code:

  ```bash
  cd ~/code/FDE/toolkit-ts
  FDEKIT_TRACE_FILE=traces.jsonl npm run demo
  ```

  **Done when:** your `summarize` reads the file and reports one row per request, with 0 Claude calls each.

- [ ] **4. Trace real Claude calls** (medium)  
  Run the demo again with `DEMO_USE_CLAUDE=1` and your API key, and send it the 16 synthetic letters in `examples/denials/cases.jsonl`. This makes 16 small billed calls. Summarize the traces with your problem 11 code.  
  **Done when:** your note has cost per request, p50 and p95 latency, and one sentence on where the time goes.

### Part 3: the main build

- [ ] **5. Trace the patient summaries** (long)  
  In `~/code/patient_summaries`, register an OpenTelemetry tracer provider before the first Claude call, wrap each request in a span of its own, and export the spans to a JSON-lines file in problem 11's shape. The Anthropic Python SDK adds its own `anthropic.messages.create` span under yours once a provider is registered; install `opentelemetry-sdk` for the provider and exporter. Keep the SDK's default of metadata only, so no patient text goes into spans.  
  **Done when:** one summary request produces one trace, with the Claude call as a child span carrying model and token counts, and no prompt text.

- [ ] **6. Write the weekly report and set a target** (medium)  
  Run the summaries on 30 synthetic patients and write `docs/ops-report.md`: requests, error rate, p50 and p95 latency, cost per request and per day at a stated volume, and cache tokens as a share of input. Then pick a target, such as "95% of summaries succeed in under 8 seconds", and report how much of its error budget the run used.  
  **Done when:** the report has every number, the target, and the budget left, and the target is one you could defend to the clinic.

### TypeScript track

- [ ] **7. Read how the demo traces** (short)  
  Read [`toolkit-ts/src/tracing.ts`](../toolkit-ts/src/tracing.ts) and its tests. The tests run the real SDK against a canned reply, so its real span appears with no network.  
  **Done when:** you can say what the context manager is for, and what would break without it.

### Practice engagement

- [ ] **8. Ask where logs and traces may go** (short)  
  Role-play [Priya Raman](../discovery/mock-customer/personas.md) and ask where application logs and traces must go and what may never be in them. Then ask Claude, playing Dana, who would read a weekly cost-per-request report.  
  **Done when:** your field note names where traces go, what must stay out of them, and who reads the cost report.

### Wrap-up and checkpoint

- [ ] **9. Final review of the depth weeks:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 17](week-17.md#self-check) and [week 15](week-15.md#self-check) without looking. Re-score your two focus areas in the [self-assessment](../docs/fde-plan.md#self-assessment) with this unit's evidence.

### Optional: interview rep

- [ ] **10.** Redo [design drill 5: scale, latency and cost](../interview-prep/system-design/05-scale-latency-cost.md), and use your ops report's numbers in the answer.

## Lesson: traces, cost and the number you promise

*Background for the steps above. Read it in step 1.*

### Spans and traces

A trace is one request. Each step inside it is a span: a name, a start and end time, a status, attributes, and a link to its parent span. Your web handler's span is the root, and the Claude call sits under it, so you can see how much of a slow request was the model and how much was your code.

[OpenTelemetry](https://opentelemetry.io/) is the open standard for this. Its conventions for generative AI attributes, the `gen_ai.*` names, live in their own repository ([semantic conventions for GenAI](https://github.com/open-telemetry/semantic-conventions-genai)), where every attribute is still marked "development", not stable, so expect names to change.

### What the Anthropic SDK records

Once your app registers a tracer provider, the Anthropic SDK adds an `anthropic.messages.create` span for each call. Its attributes include the requested and responding model, the stop reason, and the token counts: `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.usage.cache_read.input_tokens` and `gen_ai.usage.cache_write.input_tokens` ([span reference](https://platform.claude.com/docs/en/api/opentelemetry/spans)). Two details matter:

- **`input_tokens` already includes cache reads and writes.** The span reference says so. Add the cache attributes to it and you count those tokens twice.
- **Prompts and replies aren't recorded by default.** The SDK starts in metadata-only mode, and full content is something you turn on. For health data, leave it off: a trace backend keeps what it receives under its own access rules.

The span also covers the SDK's retries, so a slow span can be a fast call that was retried.

### What a call costs

Price each kind of token at its own rate, using the model that answered:

```text
cost = (input - cache reads - cache writes) x input price
     + cache reads x cache read price
     + cache writes x cache write price
     + output x output price
```

Anthropic's pricing page lists cache writes at 1.25 times the input price for five minutes and 2 times for an hour, and cache reads at between 0.025 and 0.1 times depending on the model ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)). Prices change, so read the page before you quote a number to a customer.

### Percentiles, not averages

An average hides the slow requests people remember. Report p50 (the typical request) and p95 (the slow tail). Google's SRE workbook makes the point with an example: if 90% of requests take 100 ms and the other 10% take 10 seconds, many users are unhappy, whatever the average says ([Implementing SLOs](https://sre.google/workbook/implementing-slos/)).

### Targets and error budgets

A service level indicator (SLI) is the share of good events: requests that succeeded fast enough, out of all requests. A service level objective (SLO) is the target for it, such as 95%. The error budget is what's left: 100% minus the target, which the workbook defines as the room you have for failures ([Implementing SLOs](https://sre.google/workbook/implementing-slos/)). If the budget is spent, reliability work comes before new features. That turns "is it good enough?" into a number you and the customer agreed on.

### Worked example: problem 11's ten requests

From `spans.jsonl` in problem 11:

| Route | Requests | p50 | p95 | Cost per request | Errors |
|---|---|---|---|---|---|
| `POST /classify` | 6 | 420 ms | 3,100 ms | $0.000034 | 1 of 6 |
| `POST /draft-appeal` | 4 | 8,100 ms | 12,500 ms | $0.045 | 0 of 4 |

Three things to read from it:

1. **Caching halved a request.** t06 and t07 send the same 6,000-token prefix. t06 writes it to the cache and costs $0.056; t07 reads it back and costs $0.027.
2. **One slow request owns the tail.** The classify route's p95 is a single 3.1-second timeout among six requests. With so few requests, p95 is just the slowest one, so don't promise a target from ten requests.
3. **An SLO turns it into a decision.** "90% of classify requests succeed in under a second" was missed: four of six were good, so the run used more than three times its error budget. That's a reason to fix the timeout before adding features, said in a way a customer can check.

## Self-check

1. You add `input_tokens`, `cache_read.input_tokens` and `cache_write.input_tokens` to get total input for a span. What's wrong?

    <details><summary>Answer</summary>

    `input_tokens` already includes cache reads and writes, so this counts them twice. Subtract them from `input_tokens` to get the uncached part, and price each part at its own rate.

    </details>

2. Why price a call by `gen_ai.response.model` rather than `gen_ai.request.model`?

    <details><summary>Answer</summary>

    The response model is the one that answered and was billed. It can differ from the requested one, for example when a fallback model answers.

    </details>

3. A customer asks for the average latency. What do you show them instead, and why?

    <details><summary>Answer</summary>

    p50 and p95 (or p99), because an average hides the slow tail that users notice. A service where most requests are fast and a few are very slow can have a fine-looking average.

    </details>

4. Your SLO is 95% of requests under 8 seconds. This week 97% met it. How much of the error budget did you use?

    <details><summary>Answer</summary>

    The budget is 5% bad requests. You had 3% bad, so you used 3/5, which is 60%, and 40% is left.

    </details>

5. Why leave the SDK's content capture at metadata only for the patient summaries?

    <details><summary>Answer</summary>

    With content on, prompts and replies, which hold patient data, go to the trace backend and are kept under its access and retention rules. Metadata (model, tokens, timing, status) answers the cost and latency questions without moving patient data.

    </details>

Next: [After week 18](../docs/3-month-plan.md#after-week-18): the capstone, the full production build, and the take-home.
