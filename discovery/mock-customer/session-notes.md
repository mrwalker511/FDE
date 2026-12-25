# Session notes: Kestrel Valley Health

*Part of the [practice case](README.md)* · Fictional notes from the first three discovery conversations.

These are the raw notes another FDE took, in the [session notes template](../templates/session-notes.md). They're good but not perfect: one leading question slipped in, and a few things were heard but not followed up. Part of the practice is noticing what's missing. The interviews with Marcus, Tom and Janet haven't happened yet; you run those.

---

## Session 1: Dana Whitfield, VP of Revenue Cycle

Day 1 · Type: sponsor call · Length: 30 minutes

### The three things I needed to learn

1. What number will she judge this by? → Initial denial rate for services that need prior authorization. Board goal: 9.8% down to 7% by June 30.
2. What's been tried? → A portal bot in 2025, retired after five months.
3. Who approves? → Priya (security), the CMIO "if it's clinical". Didn't ask about privacy. **Follow up.**

### What she said, in her words

- "Leadership wants to know how AI can automate prior auth."
- "The bot broke every time a payer touched their portal. I took the hit for that one. I need something that doesn't break every month."
- "Patients are getting their MRIs rescheduled two and three times. The CEO is hearing about it."
- "I've got budget for a quarter. If it works, I take it to the CFO."
- "Most of my team's day is typing into portals." (Check this against observation.)
- "The payers are supposed to have APIs soon, some federal rule."

### Nouns and verbs

- **Nouns:** prior auth, denial, portal, payer, order, scan, appointment, packet
- **Verbs:** submit, deny, reschedule, appeal

### Failure stories

- The 2025 portal bot. Worked for six weeks, then two payers redesigned their portals in the same month. Bot failed silently on some submissions; the team found out from denials.

### Risks and constraints heard

- One-quarter budget window. Expansion depends on a CFO readout.
- Sponsor credibility is at stake after the bot. Expect skepticism from the team and from security.
- Payer APIs: timing unknown. Don't plan on them.

### Surprises

- She expected me to arrive with a solution. Said I'd come back with a scope in two weeks after watching the work. She agreed, a little impatiently.

### Next steps

| Step | Owner | By |
|---|---|---|
| Introductions to Rosa (lead) and one newer specialist | Dana | Day 2 |
| Introduction to Priya in security | Dana | Day 2 |
| Monthly denial report, last 12 months, imaging split out | Dana's analyst | Day 5 |
| Ask whether privacy needs to be involved | Me | Next call |

---

## Session 2: observed session with Rosa Delgado and Kevin Park

Day 3 · Type: observed session · Length: 2 hours (Rosa for the first hour, Kevin for the second)

### The three things I needed to learn

1. Where does the time go? → Chart search. Not portals.
2. How do they know a packet is right? → Every criterion on the payer's list matched to something in the chart.
3. Why do packets get denied? → Mostly missing documentation of conservative therapy or prior imaging, and code mismatches.

### What they said, in their words

- Rosa: "The portal's the easy part. Finding the PT notes is the job."
- Rosa: "Every payer wants something different. That's what the sheet is for."
- Rosa: "I want to see where it says that." (About trusting any evidence.)
- Kevin: "I don't know where PT notes usually are, so I open them all."
- Kevin: "I ask Rosa like ten times a day."
- Rosa: "Some of these, the PT just never happened. Then it goes to Marcus."

### What I saw

All items are synthetic for this practice case.

| Item | Who | Order | Payer | Minutes | Where the time went |
|---|---|---|---|---|---|
| 1 | Rosa | MRI lumbar spine | A | 41 | 26 min finding PT notes, which were in a scanned outside record; 4 min portal |
| 2 | Rosa | MRI brain | B | 18 | Criteria simple, prior CT easy to find; 5 min portal |
| 3 | Rosa | MRI knee | A | 37 | 22 min searching for conservative therapy, none found; sent to Marcus |
| 4 | Rosa | CT abdomen with contrast | C | 22 | Caught that the order said with contrast but the note said without; messaged the clinic |
| 5 | Kevin | MRI lumbar spine | B | 61 | Opened notes one by one; asked Rosa twice where PT history lives |
| 6 | Kevin | MRI shoulder | A | 29 | Used his own "tricks" doc to find the right note type |

