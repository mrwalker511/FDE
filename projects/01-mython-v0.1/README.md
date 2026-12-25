# 1. Mython v0.1: a starter kit a team can install

*Phase 1: foundations, by Jan 23, 2027* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer’s problem:** A clinic’s two-person data team rewrites the same config, logging and LLM-call code for every script. They want one installable package with tests, so a new script starts in minutes.

**Reinforces:** Python packaging, typing, testing and CI. **Closes the gap:** shipped production Python.

**Spec**

- A uv project using the src/fde layout from your Mython design.
- `fde.config`: Pydantic Settings with layered values (defaults, then a .env file, then environment variables).
- `fde.observability`: structlog JSON logs with a correlation ID on every line.
- `fde.llm`: one Claude client wrapper with timeouts, retries with backoff, and token and cost logging, plus a fake client for tests.
- ruff, mypy in strict mode on src, and pytest with coverage.
- GitHub Actions running lint, types and tests on every push, and a tagged release that builds a wheel.

**Milestones**

- [ ] Scaffold the repo and get CI green on an empty package
- [ ] Ship the config module with tests
- [ ] Ship the logging module with tests
- [ ] Ship the LLM client and its fake, with tests
- [ ] Write a README with a 30-second quickstart
- [ ] Tag v0.1.0

**Done when**

- A fresh clone passes `uv sync && make check` with no manual steps.
- CI is green on main and coverage is 80% or higher.
- A 10-line example script uses all three modules.

**Stretch goals:** a cookiecutter template that starts a new client project, pre-commit hooks, and a release to TestPyPI.

**Publish it:** a public repo with the quickstart, and a short post on what you put in an FDE starter kit and why.
