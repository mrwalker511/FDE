# Week 14: Healthcare data standards

*[Course home](README.md) · Unit 5: Depth · Mon, Mar 29 to Sun, Apr 4 · Previous: [Week 13](week-13.md) · Next: [Week 15](week-15.md)*

**Goal:** read an X12 835 remittance and check that it balances, search a FHIR server, and know which standard carries which part of a claim's life, so the appeal assistant capstone starts on solid ground.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-three-standards-one-claim) below.  
  **Done when:** you can say which standard carries a claim to a payer, which carries the payment back, and which one CMS requires for the new payer APIs.

- [ ] **2. Do coding problem 8** (medium)  
  Work through [problem 8: read an 835 remittance](../interview-prep/coding/08_x12_835/README.md), one stage at a time:

  ```bash
  cd ~/code/FDE/interview-prep/coding
  uv run --with pytest pytest 08_x12_835 -k stage1
  ```

  **Done when:** all five stages pass, and you can walk through claim C1 in `sample.835` and show that it balances.

### Part 2: build

- [ ] **3. Run five FHIR searches** (medium)  
  Use the public HAPI test server that [Synthea's FHIR page](https://github.com/synthetichealth/synthea/wiki/HL7-FHIR) points to, at `http://hapi.fhir.org/baseR4`. Only read from it: anyone can see what's stored there, so never send it anything, not even synthetic patients. Run each search with `curl` and save the commands and one line on each result to `~/fde-notes/fhir-search.md`:

  ```bash
  curl -s "http://hapi.fhir.org/baseR4/Patient?family=Smith&_count=5" | jq '.total, .link'
  ```

  1. Patients by family name, five at a time.
  2. The next page of that search, using the `next` link from the first.
  3. One patient's conditions: `Condition?patient=<id>`.
  4. That patient's observations since a date: `Observation?patient=<id>&date=ge2020-01-01`.
  5. A search with a parameter the server doesn't support. Read what comes back.

  **Done when:** the note has five searches, and says how paging works and what an unsupported parameter did.

- [ ] **4. Map the standards for the capstone** (medium)  
  In `~/fde-notes/standards-map.md`, follow one denied claim through the [appeal assistant](../projects/07-denied-claim-appeal-assistant/README.md): the claim going out, the remittance coming back, the reason codes that say why, the clinical record an appeal would cite, and where prior authorization fits. Name the standard, the segment or resource, and the source for each.  
  **Done when:** a reader who hasn't taken this course could follow the claim from the page alone.

### Part 3: the main build

- [ ] **5. Load remittances into the claims agent** (long)  
  In your [project 5](../projects/05-claims-analytics-agent/README.md) repo, write a script that makes a synthetic 835 for 50 of its claims, with charges and payments from the claims data and adjustment reasons chosen from the codes in problem 8's `CARC` table. Say in that folder's README that the files are synthetic and their reason codes are made up. Parse each file with your problem 8 code, run `check()`, and load every adjustment into an `adjustments` table (claim ID, level, group code, reason code, amount).  
  **Done when:** every generated file balances, the table's totals match what the script generated, and two new gold questions ("denied dollars by reason code", "claims where the patient owes more than $100") run through the agent.

### Practice engagement

- [ ] **6. Map Kestrel's standards with Tom** (short)  
  Role-play [Tom Okafor](../discovery/mock-customer/personas.md) again and ask which of HL7 v2, FHIR and X12 his systems send and receive, and what the FHIR API does and doesn't expose. Add one row per interface to the standards map you made this week.  
  **Done when:** your field note lists each standard Kestrel uses and one gap that would change the build.

### Wrap-up

- [ ] **7. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 13](week-13.md#self-check) and [week 11](week-11.md#self-check) without looking.

### Optional: interview rep

- [ ] **8.** Redo [coding problem 3: HL7 messages to hospital stays](../interview-prep/coding/03_hl7_timeline/README.md) from scratch, timed at 50 minutes. It uses the same idea of declared separators as the 835.

## Lesson: three standards, one claim

*Background for the steps above. Read it in step 1.*

### Who uses which

| Standard | What it carries | Where you meet it |
|---|---|---|
| HL7 v2 | Messages between systems inside a hospital, such as admissions and lab results | [Coding problem 3](../interview-prep/coding/03_hl7_timeline/README.md) |
| HL7 FHIR | Clinical and coverage data through web APIs, as typed resources | [Week 6](week-06.md#lesson-fhir-in-one-hour-and-why-ground-truth-is-a-scoping-decision) and project 4 |
| X12 | Claims, payments and other transactions between providers, clearinghouses and payers | This week and project 5 |

X12 isn't optional for claims. Under HIPAA, CMS lists the adopted standards: X12 837 version 5010 for health care claims, and X12 835 version 5010 for claim payment and remittance advice. They apply to all HIPAA covered entities: health plans, clearinghouses, and providers who send these transactions electronically ([CMS adopted standards](https://www.cms.gov/about-cms/what-we-do/administrative-simplification/hipaa/adopted-standards-operating-rules)).

### The 837 goes out, the 835 comes back

A provider sends an 837 claim: who the patient is, what was done, and what it costs. The payer decides and sends an 835: what it paid, and for every dollar it didn't pay, an adjustment with two codes.

- **The group code** says who carries the amount: CO (contractual obligation, written off by the provider), PR (patient responsibility), OA (other adjustment) or PI (payer initiated reduction).
- **The claim adjustment reason code (CARC)** says why, such as 45 (charge exceeds the fee schedule), 1 (deductible), or 50 (not deemed a medical necessity). X12 publishes the full list ([X12 CARC list](https://x12.org/codes/claim-adjustment-reason-codes)).

Remittance advice remark codes (RARCs) add detail when a reason code needs it. Cigna's 835 companion guide, for example, requires them in the `MOA` or `MIA` segments at the claim level and in the `LQ` segment at the service level for some reason codes ([Cigna companion guide](https://www.cigna.com/sites/default/files/docs/39/5010-835-companion-guide.pdf)).

Two rules carry most of the value:

- **It balances.** CMS's manual states it for Medicare's remittances: the total paid equals the submitted charges plus or minus the adjustments, and that has to hold at the service, claim and provider levels ([Medicare Claims Processing Manual, chapter 22](https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/clm104c22.pdf)). An 835 that doesn't balance can't be posted correctly.
- **$0 paid isn't the same as "denied" in the status code.** X12's interpretation says claim status 4 is only for a patient or subscriber the payer doesn't recognize; a processed claim that paid nothing still uses 1, 2 or 3 ([X12 RFI 1423](https://x12.org/resources/requests-for-interpretation/rfi-1423-835-clp02-claim-status-code-4)). Read the adjustments to find denials.

The full X12 implementation guides are sold by X12. Payers' free companion guides and the CMS manual cover what this course uses, so you don't need to buy them.

### FHIR search

A FHIR search is an HTTP `GET` on a resource type with parameters, such as `GET [base]/Observation?patient=123&date=ge2020-01-01`. The result is a `Bundle` of type `searchset`, and when there are more results than fit, it carries a `next` link to the following page; `_count` asks for a page size ([FHIR R4 search](https://www.hl7.org/fhir/R4/search.html)). A server decides which parameters it supports, so check what it does with one it doesn't, rather than assuming it filtered.

### Why FHIR matters for payers now

CMS's interoperability and prior authorization rule (CMS-0057-F) requires Medicare Advantage plans, state Medicaid and CHIP programs, Medicaid and CHIP managed care plans, and qualified health plans on the federal exchanges to run four APIs on HL7 FHIR Release 4.0.1: three new ones (Provider Access, Payer-to-Payer and Prior Authorization) and the Patient Access API from CMS's 2020 rule, which now has to include prior authorization information. The operational rules generally start Jan 1, 2026 and the API requirements generally start Jan 1, 2027, with dates varying by payer type. Prior authorization decisions are due within 72 hours for urgent requests and seven calendar days for standard ones, except for the exchange plans ([CMS fact sheet](https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-prior-authorization-final-rule-cms-0057-f)). For a forward deployed engineer, that means payers are building FHIR APIs this year and next, and denials and prior authorization are where an assistant can help.

### Worked example: does claim C1 balance?

From problem 8's `sample.835`:

```text
CLP*C1*1*405*0*183.66*13*PCN0001~
SVC*HC:99214*405*0**1~
CAS*CO*45*221.34~
CAS*PR*1*183.66~
```

1. **The claim:** charged $405, paid $0, patient responsibility $183.66, status 1 (processed as primary).
2. **The service line:** procedure 99214, charged $405, paid $0.
3. **The adjustments,** both on the service line because they follow the `SVC`: $221.34 under CO 45 (over the fee schedule, written off) and $183.66 under PR 1 (the deductible, owed by the patient).
4. **Balance the line:** $405 charged minus $0 paid is $405, and $221.34 + $183.66 is $405. It balances.
5. **Check patient responsibility:** the PR adjustments add to $183.66, which matches the claim's patient responsibility.

So nothing was denied. The payer allowed $183.66, all of it went to the deductible, and the patient owes it. Telling a billing team "the claim paid $0" would send them to appeal a claim that was processed correctly. That's the reason to read adjustments, not totals.

## Self-check

1. A provider asks why their claim "was denied" when the 835 shows status 1 and $0 paid. What do you look at, and what might you find?

    <details><summary>Answer</summary>

    The adjustments. A $0 payment with status 1 is a processed claim. If the adjustments are PR 1 (deductible) and CO 45, the patient owes the allowed amount and nothing was denied. A denial shows up as an adjustment such as CO 50, not as status 4.

    </details>

2. An 835's charge minus paid doesn't equal the sum of its adjustments. Why does that matter to a billing team?

    <details><summary>Answer</summary>

    A remittance has to balance at the service, claim and provider levels, as CMS's manual requires for Medicare's. If it doesn't, the payment can't be posted correctly, so either the parser is wrong or someone has to contact the payer.

    </details>

3. Why read the separators from the `ISA` segment instead of hard-coding `*` and `~`?

    <details><summary>Answer</summary>

    The `ISA` declares them, in fixed positions, and senders can use different characters. Hard-coding them works on one sender's files and breaks on the next.

    </details>

4. A FHIR search for a patient's observations returns 20 results. How do you know whether there are more?

    <details><summary>Answer</summary>

    Look for a `next` link in the searchset Bundle and follow it until there isn't one. The first page alone isn't the answer.

    </details>

5. Why does CMS-0057-F matter for an engagement with a Medicare Advantage plan in 2027?

    <details><summary>Answer</summary>

    The plan has to run FHIR-based Patient Access, Provider Access, Payer-to-Payer and Prior Authorization APIs, with API requirements generally starting Jan 1, 2027, and make prior authorization decisions within 72 hours for urgent requests and seven days for standard ones. Work that helps them meet those dates is work they already have to fund.

    </details>

Next: [Week 15: retrieval that you can measure](week-15.md)
