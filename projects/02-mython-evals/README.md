# 2. Mython evals: prove a denial-letter classifier is ready

*Phase 1: foundations, by Jan 23, 2027 · Course weeks [3](../../course/week-03.md) and [4](../../course/week-04.md)* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer's problem:** A specialty clinic's billing team reads about 200 payer denial letters a week and sorts each by reason: missing documentation, not medically necessary, wrong code, out of network, eligibility, or other. They want Claude to do the first sort, but the billing manager will only trust it with proof.

**Reinforces:** error analysis, eval design, LLM judges and prompt iteration. **Closes the gap:** evals, which the plan calls the definition of done.

**Where you start:** Mython already has an evals module, `fde.evals`. It defines eval cases and suites in Python, runs them concurrently against its LLM client, scores each output with `ExactMatch`, `Contains`, `Regex` or `LLMJudge`, passes a case when the average score reaches a threshold, and offers `fde eval run module:suite --threshold 0.8`, which exits 1 below the threshold so it can gate CI. This project uses it on a real problem and adds what proof for a billing manager needs.

| Mython has | This project adds | Port from |
|---|---|---|
| Cases defined in Python code | A JSONL dataset loader with dev and test splits | The toolkit's [`load_cases`](../../toolkit/src/fdekit/evals/dataset.py) |
| `ExactMatch`, `Contains`, `Regex` | Binary checks reported one by one: JSON is valid, the label is allowed, the label matches | The toolkit's `json_valid` and `field_match` [scorers](../../toolkit/src/fdekit/evals/scorers.py) |
| `LLMJudge`, a graded 0 to 1 score that falls back to 0.5 on a parse failure | A pass or fail judge for one criterion: the explanation quotes the reason from the letter | The toolkit's `llm_judge` |
| Nothing to check a judge | Judge alignment: true positive and true negative rates against your labels | The toolkit's `judge_alignment` |
| A pass rate and a results table | A report with pass rate by category, a confusion matrix and cost per 100 letters, and a saved file of every run's outputs and scores | The toolkit's tag slices and run traces; the confusion matrix is new |
| The `contains` and `exact` scorers in the CLI | One command that rebuilds every number, such as `fde eval run denials` | |

**Spec**

- A synthetic dataset of 150 denial letters: generate them from a grid of reason, payer type, specialty and letter style, then read and label each one yourself. Hold out 50.
- The additions to `fde.evals` in the table above, each with tests.
- A trace of every run that saves its input, output, prompt version, model, cost and latency. Mython's LLM trace store records tokens and cost per call when tracing is on; the run file ties them to each case and its scores.
- One command reruns everything.

**Milestones**

- [ ] Write and label the 150 letters
- [ ] Read 50 raw outputs and write down failure categories before writing any checks
- [ ] Add the loader, the checks and the judge, and record a baseline on the held-out set
- [ ] Hand-grade 50 explanations, with failures as well as passes, and measure the judge's true positive rate (failures it catches) and true negative rate (passes it passes)
- [ ] Improve the prompt until the score stops rising, and record the final score

**Done when**

- Baseline and final held-out scores are both in the README.
- The judge's true positive and true negative rates are each at least 90% on labels you didn't use while writing its prompt.
- Every number in the report can be rebuilt with one command.

**Stretch goals:** add a confidence threshold that sends unsure letters to a human, and report how many it routes at 95% precision. Compare two models on accuracy against cost. Run the evals in CI on any change to a prompt.

**In TypeScript too:** the course ports the code checks to TypeScript and shows both harnesses agree on every held-out case ([week 4](../../course/week-04.md#typescript-track), module [TS3](../../course/typescript/ts3-boundary-and-evals.md)).

**Publish it:** the repo plus a write-up on how you would prove an LLM classifier is ready for a billing team, with the before and after table and your failure categories. Start from the [AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/).

The 12-week course trims this to 100 letters with 30 held out, and a judge checked on 30 explanations; see the [syllabus](../../docs/3-month-plan.md#what-was-cut-trimmed-or-moved).

Previous: [1. Mython](../01-mython-v0.1/README.md) · Next: [3. Provider lookup MCP server](../03-provider-lookup-mcp-server/README.md)
