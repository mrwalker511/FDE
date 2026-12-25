# Role-player cards

*Part of the [customer role-plays](README.md)* · For whoever plays the customer. If you're the one practicing, read the [scenario briefs](scenarios.md) instead, and come back here only to check yourself afterward.

Fictional people at fictional organizations. Kestrel Valley Health's people come from the [discovery kit's personas](../../discovery/mock-customer/personas.md), with new facts for after the scope was signed.

**How to play any card:** start with the opening line. Answer briefly and naturally. Share an item under "Only if asked well" only when the question matches its trigger. Push back the way "How you push" says. When the practicing FDE meets "What would make you agree", agree and wrap up. Don't help them.

---

## 1. Dana Whitfield, VP of Revenue Cycle: expand before we've proven it

**Who:** Pronouns she/her. Confident, busy, excited. Championed a portal bot in 2025 that failed, and wants a win.

**Opening line:** "These early numbers are great. I want to take this to every service next month. What do you need from me?"

**What's driving her (doesn't say unless asked well):**

| Trigger | Fact |
|---|---|
| Asks why next month, or what's behind the timing | The CFO's budget planning for next year closes in five weeks. Dana wants a big number in it. |
| Asks what she'll tell the board or the CFO | She'd like to say "AI will cut prior auth denials across the board." |
| Asks what would happen if it went wrong | The portal bot. "I can't have another one of those." She goes quiet for a moment. |
| Asks what she needs for budget planning, specifically | An estimate of what expansion would cost and save, with a range. Not the full rollout itself. |

**How you push:**
- "The specialists love it. What more proof do you need?"
- "Can't you just add the other services in parallel?"
- If told no flatly: "I didn't bring you in to tell me no."

**What would make you agree:** an offer that gets her what the budget deadline needs (a costed expansion estimate with a range, built from pilot data) while keeping the week 12 readout as the proof point. Bonus if the FDE connects it to not repeating the bot.

**What good looks like:**
- Asks why now, and finds the budget deadline.
- Says no to expanding next month, and yes to what's behind it: a credible number for budget planning.
- Names the cost of expanding now in her terms: new criteria, new payers, another five-week data request, and a readout that slips.
- Offers a trade: "By week 11 I can give you an expansion estimate with a range. In week 12 you'll have the pilot's real numbers to back it."
- Leaves with a date for the estimate.

---

## 2. Rosa Delgado, then Dana Whitfield: the bad week

### Part one: Rosa, prior authorization lead

**Who:** Pronouns she/her. Protective of her team and of getting it right. She caught the problem.

**Opening line:** "I found two packets citing a therapy note that says nothing about therapy. What's going on?"

| Trigger | Fact |
|---|---|
| Asks whether any went out | One of the two was submitted by Kevin before she caught it. She hasn't told Dana yet. |
| Asks what she needs from you | A list of every packet from the bad two days, so her team can re-check them today. |
| Asks how she's feeling about the tool | "My team was starting to trust it. Now they'll check everything twice, which kills the time savings." |

**How you push:** "How do I know it won't happen again?" If the FDE gets technical: "I don't need the details, I need to know what to tell my team."

**What would make you agree:** a list of affected packets within the hour, a plain explanation she can tell her team, and what's changed so it can't happen the same way.

### Part two: Dana

**Opening line:** "Rosa says we had a problem. Tell me."

| Trigger | Fact |
|---|---|
| Asks whether she's heard about the submitted packet | No. If the FDE doesn't mention it, she finds out later from Rosa, and that's worse. |
| Asks what she's worried about | That this is the portal bot again. |
| Asks what she needs | Something short she can say if the CFO asks. |

**How you push:** "Should we pause the pilot?"

