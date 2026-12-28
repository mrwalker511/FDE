# Practice case: Kestrel Valley Health

*Part of the [discovery kit](../README.md)* · [Personas](personas.md) · [Session notes](session-notes.md) · [Worked example](worked-example/README.md)

A fully fictional health system for practicing discovery end to end. Kestrel Valley Health, its people, its payers and every number here are made up. Any resemblance to a real organization or person is a coincidence. There is no real patient data anywhere in this kit.

## The brief you get on day 0

> **From:** Dana Whitfield, VP of Revenue Cycle, Kestrel Valley Health
>
> We're drowning in prior authorizations. My team can't keep up, our denial rate is up, and patients are getting their scans rescheduled. Leadership wants to know how AI can automate prior auth. Can you come in for a couple of weeks, figure out what we should build, and tell me what it would take?

## The organization

- **Kestrel Valley Health:** a regional health system with 4 hospitals, 31 outpatient clinics and about 6,800 employees. It runs one commercial EHR across all sites and has an existing cloud tenant with a BAA that covers the cloud provider's managed model service.
- **Central prior authorization team:** part of revenue cycle. One lead, nine specialists and two utilization review nurses handle about 3,100 requests a month across all services. Advanced imaging (MRI and CT) is about 41% of them, roughly 1,270 a month.
- **Payers:** three payers account for 68% of imaging volume. In this kit they're called Payer A (largest commercial), Payer B (commercial) and Payer C (Medicare Advantage). Each has its own portal, its own criteria and its own policy documents.

## The cast

| Person | Role | Stakeholder type | In the session notes? |
|---|---|---|---|
| Dana Whitfield | VP of Revenue Cycle | Exec sponsor | Yes |
| Rosa Delgado | Prior authorization lead | End user | Yes, observed |
| Kevin Park | Prior authorization specialist, 7 months in | End user | Yes, observed |
| Marcus Bell, RN | Utilization review nurse | End user | No, you run this one |
| Priya Raman | Director of Information Security | IT and security | Yes |
| Tom Okafor | EHR Reporting and Integration Manager | Data owner | No, you run this one |
| Janet Liu | Privacy Officer | Privacy and compliance | No, you run this one |

Full persona cards, including what each person reveals only to good questions, are in [personas.md](personas.md).

## How to practice

Do it in this order, and don't open the worked example until you've written your own.

1. **Read the brief and write your hypothesis.** One sentence: the problem, what it costs, the fix. Save it.
2. **Read the [session notes](session-notes.md)** from the first three conversations: Dana, an observed session with Rosa and Kevin, and Priya.
3. **Run the three missing interviews** as role-plays: Marcus, Tom and Janet. Use the [interview guide](../interview-guide.md) and take notes in the [session notes template](../templates/session-notes.md). See the two ways to role-play below.
4. **Build the artifacts** with the kit's templates: a [discovery map](../templates/discovery-map.md), a [risk log](../templates/risk-log.md), a [metrics worksheet](../templates/metrics-worksheet.md), then the toolkit's [scoping doc](../../toolkit/templates/engagement/scoping.md) and [success metrics sheet](../../toolkit/templates/engagement/success-metrics.md). Give yourself about three hours.
5. **Compare with the [worked example](worked-example/README.md)** and score yourself with the self-check below.
6. **Do it again in a month** with the personas played differently, or with a friend playing Dana as harder to please.

### Role-play with a friend

Give your friend [personas.md](personas.md) and ask them to read only the card for the person they're playing. Ask them to answer the way the card says, especially the rule that hidden facts come out only when you ask for past specifics. Book 30 minutes for each persona.

### Role-play with Claude

Paste this into a new chat with [personas.md](personas.md) attached. Change the persona name for each interview.

```markdown
# Role-play: discovery interview

You are playing **Tom Okafor** from the attached persona file for a fictional health system, Kestrel Valley Health. I am a forward deployed engineer running a discovery interview with you.

## How to play

- Stay in character for the whole conversation. Answer only as Tom would, in short, natural replies.
- Use only the facts on Tom's card. If I ask something the card doesn't cover, give a plausible, vague answer and don't invent big new facts.
- Reveal each item under "What comes out only with good questions" only when I ask a question that matches its trigger: a question about a specific past event, a request to be shown something, or a direct question about that topic.
- When I ask a leading question, a hypothetical ("would it help if..."), or pitch a solution, answer the way the card's "If you ask badly" section says.
- Don't coach me during the interview.

## When I type "END INTERVIEW"

Step out of character and give me feedback:

1. Which hidden facts I uncovered, and which I missed.
2. My two best questions, quoted.
3. My two weakest questions, quoted, with a better version of each.
4. The share of the conversation I spent talking versus listening, as a rough estimate.
5. One thing to do differently next time.
```

## Self-check

Give yourself a point for each one your artifacts got right. 10 or more is a strong discovery.

- [ ] You found that most of the time goes to searching the chart for evidence, not to portal entry.
- [ ] You didn't scope portal automation, and you can say why (the 2025 bot, and where the time goes).
- [ ] You found Rosa's criteria spreadsheet and that it's out of date.
- [ ] You found that many gaps are documentation that doesn't exist yet, so the fix is to flag gaps to the ordering clinic early, not to search harder.
- [ ] You narrowed the slice to advanced imaging for the top three payers, or argued well for a different narrow slice.
- [ ] You kept a person in the loop for submission and for any medical necessity judgment.
- [ ] Your number connects to Dana's board goal (the initial denial rate), and you have leading metrics because denials lag.
- [ ] You have eval targets with a reason for each, including recall on documentation gaps.
- [ ] You found that a new vendor security review takes about 13 weeks, and that building inside Kestrel's tenant on the already-approved model service avoids most of it.
- [ ] You found that your own company needs a BAA before you see PHI, and you planned to build on synthetic data while it's signed.
- [ ] You found that the FHIR API doesn't expose documents, and that notes come from the nightly reporting extract.
- [ ] You found the substance use treatment records (42 CFR Part 2) that Kestrel requires you to exclude.
- [ ] Your risk log puts data access, the BAA and the security review at the top, each with an owner and a date.
- [ ] You wrote down the slices you didn't pick, as the expansion story.
