# Decomposition drills

*Part of the [system design drills](README.md)* · [Loop overview](../loop-overview.md#palantir)

Palantir's decomposition round is reported to be nearly universal in its FDE loop: a deliberately vague real-world problem, an hour, and little or no code. Interviewers are reported to look for stated assumptions, starting from the data model, the smallest version that runs, and how you extend it when they add a requirement ([techinterview.org](https://www.techinterview.org/post/3233476805/palantir-interview-process/), [Aced](https://www.aced.io/guides/palantir-forward-deployed-engineer-interview)). The prompts below are written for this kit.

## The shape

| Step | What to do | Time |
|---|---|---|
| 1. Who and what | Pick one user and the one decision they make that you'll improve | 5 min |
| 2. Ask | Three to five questions about data, volume, and what "better" means | 5 min |
| 3. Nouns and verbs | Write the entities and their fields, and the actions people take | 10 min |
| 4. The one-week version | The smallest thing that runs and helps that one user | 15 min |
| 5. Measure | One number that would show it worked | 5 min |
| 6. Extend | Take the interviewer's new requirement and change the design out loud | 15 min |
| 7. Wrap | What you'd do in week 2, and what you left out | 5 min |

The nouns and verbs step is the same habit as the [discovery map](../../discovery/templates/discovery-map.md). Draw it as a table or boxes, then build on it.

## Drill A: ambulances waiting at the emergency department

> A regional ambulance service says its crews wait too long at hospital emergency departments to hand over patients, so fewer ambulances are free for new calls. Help them.

**If asked:** 60 ambulances, 6 hospitals, about 400 transports a day. The ambulances' system logs arrival at hospital and "back in service" times. Hospitals don't share their ED census. Dispatchers choose the destination hospital, within medical rules.

**Worked outline**

- **User and decision:** the dispatcher, choosing which hospital to send a non-critical patient to when more than one is appropriate.
- **Nouns:** Transport (id, unit, patient acuity, origin, destination hospital, times: dispatched, arrived, handover, back in service), Hospital (id, location, specialties), Unit (id, status, location).
- **Verbs:** dispatch, choose destination, arrive, hand over, clear.
- **One-week version:** from the service's own logs, compute each hospital's current handover wait from the last few hours of transports, and show it on the dispatcher's screen next to drive time. No hospital data needed. Clinical rules still decide which hospitals are eligible; the screen only ranks among them.
- **Measure:** average minutes from arrival to back in service, before and after, for non-critical transports.
- **Added requirement: "Hospitals complain you're overloading the one nearest the highway."** Add a fairness cap or a soft balance across eligible hospitals, and share the wait data with the hospitals so it becomes a joint problem, not a blame game.
- **Left out on purpose:** predicting ED census, which needs data the hospitals don't share yet.

## Drill B: a hospital pharmacy keeps running out

> A 500-bed hospital's pharmacy keeps running out of a few drugs, and nurses have to find substitutes or borrow from other units. Design something to help.

**If asked:** about 2,000 drugs stocked; maybe 30 run out each month; automated dispensing cabinets on each unit log every removal; the pharmacy orders from two wholesalers daily; some shortages are national.

**Worked outline**

- **User and decision:** the pharmacy buyer, deciding what and how much to order each morning.
- **Nouns:** Drug (id, form, strength, critical flag), Location (pharmacy, each cabinet), Stock level (drug, location, time, quantity), Removal (drug, cabinet, time, quantity), Order (drug, wholesaler, quantity, expected date), Shortage notice (drug, source, date).
- **Verbs:** remove, restock, order, receive, substitute.
- **One-week version:** a daily list of the drugs most likely to run out within three days, using cabinet removal rates and current stock across all locations, sorted with critical drugs first. Start with the 30 drugs that ran out last quarter.
- **Measure:** stock-outs per month for those 30 drugs.
- **Added requirement: "Half the stock-outs are national shortages."** Add the national shortage list as an input; for those drugs, the decision shifts from ordering more to conserving and choosing substitutes, which is a clinical pharmacist's call. Show it to them, not the buyer.
- **Where an LLM fits, if anyone asks:** reading wholesaler notices and shortage bulletins into structured records. The forecast itself is arithmetic.

## Drill C: patients skip follow-up after a hospital stay

> A health system finds that many patients discharged after heart failure don't make their follow-up appointment within a week, and many come back to the hospital. Help them.

**If asked:** about 150 heart failure discharges a month; appointments are in the EHR; there's a small nurse call team; transportation and confusion about medications are known issues.

**Worked outline**

- **User and decision:** the nurse on the transitions team, deciding whom to call first each morning and what to cover.
- **Nouns:** Patient, Discharge (date, diagnosis, discharge medications), Appointment (date, status, clinic), Call (date, outcome, issues found), Readmission.
- **Verbs:** discharge, schedule, call, reschedule, arrange transport, readmit.
- **One-week version:** a morning list of recent heart failure discharges with no follow-up booked within seven days or a known transport issue, sorted by days since discharge. Add a call note template with the three most common issues.
- **Measure:** share of patients with a completed follow-up within seven days.
- **Added requirement: "Use AI to call the patients."** I'd ask what a wrong call costs. A model drafting the call summary and the patient's medication list in plain language helps the nurse. Calling patients directly with an automated voice is a different risk and needs the care team's and compliance's sign-off, and the patients' consent.

## Drill D: school bus complaints

> A school district gets hundreds of complaints a week about buses: late, early, full, missed stops. The superintendent wants it fixed.

**If asked:** 120 buses, 9,000 riders, GPS on every bus, routes set each summer in a spreadsheet, complaints by phone and email.

**Worked outline**

- **User and decision:** the transportation coordinator, deciding which routes to change this month.
- **Nouns:** Route, Stop (location, scheduled time), Bus (GPS pings), Rider (assigned stop), Complaint (date, stop, type, text).
- **Verbs:** run route, arrive at stop, board, complain, change route.
- **One-week version:** match GPS pings to stops to get actual versus scheduled arrival times, and rank stops by how often they're more than 10 minutes off. Tag complaints to stops. Show both on one list.
- **Measure:** stops off schedule by 10 minutes or more, per week.
- **Added requirement: "Parents want live bus locations."** That's a different user and a privacy question (children's locations). Offer stop-level arrival estimates instead of a live map, and check the district's rules first.
- **Where an LLM fits:** turning free-text complaints into a stop, a type and a date.

## Score yourself

Use the [rubric](README.md#rubric), with one change: under Simplicity, a 4 means your one-week version uses only data the customer already has.

## Practice with Claude

Use the interviewer prompt in the [drills README](README.md#practice-with-claude-as-the-interviewer), attach this page, and say which drill to run. Ask it to invent its own follow-up instead of using the one written here, so the extension is a surprise.
