# 3. Provider lookup MCP server

*Phase 1: foundations, by Jan 23, 2027 · Course week [5](../../course/week-05.md); token checks and audit in week [17](../../course/week-17.md)* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer's problem:** A referral coordinator checks each referred provider's NPI, specialty and practice address by hand. They want to ask Claude "find the cardiologists named Patel in Austin and give me their NPIs" and get a sourced answer.

**Reinforces:** MCP server design, tool descriptions, API clients and testing. **Closes the gap:** agents and MCP servers.

**Spec**

- A Python MCP server built with the official SDK (version 2.4 or later, which uses `MCPServer`), starting from the [Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) tutorial and the toolkit's [server skeleton](../../toolkit/src/fdekit/mcp_server/server.py).
- Data from the public [NPPES NPI Registry API](https://npiregistry.cms.hhs.gov/registry/help-api), version 2.1.
- Tools: `search_providers` (name, city, state, specialty, limit), `get_provider` (NPI), and `validate_npi`, which runs the NPI check digit locally.
- Typed inputs, tool descriptions written for the model, readable error messages, timeouts and a response cache.
- Tests that use recorded API responses, so CI never calls the live registry.
- An eval of 30 plain-English questions with known answers that checks both the tool call and the final answer. Mython's evals score the final text, so add a tool-call check to `fde.evals` or run the questions through the toolkit's harness with a target function that returns the tool calls too.

**Milestones**

- [ ] Get the tutorial server running in Claude Desktop
- [ ] Ship the three tools with tests
- [ ] Write the 30-question eval and record a baseline
- [ ] Rewrite tool descriptions until the score stops rising
- [ ] Write a README with a short demo recording

**Done when**

- It installs from a fresh clone with one config block in Claude Desktop.
- At least 27 of the 30 eval questions pass.
- The check-digit logic has unit tests, including known bad NPIs.

**Stretch goals:** serve it over HTTP with auth, package it to run with `uvx`, and add specialty codes as an MCP resource.

**In TypeScript too:** the course ports `get_provider` to the official MCP TypeScript SDK, tested against the same fixtures ([week 5](../../course/week-05.md#typescript-track), module [TS4](../../course/typescript/ts4-mcp-server.md)).

**Publish it:** the repo, a two-minute screen recording, and a post on what changed your tool-call score the most.

The 12-week course trims this to 20 eval questions with 18 passing, and leaves out HTTP and `uvx` packaging (HTTP comes back in week 17); see the [syllabus](../../docs/3-month-plan.md#what-was-cut-trimmed-or-moved).

Previous: [2. Mython evals](../02-mython-evals/README.md) · Next: [4. Patient summaries](../04-fhir-patient-summaries/README.md)
