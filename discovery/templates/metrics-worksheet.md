# Metrics worksheet: <customer>, <workflow>

<date> · <your name> · Agreed with: <sponsor> · Status: draft

The thinking behind the toolkit's [success metrics sheet](../../toolkit/templates/engagement/success-metrics.md). Work down the page: from the sponsor's number, to metrics you can move and measure inside the engagement, to eval targets the build is held to. Copy the results into the success metrics sheet when the sponsor agrees.

## 1. The business outcome

- **The sponsor's number, in their words:** "<quote>"
- **How it's measured today:** <report, owner, how often>
- **Baseline:** <value, over what period>
- **Why it lags:** <how long after a change the number moves, for example 30 to 60 days for denials>

## 2. From outcome to what you can move

Most business numbers move too slowly to steer an engagement by. Break the outcome into the drivers your slice touches, and pick leading metrics you can measure weekly.

| Driver of the outcome | Does our slice touch it? | Leading metric | Baseline | How we measure it |
|---|---|---|---|---|
| | | | | |

## 3. Targets

Set each target with the sponsor and write down where the number came from: a benchmark, the best user's performance, what the business case needs.

| Metric | Baseline | Target | Source of the target | Measured by |
|---|---|---|---|---|
| | | | | |

## 4. Eval targets (the definition of done for the build)

What the system must score on held-out cases before users see it. Each one is a binary check you can run with `make eval`.

| Eval metric | What counts as a pass | Toolkit scorer | Target | Why this target |
|---|---|---|---|---|
| | | `field_match:<field>`, `contains`, `regex:<pattern>` or `llm_judge` | | |

## 5. Guardrails (must never get worse)

- <for example: no PHI leaves the customer's environment>
- <for example: every factual statement cites a source document>
- <for example: nothing is submitted without a person's approval>

## 6. Eval set plan

- **Where the cases come from:** <historical items, de-identified; synthetic; written with users>
- **Count:** <30 or more to start; more for each tag you need to report>
- **Held out:** <count, never tuned against>
- **Tags to slice by:** <payer, service line, site, difficulty, failure category>
- **Who labels them, and how disagreements are settled:** <names or roles>
- **Judge check:** <if an LLM judge is used, its true positive and true negative rates against human labels on 30 or more cases, with failures among them>
- **Failure categories seen in discovery:** <from the discovery map>

## 7. Value math

Rough, and labeled as an estimate. The readout will replace it with measured numbers.

| Line | Value | Source |
|---|---|---|
| Volume | <items per month> | |
| Time saved per item | <minutes> | Observed baseline minus target |
| Hours saved per month | <hours> | Volume x time saved / 60 |
| Other value | <for example: denials avoided x cost per denial> | |
| Cost to run | <model and hosting cost per month> | Eval report cost line x volume |

## 8. Decision rule

At the readout, the sponsor will <expand / change / stop> if <metric> reaches <target> on held-out cases, <leading metric> reaches <target> in the pilot, and no guardrail is broken.
