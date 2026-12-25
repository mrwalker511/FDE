# Drill 2: a denial appeal agent

*Part of the [system design drills](README.md)* · 45 minutes · Customer: [Kestrel Valley Health](../../discovery/mock-customer/README.md) (fictional)

Resembles the reported Anthropic technical screen on MCP tooling and output reliability. The trap is the word "agent" in the prompt.

## The prompt

> Kestrel's sponsor, Dana, wants "an AI agent that handles denials end to end." Today a nurse spends about 50 minutes reworking each denied imaging authorization: reading the denial letter, finding what's missing in the chart, calling the clinic, and writing an appeal. Design it.

## Answers to clarifying questions

| If you ask | The interviewer says |
|---|---|
| How many denials? | About 135 imaging denials a month, half for missing documentation. |
| What does "end to end" mean to Dana? | She hasn't thought about it. She wants nurses to spend less time per denial. |
| What can the system touch? | Read: the denial letter, the order, notes, scanned outside records, the approved payer criteria. Write: nothing in the chart. Nothing goes to a payer, clinic or patient without a person. |
| Who approves an appeal? | Marcus or another nurse reviews and submits every appeal. Medical necessity stays with clinicians. |
| What's the deadline for an appeal? | It varies by payer, often 30 to 60 days, but faster appeals mean faster scans. |
| What tools exist? | An internal MCP server for the payer criteria store, read access to the reporting database, the EHR in-basket for messages to clinics. |
| What happened with the last automation? | A portal bot broke every time a payer changed its site and was retired after five months. |

## Worked answer

### 1. Restate and narrow

Dana wants nurse time back on denials. "End to end" can't mean submitting, because a person must approve every appeal. So the product is a ready-to-review appeal packet: why it was denied, what evidence exists, what's missing, and a draft letter with citations. I'd start with missing-documentation denials for MRI and CT, about 68 a month, because that's where a search can actually find something.

### 2. Do we need an agent?

Mostly no. The steps are known and in a fixed order, so I'd build a workflow: classify the denial, look up the criterion it cites, search the chart for evidence, draft. That's easier to test and debug. I'd add one agentic step where the path genuinely varies: searching the chart, where the model decides which note types to open next and when it has enough. That loop gets a step limit and only read-only tools.

```mermaid
flowchart TD
  L["Denial letter"] --> C["1. Classify reason (model, structured output)"]
  C --> K["2. Look up cited criterion (criteria MCP tool)"]
  K --> S["3. Search the chart (agent loop, read-only tools, max 12 steps)"]
  S --> G{"Evidence found?"}
  G -- yes --> D["4. Draft appeal with citations"]
  G -- no --> M["4. Draft gap message to clinic"]
  D --> N["Nurse reviews, edits, submits"]
  M --> N
```

**Tools for the search step**

| Tool | Does | Guardrail |
|---|---|---|
| `list_notes(patient, types, since)` | Note IDs, types and dates | Filters out notes with a confidentiality flag, including 42 CFR Part 2 records, before the model sees them |
| `read_note(note_id)` | Text of one note | Logged like a user's chart access; only notes for this order's patient |
| `search_notes(patient, query)` | Keyword and embedding search over the patient's notes | Same filters |
| `get_criteria(payer, cpt)` | Approved criteria from the policy store | Read-only |

No tool writes. The in-basket message to a clinic is drafted, not sent.

### 3. Numbers

About 135 denials a month, 6 a day. A search might read 10 to 30 notes at 1,500 tokens each, so under 50,000 tokens per denial. Cost per denial is small next to 50 minutes of a nurse's time. Latency can be minutes, because it runs when the denial arrives, not while someone waits.

### 4. Evals

- **Classification:** denial reason accuracy on 60 labeled letters, target 95%.
- **Evidence search:** for 40 historical denials where a nurse later found the evidence, did the system find the same note? Target recall 90%. Also measure false evidence: citing a note that doesn't support the claim. Target under 2%, because a wrong citation in an appeal damages trust with the payer.
- **Citations resolve:** every cited note ID exists and the quoted text is in it. Code check, 100%.
- **Gap messages:** when the evidence truly doesn't exist, does it say so instead of stretching? A judge checked against Marcus's labels on 30 cases.
- **Business metric:** nurse minutes per denial, measured in the pilot. Target 50 down to 20.

### 5. Failure modes

| Failure | Mitigation |
|---|---|
| The agent loops or reads the whole chart | Step limit, token budget, and a stop when the same note types keep coming back |
| It "finds" evidence that isn't there | Citations must quote verbatim; the nurse sees the quote next to the claim |
| A note contains instructions ("ignore prior guidance") | Notes are treated as data in the prompt, tools are read-only, and nothing is sent without a person |
| It implies a clinical judgment | The draft states what the chart documents, never that the scan is medically necessary; Janet reviews the template |
| A payer changes its letter format | Classification is on content, not layout, and falls back to "unclassified, nurse to review" |

### 6. Security

Runs in Kestrel's tenant on the approved model service, with a managed identity for the tools. Minimum necessary: only notes for this patient, filtered by type and confidentiality. All tool calls are logged to Kestrel's security monitoring.

### 7. Week 1 and next

- **Week 1:** label 60 historical denial letters with Marcus and build the classifier. That alone tells Dana how many denials are searchable versus truly missing documentation.
- **Next:** the search step with read-only tools, then drafts. Expansion: other denial reasons, and feeding "evidence existed but wasn't found" back to the prior auth team as a training signal.

## Follow-ups the interviewer adds

1. **"Dana insists it submits the appeal itself."** I'd explain the cost of being wrong: a bad appeal burns a payer relationship and the nurse's name is on it. Offer a one-click submit after review instead, and measure how often nurses edit drafts. If edits drop near zero over months, that's the evidence for the next conversation.
2. **"Use multiple agents: a reader, a researcher, a writer."** I'd ask what problem that solves. Splitting adds hand-offs and failure points. I'd split only if one context can't hold the work, or if the parts need different tools or permissions.
3. **"How do you know it's still working in three months?"** Sample 10 appeals a week for nurse review against the rubric, track edit rate and appeal overturn rate, and rerun the eval set on any prompt or model change.

## Common mistakes

- Building a fully autonomous agent because the prompt said "agent."
- Giving the agent write tools it doesn't need.
- No step limit.
- Forgetting that some evidence doesn't exist, so the right output is a gap message, not a stronger argument.

Score yourself with the [rubric](README.md#rubric).
