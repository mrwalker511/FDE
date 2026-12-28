# Becoming a top forward deployed engineer

2026-12-24 · Matt Walker · Updated 2026-12-26

*[Course home](../course/README.md) · [Syllabus](3-month-plan.md) · Used in week 1 and at each checkpoint*

This is the long-term, 12-month plan behind the course. You use its [self-assessment](#self-assessment) in week 1 and at each checkpoint, and its later sections after week 12. The weekly work is in the [course](../course/README.md).

## How to use this doc

The best FDEs are judged on one thing: customer outcomes shipped in production, fast, in messy environments. This plan turns that into five skill areas, a 1 to 5 self-rating for each, and a 30, 90 and 365 day plan with projects you can point to.

1. Score yourself in the self-assessment table. Be honest; the plan only works from real gaps.
2. Pick the two lowest areas as your focus for the first 90 days.
3. Review the scorecard monthly and update your ratings with evidence, not feelings.

## What the best FDE teams expect right now

Top teams want a production-grade engineer who can run discovery, ship an LLM system on the customer's own infrastructure, prove it works with evals, and turn the one-off into something reusable.

| Company | What they ask for | Bar to note |
|---|---|---|
| [Anthropic](https://www.anthropic.com/careers/jobs/4985877008) | Build production apps with Claude inside customer systems; ship MCP servers, sub-agents and agent skills; codify repeatable patterns for Product | 4+ yrs customer-facing technical work; production LLM experience incl. agents and eval frameworks; Python, ideally plus another language; 25 to 50% travel |
| [OpenAI](https://openai.com/careers/forward-deployed-engineer-(fde)-sf/) | Own delivery from first prototype to stable production; trade off scope, speed and quality; share field feedback with Research and Product | 5+ yrs; production code across frontend and backend; has built or deployed LLM-powered systems; calm judgment under pressure |
| [Palantir](https://jobs.lever.co/palantir/7ea66860-ae93-4139-9388-b7284cb33f37) | Embed with customers, build custom apps on large datasets, drive projects from idea to deployment | 1+ yr; strong coding in Python, Java, C++ or TypeScript; up to 25% travel |
| Ramp, via [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers) | "Always Be Scoping"; generalize work instead of per-customer code; "we win when our customers win" | Drive and work ethic are its best predictor; 6 of about 15 FDEs were founders |
| Ironclad, Palantir, Serval via [First Round](https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/) | Same coding bar as SWEs, plus business reasoning, grit and "compulsive" building | Interviews use open-ended scenarios and "walk me through a problem you solved with tech" |

What the role is converging on:

- **Two flavors exist.** A former Palantir FDE separates the *product builder* (writes custom software) from the *platform operator* (configures and drives adoption, increasingly with prototypes, evals and MCPs) ([CIO](https://www.cio.com/article/4206312/there-are-two-completely-different-roles-called-fde.html)). The best FDEs can do both and know which one a deal needs.
- **Evals are the definition of done.** OpenAI calls a project successful when it is in production and holding its eval scores; its phases are scoping, validation (build evals and hill-climb), then delivery ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)).
- **Reuse beats heroics.** Vinoo Ganesh, who trained about 250 Palantir engineers as FDEs, says repeated workarounds across customers are product signals, and temporary fixes should be thrown away on purpose ([Latent Space](https://latent.space/p/forward-deployed-engineer-best-practices/)).
- **Discovery is observed, not asked.** Map the customer's "nouns and verbs" by watching real workflows; one FDE watched a data quality engineer work, and the tool that came out of it cut a pipeline from about 17 hours to 2 (same source).
- **Vertical depth is a plus.** Anthropic's post calls a background in financial services, healthcare and life sciences, or another enterprise vertical "a plus." Your health informatics and clinical systems history fits, though it's a bonus, not a requirement.

## Skills map

Five areas cover what every job post and hiring manager above asks for. A top FDE is at least a 4 in all five and a 5 in two.

| Area | What "elite" looks like | Proof a hiring manager would accept |
|---|---|---|
| 1. Technical depth | Ships production Python and TypeScript; designs data pipelines and APIs; deploys on a customer's cloud with Docker, CI and observability; debugs unfamiliar systems fast | Merged production code, a deployed service with logs and alerts, a postmortem you wrote |
| 2. AI and LLM systems | Builds RAG, tool-using agents and MCP servers; runs error analysis and evals; manages cost, latency and failure modes; knows when not to use an agent | An eval suite with a measured before and after; an MCP server or agent in real use |
| 3. Customer discovery and communication | Maps the customer's nouns and verbs by watching work; writes crisp scoping docs; explains trade-offs to engineers and executives; says no well | Scoping docs, a discovery interview guide, an exec readout that led to a decision |
| 4. Product sense and reuse | Spots patterns across customers; turns one-offs into reusable tools; feeds field signal back to product | A reusable component used by 2+ customers or teammates; a product feedback memo that shipped |
| 5. Delivery under ambiguity | Scopes in days, prototypes in a week, sequences risk first, keeps stakeholders calm when things break | A shipped engagement with dates, a risk log, a weekly status note pattern |

These map closely to the [Anthropic](https://www.anthropic.com/careers/jobs/4985877008) and [OpenAI](https://openai.com/careers/forward-deployed-engineer-(fde)-sf/) posts, plus the traits in [First Round](https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/): grit, building compulsively, and curiosity about the customer's business.

## Self-assessment

Rate each row 1 to 5 and write one line of evidence. No evidence means the score is a 2 at most.

- **1:** I've read about it.
- **2:** I've done it with help or in a tutorial.
- **3:** I've done it on real work, alone, at least once.
- **4:** I do it routinely and others ask me for help.
- **5:** I've taught it, built a reusable tool for it, or it's on my public record.

| Area | Skill | Your score (1 to 5) | Evidence | Target in 12 months |
|---|---|---|---|---|
| Technical | Production Python (typing, tests, packaging) |  |  | 5 |
| Technical | TypeScript and a simple web UI |  |  | 4 |
| Technical | SQL and data modeling |  |  | 5 |
| Technical | Cloud deploy: Docker, CI, one of AWS, GCP or Azure |  |  | 4 |
| Technical | Observability and debugging unfamiliar systems |  |  | 4 |
| AI systems | RAG over messy enterprise documents |  |  | 5 |
| AI systems | Tool-using agents and MCP servers |  |  | 5 |
| AI systems | Error analysis and eval suites |  |  | 5 |
| AI systems | Cost, latency and model choice trade-offs |  |  | 4 |
| Customer | Discovery by observation; mapping nouns and verbs |  |  | 5 |
| Customer | Scoping docs and exec readouts |  |  | 5 |
| Customer | Saying no and resetting expectations |  |  | 4 |
| Product | Turning one-offs into reusable components |  |  | 4 |
| Product | Writing product feedback that gets acted on |  |  | 4 |
| Delivery | Prototype in under a week |  |  | 5 |
| Delivery | Risk-first sequencing and status updates |  |  | 5 |
| Vertical | Healthcare data (HL7, FHIR, Epic, HIPAA) |  |  | 4 |

## Where you stand today

Your edge is the customer half of the job; your biggest gap is visible proof of production LLM work. This is my read from your resume, your career path doc and your Mython chat, so correct it in the self-assessment.

What I looked at: the resume in your Drive (last edited March 2025), your Fulfilling Career Path Search doc (December 2026), and the Mython project chat from February 2026 where you designed your Python FDE toolkit.

**Correction, Dec 26, 2026:** the first version of this read said Mython was only a plan and had no evals module, because it was based on the February design chat. The Mython repo itself (last updated Nov 18, 2026) already has tested config, logging, LLM, evals, MCP, API, connector and pipeline modules and the `fde` CLI. The strengths, gaps and 30-day goals below are updated to match.

**Likely strengths**

- **Executive and stakeholder communication.** Years of daily work with C-level leaders and the CTO at Intermedia, plus vendor management for Microsoft's Windows Devices Group.
- **Scoping and negotiation.** Contract negotiation is the same muscle as scoping an engagement and saying no to scope creep.
- **Data fluency.** SQL and Power BI dashboards used for real decisions.
- **Healthcare domain.** Navy hospital corpsman, health informatics study, and Epic experience. Anthropic's post names healthcare and life sciences among the vertical backgrounds that are a plus.
- **Calm under pressure.** Military service is a real signal for "model calm and judgment when the stakes are high" (OpenAI's wording).
- **Systems thinking.** Mython (uv, Pydantic settings, connectors, FastAPI, observability, an LLM module, evals) is a sound FDE toolkit, and it's built and tested, not just designed.

**Likely gaps to close**

- **Production Python track record.** Mython is built and tested, but nobody else has installed it yet and no deployment runs on it. The next step is a release a teammate can install, and projects that run on it.
- **Evals.** Mython has an evals module (cases, a runner, code scorers, an LLM judge and a CLI gate), but it hasn't yet proven a real system on a labeled dataset, and its judge hasn't been checked against your own labels. Top teams treat evals as the definition of done.
- **Agents and MCP.** Anthropic's post names MCP servers, sub-agents and agent skills as core deliverables.
- **Public proof of work.** First Round's hiring managers look for "compulsive builders" with things to show.

## First 30 days: foundations and baseline

Goal by Jan 23, 2027: an honest baseline, Mython released so a teammate can install it, its evals module proven on a labeled dataset, and your first MCP server working in Claude.

- [ ] Fill in the self-assessment above with evidence, and pick your two lowest areas as the 90-day focus.
- [ ] Release Mython so a teammate can install it: a clean install from Git, `fde new` working end to end, Claude as the LLM provider, and checks that pass on every push.
- [ ] Extend Mython's `evals` module and use it on a labeled dataset: cases loaded from files, binary pass or fail checks, and an LLM judge you check against your own labels ([evals FAQ](https://hamel.dev/blog/posts/evals-faq/)).
- [ ] Build one Python MCP server for a real need, starting from the [official tutorial](https://modelcontextprotocol.io/docs/develop/build-server). Use synthetic or public data, not customer data.
- [ ] Run three observed-workflow sessions with Intermedia users. Write a one-page "nouns and verbs" map for each ([Latent Space](https://latent.space/p/forward-deployed-engineer-best-practices/)).
- [ ] Practice the three [Mom Test](https://mtlynch.io/book-reports/the-mom-test/) rules in every discovery call: their life not your idea, past specifics not future opinions, listen more.
- [ ] Start a field notes log: one entry a week on what broke, what the customer really needed, and what could be reused.
- [ ] Read [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) and Hamel Husain's [field guide](https://hamel.dev/blog/posts/field-guide/).

## Days 31 to 90: one real deployment, measured

Goal by Mar 24, 2027: one LLM system in production for a real Intermedia customer or internal team, with an eval score that went up and a write-up you can show.

- [ ] Scope it in a one-page doc: the workflow, the users, what "done" means, the eval you'll hold it to, and the risks, sequenced riskiest first.
- [ ] Ship a working prototype within one week of scoping. Paraform notes that at a startup a proof of concept "might need to land in a week" ([Paraform](https://www.paraform.com/blog/forward-deployed-engineer-palantir-runway-greptile)).
- [ ] Follow OpenAI's arc: scope, then build evals and hill-climb, then deliver ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)). Record the baseline and final score.
- [ ] Deploy with logs, cost and latency tracking, and a rollback plan.
- [ ] Send a short weekly status note: done, next, risks, decisions needed.
- [ ] Close with an exec readout of one page: the outcome in business terms, the eval result, and what you'd do next.
- [ ] Build a healthcare side project: an agent or RAG system over synthetic patient records in [FHIR](https://www.hl7.org/fhir/overview.html) format, designed with HIPAA-style access controls. Publish the repo and a write-up.
- [ ] Pull two pieces of the deployment into Mython as reusable modules, and get one teammate using them.
- [ ] Read Chip Huyen's [AI Engineering](https://www.oreilly.com/library/view/ai-engineering/9781098166298/), especially evaluation and cost.
- [ ] Once a month, practice a Palantir-style open-ended scenario out loud: the data you'd need, the questions you'd ask, what you'd build first ([First Round](https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/)).

## Days 91 to 365: a record that stands out

Goal by Dec 24, 2027: three or more eval-backed production deployments, one pattern adopted beyond your own work, and a public body of work that matches the bar at Anthropic and OpenAI.

**Depth (months 4 to 6)**

- [ ] Lead a second and third deployment, each with a scoping doc, eval suite, and readout. Aim for one that uses tool-using agents or MCP in production.
- [ ] Raise TypeScript to a 4: ship one small customer-facing UI on top of an agent.
- [ ] Get comfortable on one cloud end to end: deploy, secrets, IAM, and cost alerts.

**Leverage (months 7 to 9)**

- [ ] Write a product feedback memo from your field notes: three repeated customer workarounds and the platform change each one points to ([Latent Space](https://latent.space/p/forward-deployed-engineer-best-practices/)). Track whether any ships.
- [ ] Turn your best Mython modules into an internal playbook or starter kit others use. Check Intermedia's policy before open-sourcing anything built on the job.
- [ ] Mentor one newer teammate through a scoping and a prototype.

**Visibility (months 10 to 12)**

- [ ] Publish 6 to 10 short write-ups over the year: case studies with numbers, eval lessons, healthcare AI patterns.
- [ ] Give one talk at an Austin AI or Python meetup.
- [ ] Run two mock FDE interview loops with a peer: a coding round, an open-ended scenario, and a "walk me through a problem you solved" story.
- [ ] Re-score the self-assessment and set next year's targets.

## Scorecard

Check these monthly. Each is countable, so progress is a fact, not a feeling.

| Signal | Day 30 | Day 90 | Day 365 |
|---|---|---|---|
| Production deployments with an eval suite | 0 | 1 | 3+ |
| Eval cases in your largest suite | 50 | 150 | 300+ |
| Measured eval improvement on a deployment (points) | Baseline set | +15 | +15 on each |
| MCP servers or agents in real use | 1 | 2 | 4+ |
| Discovery maps written | 3 | 6 | 15+ |
| Mython modules reused in your projects | 3 | 6 | 10+ |
| Teammates using something you built | 0 | 1 | 3+ |
| Public write-ups or talks | 0 | 2 | 8+ |
| Areas rated 4 or higher in the self-assessment | Baseline | +1 | All 5 |

The eval targets are starting points; set your own once you have a baseline.

## Sources and reading list

**Job posts read for this plan**

- [Anthropic: Forward Deployed Engineer](https://www.anthropic.com/careers/jobs/4985877008)
- [OpenAI: Forward Deployed Engineer, SF](https://openai.com/careers/forward-deployed-engineer-(fde)-sf/)
- [Palantir: Forward Deployed Software Engineer](https://jobs.lever.co/palantir/7ea66860-ae93-4139-9388-b7284cb33f37)

**How the role works**

- [Pragmatic Engineer: Forward deployed engineers](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers): Palantir, OpenAI and Ramp models, pay, career paths
- [First Round: So you want to hire a forward deployed engineer](https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/): traits and interview signals from former Palantir and Ironclad leaders
- [Latent Space: FDE best practices](https://latent.space/p/forward-deployed-engineer-best-practices/): Vinoo Ganesh on discovery, productizing and provenance
- [CIO: There are two completely different roles called FDE](https://www.cio.com/article/4206312/there-are-two-completely-different-roles-called-fde.html)
- [Paraform: What an FDE does at Palantir, Runway and Greptile](https://www.paraform.com/blog/forward-deployed-engineer-palantir-runway-greptile): a recruiter's marketing piece, so treat its numbers with care

**Building and evaluating AI systems**

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [MCP: Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server)
- [Hamel Husain and Shreya Shankar: AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/)
- [Hamel Husain: A field guide to rapidly improving AI products](https://hamel.dev/blog/posts/field-guide/)
- [Chip Huyen: AI Engineering (O'Reilly, 2024)](https://www.oreilly.com/library/view/ai-engineering/9781098166298/)

**Customers and domain**

- [The Mom Test by Rob Fitzpatrick (book report)](https://mtlynch.io/book-reports/the-mom-test/)
- [HL7 FHIR overview](https://www.hl7.org/fhir/overview.html)

