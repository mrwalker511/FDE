# 1. Your starter kit: one a team can install

*Phase 1: foundations, by Jan 23, 2027 · Course weeks [1](../../course/week-01.md) and [2](../../course/week-02.md)* · [All projects](../README.md) · [FDE plan](../../docs/fde-plan.md)

**The customer's problem:** A clinic's two-person data team rewrites the same config, logging and LLM-call code for every script. They want one installable package with tests, so a new script starts in minutes.

**Reinforces:** reading an unfamiliar codebase, Python packaging, testing and release hygiene. **Closes the gap:** shipped production Python.

**Where you start:** the course [toolkit](../../toolkit/README.md). It already has, each with tests:

| Piece | What it does |
|---|---|
| `fdekit.evals` | JSONL datasets with splits, binary scorers, an LLM judge, judge alignment, a runner that saves a trace of every run, a report and a CLI gate (`fdekit eval run`) |
| `fdekit.llm` | A Claude client with timeouts, the SDK's retries, refusal fallbacks, token counts and cost, plus a fake for tests |
| `fdekit.mcp_server` | An MCP server with one tool, `validate_npi`, over stdio or HTTP |
| `deploy/` | A multi-stage Dockerfile, a Cloud Run script and a Terraform module |
| `templates/engagement/`, `scripts/new-engagement.sh` | Scoping, success metrics and readout templates, and a script that copies the kit into a new project |

It has no settings layer and no structured logging. This project copies the toolkit into a repo of your own, adds those two pieces, written by you from tests, and proves that someone other than you can install it and trust it, the way a customer's team would have to.

**Spec**

- A recorded baseline from a fresh copy of the toolkit: `make install` and `make check` results, test coverage, and every step that needed a manual fix.
- A one-page "how the toolkit works" note for a new teammate, written after tracing at least two paths through the code (`fdekit eval run`, and one Claude call).
- Your own repo, `fde-starter`, copied from the toolkit.
- Layered settings (defaults, TOML files, `FDEKIT_` environment variables, code overrides) and JSON logs with a correlation ID, from the [week 2 exercises](../../toolkit/exercises/README.md), with their tests, passing `mypy --strict`.
- A check on every push that runs `make check`.
- A clean install path for a teammate: the README's commands alone get a fresh clone to a passing `make check`, and `scripts/new-engagement.sh` makes a project that passes too.
- A 10-line example in the README that uses settings, logging and the Claude client together.
- A tagged release with a changelog entry.

**Milestones**

- [ ] Record the fresh-copy baseline
- [ ] Trace two paths and write the "how the toolkit works" note
- [ ] Make your own repo from the toolkit
- [ ] Write settings and logs from the exercises and add them with their tests
- [ ] Add the check on every push
- [ ] Make the clean install and `new-engagement.sh` work for someone else
- [ ] Add the 10-line example to the README
- [ ] Tag the release

**Done when**

- A fresh clone passes `make check` with no manual steps, locally and on every push.
- A teammate, or you in a clean folder following only the README, installs the kit and starts a new project from it without help.
- The 10-line example runs against Claude and prints a JSON log line with its cost.
- A release is tagged and the changelog says what changed.

**Stretch goals:** publish the package to [TestPyPI](https://packaging.python.org/en/latest/guides/using-testpypi/) so projects can depend on a version instead of copying, add a `.env` file as a settings layer, or add a `make` target that prints the resolved settings with secrets masked.

**Publish it:** the kit's README with the quickstart, and a short post on what goes in an FDE starter kit and why.

Next: [2. Denial-letter evals](../02-denial-letter-evals/README.md)
