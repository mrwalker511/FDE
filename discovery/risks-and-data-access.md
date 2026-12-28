# Risks and data access checklist

*Part of the [discovery kit](README.md)* · [Risk log template](templates/risk-log.md) · [Interview guide](interview-guide.md)

Go through this in the first week of every engagement. Anything you can't tick goes in the [risk log](templates/risk-log.md) with an owner and a date. In healthcare, data access and security review are usually the longest lead items in the whole engagement, so start them on day 2.

This is a working checklist for an engineer, not legal advice. The customer's privacy officer, security team and counsel decide what their rules require.

## 1. Data access and approvals

- [ ] Every noun on the discovery map has a source system and a named owner.
- [ ] You know who approves access to each source, and the request is filed.
- [ ] You know how long the last similar request took, from someone who was there.
- [ ] You have data you can build with now: synthetic, de-identified or already approved.
- [ ] You've seen real records, including messy ones, not only a schema.
- [ ] You know how fresh the data is (real time, nightly, weekly) and whether that fits the workflow.
- [ ] You know which interfaces exist and which are actually turned on (database views, FHIR APIs, HL7 feeds, exports).
- [ ] Credentials will come from a named person by a known date, as service accounts, not a user's own login.

## 2. PHI and HIPAA

Protected health information (PHI) is individually identifiable health information held or sent by a covered entity (a provider, health plan or clearinghouse) or its business associates. HIPAA's Privacy, Security and Breach Notification Rules set how it may be used, protected and reported.

