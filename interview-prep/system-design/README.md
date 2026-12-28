# LLM system design drills

*Part of the [interview prep kit](../README.md)* · [Decomposition drills](decomposition.md) · [Loop overview](../loop-overview.md)

Six 45-minute drills, each a prompt an FDE interviewer could plausibly give, with the answers to the clarifying questions, a worked answer, the follow-ups they'll add, and the common mistakes. Four reuse the fictional [Kestrel Valley Health](../../discovery/mock-customer/README.md) case so you can go deep on one customer; two are set elsewhere so you don't only practice healthcare.

## The drills

| # | Drill | What it practices | Reported prompt it resembles |
|---|---|---|---|
| 1 | [Payer policy retrieval for prior auth](01-payer-policy-rag.md) | RAG over messy documents, citations, freshness | OpenAI: a retrieval layer over a customer's private knowledge base |
| 2 | [A denial appeal agent](02-appeal-agent.md) | Tool-using agents, when not to use one, human approval | Anthropic: MCP tooling and output reliability |
| 3 | [Evals for clinical summaries](03-evals-clinical-summaries.md) | Designing an eval suite from error analysis, judges, gates | OpenAI: evaluation design (Anthropic's job post asks for eval frameworks) |
| 4 | [Claude inside a hospital's cloud tenant](04-deploy-in-customer-tenant.md) | Deployment in the customer's environment, PHI, security review | Anthropic: security and compliance for a regulated customer |
| 5 | [10x traffic overnight](05-scale-latency-cost.md) | Throughput, latency, cost, batching, idempotency | OpenAI: batching LLM queries; a 10x traffic jump |
| 6 | [A long-running task over a huge document](06-long-running-context.md) | Context management, checkpointing, timeouts | Anthropic: a long-running task that risks timing out; context on a large document |

Each drill page says which of the reported prompts in the [loop overview](../loop-overview.md) it resembles. The prompts themselves are written for this kit.

## A shape for any LLM design answer

Interviewers say the same thing in different words: scope it yourself, name the failure modes, state the trade-offs. This eight-step shape gets you there in 45 minutes. Say the step out loud as you start it, so the interviewer can follow and redirect you.

| Step | Minutes | What you say or draw |
|---|---|---|
| 1. Restate and narrow | 3 | The user, the workflow, the one decision the system helps someone make. "I'll design for X first and come back to Y." |
| 2. Ask the five questions | 5 | Who uses it and how often; what data and where it lives; what a wrong answer costs; what must a person approve; what's the deadline or budget |
| 3. Numbers | 3 | Volume per day, tokens per request, latency target, cost per item. Round numbers are fine |
| 4. The simplest version that works | 8 | Boxes and arrows. Usually one model call with good retrieval or a fixed workflow, not an agent |
| 5. Evals | 7 | The failure categories you expect, the checks for each, the held-out set, the bar to ship, the gate in CI |
| 6. Failure modes | 7 | What breaks, how you'd know, what the user sees. Hallucinated citations, stale data, timeouts, prompt injection, cost spikes |
| 7. Security and the customer's environment | 5 | Where it runs, what data moves, who can see what, what's logged |
| 8. What you'd ship in week 1, and what's next | 4 | The first slice, the metric, the expansion path, what you'd cut if time ran short |

Leave three minutes for the interviewer's added requirement. Every drill below has two or three of those.

**Five habits that score well (Inferred from the sources in the [loop overview](../loop-overview.md))**

- Start from the user and the data, not the model.
- Say "I'd start without an agent" and give the reason, then say what would make you add one.
- Put a number on every target: "recall on documentation gaps of 95% or better, because a missed gap costs a week."
- Name one way your own design fails and how you'd catch it.
- End on what you'd ship first and how you'd know it worked.

## Rubric

Score yourself, or have a peer score you, from 1 to 4 on each row. A 3 on every row is a hire signal; a 4 on two rows is a strong one.

| Area | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Scoping | Starts drawing immediately | Asks questions but doesn't narrow | Narrows to one user and workflow, states assumptions | Narrows, and says what was left out and why |
| Simplicity | Agent and three models for a lookup | Reasonable but over-built | Simplest version first, with a reason | Simplest version, plus the signal that would justify more |
| Numbers | None | Some, not used | Volume, latency and cost drive at least one decision | Numbers change the design live when the interviewer changes them |
| Evals | "We'd test it" | Generic metrics | Failure categories, checks, a held-out set and a bar | Ties the bar to the customer's cost of a wrong answer, and gates releases on it |
| Failure modes | None | Lists generic risks | Specific failures with detection and a user-facing behavior | Includes one failure of their own design and the fix |
| Security and environment | Ignored | Mentions "be secure" | Data flow, where it runs, access, logging | Knows the customer's real approval path and designs to shorten it |
| Communication | Hard to follow | Follows but rambles | Signposts each step, checks in | Adapts to the interviewer's hints without losing the thread |

## How to practice

1. **Cold first:** read only the prompt, set a 45-minute timer, and talk through your answer out loud while you draw. Record it if you can.
2. **Then compare:** read the clarifying answers and the worked answer. Note what you missed in the rubric.
3. **Then the follow-ups:** answer each added requirement in two minutes, out loud.
4. **A week later, again:** with a peer playing interviewer, or with Claude using the prompt below. Never look at the worked answer during the attempt.

### Practice with Claude as the interviewer

Paste this into a new chat and attach the drill's page. It tells Claude to hide the worked answer from you.

```markdown
# Mock LLM system design interview

You are a senior forward deployed engineer interviewing me for an FDE role. The attached file is a design drill. It contains the prompt, the answers to clarifying questions, a worked answer and follow-ups.

## How to run it

- Read me only the section called "The prompt". Don't show or hint at the worked answer.
- When I ask a clarifying question, answer it from the "Answers to clarifying questions" section. If the section doesn't cover it, give a short, plausible answer and keep it consistent.
- Let me drive. Don't teach me during the interview. If I go quiet for long, ask "What are you thinking?"
- After about 30 minutes of my answer, add the first requirement from "Follow-ups the interviewer adds", then the second.
- Keep a rough time count and tell me when we reach 45 minutes.

## When I type "END INTERVIEW"

Step out of the role and give me feedback:

1. A score from 1 to 4 for each row of the rubric below, with one sentence of evidence for each.
2. The two most important things the worked answer covers that I missed.
3. One thing I did that the worked answer doesn't do, if it was good.
4. The single change that would raise my score most next time.

## Rubric rows

Scoping, simplicity, numbers, evals, failure modes, security and environment, communication.
```

## Sources

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), on starting with the simplest workflow and adding agents only when needed
- [Hamel Husain and Shreya Shankar: AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/), on error analysis before metrics
- [Claude docs: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing), for drill 5's batch numbers
- [CMS Interoperability and Prior Authorization final rule (CMS-0057-F) fact sheet](https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-and-prior-authorization-final-rule-cms-0057-f), for drills 1 and 2
