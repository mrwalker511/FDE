# Week 2: Make Mython installable by someone else

*[Course home](README.md) · Unit 1: Foundations · Mon, Jan 4 to Sun, Jan 10 · Previous: [Week 1](week-01.md) · Next: [Week 3](week-03.md)*

## This week

Code that only runs on your laptop isn't a toolkit yet. This week you point Mython at Claude, make a clean install work for someone who isn't you, and tag a release. It's the plan's first gap, shipped production Python, closed with a version number.

By Sunday you'll have:

- Mython calling Claude, with token counts and cost you can see.
- A fresh-machine install path that works, or an issue filed for every step that doesn't.
- A 10-line example in Mython's docs, and a tagged release.

## Lesson: what makes a starter kit production-grade

A starter kit earns its place when a teammate can install it in minutes and trust it under pressure. Four habits get it there. Mython already has the first three; this week you check them and add the fourth.

### 1. Configuration in layers, secrets out of code

The same code has to run on your laptop, in CI and in a customer's cloud, so settings come from layers, each overriding the one before. Mython's order, from its `docs/config.md`, is:

1. Defaults in the settings class
2. `config/default.yaml`, then `config/{environment}.yaml`
3. A `.env` file
4. Environment variables, prefixed `FDE_`, with `__` for nesting (`FDE_DATABASE__HOST`)
5. Values passed to `load_config()` in code

Two rules follow. Secrets (API keys, passwords) come from the environment or a secrets manager, never from a committed file. And a later layer always wins, so when a value surprises you, check the layers from the bottom up.

### 2. Logs a machine can read, with an ID that follows the request

When something fails at a customer site, you'll read logs you didn't watch being written. Structured logs (one JSON object per line) can be searched and filtered; free-text logs can only be read. A **correlation ID** is a value attached to every log line for one request, so you can pull out everything that happened to that request across modules. Mython's `fde.observability` does both.

### 3. An LLM client that fails politely and counts the cost

Every model call can be slow, fail, or cost more than expected. A good client:

- **Times out** instead of hanging.
- **Retries only what might succeed next time:** network errors, rate limits (HTTP 429) and server errors (5xx), with a growing wait between tries. Retrying a bad request (most other 4xx codes) just fails again, slower.
- **Counts tokens and cost** on every call, because a customer will ask what the system costs to run.
- **Has a fake for tests**, so tests never call the API, never need a key, and never flake.

Mython's `LLMConfig` reads `FDE_LLM__PROVIDER`, `FDE_LLM__MODEL` and `FDE_LLM__MAX_RETRIES`, among others. Its defaults point at OpenAI, so for this course you'll set the provider to `anthropic`. Its trace store, which records each call's tokens and cost for `fde traces cost`, is off by default (`FDE_LLM__TRACE_ENABLED`) because previews of prompts may hold client data. Turn it on only for synthetic data.

### 4. The fresh-clone test and a real release

The test that matters is whether someone else can use it. Run it literally: a clean environment, the install command from the README, no help from you. Every step that needs a manual fix is a bug in the docs or the package.

Then **tag a release**: a version number in `pyproject.toml`, a matching Git tag, and a changelog entry that says what changed. A tag gives every project a fixed version to depend on, so a change to Mython next month can't silently break project 1.

### Worked example: a config value that won't change

You set `log_format: console` in `config/default.yaml`, but your logs are JSON. Work through the layers from the bottom up:

1. **Code:** does anything call `load_config(..., log_format="json")`? Search for `log_format=`. No.
2. **Environment:** `env | grep FDE_` shows `FDE_LOG_FORMAT=json`, left over from a CI experiment in your shell profile. Found it.
3. **Fix:** remove it from your shell profile, open a new terminal, and confirm with `fde validate-config`, which prints the resolved values with secrets masked.

The lesson isn't the fix. It's the method: list the layers, check from the highest priority down, and confirm with a command that prints what the app actually resolved.

Now the install path. Mython's README installs it from Git, because it isn't published to PyPI:

```bash
uv tool install "fde-toolkit @ git+https://github.com/mrwalker511/Mython.git@Main"
fde version
fde new "Scratch Project" && cd scratch_project && make check
```

Mython's own phase notes (`phases.md`, phase 6) say the generated project's `uv sync` fails cleanly because `fde-toolkit` isn't on PyPI. Expect that, and decide how to fix it: point the template's dependency at the Git URL, or publish the package. Either is a good week's work, as long as a teammate can follow the result.

## Build

Project page: [1. Mython](../projects/01-mython-v0.1/README.md)

- [ ] Point `fde.llm` at Claude: set `FDE_LLM__PROVIDER=anthropic` and a current Claude model, run one real completion, and confirm the tokens and cost appear in `fde traces cost` with tracing turned on.
- [ ] Install Mython into a clean environment the way its README says, run `fde new` end to end, and fix or file an issue for every step that fails.
- [ ] Write the quickstart check and a 10-line example that uses config, logging and the LLM client together, and add the example to Mython's docs.
- [ ] Tag a release once a fresh clone passes `make check` with no manual steps.

## At work

Run observed session 1, write its nouns and verbs map, and draft a one-page scoping doc. File the data access and security review requests now, because they usually take the longest.

Use the [session notes template](../discovery/templates/session-notes.md), the [discovery map template](../discovery/templates/discovery-map.md), the toolkit's [scoping template](../toolkit/templates/engagement/scoping.md), and the [risks and data access checklist](../discovery/risks-and-data-access.md) for the review requests.

## Practice rep

[Coding problem 1](../interview-prep/coding/01_lru_cache/README.md), all stages, timed and recorded. Story bank: your corpsman story.

## Self-check

1. A teammate's API key ends up in `config/default.yaml` and gets committed. Name two things wrong, and the fix.

    <details><summary>Answer</summary>

    The secret is now in Git history, where anyone with repo access can read it, and it's shared across every environment. Revoke the key now, then load it from an environment variable or a secrets manager. Deleting the line doesn't remove it from history.

    </details>

2. Your LLM client retries every error three times. Which of these should it not retry: a timeout, a 429, a 400 for a malformed request, a 503?

    <details><summary>Answer</summary>

    The 400. The request itself is wrong, so it fails the same way every time. Timeouts, 429s and 503s are transient and may succeed after a wait.

    </details>

3. Why does Mython keep its trace store off by default?

    <details><summary>Answer</summary>

    The traces store previews of prompts and responses, which can include client data. Off by default means nobody stores sensitive text by accident; you turn it on deliberately, for synthetic data.

    </details>

4. What does a Git tag on a release protect against?

    <details><summary>Answer</summary>

    A project that depends on the tag gets the same code every time, so later changes to Mython can't silently change or break it. It also gives the changelog a fixed point to describe.

    </details>

5. What's the fastest way to see which value a layered config actually resolved?

    <details><summary>Answer</summary>

    Run a command that prints the resolved settings, such as Mython's `fde validate-config`, instead of reading the files and guessing which layer won.

    </details>

## Done when

- One real Claude call through Mython shows its tokens and cost.
- A clean install, including `fde new`, works, or each failure has an issue.
- The 10-line example is in Mython's docs, and a release is tagged.

Next: [Week 3: error analysis before metrics](week-03.md)