Across the six items (208 minutes): chart search 121 minutes (58%), criteria lookup 29 minutes (14%), portal entry 31 minutes (15%), messages and notes 27 minutes (13%). Median 33 minutes per item. Rosa says her own time study of 40 packets last spring came out at 34.

### Nouns and verbs

- **Nouns:** order, CPT code, payer, criteria, criteria sheet, conservative therapy, PT note, prior imaging, outside record, scanned fax, packet, portal, auth number, denial reason, clinic, in-basket message
- **Verbs:** look up criteria, search chart, find evidence, check code, flag gap, send to Marcus, message clinic, enter in portal, submit, track status

### Failure stories

- Lumbar MRI denied by Payer A last month for "no documentation of 6 weeks of conservative therapy". The PT notes existed in a scanned outside record that nobody found.
- Kevin submitted a CT with contrast for an order that was without. Denied.
- Rosa mentioned an authorization that expired before a rescheduled scan. Didn't get details. **Follow up.**

### Shadow tools

- **The criteria sheet:** Rosa's spreadsheet, payer by imaging code, 400-plus rows. Last full update about eight months ago. Payers change policies quarterly. Rosa learns new rules "from the denials".
- **Kevin's tricks doc:** which note types to open first, by payer.
- **Sticky notes** on Rosa's monitor with portal quirks for each payer.

### Risks and constraints heard

- Outside records are scanned faxes; the machine-read text is poor on some.
- Gaps that are missing from the chart, not just hard to find, can't be fixed by better search.
- The team is wary after the bot. Rosa: "Last time nobody asked us."

### Surprises

- Portal entry is only 15% of the time. Dana thinks it's most of the day.
- I asked Rosa, "Would it help if something pre-filled the portal?" She said, "I guess." That was a leading question and the answer tells me nothing.

### Next steps

| Step | Owner | By |
|---|---|---|
| Copy of the criteria sheet | Rosa | Day 4 |
| Session with Marcus Bell (nurse reviewer) | Me, via Rosa | Day 6 |
| Ask Kevin to share the tricks doc | Me | Day 4 |

---

## Session 3: Priya Raman, Director of Information Security

Day 4 · Type: IT and security · Length: 45 minutes

### The three things I needed to learn

1. Where could this run? → Inside Kestrel's cloud tenant, on services they already have under a BAA, including the cloud provider's managed model service.
2. What review, and how long? → A new vendor review took 13 weeks last time. An in-tenant build on approved services needs an architecture review, about three to four weeks.
3. What does she need from us? → Architecture diagram, data flow, list of services.

### What she said, in her words

- "Send me your questionnaire." Then, when I asked about the last vendor: "The scheduling vendor took thirteen weeks, and that was a fast one."
- "If it runs in our tenant on services we've already approved, it's an architecture review, not a vendor review."
- "The bot ran on a shared account with the password in a script. That was an audit finding. Never again."
- "No PHI in anybody's logging tool unless they're under a BAA. That includes your observability stack."
- "Your engineers get accounts through our identity system after the BAA is signed. Nothing on your laptops."

### Nouns and verbs

- **Nouns:** tenant, BAA, managed model service, architecture review, vendor review, service account, managed identity, audit log, SIEM, egress allowlist
- **Verbs:** review, approve, provision, log, audit

### Risks and constraints heard

- Our own company needs a BAA before our engineers see PHI. She didn't know the status. **Ask privacy.**
- Architecture review: three to four weeks once submitted. Needs diagrams.
- No shared accounts; managed identities for services.
- Audit logs must go to their security monitoring.
- Outbound traffic only to approved endpoints.

### Surprises

- She was more open than Dana suggested, once the conversation was about running inside their tenant.

### Next steps

| Step | Owner | By |
|---|---|---|
| Draft architecture diagram and data flow | Me | Day 8 |
| Confirm which services the cloud BAA covers | Priya, with Janet | Day 8 |
| Introduction to Janet Liu (privacy) and Tom Okafor (EHR reporting) | Priya | Day 5 |
