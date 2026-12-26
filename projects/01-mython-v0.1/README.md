# 1. Mython: a starter kit a team can install

*Phase 1: foundations, by Jan 23, 2027 · Course weeks [1](../../course/week-01.md) and [2](../../course/week-02.md)* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer's problem:** A clinic's two-person data team rewrites the same config, logging and LLM-call code for every script. They want one installable package with tests, so a new script starts in minutes.

**Reinforces:** reading an unfamiliar codebase, Python packaging, testing and release hygiene. **Closes the gap:** shipped production Python.

**Where you start:** Mython already exists, in its own repo. As of its last update on Nov 18, 2026, its `pyproject.toml` says version 1.0.0 and it has these modules, each with tests:

| Module | What it does |
|---|---|
| `fde.config` | Layered settings: defaults, YAML, `.env`, `FDE_` environment variables, code overrides |
| `fde.observability` | Structured logs, correlation IDs, metrics, and an optional trace store for LLM calls with `fde traces` |
| `fde.llm` | A multi-provider client on PydanticAI with retries, prompt templates and output parsers (defaults to OpenAI) |
| `fde.evals` | Eval cases and suites, a concurrent runner, `ExactMatch`, `Contains`, `Regex` and `LLMJudge` scorers, and `fde eval run` |
| `fde.mcp`, `fde.api`, `fde.connectors`, `fde.pipeline`, `fde.workspace` | An MCP server, a FastAPI app factory, data connectors, a step-based pipeline engine, and client workspaces |
| The `fde` CLI | `fde new` (a cookiecutter project), `fde check`, `fde run`, `fde validate-config`, `fde eval`, `fde client`, `fde traces` |

So this project isn't building those modules. It's proving that someone other than you can install Mython and trust it, the way a customer's team would have to.

**Spec**

- A recorded baseline from a fresh clone: `make dev` and `make check` results, test coverage, and every step that needed a manual fix.
- A one-page "how Mython works" note for a new teammate, written after tracing at least three paths through the code (loading config, one LLM call, `fde eval run`).
- `fde.llm` configured for Claude (`FDE_LLM__PROVIDER=anthropic` and a current Claude model), with tokens and cost visible through `fde traces cost`.
- A clean install path for a teammate: install from Git as Mython's README describes, `fde new` working end to end, and an issue filed or a fix merged for each failure. Mython's own `phases.md` notes that a generated project's `uv sync` fails while `fde-toolkit` isn't on PyPI.
- A 10-line example in Mython's docs that uses config, logging and the LLM client together.
- A tagged release with a changelog entry.

**Milestones**

- [ ] Record the fresh-clone baseline
- [ ] Trace three paths and write the "how Mython works" note
- [ ] Point the LLM client at Claude and confirm cost tracking
- [ ] Make the clean install and `fde new` work for someone else
- [ ] Add the 10-line example to the docs
- [ ] Tag the release

**Done when**

- A fresh clone passes `make check` with no manual steps.
- A teammate, or you on a clean machine following only the README, installs Mython from Git and runs `fde new` without help.
- The 10-line example runs against Claude and its cost shows in `fde traces cost`.
- A release is tagged and the changelog says what changed.

**Stretch goals:** publish to TestPyPI or PyPI (Mython's phase 8 goal), add the interactive prompts `fde new` was meant to have (phase 6), or add an evals section to Mython's user manual, which doesn't cover the evals module yet.

**Publish it:** Mython's README with the quickstart, and a short post on what goes in an FDE starter kit and why.

Next: [2. Mython evals](../02-mython-evals/README.md)
