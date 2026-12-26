# Week 6: Clinical data and scoping

*[Course home](README.md) · Unit 2: Clinical data, measured · Mon, Feb 1 to Sun, Feb 7 · Previous: [Week 5](week-05.md) · Next: [Week 7](week-07.md)*

## This week

Unit 2 is your healthcare showpiece: one-page pre-visit summaries for a primary care clinic, where every line links to its source record. It gets three weeks, the most of any project, because it's where your clinical background is a real edge. This week you scope it like a customer engagement and build the data and the ground truth that every later number depends on.

By Sunday you'll have:

- A one-page scoping doc, written as if for the clinic.
- 300 Synthea patients loaded into Postgres, across five FHIR resource types.
- SQL ground truth for active medications and problems on 100 held-out patients.

## Lesson: FHIR in one hour, and why ground truth is a scoping decision

### FHIR, the short version

HL7 FHIR is the standard most modern health systems use to exchange clinical data. Its [overview](https://www.hl7.org/fhir/overview.html) puts the core idea in one line: "The basic building block in FHIR is a Resource." A resource is one typed record, such as a patient, a diagnosis or a prescription, usually written as JSON, and resources point to each other with references. This project uses five:

| Resource | What it holds | What the summary uses it for |
|---|---|---|
| `Patient` | Demographics | The header: name, age, sex |
| `Condition` | A diagnosis or problem, with a clinical status | Active problems |
| `MedicationRequest` | A prescription, with a status | Active medications |
| `Observation` | A measurement: a lab result, a vital sign | Recent labs |
| `Encounter` | A visit | Recency, and "since the last visit" |

[Synthea](https://github.com/synthetichealth/synthea/wiki) generates realistic but entirely synthetic patients and exports them as FHIR bundles: one JSON file per patient, holding all of that patient's resources. The project spec uses FHIR R4, the version Synthea exports by default and the one widely used in US systems today; the FHIR site's current published version is R5.

A trimmed `MedicationRequest` looks like this:

```json
{
  "resourceType": "MedicationRequest",
  "id": "a1b2c3",
  "status": "active",
  "medicationCodeableConcept": {"text": "Lisinopril 10 MG Oral Tablet"},
  "subject": {"reference": "urn:uuid:patient-77"},
  "authoredOn": "2024-03-02"
}
```

The `id` is what every line of your summary will cite. The `subject` reference ties it to a patient.

### Why flatten into Postgres

Clinical JSON is nested and repetitive. Flattening the five resource types into tables (one row per resource, with the fields you need and the resource ID kept) turns every question into SQL, which plays to your strongest technical skill. It also gives you something more valuable: a way to compute the right answer without a model.

### Ground truth is a scoping decision

Next week you'll measure whether each summary lists the right active medications. "Right" has to be defined before anyone can measure it, and the definition is a clinical and business choice, not a technical one:

- Is a medication active if `status = 'active'`, or also if it's `on-hold`?
- Does a problem count if its clinical status is `active` but it hasn't been mentioned in five years?
- Which labs are "recent": last 90 days, or the last value of each type?

Write your answers into the scoping doc as if the clinic's medical director agreed to them. Then turn them into SQL. That SQL is your **ground truth**: for each held-out patient, the exact list the summary should contain. Recall and precision next week are measured against it, so a sloppy definition here makes every later number meaningless.

### The rules change when the data is real

Everything in this course is synthetic, so none of it is protected health information (PHI). On a real engagement, three rules from the discovery kit's [risks and data access checklist](../discovery/risks-and-data-access.md#2-phi-and-hipaa) apply from day one:

- PHI only flows to vendors that have signed a business associate agreement (BAA).
- HIPAA's **minimum necessary** standard: HHS guidance asks covered entities to "take reasonable steps to limit the use or disclosure of" PHI to what's needed for the purpose, including deciding which roles need which categories of data ([HHS](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/minimum-necessary-requirement/index.html)). It doesn't apply to disclosures to a provider for treatment, which is why week 8 lets the clinician role see everything while limiting the front desk.
- Data access and security reviews take weeks, so you file them first.

### Worked example: from definition to SQL

Scoping decision, written for the clinic: *A medication is active if its most recent `MedicationRequest` for that medication has `status = 'active'`. On-hold and stopped don't count.*

After flattening, a `medication_requests` table has `id`, `patient_id`, `medication_text`, `status` and `authored_on`. The ground truth query:

```sql
-- Latest request per patient and medication, then keep the active ones
WITH latest AS (
  SELECT DISTINCT ON (patient_id, medication_text)
         id, patient_id, medication_text, status
  FROM medication_requests
  ORDER BY patient_id, medication_text, authored_on DESC
)
SELECT patient_id, medication_text, id AS source_id
FROM latest
WHERE status = 'active';
```

Run it for the 100 held-out patients and save the result as a file. Spot-check five patients by reading their bundles by hand: if the query and your reading disagree, fix the definition or the query now, not after the baseline.

## Build

Project page: [4. Patient summaries](../projects/04-fhir-patient-summaries/README.md)

- [ ] Write a one-page scoping doc as if for the clinic.
- [ ] Generate 300 Synthea patients and load the five core resources into Postgres.
- [ ] Build SQL ground truth for active medications and problems on 100 held-out patients.

Use the toolkit's [scoping template](../toolkit/templates/engagement/scoping.md). The flattening step is a good place to use Mython's pipeline engine (`fde.pipeline`), which gives you retries and caching for free.

## At work

Run observed session 2 and write its map. Compare it with map 1: what did you misunderstand the first time?

## Practice rep

[Design drill 1: payer policy retrieval](../interview-prep/system-design/01-payer-policy-rag.md). Story bank: your C-level leader story.

## Self-check

1. What is a FHIR resource, and how do resources connect?

    <details><summary>Answer</summary>

    A resource is one typed record, such as a Patient or a MedicationRequest, usually JSON. Resources connect through references, such as a MedicationRequest's `subject` pointing to its Patient.

    </details>

2. Why compute ground truth in SQL instead of having a model label each patient?

    <details><summary>Answer</summary>

    SQL gives the exact right answer by your definition, for every patient, for free, and the same way every time. A model's labels would be one more thing to check, and its mistakes would hide inside your scores.

    </details>

3. Your query counts `on-hold` prescriptions as active, but the scoping doc says they don't count. Which do you change?

    <details><summary>Answer</summary>

    The query, because the scoping doc records what the customer agreed. If you think the definition is wrong, raise it with the customer and change both together.

    </details>

4. Under HIPAA's minimum necessary standard, why can the clinician role see the whole record while the front desk sees only demographics?

    <details><summary>Answer</summary>

    The standard limits use and disclosure of PHI to what each role needs, but it doesn't apply to disclosures to a provider for treatment. The front desk's job needs only demographics.

    </details>

5. Name the three things a real engagement needs before PHI touches your system.

    <details><summary>Answer</summary>

    A signed BAA with each vendor that handles PHI, approved data access, and a passed security review, which is why those requests get filed in week 1 of an engagement.

    </details>

## Done when

- The scoping doc defines "active" for medications and problems, and "recent" for labs.
- 300 patients are loaded, and five spot-checked patients match your ground truth.
- The 100 held-out patients and their ground truth are saved and won't change.

Next: [Week 7: grounded generation and ground truth](week-07.md)
