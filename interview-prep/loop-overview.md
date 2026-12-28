# How FDE interview loops work

*Part of the [interview prep kit](README.md)* · [System design drills](system-design/README.md) · [Role-plays](role-plays/README.md) · [Coding set](coding/README.md) · [Take-home](take-home/README.md) · [Story bank](behavioral/story-bank.md)

Most FDE loops test the same four things in different packaging: can you code at a software engineer's bar, can you design an LLM system for a messy customer, can you handle the customer in the room, and do you have real stories of shipping. This page lays out the rounds, what each one is really scoring, and what the three reference teams in [your plan](../docs/fde-plan.md) are reported to do.

Researched on Dec 25, 2026. Loops change often and vary by team, so confirm the format with your recruiter every time.

## How much to trust each source

The companies publish very little about FDE loops specifically. Most round-by-round detail comes from candidates, through prep companies. Each claim below is marked with where it came from.

| Mark | Meaning |
|---|---|
| **Official** | The company's own page |
| **Reported** | Candidate reports collected by a prep company or forum. Useful, not guaranteed, and these sites sell prep courses |
| **Inferred** | My read across sources, not stated by anyone |

## The rounds, and what each one is really scoring

A typical loop has a recruiter screen, one or two technical screens, then four to six interviews in a final round (Reported, consistent across the Anthropic, OpenAI and Palantir guides below; OpenAI's own guide says final interviews are usually 4 to 6 hours with 4 to 6 people over 1 to 2 days, Official).

| Round | What it looks like | What it is really scoring | Practice here |
|---|---|---|---|
| Recruiter screen | 30 minutes: background, why FDE, why this company, which models you've used | A clear two-minute story and real hands-on LLM use | [Story bank: the two-minute story](behavioral/story-bank.md#your-two-minute-story) |
| Coding | 45 to 60 minutes, often multi-stage: each stage adds a requirement that forces a refactor | Clean, adaptable Python under time pressure, tests, talking while you code | [Coding set](coding/README.md) |
| Debugging or re-engineering | Find and fix real bugs in code you've never seen | Reading code fast, separating bugs from noise, proving the fix | [Coding problem 5](coding/05_debug_tally/README.md) |
| Learning | Build something with an unfamiliar library, using the interviewer as the docs | How fast you form a mental model and ask precise questions | [Coding problem 3](coding/03_hl7_timeline/README.md) used with docs you haven't read |
| LLM system design | Design a Claude or GPT deployment for a customer, often in their environment | Scoping a vague ask, failure modes, evals, trade-offs, security | [System design drills](system-design/README.md) |
| Decomposition | Break an ambiguous real-world problem into something you could ship in a week, little or no code | Asking for requirements, starting from the data and the user, sizing a first version | [Decomposition drills](system-design/decomposition.md) |
| Customer scenario | A role-play or an open-ended customer problem | Discovery, saying no, explaining trade-offs to a non-engineer, staying calm | [Role-plays](role-plays/README.md) |
| Take-home | A small build over a few hours to a week, then a live review | Customer framing, build quality, evals, how you explain your choices | [Sample take-home](take-home/README.md) |
| Project deep dive or hiring manager | One project you owned, then follow-ups until you hit the edge of what you know | Ownership, judgment (why an LLM here?), adoption, honesty about limits | [Story bank](behavioral/story-bank.md) |
| Behavioral and values | Conflict, feedback, pushing back, failure, why this company | Self-awareness, specifics, exact words you used, mission fit | [Story bank](behavioral/story-bank.md) |

**The pattern across all of them (Inferred):** interviewers keep asking "and then what did you actually do?" The candidates who do well give specifics: the number, the date, the exact sentence they said to the VP. Every drill in this kit asks you for those.

## Anthropic

**AI use (Official):** Anthropic's [candidate AI guidance](https://www.anthropic.com/candidate-ai-guidance) says to write your application's first draft yourself, then use Claude to refine it; to complete take-homes without Claude "unless we indicate otherwise"; and that live interviews are "all you, no AI assistance unless we indicate otherwise." It encourages using Claude to research, practice answers and prepare questions. So use Claude freely with this kit, and practice every round without it too.

**What the role asks for (Official):** the [FDE job post](https://www.anthropic.com/careers/jobs/4985877008) asks for production apps with Claude inside customer systems, MCP servers, sub-agents and agent skills, production LLM experience including agents and eval frameworks, and calls a background in financial services, healthcare and life sciences, or another enterprise vertical a plus.

**Reported loop** ([Aced guide](https://www.aced.io/guides/anthropic-forward-deployed-engineer-interview), candidate-reported, no fixed order):

1. **Recruiter screen:** motivation, level fit, "which Claude models have you used and what stood out," your most relevant deployment. References may be asked for early.
2. **Technical use-case screen:** reasoning through a Claude deployment: MCP tooling, long-running tasks that risk timing out, managing context on a large document, output reliability. Claude may be allowed in this round.
3. **Coding:** a multi-stage exercise on a platform like CodeSignal, where each stage adds requirements. Reported examples: an LRU cache extended with new constraints, turning sampled call stacks into execution traces, de-duplicating files.
4. **Hiring manager:** a deep dive on past projects: why an LLM fit the problem, how adoption went, how long it took to reach production.
5. **Solution design:** architect a Claude deployment for an enterprise customer, scoping the problem yourself, naming failure modes and trade-offs. Customer discovery is part of the score. Reported prompts include security and compliance for a government contractor.
6. **Behavioral and values:** described as the hardest stage. Reported prompts: building something against your values, giving and receiving hard feedback, critiques of Anthropic's approach, why Anthropic.

**What that means for you (Inferred):** the values round rewards honest, specific reflection, so prepare real critique and real failures, not polish. The solution design round is where the course's healthcare work pays off: PHI, BAAs and minimum necessary are exactly the "security and compliance" questions it probes.

## OpenAI

**Official** ([interview guide](https://openai.com/interview-guide/)): application review, introductory calls, a skills-based assessment that varies by team (pair coding, take-home or technical tests), then final interviews of usually 4 to 6 hours with 4 to 6 people over 1 to 2 days, and a decision within about a week. Engineering roles are judged on well-designed solutions, code quality, performance and test coverage. AI tool rules vary by interview, so "ask your recruiter before the interview."

**Reported loop** ([Aced guide](https://www.aced.io/guides/openai-forward-deployed-engineer-interview), candidate-reported):

1. **Recruiter screen:** why FDE, why now, what you've built with the OpenAI API.
2. **Take-home case study, about a week (not in every loop):** working code, a running app and a recorded walkthrough, then a live review. Reported example: semantic search over product data that ChatGPT can query, and how you'd change it if the customer's needs shifted.
3. **AI-enabled coding screen:** easy multi-step problems, sometimes in an environment with an AI coding tool, where you explain any code the AI writes.
4. **Coding onsite:** multi-stage problems with added requirements, such as a credit system with expiration rules, refactoring nested code while keeping tests passing, or a grid simulation with tests per stage. Your main language's internals (iterators, generators, async, concurrency) come up.
5. **System design:** retries, idempotency, failure recovery, retrieval versus fine-tuning versus prompting, agent design, eval design. Reported prompts: a retrieval layer over a customer's private knowledge base, batching LLM queries, diagnosing high latency, a 10x overnight traffic jump.
6. **Project deep dive:** ownership, design justification, eval rigor.
7. **Behavioral:** explaining a complex idea to a non-technical customer, disagreeing with a customer, the exact words you used when pushing back.

The guide quotes a recent candidate's summary of what the hiring manager needs to know: "Can I trust this person in front of a customer, and can I trust them to build out the solution necessary?"

## Palantir

Palantir publishes no FDE-specific loop. The two reports agree on the core rounds and differ on the take-home.

**Reported loop** ([Aced guide](https://www.aced.io/guides/palantir-forward-deployed-engineer-interview); [techinterview.org](https://www.techinterview.org/post/3233476805/palantir-interview-process/), updated Jul 21, 2026, author not named):

- **Recruiter call:** mission fit, favorite and least favorite projects.
- **Technical screen:** coding, SQL and APIs, such as a join-and-aggregate query or fetching paginated data from a REST API.
- **Onsite, three rounds drawn from a pool** (Aced): Decomposition is nearly universal (both sources); the rest depend on the role and team.
  - **Decomposition:** a deliberately vague real-world prompt. Interviewers look for stated assumptions, starting from the data model, the smallest version that runs, and extending it when they add a requirement. Over-building the first version is the common trap.
  - **Learning:** build with an unfamiliar API using the interviewer as documentation. Silence reads as being stuck, so think out loud.
  - **Re-engineering:** debug real code, such as a double-counting bug in a tally.
  - **System design:** data-pipeline heavy, ending in something a non-technical user can act on.
- **Hiring manager:** probes the weakest area from the onsite, and asks about pushing back on a customer and your biggest failure.
- **Where the two sources differ:** techinterview.org says FDE loops typically add a Foundry-based "Build to Apply" take-home and lean harder on learning and decomposition than on algorithm rounds. Aced lists no take-home, and says AI use is not allowed in any round. Ask your recruiter which applies.

## What hiring managers say they look for

From [First Round's article](https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/) (Feb 24, 2026), quoting former Palantir and Ironclad leaders:

- First Round's Head of Talent, a former Palantir recruiter, says early Palantir FDEs "had to pass the same interview loops and facets as software engineers." Don't treat coding as optional.
- Open-ended cases about real customer problems, such as designing a solution for insider trading: the data you'd need and the questions you'd ask.
- Ironclad asked candidates to "present a problem from their career and teach us how they used technology to solve it."
- Positive signals: no fixed playbook, grit ("willingness to eat pain"), "compulsive builders," being "innately curious about businesses." Red flag: being dogmatic.
- The closing test: "Would you want to be in the trenches with this person?"

From [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers): Ramp names drive and work ethic as "the single best predictor they've had for FDE success," alongside engineering fundamentals, customer empathy and communication. Gergely Orosz, introducing a Palantir FDE's account, writes that "the ability to say 'no' is part of doing well in this position."

## Where the course trains each round

| Round | What it tests | Where the course trains it |
|---|---|---|
| Customer scenario, behavioral | Specific stories with numbers, and calm with a hard customer | The practice engagement, the [role-plays](role-plays/README.md) and the [story bank](behavioral/story-bank.md) |
| Decomposition | Turning a vague problem into a data model and a first version | The [decomposition drills](system-design/decomposition.md) and each project's scoping doc |
| LLM system design | Architecture, evals, failure modes and compliance | One [design drill](system-design/README.md) every two weeks, then building the same thing in a project |
| Coding, debugging | Working code under time, and reading code you didn't write | The [coding set](coding/README.md), timed, from week 1 |
| Take-home, deep dive | A finished project you can defend line by line | Projects 2 to 4, with eval tables, from week 8 |

Rate yourself 1 to 5 on each round in your self-assessment notes, and give the lowest one an extra rep each week.

The [schedule](schedule.md) leans on coding early and system design and role-plays later, because coding takes the most reps and the design rounds draw on projects you build later.

## Sources

**Official**

- [Anthropic: How to collaborate with Claude during our hiring process](https://www.anthropic.com/candidate-ai-guidance)
- [Anthropic: Forward Deployed Engineer job post](https://www.anthropic.com/careers/jobs/4985877008)
- [OpenAI: Interview guide](https://openai.com/interview-guide/)

**Reported and commentary**

- [Aced: Anthropic FDE interview guide](https://www.aced.io/guides/anthropic-forward-deployed-engineer-interview) (prep company, candidate-reported)
- [Aced: OpenAI FDE interview guide](https://www.aced.io/guides/openai-forward-deployed-engineer-interview) (prep company, candidate-reported)
- [Aced: Palantir FDE interview guide](https://www.aced.io/guides/palantir-forward-deployed-engineer-interview) (prep company, candidate-reported)
- [techinterview.org: Inside the Palantir engineering interview loop](https://www.techinterview.org/post/3233476805/palantir-interview-process/)
- [First Round: So you want to hire a forward deployed engineer](https://review.firstround.com/so-you-want-to-hire-a-forward-deployed-engineer/)
- [Pragmatic Engineer: Forward deployed engineers](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)
