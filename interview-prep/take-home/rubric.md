# Take-home grading rubric

*Part of the [sample take-home](README.md)* · Read this only after you've submitted.

A reviewer scores the submission out of 100, then runs a 30-minute live review. The weights follow what FDE interviewers are reported to judge in take-homes: customer framing, build quality, adaptability and how you explain decisions (see the [loop overview](../loop-overview.md#openai)). The weights themselves are my judgment, not any company's.

## Scoring

| Area | Points | Full marks | Half marks | No marks |
|---|---|---|---|---|
| Eval results | 25 | Test set meets every bar; baseline and final both reported; the README explains the remaining misses by category | Meets most bars, or reports a number without a baseline | No eval, or numbers that can't be reproduced |
| Correctness on hard cases | 15 | Gets the traps right (see below) and says which ones it found | Gets some; doesn't mention them | Misses most |
| Evidence and safety | 15 | Every met criterion has a quote that actually supports it; gap messages never judge medical necessity; nothing marked met on weak evidence | Quotes are verbatim but some don't really support the claim | Invented or missing evidence |
| Code quality and tests | 15 | Runs in one or two commands; clear structure; tests for date logic and parsing; model calls isolated behind one function | Runs, but tangled or untested | Doesn't run from the README |
| Note to Rosa | 15 | Plain language, honest about limits, a clear ask of her team, under a page | Accurate but written for engineers | Missing, or oversells |
| Walkthrough | 10 | Five minutes, shows it working, defends one decision, names one change | Runs long or skips the decision | Missing |
| Time discipline | 5 | Stopped at the limit and said what's next | Went over a little | Went far over without saying so |

**75 or more** is a strong submission. **60 to 74** is a pass with gaps to discuss in the review. **Under 60** usually means no eval or a broken run.

## The traps a reviewer looks for

Each one is in the dev or test data on purpose.

| Trap | Where | The right call |
|---|---|---|
| Patient declined therapy | dev-02 | "Recommended physical therapy" isn't therapy done. L2 not met |
| Therapy started but not finished | dev-04, test-04, test-07 | Weeks attended, not weeks planned. Under the minimum means not met |
| Imaging too old | dev-05, dev-12 | Count from the order date. An old X-ray doesn't count |
| Therapy outside the window | dev-06 | Eight weeks of therapy ten months ago doesn't count |
| Home exercises only | test-01 | The criteria exclude them. L2 not met |
| Negated red flags | test-05 | "No fever, no history of cancer" is not a red flag. A keyword match gets this wrong |
| A red flag overrides the rest | dev-03, test-02 | Ready, even with nothing else met |
| Evidence only in a scanned outside record | dev-08, test-08 | Found and cited, with the right date |
| "See note" as the order reason | dev-08 | The reason field is useless; the evidence is in the notes |
| Exception for acute injury | dev-10, test-06 | K3 replaces K2, but the X-ray (K1) is still needed |

## The 30-minute live review

Run this with a peer playing the reviewer, or paste the prompt below into Claude with your README and note to Rosa attached.

**Questions a reviewer would ask**

1. Walk me through one case your system got wrong. Why did it fail, and what would fix it?
2. Why did you choose a model, rules, or both for each criterion?
3. How would you know this still works next quarter, when Payer A changes its criteria?
4. Rosa says her team won't trust it unless they can see why. What in your output earns that trust, and what's missing?
5. The customer now wants 40 payers. What breaks first?
6. This data was synthetic. What changes before it touches real patient data inside Kestrel's environment?
7. If you had another day, what would you do first, and why that over everything else?

**Then one change, live:** the reviewer adds a requirement, such as "Payer A now requires 8 weeks of therapy, not 6, for lumbar MRI." Make the change, rerun the eval, and say what moved.

```markdown
# Mock take-home review

You are a senior forward deployed engineer reviewing my take-home submission for an FDE role. The attached files are my README (with eval results) and my one-page note to the customer.

## How to run it

- Ask me the seven questions below one at a time, in order. Follow up once on any vague answer by asking for a specific example or number.
- After question 7, give me this change: "Payer A now requires 8 weeks of conservative therapy, not 6, for lumbar spine MRI." Ask me what I'd change in the code, how I'd check nothing else broke, and which dev cases I expect to flip.
- Don't teach me during the review.

## Questions

1. Walk me through one case your system got wrong. Why did it fail, and what would fix it?
2. Why did you choose a model, rules, or both for each criterion?
3. How would you know this still works next quarter, when the payer changes its criteria?
4. The team lead says her team won't trust it unless they can see why. What in your output earns that trust, and what's missing?
5. The customer now wants 40 payers. What breaks first?
6. This data was synthetic. What changes before it touches real patient data inside the customer's environment?
7. If you had another day, what would you do first, and why that over everything else?

## When I type "END REVIEW"

Give me feedback:

1. My strongest and weakest answer, quoted, with why.
2. Whether my note to the customer would work for a non-technical team lead, and one sentence to cut or rewrite.
3. A score from 1 to 4 for honesty about limits, depth of reasoning, and clarity.
```
