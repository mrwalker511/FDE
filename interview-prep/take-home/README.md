# Sample take-home: the prior auth criteria checker

*Part of the [interview prep kit](../README.md)* · [Grading rubric](rubric.md)

A practice take-home in the shape candidates report from FDE loops: a small, realistic build over a few hours, judged on customer framing, build quality, evals and how you explain your choices, followed by a live review (see the [loop overview](../loop-overview.md#openai)). The customer, payer criteria, patients and notes are all fictional and synthetic.

Read this page as if a recruiter had just sent it to you. Don't open [the rubric](rubric.md) or `grader/test_labels.jsonl` until you've submitted.

---

## The assignment

**Time:** 4 hours of building, plus 30 minutes for the write-up and recording. Stop at the time limit, even if you're not done. Say what you'd do next instead.

**AI tools:** do it once without AI, the way [Anthropic's candidate guidance](https://www.anthropic.com/candidate-ai-guidance) asks for its take-homes unless told otherwise. Do it a second time, a month later, with AI allowed, and be ready to explain every line.

### The customer's problem

Kestrel Valley Health's prior authorization team checks each imaging order against the payer's criteria before submitting it. A specialist searches the patient's notes for evidence of each criterion. Missing documentation is the top reason for denials.

Rosa, the team lead, has asked for a tool that, for each order, says which of the payer's criteria are documented, quotes the evidence, and lists what's missing, so a specialist can review it in a minute instead of searching for half an hour. A specialist will always make the final call and submit.

### What you're given

| File | What it is |
|---|---|
| `data/criteria.json` | Payer A's criteria for two procedure codes: lumbar spine MRI (72148) and knee MRI (73721), with the rule for when an order is ready |
| `data/dev_cases.jsonl` | 12 orders, each with its notes |
| `data/dev_labels.jsonl` | The right answers for those 12: each criterion met or not, and whether the order is ready |
| `data/test_cases.jsonl` | 8 more orders without answers. You'll be graded on these |
| `grader/grade.py` | The script a reviewer will run on your output |

### What to build

A command that reads a cases file and writes one prediction per order:

```json
{
  "case_id": "dev-01",
  "ready": true,
  "criteria": {
    "L1": {"met": true, "evidence": [{"note_id": "n3", "quote": "Back pain now about 10 weeks."}]},
    "L2": {"met": true, "evidence": [{"note_id": "n3", "quote": "No better after 6 weeks of physical therapy and naproxen."}]},
    "L3": {"met": true, "evidence": [{"note_id": "n1", "quote": "Lumbar spine X-ray today shows mild degenerative changes, no fracture."}]},
    "L4": {"met": false, "evidence": []}
  },
  "gap_message": null
}
```

- Every criterion for the order's procedure gets `met` and `evidence`.
- Every `quote` must appear word for word in the cited note.
- When `ready` is false, `gap_message` is a short, polite note to the ordering clinic saying what documentation is missing. It never says whether the scan is medically necessary.
- Use Claude or any model you like, rules, or both. A rules-only baseline first is a good idea.

### What to submit

1. **Code** in a repo with a README that says how to run it in one or two commands, and tests for the parts that aren't model calls.
2. **`predictions_dev.jsonl` and `predictions_test.jsonl`.**
3. **Your eval results** in the README: run the grader on the dev set, and paste the table. Include a baseline and your final version.
4. **A one-page note to Rosa**, written for her, not for engineers: what the tool does, how well it does it, what it gets wrong, and what you'd need from her team to go further.
5. **A 5-minute recorded walkthrough:** the demo, one design decision you'd defend, and one thing you'd change with another day.

### How to check your work

```bash
python grader/grade.py predictions_dev.jsonl --cases data/dev_cases.jsonl --labels data/dev_labels.jsonl --show-misses
```

The bars a reviewer uses: order readiness right on 85% of orders, 90% of missing criteria caught, every citation verbatim, and no criterion marked met without evidence. The grader checks quotes are verbatim, not that they support the criterion; a reviewer reads those by hand.

### Rules

- The data is fictional. Treat it as if it were real patient data anyway: no pasting it into tools you wouldn't use for PHI, and say in your README how a real deployment would keep it inside the customer's environment.
- Dates matter. "Within the 6 months before the order date" is counted from each order's `order_date`.

---

## After you submit

1. Run the grader on the test set:

    ```bash
    python grader/grade.py predictions_test.jsonl --cases data/test_cases.jsonl --labels grader/test_labels.jsonl --show-misses
    ```

2. Score yourself with the [rubric](rubric.md), or better, give your repo to a peer and have them score it.
3. Do the 30-minute live review in the rubric with a peer or with Claude. That's the part most people under-prepare.
4. Put the result in your [story bank](../behavioral/story-bank.md): what you built, the numbers, and what you'd do differently.
