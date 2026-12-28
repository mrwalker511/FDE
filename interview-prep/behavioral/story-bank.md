# Behavioral story bank

*Part of the [interview prep kit](../README.md)* · [Loop overview](../loop-overview.md)

Eight to ten true stories, each told in two minutes with a number in it, cover nearly every behavioral and deep-dive question in an FDE loop. This page is the template, the questions they answer, and a slot for each story the course and your background will give you. The stories have to be yours: Anthropic's [candidate guidance](https://www.anthropic.com/candidate-ai-guidance) says Claude can help you communicate your experiences but must not invent them. Use Claude to tighten a story, never to write one.

## Why a bank

Interviewers in FDE loops are reported to probe until they hit specifics: the exact words you used with a senior stakeholder (OpenAI), how adoption went and how long it took to reach production (Anthropic), your biggest failure and a time you pushed back on a customer (Palantir). Ironclad asked candidates to "present a problem from their career and teach us how they used technology to solve it" ([First Round](https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/)). Sources and dates are in the [loop overview](../loop-overview.md). A story you've written down and said out loud three times survives those follow-ups; one you make up on the spot doesn't.

## The template

Copy this block for each story. Keep the whole thing under 250 words; you'll say it in two minutes.

```markdown
### Story: [a short name you'll remember]

- **One-line version:** [what happened and how it ended, in one sentence]
- **Situation:** [who, where, when, what was at stake, in two sentences]
- **My part:** [what was mine, not the team's. Say "I", and be exact]
- **What I did:** [three to five steps, in order]
- **The words I used:** [the exact sentence you said at the hardest moment]
- **The number:** [before and after, a date, a dollar amount, a count]
- **What went wrong or what I'd change:** [one honest sentence]
- **Proof:** [a link, a repo, a doc, a person who'd confirm it]
- **Answers:** [which questions below this story covers]
```

**Five checks before a story is ready**

- It has a number in it.
- "I" outnumbers "we" where it's about your part.
- It has one moment of real difficulty, and your exact words at that moment.
- It includes something you'd do differently. Anthropic's values round reportedly weighs self-awareness heavily.
- You've said it out loud, timed, at least three times.

## The questions it has to cover

Grouped from the prompts reported in the [loop overview](../loop-overview.md). Aim for every row to have at least one story.

| Theme | Example questions |
|---|---|
| Ownership end to end | Walk me through a project you owned from start to finish. What made it hard? |
| Technical judgment | Why did you use an LLM for this? How did you know it fit? What did you trade off? |
| Evals and proof | How did you know it worked? What was your baseline? What would you measure next? |
| Adoption | How did adoption go? How long to get to production? Who resisted, and what did you do? |
| Pushing back on a customer or senior leader | Tell me about a time you pushed back. What exactly did you say? |
| Saying no to scope | Tell me about a time you cut scope or said no to a request. |
| Failure | Your biggest failure. What did you learn, and what did you change afterward? |
| Feedback | A time you gave hard feedback. A time you received it. |
| Explaining to a non-technical person | Explain a complex technical idea to someone non-technical, and what happened next. |
| Calm under pressure | A time things broke at a bad moment. What did you do in the first hour? |
| Values | A time you were asked to build something that went against your values. A concern you have about the company you're interviewing with. |
| Learning fast | A time you had to learn an unfamiliar system or domain quickly. |

## Your story slots

These are the stories the course and your own background should give you. Each slot names where the story will come from and what to capture while it's fresh. Fill them in only with what actually happened.

### From the course

