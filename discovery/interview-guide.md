# Discovery interview guide

*Part of the [discovery kit](README.md)* · [Workflow](workflow.md) · [Session notes template](templates/session-notes.md)

One guide for every discovery conversation, with a section for each stakeholder you need before you can scope: the exec sponsor, the people who do the work, IT and security, the data owners, and, in healthcare, privacy and compliance.

## The rules for every call

1. **Ask about their life, not your idea.** Don't pitch. You learn nothing while you talk about what you'll build.
2. **Ask for past specifics, not future opinions.** "Walk me through the last one you did" beats "would this help?" Everyone says yes to a hypothetical.
3. **Listen more than you talk.** Aim for 80/20. Silence after a question is fine.
4. **Watch the work when you can.** What people do and what they say they do are different. One observed session beats three interviews.
5. **Write down their words.** Quote the nouns and verbs they use. Those words become your data model, your prompts and your eval labels.
6. **Leave every call with a next step and a name.** A document, an introduction, an access request, a date.

Rules 1 to 3 are the three [Mom Test](https://mtlynch.io/book-reports/the-mom-test/) rules from the [FDE plan](../docs/fde-plan.md), and rule 6 is the book's advice to end each meeting with a commitment or next step. Rules 4 and 5 add observation and note-taking.

## Questions that go wrong, and better ones

| Instead of | Ask | Why |
|---|---|---|
| Would an AI tool that drafts these help you? | Walk me through the last one you did, start to finish. | A hypothetical gets a polite yes. A story gets the real steps. |
| How long does it take? | How long did yesterday's take? Can I time the next one with you? | People round. A timed session doesn't. |
| What are your biggest pain points? | When did this last go wrong? What happened next? | "Pain points" gets a list. "Last time" gets the cost. |
| Would you pay for this? | What have you already tried? What did it cost and why did it stop? | Past spending shows how much they care. |
| Is data access a problem? | Who approved the last vendor's access to this data, and how long did it take? | Gets you the name and the real lead time. |
| Do you have good data? | Can you show me five real examples, including a messy one? | You judge the quality yourself. |

## Before any call

- [ ] Read what you can: their website, annual report, job postings, press, the sponsor's last few public talks.
- [ ] Write a one-line hypothesis about the problem, and expect to throw it away.
- [ ] Pick the three things you most need to learn from this person. Everything else is a bonus.
- [ ] Open a fresh copy of the [session notes template](templates/session-notes.md).
- [ ] If PHI might be shown on screen, confirm before the session that you're allowed to see it, and what you may write down. See the [risks and data access checklist](risks-and-data-access.md).

## Opening and closing (every call)

**Open (2 minutes):**

> Thanks for the time. I'm here to understand how this works today before anyone builds anything, so I'll mostly ask questions. There are no wrong answers, and I'd rather hear the messy version. Is it all right if I take notes? I won't record patient details.

**Close (5 minutes):**

- "What should I have asked that I didn't?"
- "Who else should I talk to, and will you introduce me?"
- "Can you send me [the document, the sample, the spreadsheet] you mentioned?"
- Read back the two or three things you heard that matter most, in their words, and check you got them right.
- Agree the next step and when it happens.

---

## 1. Executive sponsor

**Goal:** learn the business outcome they will judge you on, the deadline behind it, what they've tried, and how they'll decide to expand, change or stop.

**Who:** the person who owns the budget and the outcome. In healthcare that's often a VP of revenue cycle, a COO, a CMIO or a CNO. 30 to 45 minutes.

| Ask | Listen for |
|---|---|
| What made this a priority now? | The trigger: a board metric, a regulation, a contract renewal, an incident, a competitor. This is your "why now". |
| If this works, what changes in six months that you'd point to? | The one number they'll put on a slide. Write it down exactly. |
| How is that number measured today, and who owns the report? | Whether a baseline exists, and whom you need to get it. |
| What have you tried before? What happened? | Scar tissue. A failed vendor or bot tells you what not to build and who will be skeptical. |
| Who has to say yes before this goes live? Who could stop it? | The real approval path: security, compliance, clinical leadership, a union, the board. |
| What would make you stop this project? | Their decision rule, and their risk tolerance. |
| What's the budget and timeline you have in mind? | Whether the ask fits the money. A one-quarter window means a narrow first slice. |
| Who on your team knows the work best? Can I sit with them? | Your path to observation. Get names and an introduction. |

**Red flags:** no number they care about; "just make it AI"; nobody can name who does the work; they want everything at once; they can't name who approves security or data access.

**Leave with:** the one number and how it's measured, the deadline, the approval path, and introductions to two or three people who do the work.

---

## 2. End users: the people who do the work

**Goal:** see the real workflow, in their words, with the time and errors it costs. This is the most important conversation in discovery.

**Who:** two or three people who do the work every day, ideally one fast and one new. Book 60 to 90 minutes each, at their desk or on a screen share.

### Observed session (do this first)

1. Ask them to do the next real item while you watch. Don't help and don't suggest.
2. Time it. Note each system they open, each search, each copy and paste, each wait.
3. Write down every noun (a thing: order, packet, criteria, note, denial) and every verb (an action: check, attach, call, escalate). These go in the [discovery map](templates/discovery-map.md).
4. When they pause, ask "what are you looking for right now?" and "how do you know when you've found it?"
5. After two or three items, switch to the questions below.

| Ask | Listen for |
|---|---|
| Walk me through the hardest one you did this week. | Edge cases the happy path hides. |
| Where do you spend the most time? Show me. | Usually a search or a lookup, not the step the sponsor named. |
| How do you know you've done one right? | The implicit quality bar. This becomes your eval criteria. |
| When did one last come back wrong? What was the reason? | Failure categories. These become your eval tags. |
| What do you keep outside the system? A spreadsheet, a sticky note, a bookmark? | Shadow tools are the best map of what the official system lacks. |
| What would you never trust a tool to do on its own? | Where a person stays in the loop. |
| If you had an extra hour a day, what would you do with it? | What the time savings are really worth to them. |

**Red flags:** they describe the workflow the policy says, not the one they do; only the sponsor talks; the person who does the work isn't allowed to show you the screen.

**Leave with:** timed observations of real items, the nouns and verbs, three or more failure stories, a list of shadow tools, and a few real (or de-identified) examples you're allowed to use.

---

## 3. IT and security

**Goal:** learn where the system may run, what review it must pass, and how long that takes, early enough that it doesn't become the critical path.

**Who:** the CISO or director of information security, plus whoever runs their cloud or integration platform. 45 minutes. Book this in the first week, not after the prototype.

| Ask | Listen for |
|---|---|
| Walk me through the last new vendor or tool that got approved to touch this data. How long did it take? | The real security review path and lead time. Weeks are normal; months happen. |
| Where would something like this have to run? Your cloud tenant, on-premises, the vendor's cloud? | Hosting constraints. Running in their tenant often shortens review. |
| Which cloud and AI services do you already have approved, with a BAA in place? | A route that avoids a new vendor review. |
| How do people and services sign in? SSO, service accounts, network rules? | Integration effort and who grants credentials. |
| What logging and audit do you require? Who reviews it? | Requirements that shape the design, such as logging prompts that contain PHI. |
| What's your position on sending data to an external model API? | Their red lines on data residency, retention and training use. |
| What happened with the last tool that went wrong? | The failure that shaped their rules. |
| What would you need to see from us to approve a pilot? | The exact artifacts: a questionnaire, an architecture diagram, a pen test, a data flow. |

**Red flags:** "send us the questionnaire and we'll get back to you" with no date; no approved route for any AI service; the person you talk to can't approve anything.

**Leave with:** the hosting answer, the review steps and their lead time, the artifacts they need, and a named contact.

---

## 4. Data owners

**Goal:** find out what data exists, how to get a sample, how good it really is, and who approves access.

**Who:** the analyst or engineer who runs the reporting database or integration engine, and the data steward who approves requests. 45 minutes, with a screen share of the actual tables or extracts if they'll allow it.

| Ask | Listen for |
|---|---|
| Where does [each noun from the discovery map] live? Which system is the source of truth? | Systems, tables and the gap between "it's in there" and "it's usable". |
| Show me what a record looks like. A messy one too. | Free text versus structured fields, missing values, duplicates. |
| How fresh is it? Real time, nightly, weekly? | Latency limits, such as a nightly extract that rules out real-time help. |
| What APIs or interfaces exist? FHIR, HL7 feeds, database views, exports? Which are turned on? | The integration route, and what's licensed but not enabled. |
| Who approves access, and what form starts it? How long did the last request take? | The data request path and lead time. |
| What's the smallest sample we could start with? Could it be de-identified or synthetic? | A way to start building before full access lands. |
| What do people get wrong about this data? | Known traps, such as codes that changed meaning, or a field nobody fills in. |
| Is anything in here especially restricted? | Behavioral health, substance use treatment records, minors, employees as patients, VIPs. |

**Red flags:** nobody can name the source of truth; the only sample is a screenshot; access needs a project charter that doesn't exist yet.

**Leave with:** a data map of where each noun lives, a sample (or a date for one), the request form and its approver, and the restricted categories.

---

## 5. Privacy and compliance (healthcare)

**Goal:** learn the rules the system must follow and what they need to approve, so the design meets them from day one.

**Who:** the privacy officer, compliance officer or HIPAA security officer. Sometimes legal. 30 to 45 minutes, after you have a rough idea of the data flow.

| Ask | Listen for |
|---|---|
| Who would need to sign a BAA for this, and is one in place already? | Whether every vendor in the data flow is covered, including the model provider and the host. |
| What's the minimum data this could use and still work? | Their reading of the minimum necessary standard for this use. |
| Would you accept de-identified data for building and testing? Which method do you use? | Safe Harbor, expert determination or a limited data set with a data use agreement. |
| Are there records we must exclude or handle separately? | Substance use treatment records under 42 CFR Part 2, behavioral health, state-specific rules. |
| What does a person have to review before anything leaves the building? | Human review requirements, which become guardrails. |
| How do you want access and use logged? | Audit requirements. |
| Does anything here count as clinical decision support in your view? | Whether the use is administrative or clinical, which changes the review path. |
| What would make you say no? | Their hard lines. |

**Red flags:** compliance hears about the project for the first time at go-live; nobody owns the BAA question; "we'll figure that out later".

**Leave with:** the BAA status for each vendor, the data they'll allow for building and testing, the exclusions, and the review they require before a pilot.

---

## After every call

Within 24 hours:

1. Clean up your notes in the [session notes template](templates/session-notes.md). Keep their words in quotes.
2. Add new nouns, verbs and systems to the [discovery map](templates/discovery-map.md).
3. Add new risks to the [risk log](templates/risk-log.md), with an owner.
4. Send a short thank-you that confirms what you heard and the next step.
5. Update your hypothesis. If it hasn't changed after three calls, you're probably asking leading questions.
