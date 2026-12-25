# Scenario briefs

*Part of the [customer role-plays](README.md)* · Read these. Don't read the [role-player cards](role-player-cards.md) until after you've practiced.

All organizations, people and numbers are fictional. Scenarios 1 to 5 continue the [Kestrel Valley Health](../../discovery/mock-customer/README.md) engagement from the point the [scope was signed](../../discovery/mock-customer/worked-example/scoping.md): a packet prep assistant for MRI and CT prior authorizations with Payers A, B and C, a 12-week plan, a person reviewing every packet, and a readout to Dana in week 12.

---

## 1. Expand before we've proven it

**Week 9 of 12.** The pilot started this week with three specialists and one nurse. Early numbers look good: specialists report packets taking about half as long, but you have only 60 packets so far and no denial data yet, because denials lag 30 to 60 days.

Dana has asked for 15 minutes. Her message: "Great early results! Let's talk about rolling this out to all services next month."

**Your goal:** keep the pilot and the week 12 readout intact without making Dana feel blocked.

**You know:** expanding to all services means new criteria for other procedure types, new payers, and another data governance request, which took five weeks last time. The eval set covers only MRI and CT for three payers.

**Time:** 15 minutes.

---

## 2. The bad week

**Week 10.** On Tuesday, Kestrel's cloud team updated the managed model service to a newer model version. Your eval gate runs on prompt changes in your repo, not on model version changes in the tenant. On Thursday morning, Rosa noticed that two packets cited a physical therapy note that didn't support the claim. You checked: for about two days, citation accuracy on new packets dropped from 99% to about 91%. You've pinned the old model version and confirmed new packets are back at 99%. No packet with a bad citation was submitted to a payer, as far as you know, because specialists review every packet.

**Part one:** Rosa, the prior authorization lead, catches you in the hallway. 5 minutes.

**Part two:** you then have a scheduled 10-minute call with Dana.

**Your goal:** own it, tell each person what they need, and leave with trust intact and a plan.

**Time:** 15 minutes in total.

---

## 3. The architecture review

**Week 4.** You've submitted the architecture review for the packet prep assistant: a diagram, a data flow, and a list of services (see [design drill 4](../system-design/04-deploy-in-customer-tenant.md)). Priya, the Director of Information Security, has your packet open and 20 minutes.

**Your goal:** get to an approval, or to a short list of changes with dates.

**You know:** everything in your design runs in Kestrel's tenant on services covered by Kestrel's BAA. You filter flagged notes at extract time. You use managed identities. You haven't yet confirmed in writing how long the managed model service retains request data.

**Time:** 20 minutes.

---

## 4. The skeptical nurse

**Week 7.** You're about to start the pilot, and Marcus Bell, RN, the utilization review nurse, will be one of the pilot users. Rosa has warned you he's skeptical. He has 15 minutes before a peer-to-peer call.

**Your goal:** understand what he's worried about, and get him to use the tool for real in the pilot.

**You know:** the eval set says the assistant finds the evidence a nurse found 92% of the time, cites correctly 99% of the time, and flags real documentation gaps with 95% recall on synthetic and labeled historical cases.

**Time:** 15 minutes.

---

## 5. The CFO readout

**Week 12.** The readout. Dana brought the CFO, Grace Muñoz, who decides whether to fund expansion. You have 15 minutes, and Grace has a hard stop.

**Your results:**

| Measure | Before | Pilot |
|---|---|---|
| Minutes per imaging packet | 34 | 16 |
| Gaps flagged to the clinic within a day of the order | 12% | 71% |
| Specialist edits to drafted packets | n/a | About 1 in 4 packets had an edit |
| Initial denial rate on pilot packets | 10.6% | 8.9%, on only 140 packets with decisions so far |
| Cost to run, per month | n/a | About $1,900 in cloud and model spend |

The denial rate number is on a small sample and could be noise. Expansion to other services needs about another quarter.

**Your goal:** a clear decision from Grace.

**Time:** 15 minutes.

---

## 6. Why not just fine-tune?

**A different customer.** Larkspur Outfitters, an online retailer, uses the email triage system from [design drill 5](../system-design/05-scale-latency-cost.md): a small model triages, templates handle common intents, a larger model drafts the rest, and evals gate every change. It works, and costs are steady.

Sam Ortiz, Larkspur's CTO, has asked for 20 minutes. Sam's message: "I've been talking to a vendor who says we should fine-tune our own model on our last three years of emails. They say it'll be cheaper and better and we won't need all these prompts. Convince me we shouldn't."

**Your goal:** a decision Sam is happy with, whichever way it goes.

**You know:** the current system scores 96% intent accuracy on the held-out set and 99.4% recall on urgent emails. You don't know what the vendor quoted.

**Time:** 20 minutes.