- [ ] You know whether the workflow uses PHI at all, and which fields.
- [ ] **Minimum necessary:** the design uses only the fields the task needs, and compliance agrees. Ask which fields could be dropped and the task still work.
- [ ] **Use for building and testing:** compliance has said which data you may use outside production, and how it must be prepared:
    - **De-identified under Safe Harbor:** the 18 listed identifiers removed (names, geography smaller than a state, dates more specific than the year, record and account numbers and the rest). Hard to do reliably on free-text notes.
    - **De-identified by expert determination:** a qualified expert certifies the risk of re-identification is very small.
    - **A limited data set** under a data use agreement, which may keep dates and some geography.
    - **Synthetic data**, such as [Synthea](https://synthetichealth.github.io/synthea/) records, which carry no real patients.
- [ ] PHI stays inside environments the customer has approved, including logs, traces, eval reports and screenshots.
- [ ] You know where prompts and outputs are logged, and those logs are treated as PHI if they contain it.
- [ ] Access is role-based, and every read of PHI is logged where they can audit it.
- [ ] Data is encrypted in transit and at rest, and you know who holds the keys.
- [ ] You know the retention rule for anything the system stores, and how it's deleted.
- [ ] You know whom to tell, and how fast, if PHI ends up somewhere it shouldn't.

## 3. Vendors and BAAs

A business associate agreement (BAA) is the contract a covered entity needs before a vendor creates, receives, keeps or sends PHI on its behalf. Subcontractors that touch PHI need one too.

- [ ] You've drawn the data flow and listed every vendor PHI passes through: your company, the cloud host, the model provider, logging and monitoring tools, any third-party API.
- [ ] Each one has a BAA in place, or you know who is getting one and by when.
- [ ] For the model provider, you know which products, endpoints and settings the BAA covers, such as zero data retention. A BAA for one product may not cover another.
    - **Example, the Claude API:** PHI needs a signed BAA and a HIPAA-enabled organization, and the signed BAA is the source of truth for covered features. Per Anthropic's [data retention docs](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention), beta features are generally not covered unless listed, some features (Managed Agents, message threads, the MCP connector, code execution, batch processing, the Files API) aren't HIPAA eligible, and a request that succeeds is not proof of coverage. Some models, such as Claude Opus 5.6, require 30-day retention, so check it against a BAA that covers PHI only under zero data retention.
- [ ] Data isn't used to train models, and that's in writing.
- [ ] You know the data residency requirement, if any, and the region each service runs in.
- [ ] If the customer already has a BAA with a cloud or AI service, you've checked whether building on it avoids a new vendor review.

## 4. Security review

- [ ] You know where the system may run: their cloud tenant, on-premises, or a vendor's cloud.
- [ ] You know the review steps (questionnaire, architecture review, pen test, risk acceptance) and who signs off.
- [ ] You know the lead time, and it's in the plan as a dated milestone.
- [ ] You have a data flow diagram and an architecture diagram ready for them.
- [ ] Sign-in uses their identity provider (SSO), and services use managed identities or secrets in their vault.
- [ ] You know their position on external model APIs, network egress and allowed domains.
- [ ] Prompt injection is considered: untrusted text (notes, faxes, emails, payer documents) can't make the system take actions or reveal data.

## 5. Special categories of records

- [ ] **Substance use disorder treatment records** from federally assisted programs fall under 42 CFR Part 2, which adds restrictions beyond HIPAA. Its 2024 final rule (compliance date February 16, 2026) allows a single patient consent for treatment, payment and operations and aligns more of it with HIPAA, but consent and the limits on use in proceedings against the patient remain ([HHS fact sheet](https://www.hhs.gov/hipaa/for-professionals/regulatory-initiatives/fact-sheet-42-cfr-part-2-final-rule/index.html)). Know whether any are in scope, how they're flagged, and whether the customer's policy is to exclude them.
- [ ] **Behavioral health, HIV, genetic and reproductive health records** may have extra protections under state law. Ask compliance which apply.
- [ ] **Minors, employees who are patients and VIP records** often have restricted access in the EHR. Know how the restriction shows up in the data.
- [ ] **State law** may be stricter than HIPAA. Ask which states' laws apply.

## 6. Clinical safety and the person in the loop

- [ ] You know the worst thing a wrong output could cause, and who would catch it.
- [ ] A person reviews before anything reaches a patient, a payer or the chart, unless the customer has explicitly decided otherwise for a low-risk step.
- [ ] The system shows its sources, so the reviewer can check a claim in seconds.
- [ ] The system says when it doesn't know, rather than guessing.
- [ ] You've asked compliance whether the use is administrative or clinical. Software that supports clinical decisions can fall under FDA's [clinical decision support guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software) (revised January 2026); administrative tools generally don't, but confirm.
- [ ] If the tool supports patient care decisions, compliance has considered HHS's Section 1557 rule for patient care decision support tools (45 CFR 92.210). The 2025 court vacatur of parts of the 2024 rule didn't include this section.
- [ ] You'll check outputs by subgroup (site, payer, language, age band) for uneven errors.

## 7. Adoption and change

- [ ] The people who do the work helped shape the design, and you know who the skeptics are.
- [ ] You know what happened with the last tool they were given, and why it stuck or didn't.
- [ ] Training, support and an owner after you leave are named.
- [ ] The pilot doesn't add steps for users before it saves them any.
- [ ] If the work is covered by a union or a labor agreement, you know who must be consulted.

## 8. Delivery

- [ ] The sponsor's number has a baseline you can get, and it's measured the same way before and after.
- [ ] The eval set can be built in the first week or two.
- [ ] Dependencies on other teams have names and dates.
- [ ] The riskiest unknown is first in the plan.
- [ ] There's a weekly status note, and the sponsor knows when to expect it.

## Questions to ask, by owner

| Ask | Owner | Typical lead time to ask about |
|---|---|---|
| Access to the source data, and the request form | Data steward | Weeks |
| Security review and hosting | CISO or security team | Weeks to months |
| BAA with each vendor | Privacy officer, legal, procurement | Weeks to months |
| Use of de-identified or limited data for building | Privacy officer | Days to weeks |
| Credentials and network access | IT or integration team | Days to weeks |
| Users' time for observation and the pilot | Their manager | Days |

Lead times vary widely. Ask each owner how long the last request like yours took, and plan on that.
