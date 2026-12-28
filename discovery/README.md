# FDE discovery kit

*[Course home](../course/README.md) · Used in the practice engagement every week · Start with the [interview guide](interview-guide.md)*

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

The course runs the [Kestrel Valley Health case](mock-customer/README.md) as its practice engagement, one step a week. On its own, the discovery part takes about four hours: read the brief and notes, run three role-played interviews, build the artifacts, then compare with the worked example and score yourself. Do it again a month later with the personas played differently.

## How it maps to the course

Each week page has one practice engagement step. The first twelve weeks take Kestrel from the brief to a readout:

| Weeks | Practice engagement step | What to use |
|---|---|---|
| 1 | The brief, your hypothesis, and the first three session notes | [Practice case](mock-customer/README.md), [session notes](mock-customer/session-notes.md) |
| 2 | The observed session with Marcus, map 1 and the risk log | [Observed session questions](interview-guide.md#2-end-users-the-people-who-do-the-work), [discovery map](templates/discovery-map.md), [risk log](templates/risk-log.md), [risks checklist](risks-and-data-access.md) |
| 3 | Tom and Janet, the slice, the metrics worksheet, and a scope Dana agrees | [Workflow steps 7 to 10](workflow.md#7-pick-the-slice), [metrics worksheet](templates/metrics-worksheet.md), the toolkit's [scoping doc](../toolkit/templates/engagement/scoping.md) |
| 4 | Compare with the worked example and score yourself | [Worked example](mock-customer/worked-example/README.md), [self-check](mock-customer/README.md#self-check) |
| 5 | The first 10 eval cases for the slice | [Handing off to the build](workflow.md#handing-off-to-the-build) |
| 6 and 10 | Observed sessions 2 and 3, with Rosa and Kevin, and maps 2 and 3 | [Discovery map template](templates/discovery-map.md); the [worked map](mock-customer/worked-example/discovery-map.md) shows the level of detail |
| 7 to 9 | A weekly status note, the security review pack, and the rollout and rollback plan | [Security review list](risks-and-data-access.md#4-security-review) |
| 11 and 12 | The exec readout, written and then given to Dana | [The exec readout](../course/week-08.md#the-exec-readout) |
| 13 to 18 | One interview a week on that week's skill | The [role-play prompt](mock-customer/README.md#role-play-with-claude) |
| Any week | The three Mom Test rules on every call | [Rules for every call](interview-guide.md#the-rules-for-every-call) |
| Capstone | Project 7's role-played discovery and risk log | The [role-play prompt](mock-customer/README.md#role-play-with-claude) with your own persona cards |

The plan's dates are in the [syllabus](../docs/3-month-plan.md). If you have a real deployment at work, you can run the same steps there instead, using the section above.

## Rules

- The practice case is fictional and synthetic. Kestrel Valley Health, its people, payers and numbers are made up.
- Keep employer and customer data, notes, names and prompts out of this repo. Fill in templates for real engagements in the engagement's own repo.
- The healthcare items in the checklist are prompts for an engineer, not legal advice. The customer's privacy, security and legal teams decide what their rules require.
