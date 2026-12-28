# Drill 6: a long-running task over a huge document

*Part of the [system design drills](README.md)* · 45 minutes · Customer: [Kestrel Valley Health](../../discovery/mock-customer/README.md) (fictional)

Resembles two reported questions from Anthropic's technical use-case screen: "How would you build a reliable Claude workflow for a long-running task that risks timing out?" and "How would you manage the context window and memory when working from a large document?"

## The prompt

> Some prior auth cases come with outside records from another hospital: a faxed, scanned packet of 300 to 900 pages, in no order, with poor machine-read text. Nurses spend hours on these. Design a system that reads the whole packet and produces a timeline of the patient's treatment for one condition, with a citation to the page for every entry. The first version timed out and lost all its work halfway through a 900-page packet.

## Answers to clarifying questions

| If you ask | The interviewer says |
|---|---|
| How many packets? | About 40 a month. |
| How fast is needed? | Within a few hours of arrival is fine. Nobody waits on it live. |
| What did the first version do? | One request: all the text in one prompt, or as much as fit, then a single long answer. |
| What's in the packet? | Notes, imaging reports, therapy notes, medication lists, billing pages, fax cover sheets, blank pages. |
| What matters most in the output? | Dates, treatment type, and the page. A missed therapy episode means a denial. |
| Where does it run? | Kestrel's tenant, on the approved model service. |

## Worked answer

### 1. Restate

Two separate problems: the packet is bigger than you want in one context, and the job is longer than one request should run. The fix for both is the same shape: break the work into small, resumable steps whose results are saved, then combine the saved results.

### 2. The design

```mermaid
flowchart TD
  P["Packet arrives"] --> J["Create job record with packet hash"]
  J --> O["OCR pages, store text per page"]
  O --> C["Classify each page: note, imaging, therapy, meds, billing, blank (small model, batched)"]
  C --> F["Keep pages relevant to the condition"]
  F --> E["Extract events per chunk of 5 to 10 pages (date, type, detail, page)"]
  E --> S[("Saved results per chunk")]
  S --> M["Merge: sort, de-duplicate, resolve conflicts"]
  M --> V["Verify: each event's quote is on its cited page"]
  V --> T["Timeline for nurse review"]
```

- **Job record and checkpoints:** each step writes its output with the job ID and chunk ID. If a step fails or times out, a retry picks up from the last saved chunk, not page 1. Steps are idempotent: re-running a chunk overwrites its own result.
- **Classify first:** a cheap pass labels every page, so billing pages, cover sheets and blanks never reach the expensive extraction step. In a 900-page packet that may cut the work by half or more (an assumption to check on real packets).
- **Small chunks, structured output:** extraction returns a list of events in a fixed schema, each with a page number and a short verbatim quote. Small chunks keep each call fast and keep page citations accurate.
- **Merge in code, not in the model:** sort by date, de-duplicate the same visit mentioned in three places, and keep conflicts visible ("two dates for the same MRI, pages 212 and 640").
- **Verify:** check every quote appears on its cited page. Drop or flag anything that fails.

### 3. Why not one huge context?

Even when a model can take a very long input, one huge request is slow, costly to retry, harder to cite precisely, and loses everything on a timeout. Chunking with saved results is cheaper to retry and easier to evaluate per step. I'd use long context for the merge step only if the merged event list needs a second read, and even then it's the event list, not the raw pages.

### 4. Numbers

900 pages at about 500 tokens each is roughly 450,000 tokens of raw text. After classification, maybe half goes to extraction, in about 50 to 90 chunks. Each chunk call is quick and independent, so they run in parallel within rate limits, and the whole job finishes in minutes. 40 packets a month is small, so a batch API would fit if a few hours is acceptable, but only if the BAA covers it: these pages are PHI, and Anthropic lists its own Message Batches API as not HIPAA eligible ([data retention docs](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)). Check the tenant's managed model service the same way.

### 5. Evals

- **Page classification:** 300 labeled pages from synthetic packets; recall on "relevant" pages of 98%, because a dropped therapy page means a missed episode.
- **Event recall:** for 10 synthetic packets with a hand-built timeline, share of true events found. Target 95%.
- **Citation accuracy:** every quote on its page, 100% by code check.
- **Date accuracy:** exact date match on 95% of found events.
- **Resumability test:** kill the job at a random step, restart it, and check the output matches a clean run.

### 6. Failure modes

| Failure | Mitigation |
|---|---|
| Timeout mid-job | Checkpoints per chunk; retry resumes |
| OCR so bad a page is unreadable | Flag pages under an OCR confidence threshold for the nurse instead of guessing |
| The same event extracted twice with different dates | Merge keeps both and flags the conflict |
| A relevant page misclassified as billing | Recall target on classification; nurse can open any skipped page from the review screen |
| A page contains text that reads like instructions | Pages are passed as data; output is a fixed schema; nothing is sent anywhere without a person |

### 7. Week 1

Build three synthetic packets of 300 pages with known timelines, so there's an eval before there's a pipeline. Then build the classify step and measure it, because everything downstream depends on not dropping relevant pages.

## Follow-ups the interviewer adds

1. **"Nurses also want to ask free-text questions about the packet."** Index the page text per job so a question retrieves pages, then answers with page citations. The timeline stays the primary view.
2. **"Some packets are for patients whose records include substance use treatment."** Those are 42 CFR Part 2 records, and Kestrel's policy excludes them unless its privacy officer says otherwise. Add a classifier label for it, test it, and drop those pages before extraction.
3. **"A job is stuck at 80% for an hour."** Look at the job record for the failing chunk, its retries and its error. Add a dead-letter state so one bad chunk can't block the job; finish the rest and flag the gap.

## Common mistakes

- Answering "use a model with a bigger context window" and stopping there.
- No saved state, so every failure starts over.
- Asking the model to merge and de-duplicate what code can do exactly.
- Citations at the packet level instead of the page.

Score yourself with the [rubric](README.md#rubric).
