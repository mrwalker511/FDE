# 2. Denial-letter evals: prove a classifier is ready

*Phase 1: foundations, by Jan 23, 2027 · Course weeks [3](../../course/week-03.md) and [4](../../course/week-04.md)* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer's problem:** A specialty clinic's billing team reads about 200 payer denial letters a week and sorts each by reason: missing documentation, not medically necessary, wrong code, out of network, eligibility, or other. They want Claude to do the first sort, but the billing manager will only trust it with proof.

**Reinforces:** error analysis, eval design, LLM judges and prompt iteration. **Closes the gap:** evals, which the plan calls the definition of done.

**Where you start:** a project made from your [starter kit](../01-starter-kit/README.md), which has the toolkit's eval harness and its 16-letter worked example. This project uses the harness on a real problem, writes three of its pieces yourself from tests so you know exactly what they do, and adds what proof for a billing manager needs.

| The kit has | This project adds | How |
|---|---|---|
| `load_cases`, a JSONL loader with dev and test splits | Your own version, written from its tests, then 150 letters loaded with it | The [load_cases exercise](../../toolkit/exercises/load_cases/load_cases.py) |
| `json_valid` and `field_match` | A third binary check: the label is one of the six allowed values | `label_allowed` from the [checks exercise](../../toolkit/exercises/checks/checks.py), added to the project's scorers |
| `llm_judge`, pass or fail on one criterion | A criterion for "the explanation quotes the reason from the letter", with pass and fail defined and an example of each | Your criterion text |
| `judge_alignment` | The judge's true positive and true negative rates on labels you wrote and didn't tune on | `judge_alignment` from the checks exercise first, then the kit's |
| A pass rate per scorer and per tag, cost, and a trace of every run | A confusion matrix and cost per 100 letters | New |
| `fdekit eval run` | One command that rebuilds every number, such as `make eval` | |

**Spec**

- A synthetic dataset of 150 denial letters: generate them from a grid of reason, payer type, specialty and letter style, then read and label each one yourself. Hold out 50.
- The additions in the table above, each with tests.
- A trace of every run that saves each case's input, output, scores, cost and latency, with the prompt version and model named in the run name or the README. The kit's runner writes one to `runs/` on every run.
- One command reruns everything.

**Milestones**

- [ ] Write and label the 150 letters
- [ ] Read 50 raw outputs and write down failure categories before writing any checks
- [ ] Write the loader, the label check and judge alignment from their tests, write the judge criterion, and record a baseline on the held-out set
- [ ] Hand-grade 50 explanations, with failures as well as passes, and measure the judge's true positive rate (failures it catches) and true negative rate (passes it passes)
- [ ] Improve the prompt until the score stops rising, and record the final score

**Done when**

- Baseline and final held-out scores are both in the README.
- The judge's true positive and true negative rates are each at least 90% on labels you didn't use while writing its criterion.
- Every number in the report can be rebuilt with one command.

**Stretch goals:** add a confidence threshold that sends unsure letters to a human, and report how many it routes at 95% precision. Compare two models on accuracy against cost. Run the evals in CI on any change to a prompt.

**In TypeScript too:** the course ports the code checks to TypeScript and shows both harnesses agree on every held-out case ([week 4](../../course/week-04.md#typescript-track), module [TS3](../../course/typescript/ts3-boundary-and-evals.md)).

**Publish it:** the repo plus a write-up on how you would prove an LLM classifier is ready for a billing team, with the before and after table and your failure categories. Start from the [AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/).

The 12-week course trims this to 100 letters with 30 held out, and a judge checked on 30 explanations; see the [syllabus](../../docs/3-month-plan.md#what-was-cut-trimmed-or-moved).

Previous: [1. Your starter kit](../01-starter-kit/README.md) · Next: [3. Provider lookup MCP server](../03-provider-lookup-mcp-server/README.md)
