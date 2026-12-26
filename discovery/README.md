# FDE discovery kit

*[Course home](../course/README.md) · Used in your deployment at work, weeks 1 to 12 · Start with the [interview guide](interview-guide.md)*

Everything you need to go from a vague customer ask to a signed, measurable scope: an interview guide for each stakeholder, a ten-day workflow, a metrics and eval-target worksheet, a risks and data access checklist with healthcare concerns built in, and a fictional health system to practice on.

It picks up where the [toolkit's engagement templates](../toolkit/templates/engagement/) start. The kit gets you the facts; the toolkit's scoping doc, success metrics sheet and readout record what you agreed and what you delivered.

## What's here

| Piece | What it gives you |
|---|---|
| [Interview guide](interview-guide.md) | Rules for every call, better versions of common bad questions, and a question set for the exec sponsor, the people who do the work, IT and security, data owners, and privacy and compliance |
| [Discovery to scope workflow](workflow.md) | A ten-day path from the first call to a signed scope, how to pick the slice, and how to say no to scope creep |
| [Risks and data access checklist](risks-and-data-access.md) | What to check in week 1: data access, PHI and HIPAA, BAAs, security review, special record types, clinical safety, adoption and delivery |
| [Templates](templates/) | [Session notes](templates/session-notes.md), [discovery map](templates/discovery-map.md), [metrics worksheet](templates/metrics-worksheet.md) and [risk log](templates/risk-log.md) |
| [Practice case: Kestrel Valley Health](mock-customer/README.md) | A fictional health system with seven stakeholder personas, notes from three interviews, three interviews for you to run, a role-play prompt, a self-check, and a [worked example](mock-customer/worked-example/README.md) of every filled-in template |

## How the pieces fit

```mermaid
flowchart LR
  G[Interview guide] --> N[Session notes]
  N --> M[Discovery map]
  N --> R[Risk log]
  C[Risks and data access checklist] --> R
  M --> W[Metrics worksheet]
  W --> SM["Toolkit: success metrics"]
  M --> S["Toolkit: scoping doc"]
  R --> S
  SM --> S
  S --> B["Build: eval set first"]
```

## Use it on a real engagement

1. Start the engagement with the toolkit's `scripts/new-engagement.sh`, which puts the scoping, metrics and readout templates in `docs/`.
2. Copy this kit's templates next to them:

    ```bash
    cp -r discovery/templates /path/to/acme-referrals/docs/discovery
    ```

3. Follow the [workflow](workflow.md): sponsor call on day 1, observation and the long-lead conversations from day 2, a map users have corrected by day 6, a signed scope by day 10.
4. Hand off to the build in the toolkit's [order of work](../toolkit/README.md#start-a-new-engagement): eval cases first.

## Practice before you need it

Work through the [Kestrel Valley Health case](mock-customer/README.md) once before your first real discovery, and again a month later. It takes about four hours: read the brief and notes, run three role-played interviews, build the artifacts, then compare with the worked example and score yourself.

## How it maps to the 12-week plan

| When | Plan item | What to use |
|---|---|---|
| Weeks 1 and 2 | At work: book and run observed session 1, write its nouns and verbs map, draft a one-page scoping doc | [Observed session questions](interview-guide.md#2-end-users-the-people-who-do-the-work), [discovery map](templates/discovery-map.md), [workflow](workflow.md) |
| Weeks 1 to 2 | At work: get the scoping doc agreed | [Workflow steps 7 to 10](workflow.md#7-pick-the-slice), [metrics worksheet](templates/metrics-worksheet.md), [risk log](templates/risk-log.md) |
| Jan 8, Feb 5, Mar 5 | Discovery maps 1, 2 and 3 | [Discovery map template](templates/discovery-map.md); the [worked map](mock-customer/worked-example/discovery-map.md) shows the level of detail |
| Any week | The three Mom Test rules on every call | [Rules for every call](interview-guide.md#the-rules-for-every-call) |
| Capstone | Project 7's role-played discovery and risk log | The [role-play prompt](mock-customer/README.md#role-play-with-claude) with your own persona cards |

The plan's dates are in the [syllabus](../docs/3-month-plan.md), and each [weekly lesson](../course/README.md) names the page to use that week.

## Rules

- The practice case is fictional and synthetic. Kestrel Valley Health, its people, payers and numbers are made up.
- Keep employer and customer data, notes, names and prompts out of this repo. Fill in templates for real engagements in the engagement's own repo.
- The healthcare items in the checklist are prompts for an engineer, not legal advice. The customer's privacy, security and legal teams decide what their rules require.