| Slot | Source | Capture while it's fresh | Likely covers |
|---|---|---|---|
| The practice engagement | The practice engagement step in each [week](../../course/README.md), with [Kestrel Valley Health](../../discovery/mock-customer/README.md) | The slice you picked and the one you turned down, the hidden fact you found, who pushed back in the role-plays and what you said, the readout decision. Say plainly that it was a role-played practice case | Discovery, scoping, pushing back |
| Proving a classifier is ready | [Project 2](../../projects/02-denial-letter-evals/README.md) | Failure categories you found by reading outputs, the judge's agreement with your labels, baseline to final | Evals, technical judgment |
| The MCP server | [Project 3](../../projects/03-provider-lookup-mcp-server/README.md) | Which tool descriptions you rewrote and how many eval questions passed before and after | Learning fast, technical judgment |
| Clinical summaries you can trust | [Project 4](../../projects/04-fhir-patient-summaries/README.md) | The worst error you found, the access control decision, the eval gain | Evals, values (safety), explaining to non-technical |
| Where an agent beat one-shot SQL | [Project 5](../../projects/05-claims-analytics-agent/README.md) | Baseline versus agent, the injection test, the refusals | Technical judgment, failure modes |
| The deploy | Week 11 of the plan | What broke, how you found it, what it cost | Calm under pressure, failure |
| A week that went wrong | Your Friday field notes | The entry where something broke or a guess was wrong | Failure, feedback |

### From before the course

| Slot | What to recall | Likely covers |
|---|---|---|
| Acting fast with incomplete information | One specific day when you had to decide before you had all the facts | Calm under pressure, values |
| A negotiation | One time you held a line or walked away, and the exact words | Pushing back, saying no |
| Changing a senior person's mind | One time you changed a manager's or executive's mind with data, or gave news they didn't want | Pushing back, explaining to non-technical, feedback |
| Something you built that changed a decision | A report, script, tool or analysis: what decision it changed and the number | Technical judgment, adoption |
| Learning a complex system fast | A time you had to understand a system or a field quickly to help someone | Learning fast |
| Moving into FDE work | Why you're moving toward this work, and what you're giving up | "Why FDE", values |

## Your two-minute story

Every recruiter screen opens with some version of "walk me through your background." Write yours once, out loud, timed:

1. **Where you started** (20 seconds): the work you did before, and the one strength from it that a customer would feel.
2. **The turn** (20 seconds): why you moved toward building.
3. **What you've built** (50 seconds): two projects with numbers, such as project 4 and project 2.
4. **Why this role, here** (30 seconds): specific to the company, tied to what they ship.

Rewrite it after week 8 and again after week 12, when you have the numbers.

## "Why us" and the hard values questions

- **Why this company:** read their recent engineering posts and job post. Name one thing they shipped and one way your background helps their customers, such as healthcare data for Anthropic, which lists healthcare among the preferred backgrounds in its [FDE post](https://www.anthropic.com/careers/jobs/4985877008).
- **A concern about the company:** candidates report being asked for a critique of Anthropic's approach. Prepare one real, considered concern and what would change your mind. An interviewer can tell flattery from thought.
- **Building against your values:** have a true story ready. If you don't have a dramatic one, a small one told honestly is better than an inflated one.

## Questions to ask them

Pick two or three per interview. Good questions show you've thought about the job, not just the offer.

- What does a typical first 90 days look like for a new FDE here?
- How do you decide when a customer request becomes a product feature?
- What's a recent engagement that went wrong, and what changed afterward?
- How are FDEs measured: customer outcomes, revenue, reuse, something else?
- How much of the work is building custom software versus configuring and driving adoption? (The [CIO piece](https://www.cio.com/article/4206312/there-are-two-completely-different-roles-called-fde.html) in the FDE plan describes those as two different jobs with the same title.)
- How do evals work on customer deployments here, and who owns them after launch?

## Practice with Claude

Paste this into a new chat with one of your finished stories pasted below it.

```markdown
# Behavioral interview practice

You are interviewing me for a forward deployed engineer role. Below is one of my stories, written in a template. Don't rewrite it or add details that aren't there.

## How to run it

1. Ask me a behavioral question this story should answer. Let me tell the story out loud (I'll type it).
2. Then ask three follow-up questions, one at a time, the way a sharp interviewer would: push for the exact words I used, the number, and what I'd do differently.
3. If I give a vague answer, ask for a specific example.

## When I type "DONE"

Give me feedback:

1. Whether my spoken version matched the written story, and anything important I left out.
2. The follow-up I handled worst, and what a strong answer would have included, using only facts from my story.
3. One sentence from my answer to cut.
4. Whether the story is ready, using these checks: a number, "I" over "we" for my part, one hard moment with my exact words, something I'd do differently.

My story:
```
