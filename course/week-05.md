# Week 5: Tools, agents and MCP

*[Course home](README.md) · Unit 1: Foundations · Mon, Jan 25 to Sun, Jan 31 · Previous: [Week 4](week-04.md) · Next: [Week 6](week-06.md)*

**Goal:** an MCP server that lets Claude look up providers by name, place or NPI, with 18 of 20 eval questions passing.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson and Building effective agents** (medium)  
  Read the [lesson](#lesson-when-to-use-an-agent-and-how-to-give-it-good-tools) below, then [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).  
  **Done when:** you can say when to use a workflow instead of an agent.

- [ ] **2. Run the tutorial server in Claude Desktop** (medium)  
  Follow the official [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) tutorial.  
  **Done when:** Claude Desktop lists the tutorial's tools and calls one.

### Part 2: build

- [ ] **3. Create the project from your starter kit** (short)

  ```bash
  ~/code/fde-starter/scripts/new-engagement.sh ~/code/provider-lookup "Referral clinic"
  cd ~/code/provider-lookup && make install && make check
  ```

  **Done when:** `make check` passes. The copy already has the MCP server skeleton and a working `validate_npi`.

- [ ] **4. Record real API responses for tests** (medium)  
  Save a few responses from the public NPPES API as test fixtures, so tests never call the live registry:

  ```bash
  mkdir -p tests/fixtures
  curl -s "https://npiregistry.cms.hhs.gov/api/?version=2.1&last_name=patel&city=austin&state=TX&limit=10" > tests/fixtures/patel_austin.json
  ```

  **Done when:** you have at least four fixtures: a name search, a single NPI, an empty result and an error.

- [ ] **5. Ship `get_provider`** (medium)  
  Look up one provider by NPI, with a timeout and a readable error. Test it against the fixtures.  
  **Done when:** tests pass without network access.

### Part 3: the main build

- [ ] **6. Ship `search_providers`** (long)  
  Typed arguments (last name, first name, city, two-letter state, specialty, limit) and a description written for the model, as in [worked example 1](#worked-example-1-rewriting-a-tool-description).  
  **Done when:** tests pass, and the tool works from Claude Desktop.

- [ ] **7. Write 20 eval questions** (medium)  
  Each with the expected tool, its key arguments and the expected answer.  
  **Done when:** 20 questions are saved, including a few with no match and one with a mistyped NPI.

- [ ] **8. Baseline, then rewrite descriptions** (long)  
  Run the eval, then improve tool descriptions one change at a time.  
  **Done when:** at least 18 of 20 pass on both the tool call and the answer.

- [ ] **9. Record a two-minute demo** (medium) and link it from the README.  
  **Done when:** the README has the demo, the eval score and the one-block Claude Desktop config.

### TypeScript track

This week's module builds the same MCP tool in TypeScript, with the official SDK.

- [ ] **10. Read module TS4** (medium)  
  Read [TS4: an MCP server in TypeScript](typescript/ts4-mcp-server.md) with [`toolkit-ts/src/mcp/`](../toolkit-ts/src/mcp/) and [`tests/mcp.test.ts`](../toolkit-ts/tests/mcp.test.ts) open.  
  **Done when:** you can say why the HTTP handler builds a fresh server per request, and how a tool should report a registry error.

- [ ] **11. Add a TypeScript folder to the project** (short)

  ```bash
  ~/code/FDE/toolkit-ts/scripts/new-ts-project.sh ~/code/provider-lookup/ts
  cd ~/code/provider-lookup/ts && npm ci && npm run check
  ```

  **Done when:** `npm run check` passes.

- [ ] **12. Port `get_provider`** (long)  
  Write `src/mcp/nppes.ts` from the module's worked example, with a timeout, a zod schema for the response and an injectable `fetch`. Register `get_provider` in `src/mcp/server.ts`, returning a registry error as a result with `isError: true`. Test it against the fixtures you saved in step 4 (`../tests/fixtures/`), with no network.  
  **Done when:** tests pass offline for a single NPI, an empty result and an error fixture, and `npm run check` is clean.

- [ ] **13. Run it two ways** (short)  
  Add the TypeScript server to Claude Desktop with `"command": "node"` and the full path to `src/mcp/main.ts`, and ask it for a provider by NPI. Then run `npm run mcp:http` in one terminal and `scripts/smoke-mcp.sh` in another.  
  **Done when:** Claude Desktop calls the TypeScript `get_provider`, and the smoke test passes.

### Practice engagement

- [ ] **14. Write the first eval cases for the slice** (medium)  
  Turn your metrics worksheet into cases, the way you did for the denial letters. Write 10 short synthetic cases in `~/fde-notes/kestrel/eval-cases.jsonl`: each has an imaging order and a few lines of chart notes as `input`, and the documentation gaps a correct packet would flag as `expected`. Put at least three gaps in a scanned outside record, which is where Rosa's team misses them, and check the [handoff list](../discovery/workflow.md#handing-off-to-the-build).  
  **Done when:** `load_cases` from your kit loads all 10, and each case's gaps match a criterion in your metrics worksheet.

### Wrap-up

- [ ] **15. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 4](week-04.md#self-check) and one from [week 2](week-02.md#self-check) without looking.  
  **Done when:** you got at least 4 of 5 self-check questions right, or reread the parts you missed.

### Optional: interview rep

- [ ] **16.** [Coding problem 3: the HL7 timeline](../interview-prep/coding/03_hl7_timeline/README.md), as a learning round with a friend answering questions if you can. Story bank: your MCP server story.

## Lesson: when to use an agent, and how to give it good tools

*Background for the steps above. Read it in step 1.*

### Workflows and agents

Anthropic's [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) draws one distinction you'll use for the rest of your career:

- **Workflows** are "systems where LLMs and tools are orchestrated through predefined code paths." Your code decides the steps.
- **Agents** are "systems where LLMs dynamically direct their own processes and tool usage." The model decides the steps.

The post names five workflow patterns: prompt chaining, routing, parallelization, orchestrator-workers, and evaluator-optimizer. Its advice is to start with "the simplest solution possible," and add multi-step agents only when simpler solutions fall short. Project 2's classifier is a single call, no agent needed. This week's lookup is a small step up: the model picks which tool to call and with what arguments. Week 10's claims agent is the first full agent loop.

In an interview or with a customer, "why not just use an agent?" has a good answer: agents cost more, run slower, and fail in more ways, so you use one when the task's steps can't be known in advance.

### What MCP gives you

The Model Context Protocol (MCP) is a standard way for an AI application, such as Claude Desktop or Claude Code, to use capabilities that a server exposes. The [MCP server concepts](https://modelcontextprotocol.io/docs/learn/server-concepts) page describes three building blocks, each controlled by a different party:

| Building block | What it is | Who controls it | In this project |
|---|---|---|---|
| **Tools** | Functions the model can call | The model | `search_providers`, `get_provider`, `validate_npi` |
| **Resources** | Read-only data the application can add as context | The application | A stretch goal: specialty codes as a resource |
| **Prompts** | Reusable templates the user picks | The user | Not needed this week |

Because it's a standard, one server works in any MCP client. That's why FDEs build them: you write the integration with a customer's system once, and every Claude surface they use can reach it.

### Tool descriptions are prompts

The model chooses tools by reading their names, descriptions and argument schemas. The Anthropic post says to put as much effort into this agent-computer interface as into a human one, and to think of each description as "a great docstring for a junior developer on your team." It also says to "poka-yoke your tools": design the arguments so mistakes are hard to make. In this project:

- Say **when to use** the tool and when not to, not just what it does.
- Describe **each argument**, with its format and an example.
- Say **what comes back**, including what an empty result means.
- Make **errors readable**: "An NPI has 10 digits; this one has 9" lets the model fix its own call.
- **Narrow the inputs:** a two-letter `state` argument beats a free-text `location` the model has to guess at.

The toolkit's server comment puts the payoff plainly: tool descriptions move eval scores more than most code changes.

### Evaluating a tool-using system

A right final answer can come from a lucky path, and a wrong one can come from a good tool call misread. So each eval question checks two things: did the model call the right tool with the right arguments, and is the final answer right? Record API responses once and replay them in tests and evals, so the score measures your server and the model, not the live registry's mood that day.

### Worked example 1: rewriting a tool description

First draft:

```python
@mcp.tool()
def search_providers(query: str) -> list[dict]:
    """Search for providers."""
```

Eval questions like "find cardiologists named Patel in Austin" fail because the model stuffs everything into `query`, and the registry API expects separate fields. Second draft:

```python
@mcp.tool()
def search_providers(
    last_name: str | None = None,
    first_name: str | None = None,
    city: str | None = None,
    state: str | None = None,       # two-letter code, e.g. "TX"
    specialty: str | None = None,   # taxonomy description, e.g. "Cardiology"
    limit: int = 10,
) -> list[dict]:
    """Find US healthcare providers in the public NPPES NPI Registry.

    Use this when the user describes a provider by name, place or specialty and
    doesn't have an NPI yet. If they give a 10-digit NPI, use get_provider instead.
    Give at least one of last_name, first_name or specialty, plus a city or state
    when known. Returns up to `limit` matches, each with npi, name, specialty and
    practice address. An empty list means no match; try fewer filters.
    """
```

Same code underneath; a different score. Change one thing at a time and rerun the eval, as in week 4.

### Worked example 2: the NPI check digit by hand

An NPI is 10 digits; the last is a check digit from the Luhn formula, with the prefix 80840 added in front. The toolkit's [`npi.py`](../toolkit/src/fdekit/mcp_server/npi.py) does this; here's the arithmetic for the first nine digits 123456789:

1. Starting from the rightmost digit, double every other digit: 9, 7, 5, 3, 1 become 18, 14, 10, 6, 2. Where a result is over 9, subtract 9: 9, 5, 1, 6, 2. They sum to 23.
2. Add the digits you didn't double: 8 + 6 + 4 + 2 = 20. Running total: 43.
3. Add 24, the fixed contribution of the 80840 prefix: 67.
4. The check digit brings the total up to the next multiple of 10: (10 - 67 mod 10) mod 10 = 3.

So 1234567893 passes the check, and 1234567890 fails with "Check digit should be 3, not 0." A check that runs locally like this is a perfect first tool: no network, fully testable, and it stops a typo before an API call.

## Self-check

1. A customer asks for "an agent" to route incoming faxes into one of four queues. Agent or workflow?

    <details><summary>Answer</summary>

    A workflow: a single classification call (the routing pattern) with fixed code around it. The steps are known in advance, so an agent adds cost, latency and failure modes without adding value.

    </details>

2. In MCP, who decides when a tool is called, and who decides when a resource is included?

    <details><summary>Answer</summary>

    The model decides when to call a tool. The application decides which resources to include as context. Prompts are picked by the user.

    </details>

3. Your eval question "What's the NPI for Dr. Ana Patel, cardiologist in Austin?" passes on the final answer, but the trace shows the model called `get_provider` with a made-up NPI first. Pass or fail?

    <details><summary>Answer</summary>

    Fail on the tool-call check. It got lucky; with a different made-up number it would have returned wrong data. That's why each question checks the tool call and the final answer separately.

    </details>

4. Is 1234567890 a valid NPI? Show the step that decides it.

    <details><summary>Answer</summary>

    No. For the first nine digits 123456789, the Luhn sum is 43, plus 24 for the 80840 prefix is 67, so the check digit must be 3. The last digit is 0.

    </details>

5. Name two changes to a tool description that usually move a tool-call score.

    <details><summary>Answer</summary>

    Any two of: saying when to use it and when to use another tool instead; describing each argument with format and example; narrowing free-text arguments into specific typed fields; saying what an empty result means; making errors specific enough for the model to fix its call.

    </details>

Next: [Week 6: clinical data and scoping](week-06.md)
