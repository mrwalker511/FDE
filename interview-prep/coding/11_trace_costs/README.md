# Problem 11: what each request cost, and how slow it was

*Part of the [coding set](../README.md)* · 45 minutes · The numbers a customer asks for once an LLM feature is live: cost per request, tail latency, and whether you're meeting the target you promised. Used in [week 18](../../../course/week-18.md).

`spans.jsonl` holds 23 synthetic spans from ten requests to the [demo app](../../../toolkit-ts/README.md), one span per line and in no particular order. The attribute names on the Claude calls are the ones the Anthropic SDK puts on its `anthropic.messages.create` spans ([span reference](https://platform.claude.com/docs/en/api/opentelemetry/spans)). Write your code in `traces.py`, one stage at a time:

```bash
pytest 11_trace_costs -k stage1
```

## What you need to know about spans

A trace is one request. Each step inside it is a span with a `trace_id`, its own `span_id`, its parent's `parent_span_id`, a start and end time in nanoseconds, a status (`OK` or `ERROR`), and attributes. The root span is the one whose parent isn't in the trace, and its length is how long the user waited.

Two facts about the SDK's token attributes matter for cost:

- **`gen_ai.usage.input_tokens` already includes cache reads and writes.** The span reference says so. Subtract them to get the tokens billed at the normal input price, or you'll count them twice.
- **`gen_ai.response.model` is the model that answered.** It can differ from `gen_ai.request.model`, for example when a fallback model answers, and a fallback is billed at the fallback model's prices.

Cache reads cost a fraction of normal input and cache writes cost more: 1.25 times for a 5-minute write and 2 times for a 1-hour write, with reads at 0.025 to 0.1 times depending on the model (0.05 or 0.1 for the models in this problem) ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)). The `PRICES` table in `traces.py` copies those numbers as read in December 2026. Check the page before you quote a cost to anyone.

## Stages

1. **`load_spans(text)`** parses one JSON object per line, skips blank lines, and raises `ValueError` naming the line number of a bad one. **`group_traces(spans)`** groups spans by trace, and **`root_span(trace)`** returns its one root (raise `ValueError` if there isn't exactly one).
2. **`call_cost(attributes, prices)`** returns the dollar cost of one Claude call: uncached input, cache reads, 5-minute and 1-hour cache writes, and output, each at its own price, priced by the model that answered. A call that failed before usage came back costs 0. A model missing from the table raises `KeyError`.
3. **`summarize(spans, prices)`** returns a `TraceSummary` per trace, sorted by trace ID: route (the root's name), duration in milliseconds, number of Claude calls, total cost, whether any span errored, and any models it couldn't price.
4. **`percentile(values, p)`** uses the nearest-rank method: sort, then take the value at position `ceil(p / 100 * n)`, counting from 1. **`route_report(summaries)`** returns a `RouteStats` per route, sorted by route: requests, p50 and p95 latency, total cost, cost per request, and error rate.
5. **`slo(summaries, route, threshold_ms, target)`** counts good requests (no error, and no slower than the threshold), and returns the ratio, whether it meets the target, and how much error budget is left. Google's SRE workbook defines the measure as good events over total events, and the error budget as 100% minus the target ([Implementing SLOs](https://sre.google/workbook/implementing-slos/)). Budget left is `1 - (share of bad requests) / (1 - target)`, so 0 means used up and a negative number means overspent.

## What the interviewer is watching

- Did you catch that cache tokens are inside `input_tokens`?
- Did you price by the model that answered, not the one requested?
- Did you report the unpriced model instead of silently counting it as free?
- Why p95 and not the average? (The workbook's example: if 90% of requests take 100 ms and 10% take 10 seconds, many users are unhappy. Here, one slow request out of six sets the classify route's p95.)
- Haiku 5.5 charges more per token for prompts over 100,000 tokens. Where would you add that to `call_cost`?
- Would you trust a p95 from ten requests? (No. Say how many you'd want before setting a target.)

Reference answer: `../solutions/traces.py`.
