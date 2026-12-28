# Scoping: Kestrel Valley Health, imaging prior authorization packet prep

Practice case, fictional · Day 9 of discovery · Status: signed by the sponsor

Built from the toolkit's [scoping template](../../../toolkit/templates/engagement/scoping.md).

## The problem in their words

- **Who does the work today:** the central prior authorization team in revenue cycle: one lead, nine specialists and two nurse reviewers. They handle about 3,100 requests a month; advanced imaging is about 1,270 of them.
- **What they do:** a specialist looks up the payer's criteria in a spreadsheet, searches the chart for evidence of each one (physical therapy, medications, how long symptoms have lasted, prior imaging), sends gaps to a nurse who calls the ordering clinic, then enters the packet in the payer's portal and tracks the decision. See the [discovery map](discovery-map.md).
- **What it costs them:** 34 minutes per imaging packet, 58% of it searching the chart. An initial denial rate of 10.6% on imaging, half of it for documentation. A median of 3.4 business days from order to submission, and patients' scans rescheduled while authorizations are pending.
- **Why now:** the board's goal is to cut the initial denial rate for prior authorization services from 9.8% to 7% by June 30, and patient complaints about rescheduled scans have reached the CEO.

## What we will build

- **In scope:** a packet prep assistant for MRI and CT orders with Payers A, B and C (68% of imaging volume). Each morning, for every new order from the nightly extract, it checks each payer criterion against the order, notes and scanned outside records; cites the evidence for each; lists gaps; checks the code against the note; and drafts a short summary and a gap message to the ordering clinic. Specialists see it on a review screen inside Kestrel's tenant, signed in with Kestrel's single sign-on. Payer criteria are structured from the payers' current policy documents and reviewed by Rosa.
- **Out of scope:** entering or submitting anything in payer portals; contacting payers, clinics or patients; writing to the chart; deciding medical necessity; other services and payers; denial appeals, which are the expansion path (see [project 7](../../../projects/07-denied-claim-appeal-assistant/README.md)); real-time help at order signing.
- **Where a person stays in the loop:** a specialist reviews every packet and submits it. During the pilot a nurse reviews every gap message before a specialist sends it to the clinic. Medical necessity stays with nurses and clinicians.

## How we will know it works

See the [success metrics](success-metrics.md) and the [metrics worksheet](metrics-worksheet.md). The number Dana cares about most is the initial denial rate. Because it lags by 30 to 60 days, the decision at the readout rests on minutes per packet, gaps flagged within a day, and the eval scores. This slice alone accounts for about 0.8 of the 2.8 points she needs; expansion covers the rest.

## Data and access

- **Data we need:** imaging orders, notes and the machine-read text of scanned outside records for the patients on those orders, from the nightly reporting extract. The FHIR API doesn't expose documents today, and turning it on would take six weeks or more, so the extract is the route. A day's lag is fine for this workflow.
- **Sensitive data:** PHI. Only the notes and fields the criteria need (minimum necessary). Notes with a confidentiality flag, including substance use treatment records under 42 CFR Part 2 and behavioral health notes, are filtered out before anything is read. Building starts on synthetic data; real data is used only inside Kestrel's tenant by people with approved accounts. Janet Liu approves.
- **Systems and credentials:** Kestrel's cloud tenant and its managed model service, already under Kestrel's BAA. Accounts through Kestrel's identity system once our company's BAA is signed. Managed identities for services, audit logs to Kestrel's security monitoring, no PHI in our own tools. Priya Raman approves the architecture; Tom Okafor approves the data request.

## Plan

| Week | Milestone | Done when |
|---|---|---|
| 1 to 2 | Discovery and scope | Dana signs this doc; BAA, data governance and architecture requests filed |
| 3 | Payer criteria structured; synthetic eval set and baseline | Rosa approves the criteria; baseline recorded on 50 held-out synthetic cases |
| 4 to 6 | Build and improve on synthetic data | Synthetic held-out scores meet the eval targets; architecture review passed; BAA signed |
| 7 | Deploy in Kestrel's tenant; label real historical packets | Real held-out baseline recorded |
| 8 | Improve on real data | Real held-out scores meet the eval targets |
| 9 to 11 | Pilot with three specialists and one nurse | Pilot users finish real packets with it for three weeks |
| 12 | Readout | Dana decides to expand, change or stop |

## Risks and open questions

The full list, riskiest first, is in the [risk log](risk-log.md). The top three set the critical path:

- **Our BAA isn't signed in time:** build on synthetic data until it is; legal review starts in week 1.
- **Security review becomes a full vendor review:** run only on services already in Kestrel's tenant and BAA, which needs a three-to-four-week architecture review instead of about 13 weeks.
- **Data governance takes five weeks or more:** file in week 1, ask only for the fields the criteria need.

Open question: whether Payer C's Medicare Advantage criteria differ enough by plan to need their own rules. Rosa to confirm in week 3.

## People

- **Sponsor:** Dana Whitfield, VP of Revenue Cycle
- **Day-to-day contact:** Rosa Delgado, Prior Authorization Lead
- **Users in the pilot:** Rosa Delgado, Kevin Park, one more specialist, and Marcus Bell, RN
- **Approvers:** Priya Raman (security), Janet Liu (privacy), Tom Okafor (data)
