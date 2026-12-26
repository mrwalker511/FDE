# Week 12: Publish and prove it

*[Course home](README.md) · Unit 4: Ship and prove it · Mon, Mar 15 to Sun, Mar 21 · Previous: [Week 11](week-11.md) · Next: [After week 12](../docs/3-month-plan.md#after-week-12)*

## This week

Work nobody can see doesn't count in a hiring process. This week turns eleven weeks of building into proof: four finished READMEs, three write-ups, a re-scored self-assessment, an exec readout at work, and a full mock interview loop.

By Sunday you'll have:

- Four READMEs with eval tables, run instructions, limits and the synthetic data banner.
- Three finished write-ups.
- The week 12 scorecard filled in, and the self-assessment re-scored with evidence.
- One mock FDE interview loop done, with a two-minute story for each project.

## Lesson: show the number, tell the story

### A README a hiring manager reads in 60 seconds

Every project README has the same parts, from the [publishing checklist](../projects/README.md#publishing-your-work):

1. The customer problem in two sentences.
2. A demo: a screenshot, a short recording or a sample output.
3. An architecture diagram.
4. The eval table: baseline, final score, held-out set size, cost and latency.
5. How to run it from a fresh clone.
6. Limits and what you'd do next.
7. A banner saying the data is synthetic or public, and nothing is for clinical use.

The eval table is what separates your repo from a tutorial. Put it near the top.

### A write-up with a point

A write-up isn't a diary of the project. It makes one argument, backed by your numbers. Use this shape:

- **The claim,** in the title: "How I'd prove a denial-letter classifier is ready for a billing team."
- **The problem** in the customer's terms.
- **How you measured it:** the dataset, the checks, how you checked the judge.
- **The before and after,** as a table.
- **What surprised you:** a failure category you didn't expect, a fix that didn't help.
- **What you'd do next,** and the limits of what you showed.

Six to ten paragraphs is enough. Check your employer's policy before posting anything publicly; posting is your call.

### The two-minute story

In interviews, "walk me through a problem you solved" is where projects become offers. The [story bank](../interview-prep/behavioral/story-bank.md) has the template. Each project story covers, in about two minutes: the problem and who had it, what you built, how you measured it, the number that moved, and what you'd do differently. The last part matters most: it shows judgment.

### Re-score honestly

Go back to the [self-assessment](../docs/fde-plan.md#self-assessment) and re-score with the same rule as week 1: no evidence, no score above 2. You now have evidence for most rows: repos, eval tables, a deploy, a readout. Then fill in the [week 12 scorecard](../docs/3-month-plan.md#where-you-are-at-week-12). Where you missed a target, write one line on why and what you'll change; that line is useful interview material too.

### Worked example: an eval table and a story

The table at the top of project 2's README (numbers are illustrative):

| | Baseline | Final |
|---|---|---|
| Label correct (30 held-out letters) | 70% | 90% |
| Explanation quotes the letter (judge) | 63% | 93% |
| Judge vs. your labels (30 graded) | | TPR 92%, TNR 94% |
| Cost per 100 letters | $0.41 | $0.44 |
| p95 latency | 2.1 s | 2.3 s |

*Synthetic data. Not for clinical or billing use.*

The two-minute story for the same project, as an outline:

1. **Problem (20 seconds):** a billing team sorts 200 denial letters a week and won't trust a model without proof.
2. **Approach (40 seconds):** 100 synthetic letters labeled by hand, failure categories from reading outputs before writing checks, code checks plus one judge.
3. **Proof (30 seconds):** the judge checked against my own labels at over 90% on both rates; label accuracy from 70% to 90% on letters I never tuned on.
4. **Judgment (30 seconds):** out-of-network versus eligibility was still the top confusion, so I'd route those letters to a person and measure how many that sends.

## Build

- [ ] Finish the four READMEs with eval tables, how to run, limits, and the synthetic data banner.
- [ ] Finish the three write-ups.
- [ ] Re-score the self-assessment and fill in the week 12 scorecard.
- [ ] Run one mock FDE interview loop with a peer, using a two-minute story for each project.

## At work

Give the one-page exec readout. Use the structure from [week 8](week-08.md#the-exec-readout): open with the decision.

## Practice rep

The [week 12 mock loop](../interview-prep/schedule.md#the-week-12-mock-loop): about four hours with breaks, covering a recruiter screen, coding, LLM system design, a customer scenario and behavioral questions. Story bank: your final two-minute story, and check that every theme in the [question table](../interview-prep/behavioral/story-bank.md#the-questions-it-has-to-cover) has a story.

## Self-check

1. Where in a project README does the eval table go, and what are its five columns or rows?

    <details><summary>Answer</summary>

    Near the top, right after the problem and demo. It shows baseline, final score, held-out set size, cost and latency.

    </details>

2. Your write-up's title is "Project 2: denial letters." How would you improve it?

    <details><summary>Answer</summary>

    Make it state the claim, for example "How I'd prove a denial-letter classifier is ready for a billing team." A title with a point tells the reader why to read on.

    </details>

3. Which part of a two-minute project story shows judgment most clearly?

    <details><summary>Answer</summary>

    What you'd do differently, or what you'd do next given what the evals showed. It proves you understood the limits of your own work.

    </details>

4. You missed the "+15 points" target on the patient summaries by 4 points. What goes in the scorecard?

    <details><summary>Answer</summary>

    The real number, plus one line on why (for example, recall plateaued on as-needed medications) and what you'd change. An honest miss with a reason is stronger evidence than a fudged hit.

    </details>

5. Before posting a write-up publicly, what do you check?

    <details><summary>Answer</summary>

    Your employer's policy, and that nothing from your job (data, code, prompts, customer names) is in it. All project data should be synthetic or public, with a banner saying so.

    </details>

## Done when

- Four READMEs and three write-ups are finished.
- The scorecard is filled in, with a line for each miss.
- The mock loop is done, and you've written the one thing to improve in each round.
- The exec readout at work is given.

Next: [After week 12](../docs/3-month-plan.md#after-week-12): the capstone, the full production build, and the take-home.
