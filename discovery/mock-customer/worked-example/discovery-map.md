# Discovery map: Kestrel Valley Health, advanced imaging prior authorization

Practice case, fictional · Reviewed with: Rosa Delgado, Kevin Park, Marcus Bell · Status: agreed

## The workflow in one line

Imaging order signed → criteria looked up → chart searched for evidence → gaps sent to the nurse or clinic → packet entered in the payer portal → status tracked. About 33 minutes of specialist time per item, roughly 1,270 imaging requests a month, 864 of them for Payers A, B and C.

## Steps

| # | Step (verb) | Who | System | In (nouns) | Out (nouns) | Minutes (observed) | Where errors start |
|---|---|---|---|---|---|---|---|
| 1 | Pick up the order from the work queue | Specialist | EHR work queue | Order, CPT code, payer | Claimed order | 1 | |
| 2 | Look up the payer's criteria | Specialist | Criteria sheet (spreadsheet) | Payer, CPT code | Criteria list | 5 | Sheet is out of date |
| 3 | Check the code matches the note | Specialist | EHR | Order, note | Confirmed code | 2 | With versus without contrast |
| 4 | Search the chart for evidence | Specialist | EHR notes, scanned outside records | Criteria list, notes, PDFs | Evidence for each criterion | 20 | Evidence in scanned records missed |
| 5 | Decide if a gap needs the nurse | Specialist | EHR | Evidence, criteria | Gap or complete | 1 | |
| 6 | Work the gap | Nurse reviewer | Phone, EHR in-basket | Gap, clinic | Documentation, or a new order, or a peer-to-peer | 30+ (Marcus) | Clinic called a week after the order |
| 7 | Enter the packet in the portal | Specialist | Payer portal | Evidence, codes | Submitted request | 5 | Portal quirks |
| 8 | Track status and record the auth number | Specialist | Payer portal, EHR | Request | Auth number, or a denial | 2 | Auth expires before a rescheduled scan |

## Where the time goes

Across six timed items (208 minutes): searching the chart 58%, looking up criteria 14%, portal entry 15%, messages and notes 13%. Rosa's own study of 40 packets put the median at 34 minutes. The longest item (61 minutes) was a newer specialist searching for physical therapy history note by note.

## Nouns

| Noun | What it is, in their words | Where it lives | Structured or free text |
|---|---|---|---|
| Order | "The imaging order the doctor signed" | EHR reporting database | Structured, but the reason field often says "see note" |
| CPT code | "The exam code, with or without contrast" | Order; scheduled exam | Structured; ordered and scheduled codes can differ |
| Criteria | "What the payer wants to see for that code" | Rosa's criteria sheet; payer policy documents | Semi-structured spreadsheet; policy PDFs |
| Conservative therapy | "PT, meds, how long they've had the pain" | Clinic notes, PT notes, outside records | Free text |
| Prior imaging | "X-ray or CT before the MRI" | Results, outside records | Mixed |
| Outside record | "The faxes" | Scanned PDFs attached to the chart | Machine-read text, uneven quality |
| Packet | "Everything we send the payer" | Payer portal | Portal form fields and attachments |
| Gap | "Something the payer wants that we can't show" | Specialist's judgment | None today |
| Auth number | "The approval" | Portal, then the EHR | Structured |

## Verbs that need judgment

- **Deciding whether a criterion is met:** the specialist matches evidence to criteria. They want to see the source for every match.
- **Deciding medical necessity:** the nurse reviewer and the ordering clinician only. Never a tool.
- **Deciding what to ask the clinic for:** the nurse reviewer. A tool can draft the question; a person sends it.

## Shadow tools

- **The criteria sheet:** 400-plus rows, payer by code, last fully updated about eight months ago. Says the official systems hold no current, structured payer criteria.
- **Kevin's tricks doc:** which note types to check first. Says the knowledge of where evidence lives is in people's heads.
- **Sticky notes with portal quirks:** says portals vary, but this is a small share of the time.

## Failure categories

| Category | Example | How often | What it costs |
|---|---|---|---|
| Evidence exists but wasn't found | PT notes in a scanned outside record | Most common in denials Rosa recalls | A denial, about 50 minutes to rework, a rescheduled scan |
| Evidence doesn't exist | No conservative therapy tried or documented | About half of flagged gaps (Marcus) | A week's delay; caught late, the patient is rescheduled |
| Code mismatch | Order with contrast, note without | A few a month | A denial |
| Criteria out of date | Payer changed its rule last quarter | Unknown; learned from denials | Denials until the sheet is updated |
| Authorization expired | Scan rescheduled past the auth window | Mentioned, not measured | A new request, or a denial |

## Candidate slices

| Slice | Value (x3) | Measurable (x2) | Data access (x2) | Risk (x2) | Feasible (x1) | Total |
|---|---|---|---|---|---|---|
| Imaging packet prep with gap flags, top 3 payers | 4 | 5 | 3 | 4 | 4 | 40 |
| Payer criteria kept current from policy documents | 2 | 4 | 5 | 5 | 4 | 38 |
| Denial appeal drafting | 3 | 4 | 3 | 3 | 4 | 33 |
| All services, all payers | 5 | 2 | 1 | 3 | 2 | 29 |
| Portal submission automation | 2 | 3 | 3 | 2 | 2 | 24 |
