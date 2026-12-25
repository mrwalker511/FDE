# 2. Mython evals: prove a denial-letter classifier is ready

*Phase 1: foundations, by Jan 23, 2027* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer’s problem:** A specialty clinic’s billing team reads about 200 payer denial letters a week and sorts each by reason: missing documentation, not medically necessary, wrong code, out of network, eligibility, or other. They want Claude to do the first sort, but the billing manager will only trust it with proof.

**Reinforces:** error analysis, eval design, LLM judges and prompt iteration. **Closes the gap:** evals, which the plan calls the definition of done.

**Spec**

- A synthetic dataset of 150 denial letters: generate them from a grid of reason, payer type and specialty, then read and label each one yourself. Hold out 50.
- `fde.evals`: a JSONL dataset loader; a trace store that saves every run’s input, output, prompt version, model, cost and latency; binary pass or fail checks in code (label matches, JSON is valid); and an LLM judge for whether the explanation quotes the reason from the letter.
- A report with pass rate by category, a confusion matrix and cost per 100 letters.
- One command reruns everything, such as `fde eval run denials`.

**Milestones**

- [ ] Write and label the 150 letters
- [ ] Read 50 raw outputs and write down failure categories before writing any checks
- [ ] Build the checks and record a baseline on the held-out set
- [ ] Hand-grade 50 explanations, with failures as well as passes, and measure the judge's true positive rate (failures it catches) and true negative rate (passes it passes)
- [ ] Improve the prompt until the score stops rising, and record the final score

**Done when**

- Baseline and final held-out scores are both in the README.
- The judge's true positive and true negative rates are each at least 90% on labels you didn't use while writing its prompt.
- Every number in the report can be rebuilt with one command.

**Stretch goals:** add a confidence threshold that sends unsure letters to a human, and report how many it routes at 95% precision. Compare two models on accuracy against cost. Run the evals in CI on any change to a prompt.

**Publish it:** the repo plus a write-up on how you would prove an LLM classifier is ready for a billing team, with the before and after table and your failure categories. Start from the [AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/).
