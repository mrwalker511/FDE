# Week 7: Grounded generation and ground truth

*[Course home](README.md) · Unit 2: Clinical data, measured · Mon, Feb 8 to Sun, Feb 14 · Previous: [Week 6](week-06.md) · Next: [Week 8](week-08.md)*

**Goal:** summaries that cite a source record on every line, scored against your ground truth.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-make-the-model-show-its-sources-then-check-them) below.  
  **Done when:** you can define recall and precision for the medication list in one sentence each.

- [ ] **2. Write the retrieval queries** (medium)  
  For one patient: active problems, active medications, the last value of key labs, and recent encounters, each row with its resource ID.  
  **Done when:** running them for one patient returns rows that match your ground truth.

### Part 2: build

- [ ] **3. Ship the summary writer** (long)  
  Pass the retrieved rows with their IDs to Claude and ask for JSON with a `sources` list on every line.  
  **Done when:** five sample summaries have a source ID on every line.

### Part 3: the main build

- [ ] **4. Add the citation check** (medium)  
  Every cited ID exists, belongs to the patient, and is the right resource type for the line.  
  **Done when:** it runs on all 100 held-out patients.

- [ ] **5. Add recall and precision against SQL** (long)  
  Match medications on cited IDs first, and micro-average across patients, as in the [worked example](#worked-example-scoring-one-patient-then-all-of-them).  
  **Done when:** the check prints recall, precision and the counts behind them.

- [ ] **6. Record the baseline** (medium).  
  **Done when:** recall, precision and the citation rate are in the README as the baseline.

- [ ] **7. Read the misses and make one improvement** (long)  
  Run the ground truth queries for a batch of dev patients (any not in the held-out 100), score them, and group their misses into categories. Leave the held-out patients unread until week 8's final score. Fix retrieval problems in SQL and instruction problems in the prompt.  
  **Done when:** at least one change raised the score.

### Practice engagement

- [ ] **8. Send the first weekly status note to Dana** (short)  
  Write it as if two weeks into a pilot built on your scope: done, next, risks, decisions needed, in five lines. Then ask Claude, playing Dana, to reply to it, and fix anything she had to ask about.  
  **Done when:** the note is five lines and Dana's reply asked no question the note should have answered.

### Wrap-up

- [ ] **9. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 6](week-06.md#self-check) and [week 4](week-04.md#self-check) without looking.

### Optional: interview rep

- [ ] **10.** [Coding problem 4: the chunker](../interview-prep/coding/04_chunker/README.md), then [role-play 4: the skeptical nurse](../interview-prep/role-plays/scenarios.md#4-the-skeptical-nurse). Story bank: first draft of your work deployment story. Or, for TypeScript, [drill 3: the paginated client](../interview-prep/coding-ts/03_paginated_client/README.md).

### Bash track

- [ ] **Module B6: grep, sed, awk and jq** (medium)  
  Read [module B6](bash/b6-data-tools.md), try its commands, then do its exercise in `toolkit-bash`. The [Bash track](bash/README.md) runs at its own pace: it can move a week or two later, and you can skip a module whose self-check and exercise you can already do without reading it.

  ```bash
  cd ~/code/FDE/toolkit-bash && ./run-tests.sh 06_report
  ```

  **Done when:** `./run-tests.sh 06_report` prints `10 passed, 0 failed` and you've answered the module's self-check.

## Lesson: make the model show its sources, then check them

*Background for the steps above. Read it in step 1.*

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

Ground truth for patient 77 lists four active medications: lisinopril, metformin, atorvastatin, albuterol. The summary lists lisinopril, metformin, atorvastatin and ibuprofen, each with a cited ID. The ibuprofen line cites a `MedicationRequest` with status `completed`, which is how Synthea marks a prescription that has ended.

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

Now do week 3 again, on dev patients so the held-out 100 stay a fair test: score a batch of dev patients the same way, read their misses and group them. Say most are inhalers and other as-needed drugs the prompt treated as unimportant. That's one prompt sentence ("list every active medication, including as-needed ones"), one rerun, and probably most of your gap. The ibuprofen-style errors tell you something different: the retrieval passed an ended prescription into the prompt. Fix that in the SQL, not the prompt.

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

Next: [Week 8: trust, access control and the readout](week-08.md)
