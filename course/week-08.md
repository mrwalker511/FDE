# Week 8: Trust, access control and the readout

*[Course home](README.md) · Unit 2: Clinical data, measured · Mon, Feb 15 to Sun, Feb 21 · Previous: [Week 7](week-07.md) · Next: [Week 9](week-09.md)*

## This week

You finish the patient summaries: the last push on quality, role-based access with an audit log, a judge you've checked against your own grades, and a one-page readout an executive could decide from. This is one of the fullest weeks, and it ends Unit 2.

By Sunday you'll have:

- A summary score 15 points over baseline, or a clear reason why not.
- Clinician and front desk roles, minimum necessary fields and an audit log, each with tests.
- The usefulness judge's true positive and true negative rates on 20 summaries you graded.
- A one-page exec readout and a draft of write-up 2.

Checkpoint on Sunday, Feb 21: re-score your two focus areas, and use the slip rule if you're behind.

## Lesson: build trust into the system, then report it in business terms

### Access control the auditors will accept

A clinical system has to answer three questions at any time: who can see what, why, and who actually looked. The project builds all three:

- **Roles:** each user has a role, and each role maps to the fields it may read. The clinician sees the full summary; the front desk sees demographics only. This is role-based access control (RBAC).
- **Minimum necessary fields:** the role-to-fields map is your written answer to HIPAA's minimum necessary standard, which asks organizations to decide which roles need which categories of data (see [week 6](week-06.md#the-rules-change-when-the-data-is-real)).
- **An audit log:** every read writes a row with who, which patient, which fields, when, and through which code path. Append-only: the application can insert rows but never update or delete them.

The most important rule is where you enforce it. Filter fields **in the data layer, before anything reaches the model or the screen**. If the front desk's request ever pulls clinical fields into a prompt, the model can repeat them, no matter what the UI hides.

### Tests that prove it

Access control isn't done until a test fails when it breaks. Write tests that:

- Request a summary as the front desk role and assert no clinical field appears anywhere in the response or in the prompt sent to the model.
- Read a patient as each role and assert exactly one audit row per read, with the right role and fields.
- Try to update or delete an audit row as the application's database user and assert it's refused.

### The judge, one more time

The usefulness judge from week 7 is subjective, so check it the way you did in [week 4](week-04.md#a-judge-is-a-model-so-test-it): grade 20 summaries yourself as pass or fail, run the judge on the same 20, and report TPR and TNR. Twenty is a small sample, so say so in the README. Include enough failing summaries that the TPR means something.

### The exec readout

An executive reads the first paragraph and decides. The toolkit's [readout template](../toolkit/templates/engagement/readout.md) has the shape: the answer, results, what we learned, recommendation, next steps, and product feedback. Three rules:

1. **Lead with the decision you want**, not the work you did.
2. **Put numbers in business terms:** minutes saved per visit, errors avoided, cost per summary. Mention eval scores in support, not as the headline.
3. **Name the limits and the next step,** so the reader trusts the numbers you did give.

### Worked example: a role map and a readout opening

The role map, as data your code reads:

```python
ROLE_FIELDS = {
    "clinician":   {"demographics", "problems", "medications", "labs", "care_gaps"},
    "front_desk":  {"demographics"},
}
```

The test that matters most:

```python
def test_front_desk_prompt_has_no_clinical_data(fake_llm):
    build_summary(patient_id="77", role="front_desk", client=fake_llm)
    prompt = fake_llm.last_prompt
    for field in ("Lisinopril", "Type 2 diabetes", "HbA1c"):
        assert field not in prompt
```

It checks the prompt, not just the output, because the prompt is where a leak starts.

A readout opening that works (numbers are illustrative):

> **The answer:** Pilot the pre-visit summaries with Dr. Alvarez's panel for four weeks starting March 2. In testing on 100 synthetic patients, summaries listed 98.6% of active medications with a source link on every line, at about 2 cents each.
>
> **Why it's safe to pilot:** front desk staff can't see clinical data, every read is logged, and a doctor can check any line in one click.

And one that doesn't:

> Over the past three weeks we built a pipeline that flattens FHIR resources into Postgres and uses retrieval-augmented generation with...

The second one may be true, but it makes the executive dig for the decision.

## Build

Project page: [4. Patient summaries](../projects/04-fhir-patient-summaries/README.md)

- [ ] Keep improving until the score stops rising, aiming for 15 points over baseline.
- [ ] Add clinician and front desk roles, minimum necessary fields and an audit log, with tests.
- [ ] Check the usefulness judge against 20 summaries you grade yourself, and report its true positive and true negative rates.
- [ ] Write the one-page exec readout and draft write-up 2: grading clinical summaries against the record.

## At work

Keep improving against the eval, and confirm the deploy path and its approvals for week 9.

The [risks and data access checklist](../discovery/risks-and-data-access.md#4-security-review) lists what a security review usually asks for; make sure nothing on it is still open.

## Practice rep

[Design drill 4: Claude in the customer's tenant](../interview-prep/system-design/04-deploy-in-customer-tenant.md), then [role-play 3: the architecture review](../interview-prep/role-plays/scenarios.md#3-the-architecture-review). Story bank: your project 4 story, and rewrite your two-minute story with numbers.

## Self-check

1. The UI hides clinical fields from the front desk, but the server sends the full record to the model and filters the model's output. What's wrong?

    <details><summary>Answer</summary>

    Clinical data still reaches the model for a role that shouldn't see it, and the model can leak it in ways an output filter misses. Filter in the data layer, before the prompt is built.

    </details>

2. What four facts should every audit log row hold, at minimum?

    <details><summary>Answer</summary>

    Who read (user and role), which patient, which fields, and when. The code path or request ID helps with investigations.

    </details>

3. How do you prove the audit log is append-only?

    <details><summary>Answer</summary>

    Give the application's database user insert rights but not update or delete rights on the audit table, and write a test that tries an update and a delete and expects both to be refused.

    </details>

4. Your readout's first line is "We achieved 0.95 precision and 0.98 recall." How would you rewrite it?

    <details><summary>Answer</summary>

    Lead with the decision and put the numbers in the reader's terms, for example: "Pilot the summaries with one panel for four weeks. In testing they listed 98% of active medications, each with a link to its source." Keep precision and recall in the results section.

    </details>

5. Your usefulness judge scores TPR 100% and TNR 100% on 20 summaries, of which 2 were failures. What do you write in the README?

    <details><summary>Answer</summary>

    Report the numbers with the sample: 2 of 2 failures caught and 18 of 18 passes passed. Say it's too few failures to rely on, and that you'll grade more failing summaries before trusting the judge for decisions.

    </details>

## Done when

- The final score, the gain over baseline, cost per summary and p95 latency are in the README.
- Tests prove the front desk can't read clinical fields and every read is logged.
- The judge's TPR and TNR are reported with their sample sizes.
- The readout fits on one page and opens with a decision.

Next: [Week 9: text-to-SQL and a fair baseline](week-09.md)