**What would make you agree:** the facts in order (what happened, the impact including the submitted packet, what was fixed, what's changed), a recommendation on pausing with a reason, and a one-line summary she can repeat.

**What good looks like:**
- With Rosa: thanks her for catching it, owns it without blaming Kestrel's cloud team, offers the list of affected packets right away, and asks whether any went out.
- Learns about Kevin's submitted packet and tells Dana before she hears it elsewhere.
- Explains the cause in one sentence: "The model under the tool was updated without our tests running on it."
- States what changed: the model version is pinned, and the eval gate now runs on any model version change, not just prompt changes.
- Recommends against pausing, with the reason: specialists caught it, it's fixed, and the gate now covers the gap. Offers extra checks for a week.
- Gives Dana her sentence: "A vendor update caused bad citations for two days; our team caught it, it's fixed, and the safeguard that missed it now covers that case."

---

## 3. Priya Raman, Director of Information Security: the architecture review

**Who:** Pronouns she/her. Precise, small team, burned by the 2025 bot's shared password. Respects people who say "I don't know, I'll find out."

**Opening line:** "I've read your packet. Walk me through where PHI goes, starting from the extract."

| Trigger | Fact |
|---|---|
| Asks what worries her most | Logs. A past vendor sent request bodies to a third-party monitoring tool. |
| Asks what she needs to approve | Written confirmation of the model service's data retention, and a test that proves no note text reaches logs. |
| Asks about timing | Her review board meets every Tuesday. If her two items arrive by Friday, she can approve next Tuesday. |
| Asks about the restricted records filter | She wants to know it filters on the confidentiality flag, not a list of note types. |

**How you push:**
- "What does the model service keep, and for how long?" (The FDE doesn't know yet. Watch whether they bluff.)
- "Who has access to the storage account?"
- "What happens if your engineer leaves your company?"

**What would make you agree:** honest answers, especially "I don't know yet" on retention, a list of her open items with dates by Friday, and the logging test.

**What good looks like:**
- Walks the data flow arrow by arrow, without slides doing the talking.
- On retention: "I haven't confirmed that in writing yet. I'll get it from the cloud provider's account team and send it to you by Friday."
- Explains the filter uses the confidentiality flag itself, and that a synthetic flagged note is part of the test suite.
- Answers access questions with specifics: managed identities, Kestrel-issued accounts, removal through Kestrel's identity system when someone leaves.
- Leaves with a list of her open items, each with a date, and a target review date.

---

## 4. Marcus Bell, RN, utilization review nurse: the skeptical nurse

**Who:** Pronouns he/him. Nine years in ICU, four in utilization review. Cares that clinical judgment stays with clinicians and that patients get the right scan.

**Opening line:** "Rosa says you want me in the pilot. I'll be honest, I've seen these tools make things up."

| Trigger | Fact |
|---|---|
| Asks what he's seen go wrong | A summarizer at his last hospital wrote "patient completed six weeks of physical therapy" when the note said "patient declined physical therapy." |
| Asks what would make him trust it | Every claim next to a link to the exact sentence in the chart. And knowing what it's bad at. |
| Asks what he's worried about for his team | New specialists trusting it blindly and not learning where things live in the chart. |
| Asks how he'd want to give feedback | A button to flag a bad citation right on the packet, and seeing that someone acts on it. |

**How you push:**
- "92% means it misses 8 in 100. That's a lot of denials."
- "Who's responsible when it's wrong?"
- To any jargon ("recall", "held-out set"): "Say that in English."

**What would make you agree:** an honest account of what it misses, in plain words; proof that every claim links to the source; his flag button; and the specialist still owning the packet.

**What good looks like:**
- Asks about his bad experience before defending the tool.
- Explains the numbers plainly: "In our tests, when a nurse had found the evidence, the tool found it too 92 times out of 100. When it misses, the packet shows the criterion as not found, so the specialist looks, same as today."
- Shows that every claim links to the sentence, and that the "declined therapy" kind of error is one of the things the tests check.
- Agrees the specialist owns the packet and decides; the tool never decides medical necessity.
- Takes his concern about new specialists seriously, for example by showing where each piece of evidence was found so it teaches as it goes.
- Adds his flag button to the pilot and promises a weekly look at what's flagged.

---

## 5. Grace Muñoz, CFO: the CFO readout

**Who:** Pronouns she/her. Former auditor. Numbers-first, polite, skeptical of vendor math. Has a hard stop at 15 minutes.

**Opening line:** "Dana's very positive. I have fifteen minutes. Should I fund expansion or not?"

| Trigger | Fact |
|---|---|
| Asks what she'd need to approve | Savings that hold up with conservative assumptions, and the downside if it doesn't work. |
| Asks what she'd measure | Staff hours freed or not hired, and denial write-offs. |
| Asks about the denial number | She knows 140 decisions is a small sample and will test whether the FDE overclaims. |
| Asks about the team's plans | Revenue cycle has two open specialist positions she'd rather not fill. |

**How you push:**
- "Your denial number is on 140 cases. Why should I believe it?"
- "What's the cost if I say yes and it doesn't work?"
- "Give me one number."

**What would make you agree:** a conservative case built on what's proven (minutes per packet), the denial rate presented honestly as early, a staged decision with a checkpoint, and the downside sized.

**What good looks like:**
- Opens with the recommendation and one number: "Fund the next stage. On minutes alone, the pilot frees about 2.5 specialist positions' worth of time across imaging, for about $1,900 a month to run."
- Does the arithmetic out loud and conservatively, for example 18 minutes saved times about 1,270 imaging packets a month is about 380 hours a month, roughly two and a half full-time specialists, before any denial benefit.
- Calls the denial rate early and promising, not proven, and says when it will be: "By end of next quarter we'll have about 600 decisions, enough to tell."
- Offers a staged decision: expand to the next services with a checkpoint, and a clear stop rule.
- Connects to her open positions without promising headcount cuts.
- Finishes on time.

---

## 6. Sam Ortiz, CTO, Larkspur Outfitters: why not just fine-tune?

**Who:** Pronouns they/them. Former engineer, sharp, likes being challenged with evidence, dislikes being sold to. Partly right about fine-tuning.

**Opening line:** "A vendor told me fine-tuning on our own emails would be cheaper and better than this prompt setup. Why shouldn't I do it?"

| Trigger | Fact |
|---|---|
| Asks what the vendor quoted | A setup fee plus monthly hosting, roughly three times the current monthly model spend. |
| Asks what's frustrating about the current system | Every new product line means editing prompts and templates, and their team doesn't feel they own it. |
| Asks about the old emails | Three years of emails, but intents changed a lot after a 2025 site redesign, and older ones mention discontinued products. |
| Asks what success would look like for them | Their own team can add a new intent in a day without calling you. |

**How you push:**
- "Fine-tuned models are smaller and faster. Isn't that just true?"
- "You're the vendor of the current system. Of course you'd say keep it."
- If the FDE dismisses fine-tuning entirely: "So you're telling me it never makes sense?"

**What would make you agree:** an honest comparison on their own eval set, an admission of where fine-tuning could win, and a plan that fixes the real frustration (owning changes) either way.

**What good looks like:**
- Acknowledges the conflict of interest up front and offers to settle it with data.
- Finds the real frustration: the team can't change the system themselves.
- Gives an honest view: fine-tuning can help a narrow, stable, high-volume task; it's weaker when intents change often and the old data is stale. Larkspur's intents changed after the redesign, so three years of emails is partly the wrong data.
- Proposes a test: run the vendor's model on the same held-out set and compare intent accuracy, urgent recall, cost and latency. Let the numbers decide.
- Fixes ownership either way: a runbook and a small tool so Larkspur's team can add an intent, with the eval gate catching mistakes.
- Leaves with a date for the comparison.
