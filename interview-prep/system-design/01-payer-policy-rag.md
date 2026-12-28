# Drill 1: payer policy retrieval for prior auth

*Part of the [system design drills](README.md)* · 45 minutes · Customer: [Kestrel Valley Health](../../discovery/mock-customer/README.md) (fictional)

Resembles the reported OpenAI prompt "design a retrieval layer for a customer's private knowledge base," with a healthcare twist: the documents change every quarter and a wrong answer gets a scan denied.

## The prompt

> Kestrel Valley Health's prior authorization team checks every imaging order against the payer's criteria. Today the criteria live in a 400-row spreadsheet one person maintains, and it's eight months out of date. The payers publish their policies as PDFs and web pages. Design a system that tells a specialist, for a given order, exactly what the payer requires and where that requirement is written.

## Answers to clarifying questions

Use these only after you've asked. If you didn't ask, that's a scoping miss.

| If you ask | The interviewer says |
|---|---|
| Which payers and services? | Start with MRI and CT for Payers A, B and C. They're 68% of imaging volume: about 860 of the 1,270 imaging orders a month. |
| How many policy documents? | About 140 PDFs and pages across the three payers, 5 to 60 pages each. Some are scans. Each payer updates some policies every quarter. |
| Who uses the answer? | Nine specialists and Rosa, the lead. They need to see the exact policy text. Rosa reviews any change to the criteria. |
| What does a wrong answer cost? | A missed requirement means a denial, about 50 minutes of rework and a rescheduled scan. An extra requirement wastes a specialist's time but doesn't cause a denial. |
| Does it need patient data? | Not for this part. Policies are public or payer-provided. Matching the criteria to a chart is a separate system. |
| Where does it run? | Kestrel's cloud tenant. The model service there is approved. |
| Latency? | A specialist looks up a policy while working an order. Under five seconds is fine. |
| Do payers have an API for this? | Payer C (Medicare Advantage) is covered by the CMS prior authorization rule (CMS-0057-F), which requires a Prior Authorization API by Jan 1, 2027. Nobody knows yet whether Payer C's will be live on time or cover imaging documentation rules. Payers A and B are commercial employer plans, which the rule doesn't cover (it covers Medicare Advantage, Medicaid and CHIP, and plans sold on the federal exchanges). |

## Worked answer

### 1. Restate and narrow

The real product is a correct, current, cited list of criteria per payer and procedure code, not a chatbot. Rosa's spreadsheet is the right shape; it's just stale and hand-maintained. I'd design for "given payer and CPT code, return the criteria with quotes and links," and treat free-text questions as a later feature.

### 2. Numbers

- About 140 documents, say 3,000 pages. At roughly 600 tokens a page that's under 2 million tokens. Small. Re-processing everything costs little, so I can afford to re-extract whenever a document changes.
- Lookups: about 860 orders a month is about 40 a working day. Load is not the problem. Correctness and freshness are.

### 3. The simplest version that works

Two parts. An offline pipeline turns policies into structured criteria that Rosa approves. An online lookup reads those approved criteria, with the source quote attached. The model never answers a specialist from raw retrieval alone.

```mermaid
flowchart LR
  subgraph Offline["Offline, on a schedule"]
    S["Payer sites and PDFs"] --> F["Fetch and hash"]
    F --> X{"Changed?"}
    X -- yes --> P["Parse and OCR"]
    P --> E["Extract criteria per code, with quotes"]
    E --> D["Diff against approved criteria"]
    D --> R["Rosa reviews and approves"]
  end
  R --> DB[("Approved criteria store")]
  subgraph Online["Online lookup"]
    Q["Payer + CPT code"] --> DB
    DB --> A["Criteria with quote, page and link"]
  end
```

- **Fetch and hash:** pull each policy on a schedule, store the file and its hash, and only re-process what changed. Store the effective date from the document.
- **Parse:** text PDFs through a PDF parser, scans through OCR, keeping page numbers. Flag low-confidence OCR pages for a person.
- **Extract:** for each policy, a model call per section that returns structured criteria: code, criterion, the exact quote, page. Validate that every quote appears verbatim in the source text. Reject anything that doesn't.
- **Diff and approve:** show Rosa only what changed since the approved version. This turns her eight-month backlog into a weekly 20-minute review.
- **Online:** a lookup by payer and code. No retrieval needed at request time, because the approved store is already keyed by code.

**Why not plain RAG at query time?** Embedding search over chunks would sometimes miss the one paragraph with the exception, and a specialist can't tell a complete answer from a partial one. A structured, reviewed store makes completeness checkable and gives Rosa a place to say "that's wrong." I'd still keep an embedding index over the policy text for the free-text questions later.

### 4. Evals

- **Failure categories I'd expect, before measuring:** missed criterion, wrong code mapping (with contrast versus without), stale version, invented or paraphrased quote, a criterion from the wrong plan type.
- **Checks:** quote appears verbatim (code check, must be 100%); criteria recall against a gold set Rosa builds for the 30 highest-volume codes (target 98%, because a miss causes a denial); precision (target 90%, because extras only cost time); correct effective date (code check).
- **Gold set:** Rosa and one specialist label 30 code and payer pairs from the current policies. Hold out 10.
- **Gate:** no extraction change ships unless held-out recall stays at or above the bar.

### 5. Failure modes

| Failure | How I'd know | What the user sees |
|---|---|---|
| A payer changes a page layout and fetch breaks | Fetch job alerts when a document's size or hash fails to parse | A banner: "Payer B policies last checked 9 days ago" |
| Policy changed but nobody approved the diff | Age of oldest pending diff on Rosa's queue | The old criteria with a "pending update" marker |
| Extraction invents a quote | Verbatim check fails | Nothing; the criterion is rejected before review |
| OCR garbles a scanned policy | Low OCR confidence | Page flagged for manual entry |
| Prompt injection inside a fetched page | Inputs are public documents, so low risk, but extraction output is structured and validated | No free-text from the model reaches the user without review |

### 6. Security and environment

No PHI in this system, which is worth saying out loud: it means it can start before the BAA and data governance requests clear. It runs in Kestrel's tenant anyway, so the later chart-matching system can read the store directly.

### 7. Week 1 and next

- **Week 1:** fetch and parse Payer A's imaging policies, extract the top 10 codes, and sit with Rosa to compare against her spreadsheet. That comparison is the first eval set.
- **Next:** Payers B and C, then the chart-matching system that uses this store. When Payer C's prior authorization API arrives under the CMS rule, use its coverage and documentation requirements as a second source and diff the two.
- **If time runs short:** cut free-text questions and scanned policies first. Never cut the verbatim quote check.

## Follow-ups the interviewer adds

1. **"Rosa says she doesn't have time to review diffs."** Measure the review load first; I'd expect 20 to 40 changed criteria a quarter across three payers. Offer to batch reviews weekly, show only changes, and pre-sort by order volume so she reviews what matters first. If she still can't, the sponsor has to assign a reviewer, because unreviewed criteria shouldn't drive submissions.
2. **"Now do it for all 40 payers."** The pipeline scales; the review doesn't. I'd rank payers by volume, cover the top ones with review, and mark the long tail as "unreviewed, check the source" with the quote and link.
3. **"Can it just tell the specialist whether the order meets the criteria?"** That's a different system with PHI, the chart-matching step. It reads this store. I'd keep them separate so the policy store can be tested and approved without patient data.

## Common mistakes

- Jumping to a vector database before asking how many documents there are.
- Treating freshness as an afterthought, when staleness is the problem the customer described.
- No human owner for the criteria.
- A recall target with no reason behind it.

Score yourself with the [rubric](README.md#rubric).
