# Week 2: Make Mython installable by someone else

*[Course home](README.md) · Unit 1: Foundations · Mon, Jan 4 to Sun, Jan 10 · Previous: [Week 1](week-01.md) · Next: [Week 3](week-03.md)*

**Goal:** Mython calls Claude, a teammate can install it without your help, and it has a tagged release.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/Mython` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-what-makes-a-starter-kit-production-grade) below.  
  **Done when:** you can list Mython's five config layers in order, highest priority last.

- [ ] **2. Point Mython at Claude** (medium)  
  Get an API key from the Claude Console. Then, in `~/code/mython-fresh`:

  ```bash
  export ANTHROPIC_API_KEY="your-key"        # in your shell only, never in a file you commit
  export FDE_LLM__PROVIDER=anthropic
  export FDE_LLM__MODEL=claude-opus-5-6       # or another current Claude model
  export FDE_LLM__TRACE_ENABLED=true          # synthetic prompts only
  uv run python -c "import asyncio; from fde.llm.client import LLMClient, LLMConfig; print(asyncio.run(LLMClient(LLMConfig()).complete('Say hello in five words.')).text)"
  uv run fde traces cost
  ```

  **Done when:** the reply prints, and `fde traces cost` shows the call's cost.

### Part 2: build

- [ ] **3. Install Mython the way a teammate would** (long)  
  Follow only Mython's README:

  ```bash
  uv tool install "fde-toolkit @ git+https://github.com/mrwalker511/Mython.git@Main"
  fde version
  cd /tmp && fde new "Scratch Project" && cd scratch_project && make check
  ```

  Expect `make check` in the new project to fail: Mython's `phases.md` notes that a generated project's `uv sync` fails while `fde-toolkit` isn't on PyPI. Write each failure down as a GitHub issue on Mython.  
  **Done when:** every failure has an issue.

### Part 3: the main build

- [ ] **4. Fix the install** (long)  
  Make the generated project install Mython from Git: edit the dependency in `src/fde/templates/new_project/{{cookiecutter.project_slug}}/pyproject.toml`, reinstall with `uv tool install --force` on your branch, and repeat step 3's commands.  
  **Done when:** `make check` passes inside a freshly generated project.

- [ ] **5. Add a 10-line example** (medium)  
  Write a script that loads settings with `load_config`, logs one line with `get_logger`, and makes one Claude call. Add it to Mython's README under Quick Start.  
  **Done when:** the script runs from a fresh clone and prints a reply and one log line.

- [ ] **6. Tag a release** (medium)  
  Add a `CHANGELOG.md` entry, bump the version in `pyproject.toml` and `src/fde/__init__.py` if anything changed, then:

  ```bash
  git tag v1.0.1 && git push origin v1.0.1    # use the version you just set
  ```

  **Done when:** the tag shows on GitHub, and a fresh clone of that tag passes `make check`.

### TypeScript track

This week's module reads the TypeScript Claude client, then adds a method that only returns data that matches a schema.

- [ ] **7. Read module TS2 and trace one call** (medium)  
  Read [TS2: a typed Claude client](typescript/ts2-typed-claude-client.md) with [`toolkit-ts/src/llm.ts`](../toolkit-ts/src/llm.ts) and its tests open.  
  **Done when:** you can say why the client reads `content` by block type, and why it adds no retry loop.

- [ ] **8. Build `completeJson`** (medium)  
  Write it in [the exercise file](../toolkit-ts/exercises/ts2-complete-json/complete-json.ts), then run its tests:

  ```bash
  cd ~/code/FDE/toolkit-ts && npm run test:exercises -- ts2
  ```

  **Done when:** all 5 tests pass. Then compare with `solution.ts` and write one difference in your field notes.

- [ ] **9. Call Claude from TypeScript once** (short)  
  With the `ANTHROPIC_API_KEY` from step 2 exported in this shell (or after `ant auth login`, which the TypeScript client also reads), run the Claude target on the 16 example letters. It makes 16 small calls, which cost a few cents.

  ```bash
  cd ~/code/FDE/toolkit-ts
  node src/evals/cli.ts --dataset examples/denials/cases.jsonl \
    --target examples/denials/target.ts:claudeClassify --scorer exact_match --no-trace
  ```

  **Done when:** the report shows a pass rate and a cost above $0.

### At work

- [ ] **10. Run observed session 1, write its map, and draft a one-page scoping doc.** File the data access and security review requests now; they take the longest.  
  Use the [session notes](../discovery/templates/session-notes.md) and [discovery map](../discovery/templates/discovery-map.md) templates, the [scoping template](../toolkit/templates/engagement/scoping.md), and the [risks and data access checklist](../discovery/risks-and-data-access.md).  
  **Done when:** the map and scoping draft exist and both review requests are filed.

### Wrap-up

- [ ] **11. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 1](week-01.md#self-check) without looking.  
  **Done when:** you got at least 4 of 5 self-check questions right, or reread the parts you missed.

### Optional: interview rep

- [ ] **12.** [Coding problem 1](../interview-prep/coding/01_lru_cache/README.md), all stages, timed and recorded: `uv run --with pytest pytest 01_lru_cache`. Story bank: your corpsman story.  
  **Done when:** all stages pass and the story is written.

## Lesson: what makes a starter kit production-grade

*Background for the steps above. Read it in step 1.*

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

Next: [Week 3: error analysis before metrics](week-03.md)
