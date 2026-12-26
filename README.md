# Forward Deployed Engineer: the 12-week course

A hands-on course that trains you to work as a forward deployed engineer (FDE) at the level top AI companies hire for. You learn by doing the job: over 12 weeks you scope, build, test and ship six simulated customer projects on synthetic healthcare data, run one real deployment at work alongside them, and finish with four public repos, three write-ups and a full mock interview loop.

**New here?** Go straight to [Start here](#start-here). Everything else on this page explains what's in the repo.

## Contents

- [Start here](#start-here)
- [What a forward deployed engineer does](#what-a-forward-deployed-engineer-does)
- [Who this course is for](#who-this-course-is-for)
- [What you'll be able to do](#what-youll-be-able-to-do)
- [The course at a glance](#the-course-at-a-glance)
- [What's in this repo](#whats-in-this-repo)
- [Time commitment](#time-commitment)
- [Rules for the whole course](#rules-for-the-whole-course)

## Start here

Follow these three steps in order. You don't need to read anything else in the repo first; each page links to the next.

1. **Set up (about 1 hour, before Monday, Dec 28, 2026):** read [Before you start](course/00-before-you-start.md). It walks you through the accounts and tools you need and three commands that prove your setup works.
2. **Begin week 1 on Monday, Dec 28:** open [Week 1: Baseline and a tour of Mython](course/week-01.md). Every week has one lesson page like it, and each page ends with a link to the next week.
3. **Keep the course home open:** the [course home](course/README.md) lists all 12 weeks, what you build in each, and the three checkpoints (Jan 24, Feb 21 and Mar 21).

## What a forward deployed engineer does

An FDE is an engineer who works directly with a customer to find their real problem, builds an AI system that solves it inside the customer's own environment, proves it works with measurements, and turns what they built into something other customers can reuse. The role sits between software engineering, consulting and product. Anthropic, OpenAI and Palantir all hire for it; the [FDE plan](docs/fde-plan.md#what-the-best-fde-teams-expect-right-now) summarizes what each one asks for.

## Who this course is for

- **You work with customers or stakeholders** today and want to move into an FDE role.
- **You can read and write Python and SQL**, and you're comfortable in a terminal and with Git. You don't need experience shipping AI systems; building that experience is the point of the course.
- **You have about 10 hours a week for 12 weeks**, plus about 90 minutes a week if you're also preparing for interviews.

The course was written for one learner, who has a healthcare background and a job that includes a real deployment, so some pages speak to "you" directly. Anyone with a similar profile can follow it as written.

## What you'll be able to do

By the end of week 12 you'll have done each of these at least once, with the evidence in a repo:

1. **Run discovery:** turn a vague customer request into a signed, measurable scope.
2. **Prove an AI system works:** read its outputs to find how it fails, write pass or fail checks, and check an AI grader against your own judgment.
3. **Build tools and agents:** an MCP server that lets Claude look up providers, and an agent that writes SQL safely and refuses questions it can't answer.
4. **Work with clinical data safely:** summaries that cite their source records, with role-based access and an audit log.
5. **Ship it:** a container on a managed cloud service, with an automatic check that blocks a worse prompt from going live.
6. **Tell the story:** an executive readout, a public write-up with numbers, and a two-minute interview story for each project.

## The course at a glance

The 12 weeks are grouped into four units. Each unit ends with something you could show a hiring manager.

| Unit | Weeks | Dates | What you build | Lessons |
|---|---|---|---|---|
| 1. Foundations | 1 to 5 | Dec 28 to Jan 31 | Mython, your Python toolkit, made installable for a teammate; its evals proven on a denial-letter classifier; a provider lookup MCP server | [1](course/week-01.md) · [2](course/week-02.md) · [3](course/week-03.md) · [4](course/week-04.md) · [5](course/week-05.md) |
| 2. Clinical data, measured | 6 to 8 | Feb 1 to Feb 21 | One-page patient summaries from synthetic medical records, graded against the records, with access control | [6](course/week-06.md) · [7](course/week-07.md) · [8](course/week-08.md) |
| 3. Agents | 9 to 10 | Feb 22 to Mar 7 | An agent that answers questions about synthetic Medicare claims by writing and running SQL | [9](course/week-09.md) · [10](course/week-10.md) |
| 4. Ship and prove it | 11 to 12 | Mar 8 to Mar 21 | A cloud deploy with an automatic quality check, four finished repos, three write-ups, a mock interview loop | [11](course/week-11.md) · [12](course/week-12.md) |

**How each week works.** Every week starts on its lesson page, which has the same parts in the same order:

| Part | What it gives you |
|---|---|
| This week | The outcome and dates |
| Lesson | The idea behind the week's work, in plain words, with sources |
| Worked example | The idea applied step by step to this week's project |
| Build | The week's checklist, linked to the full project spec |
| At work | The week's task for your real deployment, with the page to use |
| Practice rep | The week's 90-minute interview exercise |
| Self-check | Five questions, with answers you reveal after trying |
| Done when | How you know the week is finished |

## What's in this repo

```
course/          Start here. Orientation, 12 weekly lessons, glossary
docs/            The 12-week syllabus and the long-term 12-month plan
projects/        Full specs for the seven practice projects
toolkit/         Tested starter code you reuse: eval harness, Claude client, MCP server, deploy
discovery/       Customer discovery kit and a fictional health system to practice on
interview-prep/  Interview practice for every round, with a weekly schedule
```

### [course/](course/README.md): the lessons

Where every week begins. [Before you start](course/00-before-you-start.md) gets you set up, the 12 weekly lessons teach and assign the work, and the [glossary](course/glossary.md) defines every term the course uses, such as eval, judge, MCP and FHIR.

### [docs/](docs/3-month-plan.md): the plans

- **[The syllabus](docs/3-month-plan.md):** the 12 weeks on one page, with dates, the outcomes you finish with, the week 12 scorecard, and what was trimmed from the full projects to fit.
- **[The FDE plan](docs/fde-plan.md):** the long-term plan behind the course: what top FDE teams expect, a five-area skills map, the self-assessment you fill in during week 1, goals for 30, 90 and 365 days, and a reading list.

### [projects/](projects/README.md): what you build

Seven practice projects, each written as a customer engagement: the customer's problem, a spec, milestones, "Done when" criteria, stretch goals, and what to publish. Weeks 1 to 11 cover projects 1 to 6, some in trimmed form; project 7, the capstone, comes after week 12.

| # | Project | Course weeks |
|---|---|---|
| 1 | [Mython: a starter kit a team can install](projects/01-mython-v0.1/README.md) | 1 and 2 |
| 2 | [Mython evals: prove a denial-letter classifier is ready](projects/02-mython-evals/README.md) | 3 and 4 |
| 3 | [Provider lookup MCP server](projects/03-provider-lookup-mcp-server/README.md) | 5 |
| 4 | [Pre-visit patient summaries over FHIR records](projects/04-fhir-patient-summaries/README.md) | 6 to 8 |
| 5 | [Claims analytics agent over synthetic Medicare claims](projects/05-claims-analytics-agent/README.md) | 9 and 10 |
| 6 | [Ship the patient summaries to production](projects/06-patient-summaries-production/README.md) | 11 (one-week version) |
| 7 | [Denied-claim appeal assistant](projects/07-denied-claim-appeal-assistant/README.md) | After week 12 |

Mython, the Python toolkit in projects 1 and 2, lives in its own repo. It already has config, logging, an LLM client, an evals module and more; the course hardens it and extends its evals rather than building it from scratch.

### [toolkit/](toolkit/README.md): code you reuse

A tested starter kit to copy at the start of every engagement: an eval harness with a pass or fail gate for CI, a Claude client that tracks cost, an MCP server skeleton, a Dockerfile and a Cloud Run deploy script, and scoping, metrics and readout templates. The lessons in weeks 3 to 11 tell you which piece to use. Everything runs without an API key.

### [discovery/](discovery/README.md): working with customers

How to go from a vague request to a signed scope: an interview guide for each kind of stakeholder, a ten-day discovery workflow, worksheets for metrics and risks, a data access checklist with healthcare rules built in, and Kestrel Valley Health, a fictional health system to practice on. Each week's "At work" section names the page you need.

### [interview-prep/](interview-prep/README.md): getting hired

Practice for every round of an FDE interview: how the loops at Anthropic, OpenAI and Palantir are reported to run, system design drills with worked answers, customer role-plays, six coding problems with tests, a take-home with a grader, and a story bank. The [schedule](interview-prep/schedule.md) gives one 90-minute exercise a week and ends with a full mock loop in week 12.

## Time commitment

- **About 10 hours a week:** two weeknight sessions of 2 hours and one 6-hour weekend block. The lesson and its self-check take about 40 minutes of that.
- **About 90 minutes a week more** for interview practice, or 45 minutes on the lighter option in the [schedule](interview-prep/schedule.md).
- **Weeks 4, 8 and 11 are the fullest.** If a week runs over, the [slip rule](docs/3-month-plan.md#how-this-plan-works) says what to drop first: polish, then the size of the test set, but never the test itself.

## Rules for the whole course

- **Data is synthetic or public.** Keep employer and customer data, code and prompts out of this repo and every project repo.
- **Measuring results is never skipped.** Every project ends with a baseline, a final score and a results table.
- **Use AI to build, not to interview.** Use Claude to build and to run mock interviews, never to answer a live interview or take-home for you unless the company says it's allowed.
- **Nothing here is for clinical use.**

[Before you start](course/00-before-you-start.md) · [Course home](course/README.md) · [Glossary](course/glossary.md)
