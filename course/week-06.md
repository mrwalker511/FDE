# Week 6: Clinical data and scoping

*[Course home](README.md) · Unit 2: Clinical data, measured · Mon, Feb 1 to Sun, Feb 7 · Previous: [Week 5](week-05.md) · Next: [Week 7](week-07.md)*

**Goal:** a signed-off definition of "right" for patient summaries, and the data and SQL ground truth to measure against.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-fhir-in-one-hour-and-why-ground-truth-is-a-scoping-decision) below.  
  **Done when:** you can name the five FHIR resources this project uses and what each holds.

- [ ] **2. Write the scoping doc** (medium)  
  Create the project from your starter kit, which puts the scoping template in `docs/scoping.md`:

  ```bash
  ~/code/fde-starter/scripts/new-engagement.sh ~/code/patient_summaries "Primary care clinic"
  cd ~/code/patient_summaries && make install
  ```

  Fill in `docs/scoping.md` as if for the clinic.  
  **Done when:** it defines "active" for medications and problems and "recent" for labs, in one sentence each.

### Part 2: build

- [ ] **3. Generate 300 patients and start Postgres** (long)  
  Synthea needs Java 17 or newer (the JDK). Download `synthea-with-dependencies.jar` as the Synthea wiki's [Basic Setup and Running](https://github.com/synthetichealth/synthea/wiki/Basic-Setup-and-Running) page shows, then:

  ```bash
  java -jar synthea-with-dependencies.jar -p 300
  docker run -d --name summaries-db -e POSTGRES_PASSWORD=dev -p 5432:5432 postgres:16
  ```

  **Done when:** `output/fhir/` has a bundle per patient and `docker ps` shows the database running.

### Part 3: the main build

- [ ] **4. Load the five resources into Postgres** (long)  
  One table each for Patient, Condition, MedicationRequest, Observation and Encounter, keeping each resource's `id`.  
  **Done when:** row counts look sane and every row keeps its resource ID.

- [ ] **5. Write the ground truth SQL** (medium)  
  Turn your scoping definitions into queries, like the [worked example](#worked-example-from-definition-to-sql). Pick 100 patients as the held-out set and save their ground truth to a file. Keep the queries reusable: week 7 runs them on dev patients too.  
  **Done when:** the file lists each held-out patient's active medications and problems with source IDs.

- [ ] **6. Spot-check five patients by hand** (medium)  
  Read five bundles and compare with the ground truth file.  
  **Done when:** all five match, or you've fixed the query or the definition.

### Practice engagement

- [ ] **7. Run observed session 2 with Rosa and write map 2** (medium)  
  Role-play [Rosa Delgado](../discovery/mock-customer/personas.md) with the [role-play prompt](../discovery/mock-customer/README.md#role-play-with-claude), and ask her to show you how she checks a packet before it goes out and what happened with the last denial. Write map 2 and compare it with map 1.  
  **Done when:** map 2 is written, with one thing you got wrong in map 1.

### Wrap-up

- [ ] **8. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 5](week-05.md#self-check) and one from [week 3](week-03.md#self-check) without looking.  
  **Done when:** you got at least 4 of 5 self-check questions right, or reread the parts you missed.

### Optional: interview rep

- [ ] **9.** [Design drill 1: payer policy retrieval](../interview-prep/system-design/01-payer-policy-rag.md). Story bank: your C-level leader story. Or, for TypeScript, [drill 2: the cache](../interview-prep/coding-ts/02_cache/README.md).

### Bash track

- [ ] **Module B5: functions, arguments and scripts others can use** (medium)  
  Read [module B5](bash/b5-functions-arguments.md), try its commands, then do its exercise in `toolkit-bash`. The [Bash track](bash/README.md) runs at its own pace: it can move a week or two later, and you can skip a module whose self-check and exercise you can already do without reading it.

  ```bash
  cd ~/code/FDE/toolkit-bash && ./run-tests.sh 05_envcheck
  ```

  **Done when:** `./run-tests.sh 05_envcheck` prints `9 passed, 0 failed` and you've answered the module's self-check.

## Lesson: FHIR in one hour, and why ground truth is a scoping decision

*Background for the steps above. Read it in step 1.*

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
- HIPAA's **minimum necessary** standard: HHS guidance asks covered entities to "take reasonable steps to limit the use or disclosure of" PHI to what's needed for the purpose, including deciding which roles need which categories of data ([HHS](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/minimum-necessary-requirement/index.html)). The same guidance says those role-based policies may let "doctors, nurses, or others involved in treatment" see the entire record as needed, and the standard doesn't apply at all to disclosures to a provider for treatment. That's why week 8 lets the clinician role see everything while limiting the front desk.
- Data access and security reviews take weeks, so you file them first.

### Worked example: from definition to SQL

Scoping decision, written for the clinic: *A medication is active if its most recent `MedicationRequest` for that medication has `status = 'active'`. On-hold, completed and stopped don't count (Synthea marks an ended prescription `completed`).*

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

    The standard limits use and disclosure of PHI to what each role needs. HHS guidance lets role-based policies give people involved in treatment the entire record as needed, and the standard doesn't apply to disclosures to a provider for treatment. The front desk's job needs only demographics.

    </details>

5. Name the three things a real engagement needs before PHI touches your system.

    <details><summary>Answer</summary>

    A signed BAA with each vendor that handles PHI, approved data access, and a passed security review, which is why those requests get filed in week 1 of an engagement.

    </details>

Next: [Week 7: grounded generation and ground truth](week-07.md)
