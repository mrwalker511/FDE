# Drill 3: evals for clinical summaries

*Part of the [system design drills](README.md)* · 45 minutes · Customer: Alder Creek Primary Care (fictional)

Resembles the reported eval design questions in OpenAI's loop, and the eval frameworks Anthropic's job post asks for. It's also the core of [project 4](../../projects/04-fhir-patient-summaries/README.md), so after you build that project, this drill becomes a story you can tell.

## The prompt

> A primary care group has a prototype that writes a one-page pre-visit summary from a patient's record: active problems, medications, recent results, open care gaps. The doctors like the demo. The medical director says, "Before this goes near a real visit, prove to me it's safe." Design how you'd evaluate it, and how you'd keep it evaluated after launch.

## Answers to clarifying questions

| If you ask | The interviewer says |
|---|---|
| What's in the record? | FHIR R4 resources: Patient, Condition, MedicationRequest, AllergyIntolerance, Observation, Encounter, plus free-text notes. |
| Volume? | About 400 visits a day across 30 doctors. Summaries are generated the night before. |
| What's the worst thing it could do? | Leave out an active medication or allergy, list a stopped medication as active, or invent something. |
| Who can label? | Two physicians can give about four hours each a month. A nurse informaticist can give more. |
| What did the prototype team measure? | They had five doctors rate 20 summaries "helpful or not." 17 were helpful. |
| Is there a ground truth anywhere? | The structured medication and problem lists are the source of truth for what's active. |
| Release process? | Prompt or model changes go through a pull request. |

## Worked answer

### 1. Restate

"Safe" has to become a short list of failures we measure, each with a bar, and a gate that stops a worse version from shipping. "17 of 20 helpful" says nothing about safety, because a helpful summary can still drop a blood thinner.

### 2. Start with error analysis, not metrics

Before writing any check, I'd generate summaries for 50 synthetic or approved patients and read every one with the nurse informaticist, writing down each problem in plain words. Then group them. I'd expect categories like:

- Active medication missing
- Stopped medication listed as active
- Wrong dose or frequency
- Claim with no source, or a citation that doesn't support it
- A result reported without its date, so a two-year-old value reads as current
- Missing allergy
- Too long, or the important item buried

The categories come from reading, not from a template. Whatever shows up most, or costs most, gets a check first.

### 3. The checks

Split by what can be checked in code and what needs judgment.

| Failure | Check | Kind | Bar to ship |
|---|---|---|---|
| Active medication missing | Compare summary meds to active MedicationRequest list | Code, against structured data | Recall 99% or better |
| Stopped med listed as active | Same comparison, precision | Code | Precision 99% or better |
| Missing allergy | Compare to AllergyIntolerance | Code | 100% on the held-out set |
| Unsupported claim | Every line carries a resource ID; check it resolves and the value matches | Code | 100% of citations resolve; 98% match |
| Stale result shown as current | Results must carry a date; flag anything older than a set window without a date label | Code | 100% |
| Usefulness and ordering | LLM judge with a rubric, checked against physician labels | Judge | On 40 physician-labeled cases, the judge catches 90% of the failures and passes 90% of the good ones before it's trusted |

The structured record makes most of the safety checks deterministic, which is the main design choice: use the judge only for what code can't check.

### 4. Data sets

- **Dev set:** 100 patients for iteration.
- **Held-out set:** 100 patients nobody looks at while tuning, chosen to cover the hard cases on purpose: many medications, recent changes, conflicting notes, pediatric and geriatric patients.
- **Physician labels:** 40 summaries graded by the two physicians, used only to validate the judge. That fits their eight hours a month.

### 5. The gate and monitoring

```mermaid
flowchart LR
  PR["Prompt or model change (PR)"] --> E["Run evals on held-out set"]
  E --> G{"All bars met?"}
  G -- no --> B["Block merge, show failing cases"]
  G -- yes --> M["Merge and deploy"]
  M --> N["Nightly run on real visits"]
  N --> C["Code checks on every summary"]
  N --> S["Sample 10 a week for physician review"]
  C --> A["Alert on any safety failure"]
```

- **Every summary in production** runs the code checks before a doctor sees it. A failure means the summary is held back or shown with a warning, not shipped silently.
- **Weekly sample** for physician review keeps the judge honest and catches new failure types.
- **Doctor feedback button** with a reason, which feeds new cases into the dev set.

### 6. What I'd tell the medical director

"Here are the five ways it can hurt a patient, the bar for each, and the current score. Every change has to pass all five before it ships, and every summary is checked again the night it's made." That turns "prove it's safe" into something she can sign off on, and gives her a number to watch.

## Follow-ups the interviewer adds

1. **"The judge agrees with physicians only 75% of the time."** First split that into the failures it misses and the good summaries it fails, because overall agreement hides which one is the problem. Then read the disagreements. Usually the rubric is vague or asks two things at once. Split it into binary questions ("Is the most urgent issue in the first three lines?") and re-measure. Don't use the judge to gate releases until it passes.
2. **"A new model is cheaper. Can we switch?"** Run the same held-out set on both, compare every bar, and read the cases where they differ. Switch only if every safety bar still holds, and report the cost per summary for each.
3. **"The physicians stop labeling after month two."** Make labeling cheap: 10 cases, pre-sorted to the ones the judge was least sure about, in a two-minute form. Ask the medical director to make it part of their quality time.

## Common mistakes

- Using a single "helpfulness" score as the safety measure.
- Using an LLM judge for things the structured record can check exactly.
- No held-out set, so the prompt is tuned to the test.
- No plan for after launch.

Score yourself with the [rubric](README.md#rubric).

## Read more

- [Hamel Husain and Shreya Shankar: AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/)
- [Hamel Husain: A field guide to rapidly improving AI products](https://hamel.dev/blog/posts/field-guide/)
