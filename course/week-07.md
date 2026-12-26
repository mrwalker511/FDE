# Week 7: Grounded generation and ground truth

*[Course home](README.md) · Unit 2: Clinical data, measured · Mon, Feb 8 to Sun, Feb 14 · Previous: [Week 6](week-06.md) · Next: [Week 8](week-08.md)*

## This week

You ship version 1 of the summary writer, with a source record ID on every line, and grade it against the ground truth you built last week. Here the eval measures what the model got right and wrong against the record itself, not anyone's opinion. That is the strongest kind of eval you can build, and the one a clinic will trust.

By Sunday you'll have:

- A summary writer whose every line cites the FHIR resource IDs it came from.
- Checks for medication recall and precision against SQL, and for citations that resolve.
- A recorded baseline, and the first round of improvements.

## Lesson: make the model show its sources, then check them

### Grounded generation

A model writing a clinical summary from memory, or from a vague pile of context, will sooner or later write something plausible and false. **Grounded generation** means the model may only state facts that appear in the records you give it, and must say which record each fact came from. You get two things from that rule:

- **Trust:** a doctor with three minutes can hover a line and see the source.
- **Checkability:** a citation is a claim you can test in code.

### Retrieval: SQL first

Retrieval means choosing which records go into the prompt. For this project, most facts are structured, so SQL retrieves them exactly: the patient's active problems, active medications, last values of key labs, and recent encounters. Search over free text (notes, descriptions) fills gaps SQL can't reach. Pass each record to the model with its ID, and ask for output in a structure that keeps the IDs, such as JSON with a `sources` list on every line.

### Three checks, from strict to soft

1. **Citations resolve (code):** every cited ID exists, belongs to this patient, and is of a type that can support the line (a medication line citing a `MedicationRequest`, not an `Encounter`). The target is 100%.
2. **Medication recall and precision (code, against SQL):**
    - **Recall** = of the medications that ground truth says are active, the share the summary lists. A miss is a safety issue: the doctor doesn't see a drug the patient takes.
    - **Precision** = of the medications the summary lists, the share that are truly active. A false entry is a safety issue too: a stopped drug shown as current.
3. **Clinical usefulness (LLM judge):** is this summary something a doctor could use in three minutes? You'll check this judge against your own grades next week, exactly as in week 4.

The project's starting targets are recall of at least 98% and precision of at least 95%, and the project page says to set your own after the baseline.

### Matching names is the hard part

"Lisinopril 10 MG Oral Tablet" in the record and "lisinopril 10 mg" in the summary are the same drug. Match on the cited resource ID where you can: if the summary's medication line cites a `MedicationRequest` ID, compare IDs, not strings. Fall back to normalized names (lowercase, strip dose form) only for lines without a usable citation, and count those separately, because they're the ones to read by hand.

### Worked example: scoring one patient, then all of them

Ground truth for patient 77 lists four active medications: lisinopril, metformin, atorvastatin, albuterol. The summary lists lisinopril, metformin, atorvastatin and ibuprofen, each with a cited ID. The ibuprofen line cites a `MedicationRequest` whose latest status is `stopped`.

- True positives: 3 (lisinopril, metformin, atorvastatin)
- Missed (false negatives): 1 (albuterol)
- Wrongly listed (false positives): 1 (ibuprofen)
- Recall = 3 / 4 = **75%**. Precision = 3 / 4 = **75%**.

Across all 100 held-out patients, add up the counts before dividing (this is called micro-averaging), so a patient with 12 medications counts more than one with 1:

| | Count |
|---|---|
| True positives | 412 |
| False negatives | 21 |
| False positives | 9 |

Recall = 412 / (412 + 21) = **95.2%**. Precision = 412 / (412 + 9) = **97.9%**. Precision is above the starting target; recall is below it.

Now do week 3 again on the 21 misses: read them and group them. Say 14 are inhalers and other as-needed drugs the prompt treated as unimportant. That's one prompt sentence ("list every active medication, including as-needed ones"), one rerun, and probably most of your gap. The ibuprofen-style errors tell you something different: the retrieval passed a stopped prescription into the prompt. Fix that in the SQL, not the prompt.

## Build

Project page: [4. Patient summaries](../projects/04-fhir-patient-summaries/README.md)

- [ ] Ship the summary writer, with FHIR resource IDs on every line.
- [ ] Add checks for medication recall and precision against SQL, and for citations that resolve.
- [ ] Record the baseline and start improving.

The toolkit's `field_match` scorer and tag slices in its report help here; see [how the toolkit maps to the 12 weeks](../toolkit/README.md#how-it-maps-to-the-12-week-plan).

## At work

Improve against the eval and send the first weekly status note: done, next, risks, decisions needed. Keep it to five lines.

## Practice rep

[Coding problem 4: the citation-safe chunker](../interview-prep/coding/04_chunker/README.md), then [role-play 4: the skeptical nurse](../interview-prep/role-plays/scenarios.md#4-the-skeptical-nurse). Story bank: first draft of your work deployment story.

## Self-check

1. Define recall and precision for the medication list in one sentence each.

    <details><summary>Answer</summary>

    Recall is the share of truly active medications the summary lists. Precision is the share of listed medications that are truly active.

    </details>

2. Which error is worse for a pre-visit summary: a missed active medication, or a stopped one listed as active?

    <details><summary>Answer</summary>

    Both are safety issues, which is why both have targets. A miss can hide a drug interaction; a false entry can lead a doctor to act on a drug the patient no longer takes. Set the targets with the clinic, not alone.

    </details>

3. A summary line says "Metformin 500 mg" and cites an `Encounter` ID. Does it pass the citation check?

    <details><summary>Answer</summary>

    No. The ID exists, but an Encounter can't support a medication line. The check should require a MedicationRequest from the same patient.

    </details>

4. Why micro-average recall across patients instead of averaging each patient's recall?

    <details><summary>Answer</summary>

    Micro-averaging counts every medication equally, so patients with long medication lists, where misses are most likely and most dangerous, carry their real weight. Averaging per-patient rates lets a patient with one medication count as much as one with twelve.

    </details>

5. A stopped prescription keeps showing up in summaries. Prompt fix or retrieval fix?

    <details><summary>Answer</summary>

    Retrieval. The model can't know the drug was stopped if your SQL passed it in as current. Fix the query so only active medications reach the prompt, then rerun.

    </details>

## Done when

- Every summary line carries at least one source ID, and the citation check runs on all 100 held-out patients.
- Recall, precision and the citation rate are recorded as the baseline.
- You've read the misses, named their categories, and made at least one improvement.

Next: [Week 8: trust, access control and the readout](week-08.md)
