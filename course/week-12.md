# Week 12: Publish and prove it

*[Course home](README.md) · Unit 4: Ship and prove it · Mon, Mar 15 to Sun, Mar 21 · Previous: [Week 11](week-11.md) · Next: [After week 12](../docs/3-month-plan.md#after-week-12)*

**Goal:** turn the work into proof: four finished READMEs, three write-ups, your scorecard, an exec readout and a mock interview loop.

**Time:** about 10 hours (two 2-hour weeknights and one 6-hour weekend block), plus an optional 90-minute interview rep.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here-about-1-hour): `~/code/FDE`, `~/code/Mython` and `~/fde-notes`.

### Weeknight 1 (2 hours)

- [ ] **1. Read the lesson** (30 min)  
  Read the [lesson](#lesson-show-the-number-tell-the-story) below.  
  **Done when:** you know the seven parts every README needs.

- [ ] **2. Finish two READMEs** (90 min): Mython and the provider lookup server. Use the [publishing checklist](../projects/README.md#publishing-your-work).  
  **Done when:** each has the eval table near the top and the synthetic data banner.

### Weeknight 2 (2 hours)

- [ ] **3. Finish the other two READMEs** (2 hours): the patient summaries and the claims agent.

### Weekend (6 hours)

- [ ] **4. Finish the three write-ups** (2 hours)  
  Each title states a claim, each has a before-and-after table.  
  **Done when:** all three are ready to publish once you've checked your employer's policy.

- [ ] **5. Re-score and fill in the scorecard** (60 min)  
  Re-score `~/fde-notes/self-assessment.md` with evidence, and fill in the [week 12 scorecard](../docs/3-month-plan.md#where-you-are-at-week-12).  
  **Done when:** every miss has one line on why.

- [ ] **6. Run the mock interview loop** (3 hours here, plus your 90-minute rep time)  
  Follow the [week 12 mock loop](../interview-prep/schedule.md#the-week-12-mock-loop) with a peer, using a two-minute story for each project.  
  **Done when:** you've written the one thing to improve in each round.

### At work

- [ ] **7. Give the one-page exec readout.** Open with the decision, as in [week 8](week-08.md#the-exec-readout).

### Friday (15 minutes)

- [ ] **8. Final review:** answer the [self-check](#self-check), write your last field note, and check every box in the course.

## Lesson: show the number, tell the story

*Background for the steps above. Read it in step 1.*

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

Next: [After week 12](../docs/3-month-plan.md#after-week-12): the capstone, the full production build, and the take-home.
