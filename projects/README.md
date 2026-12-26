# FDE practice projects

2026-12-24 · Matt Walker · Updated 2026-12-26

*[Course home](../course/README.md) · [Syllabus](../docs/3-month-plan.md) · Used in weeks 1 to 11*

The course's weekly lessons tell you which project to work on and which milestones to finish each week. Come here for the full spec of each project. The phase dates on this page come from the long-term [FDE plan](../docs/fde-plan.md); the 12-week course trims some projects and moves others, as its [syllabus](../docs/3-month-plan.md#what-was-cut-trimmed-or-moved) explains.

## How to use this doc

Seven projects, each a simulated customer engagement, take you from a one-week Python release to a full multi-agent deployment. They follow the phases in [Becoming a top forward deployed engineer](../docs/fde-plan.md) and close its four gaps: shipped production Python, evals, agents and MCP servers, and public work you can point to.

- **Build them in order.** Each project reuses code from the ones before it, so by the capstone you are assembling parts you already trust.
- **Run each one like an engagement.** Write a one-page scoping doc before you code and a one-page readout when you finish. That keeps your strengths in scoping and exec communication sharp while you build the gaps.
- **Use only public or synthetic data.** Every dataset named here is synthetic or public. Never put Intermedia or customer data, code or prompts in these repos.
- **Grow Mython as you go.** Put each project in Mython or in a repo that imports it, and pull anything you reuse twice into Mython.
- **Count a project done only when every Done when line is true**, with the numbers in its README.
- **Healthcare is your edge.** Four of the seven use synthetic clinical or claims data, because that is your strongest vertical, and Anthropic's post names healthcare among the backgrounds that are a plus.

```mermaid
flowchart LR
  subgraph P1["Phase 1, by Jan 23"]
    A["1. Mython<br/>hardened, released"]
    B["2. Mython evals<br/>denial classifier"]
    C["3. MCP server<br/>provider lookup"]
  end
  subgraph P2["Phase 2, by Mar 24"]
    D["4. FHIR summaries<br/>retrieval, access control"]
    E["5. Claims agent<br/>SQL tools, refusals"]
  end
  subgraph P3["Phase 3, months 4 to 6"]
    F["6. Production<br/>cloud, eval gate, UI"]
  end
  subgraph P4["Capstone, months 7 to 12"]
    G["7. Appeal agents<br/>multi-agent, ROI"]
  end
  A --> B
  B --> D
  C --> E
  D --> F
  E --> G
  F --> G
```

*Each phase builds on the last, and all seven meet in the capstone. Mython holds the reusable code that every project imports.*

The evals module feeds the FHIR summaries, the MCP patterns feed the claims agent, and the capstone reuses the claims agent and the production stack.

## The seven projects

### Phase 1: foundations, by Jan 23, 2027

Three small builds give you shipped, tested Python, an evals module proven on a real problem, and your first MCP server, which is the plan's 30-day goal. Aim for about a week each.

1. [Mython: a starter kit a team can install](01-mython-v0.1/README.md)
2. [Mython evals: prove a denial-letter classifier is ready](02-mython-evals/README.md)
3. [Provider lookup MCP server](03-provider-lookup-mcp-server/README.md)

### Phase 2: measured builds, by Mar 24, 2027

Two healthcare builds rehearse the plan's 90-day arc: scope, build evals and hill-climb, then deliver with a readout. Project 4 is the plan's FHIR side project. Aim for three to four weeks each, alongside your real deployment.

4. [Pre-visit patient summaries over FHIR records](04-fhir-patient-summaries/README.md)
5. [Claims analytics agent over synthetic Medicare claims](05-claims-analytics-agent/README.md)

### Phase 3: depth, months 4 to 6

One build takes project 4 from a repo to something a customer could run, which covers the plan's cloud, observability and TypeScript targets.

6. [Ship the patient summaries to production](06-patient-summaries-production/README.md)

### Capstone, months 7 to 12

The capstone joins projects 2 to 6 into one multi-agent system and runs a full engagement around it, from discovery to a product feedback memo. It is the story you tell in a "walk me through a problem you solved" interview.

7. [Denied-claim appeal assistant](07-denied-claim-appeal-assistant/README.md)

## Publishing your work

Each project ends as a public repo and a short write-up with numbers, which gives you seven or more public pieces by the end of 2027 against the plan's target of 8. Posting anything is your call, and checking Intermedia's policy comes first.

**Every README has the same parts**

- [ ] The customer problem in two sentences
- [ ] A demo: a screenshot, a short recording or a sample output
- [ ] An architecture diagram
- [ ] The eval table: baseline, final score, held-out set size, cost and latency
- [ ] How to run it from a fresh clone
- [ ] Limits and what you'd do next
- [ ] A banner saying the data is synthetic or public, and nothing is for clinical use

**What each project becomes**

| Project | Public piece | Write-up angle |
|---|---|---|
| 1. Mython | Repo and package | What goes in an FDE starter kit |
| 2. Mython evals | Repo and results table | Proving a classifier is ready for a billing team |
| 3. Provider lookup MCP server | Repo and recording | What moved the tool-call score |
| 4. Patient summaries | Repo and diagram | Grading clinical summaries against the record |
| 5. Claims agent | Repo and eval report | Where the agent beat one-shot SQL |
| 6. Production deploy | Infrastructure code | The game day postmortem |
| 7. Appeal assistant | Case study and talk | A full engagement, discovery to ROI |

**Habits that make it count**

- Pin your three best repos on your GitHub profile and link the write-ups from each README.
- Build on your own time and equipment, and keep anything from your job out of these repos.
- Turn each project into a two-minute interview story: the problem, the eval, the number that moved, and what you'd do differently.

## Sources

- [Becoming a top forward deployed engineer](../docs/fde-plan.md), your plan, for phases, gaps and scorecard targets
- [AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/) by Hamel Husain and Shreya Shankar, for binary checks and error analysis first
- [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server), the official tutorial for project 3
- [NPPES NPI Registry API](https://npiregistry.cms.hhs.gov/registry/help-api), public provider data for project 3
- [Synthea](https://github.com/synthetichealth/synthea/wiki), synthetic patients with FHIR export for projects 4, 6 and 7
- [CMS DE-SynPUF](https://cms.gov/data-research/statistics-trends-and-reports/medicare-claims-synthetic-public-use-files/cms-2008-2010-data-entrepreneurs-synthetic-public-use-file-de-synpuf), synthetic Medicare claims for projects 5 and 7
