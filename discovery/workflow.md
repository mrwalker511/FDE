# From discovery to a signed scope

*Part of the [discovery kit](README.md)* · [Interview guide](interview-guide.md) · [Scoping template](../toolkit/templates/engagement/scoping.md)

Discovery ends when the sponsor agrees in writing to one narrow workflow, a number to hit and the risks you'll manage. This is the path there, in about ten working days. It feeds week 1 of the [toolkit's scoping plan](../toolkit/templates/engagement/scoping.md) and lands in its scoping doc and success metrics sheet.

## The path at a glance

```mermaid
flowchart LR
  A[Pre-read and hypothesis] --> B[Sponsor call]
  B --> C[Observe the work]
  B --> D["IT, security, data, compliance"]
  C --> E[Discovery map]
  D --> F[Risk log]
  E --> G[Pick the slice]
  F --> G
  G --> H[Metrics worksheet]
  H --> I[Scoping doc]
  I --> J{Sponsor signs?}
  J -- yes --> K["Build: eval set first"]
  J -- no --> G
```

Start the IT, security, data and compliance conversations on day 2, alongside observation. Their lead times are the longest in the engagement, and they rarely shrink.

| Day | Step | Output | Done when |
|---|---|---|---|
| 0 | Pre-read and hypothesis | One-line hypothesis, call list | You know whom to talk to first |
| 1 | [Sponsor call](interview-guide.md#1-executive-sponsor) | The one number, the deadline, the approval path | Sponsor has introduced you to two or three users |
| 2 to 5 | [Observe the work](interview-guide.md#2-end-users-the-people-who-do-the-work), two or three sessions | Timed notes, failure stories, shadow tools | You've timed at least six real items |
| 2 to 5 | [IT and security](interview-guide.md#3-it-and-security), [data owners](interview-guide.md#4-data-owners), [compliance](interview-guide.md#5-privacy-and-compliance-healthcare) | Hosting answer, data map, BAA status, lead times | Every access request is filed with an owner and a date |
| 5 to 6 | [Discovery map](templates/discovery-map.md) | Nouns, verbs, systems, time per step | A user has corrected it and agrees it's right |
| 6 | [Risk log](templates/risk-log.md) and [data access checklist](risks-and-data-access.md) | Ranked risks, riskiest first | Every risk has an owner and a next step |
| 7 | Pick the slice | One workflow, scored against the others | You can say why this slice and not the others |
| 7 to 8 | [Metrics worksheet](templates/metrics-worksheet.md) | Business metric, leading metrics, eval targets, decision rule | Sponsor agrees on the number and the decision rule |
| 8 to 9 | [Scoping doc](../toolkit/templates/engagement/scoping.md) and [success metrics](../toolkit/templates/engagement/success-metrics.md) | Draft scope, reviewed with the day-to-day contact | No surprises left for the sponsor |
| 10 | Sponsor review | Signed scope | Sponsor's yes is in writing |

## Step by step

### 1. Pre-read and hypothesis

Read everything public, and anything the sponsor sent. Write one sentence: "I think the problem is X, it costs them Y, and the fix is Z." You'll be wrong. The point is to notice when you are.

### 2. Sponsor call

Use the [sponsor questions](interview-guide.md#1-executive-sponsor). The goal is the one number they'll judge you on and the approval path. Don't agree to a solution on this call, even if they arrive with one. "Let me watch the work first, and I'll come back with a scope by [date]" is the right answer.

### 3. Observe the work

Sit with two or three users. Time real items. Capture nouns and verbs. Ask for failure stories. Where the time actually goes is usually not where the sponsor said it goes, and that gap is the most valuable thing discovery finds.

### 4. Start the long-lead conversations

On day 2, book IT and security, the data owners and compliance. File the access requests the same week, even if you'll start on synthetic data. Ask each one, "how long did the last request like this take?"

### 5. Draw the discovery map

Fill in the [discovery map template](templates/discovery-map.md): the steps, who does each, the system, the nouns that go in and out, and the time each takes. Mark where the time goes and where errors start. Show it to a user and let them correct it. A map the users haven't corrected is a guess.

### 6. Log the risks

Go through the [risks and data access checklist](risks-and-data-access.md) and put everything that applies in the [risk log](templates/risk-log.md), riskiest first. In healthcare the top risks are nearly always data access, security review and PHI handling. Sequence the work so the riskiest unknowns get answered first.

### 7. Pick the slice

List the candidate workflows from the map and score each one from 1 to 5:

| Criterion | Question | Weight |
|---|---|---|
| Value | How much of the sponsor's number does it move? | 3 |
| Measurable | Can you build an eval set and a baseline for it in a week? | 2 |
| Data access | Can you get the data it needs within the engagement? | 2 |
| Risk | How bad is a wrong output, and can a person catch it? (5 is safest) | 2 |
| Feasible | Can a model do it well today, given what you saw? | 1 |

Pick the highest weighted score, and check it against your gut. Then cut it narrower: one service line, one site or the top payers, so you can show a result inside the engagement. Write down the slices you didn't pick and why. They become your expansion story at the readout.

### 8. Fill in the metrics worksheet

Use the [metrics worksheet](templates/metrics-worksheet.md) to go from the sponsor's number to metrics you can move and measure within weeks, then to eval targets. It's the thinking behind the toolkit's [success metrics sheet](../toolkit/templates/engagement/success-metrics.md). Copy the results there.

### 9. Write the scoping doc

Fill in the toolkit's [scoping template](../toolkit/templates/engagement/scoping.md). Keep it to two pages. Review it with the day-to-day contact first so the sponsor sees nothing new.

### 10. Get the sponsor's yes in writing

Walk the sponsor through the one number, the slice, what's out of scope, the top three risks and the decision rule. Ask for a written yes, even a one-line email. If they want changes, go back to step 7, not to the build.

## Saying no well

Scope creep starts on day 1. A few lines that hold the boundary without losing the room:

- "That's a good second phase. Can we prove the first one before we add it?"
- "If we add that, the readout moves out by about [weeks]. Which would you rather have?"
- "We can do that, but we'd have to drop [the thing they care about]. I don't recommend it."
- "I don't think a model should make that decision alone. Here's where a person stays in the loop."

## Handing off to the build

Discovery is done when you can start the build on the toolkit's [order of work](../toolkit/README.md#start-a-new-engagement): eval cases first, then a baseline, then improvements. Before you write code, check you have:

- [ ] A signed scope with one workflow and one number.
- [ ] A metrics worksheet with eval targets and a decision rule.
- [ ] A risk log with the top risks owned.
- [ ] Data you can use now (synthetic, de-identified or approved), and a date for the real thing.
- [ ] 10 or more real examples you've read yourself, with failure categories written down.
