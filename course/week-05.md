# Week 5: Tools, agents and MCP

*[Course home](README.md) · Unit 1: Foundations · Mon, Jan 25 to Sun, Jan 31 · Previous: [Week 4](week-04.md) · Next: [Week 6](week-06.md)*

## This week

You build your first MCP server: a provider lookup that lets a referral coordinator ask Claude for a provider's NPI, specialty and address and get a sourced answer. MCP servers are a core FDE deliverable in Anthropic's job post, and this one fits in a week because the toolkit already has a skeleton and a working `validate_npi` tool.

By Sunday you'll have:

- Three tools, `search_providers`, `get_provider` and `validate_npi`, tested against recorded API responses.
- A 20-question eval, with at least 18 passing after you rewrite the tool descriptions.
- A two-minute demo recording.

## Lesson: when to use an agent, and how to give it good tools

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

## Build

Project page: [3. Provider lookup MCP server](../projects/03-provider-lookup-mcp-server/README.md)

- [ ] Read [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) and get the tutorial server running in Claude Desktop.
- [ ] Ship `search_providers`, `get_provider` and `validate_npi`, tested against recorded API responses.
- [ ] Write 20 eval questions and rewrite tool descriptions until at least 18 pass.
- [ ] Record a two-minute demo for the README.

Start from the toolkit's [server skeleton](../toolkit/src/fdekit/mcp_server/server.py) and the official [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) tutorial. Mython also has an `fde.mcp` module; read it first and decide whether to build on it or on the toolkit's skeleton.

## At work

Record the deployment's eval baseline. Write down the date and the exact eval set version next to the number, because you'll compare against it in week 11.

## Practice rep

[Coding problem 3: the HL7 timeline](../interview-prep/coding/03_hl7_timeline/README.md), as a learning round with a friend answering questions if you can. Story bank: your MCP server story.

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

## Done when

- The server installs from a fresh clone with one config block in Claude Desktop.
- At least 18 of 20 eval questions pass, checking both the tool call and the answer.
- The check-digit logic has unit tests, including known bad NPIs.
- The demo is recorded and linked from the README.

Next: [Week 6: clinical data and scoping](week-06.md)
