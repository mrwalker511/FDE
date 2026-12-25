# Success metrics: <customer>, <workflow>

Agree on these with the sponsor in week 1. Every metric has a baseline, a target and a way
to measure it that the customer trusts.

| Metric | Why it matters to them | Baseline | Target | How we measure it |
|---|---|---|---|---|
| Accuracy on held-out cases | They act on the output | <x%> | <y%> | `make eval` on the test split |
| Time per item | The cost they want to cut | <minutes> | <minutes> | Timed sample of 20 items |
| Items needing a person | Their capacity | <x%> | <y%> | Share routed to review |
| Cost per 100 items | Their budget | n/a | <$> | Eval report cost line |
| p50 latency | Whether users wait | n/a | <seconds> | Eval report latency line |

## Guardrails (must never get worse)

- <for example: no PHI leaves their environment; every claim cites its source record>

## Eval set

- **Cases:** <count>, of which <count> held out and never tuned against
- **Labels by:** <who labeled them, and how disagreements were settled>
- **Judge check:** <the LLM judge's true positive and true negative rates against human labels, on labels not used to write its prompt>

## Decision rule

At the readout, the sponsor expands the pilot if <metric> reaches <target> and no guardrail
is broken.
