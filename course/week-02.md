# Week 2: Your own starter kit, installable by someone else

*[Course home](README.md) · Unit 1: Foundations · Mon, Jan 4 to Sun, Jan 10 · Previous: [Week 1](week-01.md) · Next: [Week 3](week-03.md)*

**Goal:** your own starter kit, copied from the course toolkit, with layered settings and structured logs you wrote yourself, a check on every push, a teammate able to install it without your help, and a tagged release.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE` and `~/fde-notes`. This week adds `~/code/fde-starter`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-what-makes-a-starter-kit-production-grade) below.  
  **Done when:** you can list the kit's four settings layers in order, highest priority last.

- [ ] **2. Call Claude once from the toolkit** (medium)  
  Get an API key from the Claude Console. Then:

  ```bash
  export ANTHROPIC_API_KEY="your-key"        # in your shell only, never in a file you commit
  cd ~/code/FDE/toolkit
  uv run python -c "from fdekit.llm import ClaudeClient; r = ClaudeClient(effort='low').complete('Say hello in five words.'); print(r.text, r.input_tokens, r.output_tokens, f'\${r.cost_usd:.5f}')"
  ```

  The model comes from `FDEKIT_MODEL` and defaults to a current Claude model.  
  **Done when:** the reply prints with its token counts and a cost above $0.

### Part 2: build

- [ ] **3. Make the starter kit yours** (short)  
  Copy the toolkit, without the course exercises, into a repo of your own:

  ```bash
  mkdir -p ~/code/fde-starter
  git -C ~/code/FDE archive HEAD:toolkit | tar -x -C ~/code/fde-starter --exclude=exercises
  cd ~/code/fde-starter && make install && make check
  git init -b main && git add -A && git commit -m "Start from the FDE course toolkit"
  ```

  Then create an empty repository called `fde-starter` on GitHub (private is fine) and run the push commands GitHub shows you.  
  **Done when:** `make check` passes in `~/code/fde-starter` and the commit is on GitHub.

- [ ] **4. Write layered settings** (medium)  
  Open the [settings exercise](../toolkit/exercises/settings/settings.py), read its docstring, and write `load_settings` and `masked` until the tests pass:

  ```bash
  cd ~/code/FDE/toolkit && uv run pytest exercises/settings
  ```

  **Done when:** all 12 tests pass. Then compare with `solution.py` and write one difference in your field notes.

- [ ] **5. Write structured logs with a correlation ID** (medium)  
  Do the same with the [logs exercise](../toolkit/exercises/logs/logs.py):

  ```bash
  uv run pytest exercises/logs
  ```

  **Done when:** all 7 tests pass, and you've compared with `solution.py`.

### Part 3: the main build

- [ ] **6. Add both to your kit, with their tests** (medium)  
  Copy your two files into the kit as `src/fdekit/settings.py` and `src/fdekit/logs.py`, and the two test files into `tests/`. In each test file, replace the `mod` fixture so it returns your module instead of loading a file:

  ```python
  import fdekit.settings     # fdekit.logs in test_logs.py

  @pytest.fixture
  def mod() -> ModuleType:
      return fdekit.settings
  ```

  Remove the `Callable` import if ruff says it's unused. The kit runs `mypy --strict` on `src/`, so add any type hints it asks for.  
  **Done when:** `make check` passes in `~/code/fde-starter` with the 19 new tests.

- [ ] **7. Run the checks on every push** (short)  
  Add `.github/workflows/check.yml` to the kit:

  ```yaml
  name: check
  on: [push, pull_request]
  permissions:
    contents: read
  jobs:
    check:
      runs-on: ubuntu-latest
      steps:
        - uses: actions/checkout@v4
        - uses: astral-sh/setup-uv@v6
        - run: make install
        - run: make check
  ```

  **Done when:** the check shows green on GitHub for your latest commit. If GitHub's checks don't start at all, see [setup details](00-before-you-start.md#githubs-automatic-checks).

- [ ] **8. Install it the way a teammate would** (long)  
  First rewrite the top of the kit's README: what the kit is, who it's for, and the install commands. Then follow only that README, in a clean folder:

  ```bash
  git clone <your fde-starter repo URL> /tmp/kit-test && cd /tmp/kit-test
  make install && make check
  scripts/new-engagement.sh /tmp/scratch-engagement "Scratch Clinic"
  cd /tmp/scratch-engagement && make install && make check
  ```

  Every step that needed something the README didn't say is a bug in the README or the script. Fix each one in `~/code/fde-starter`, commit, and run the test again from a fresh clone.  
  **Done when:** both `make check` runs pass from a fresh clone with no manual steps.

- [ ] **9. Add a 10-line example** (medium)  
  Save this as `examples/hello.py` in the kit, and add it to the README's quickstart:

  ```python
  from fdekit.llm import ClaudeClient
  from fdekit.logs import correlation, get_logger
  from fdekit.settings import load_settings

  settings = load_settings({"model": "claude-opus-5-6", "effort": "low"}, config_dir="config")
  log = get_logger("hello")
  with correlation():
      client = ClaudeClient(settings["model"], effort=settings["effort"])
      reply = client.complete("Say hello in five words.")
      log.info("called claude", extra={"fields": {"cost_usd": reply.cost_usd}})
      print(reply.text)
  ```

  Run it with `uv run python examples/hello.py`, then with `FDEKIT_EFFORT=medium` set, and see the second run use the environment's value. Change the defaults to match the models and prices in `src/fdekit/llm.py` if they've moved on.  
  **Done when:** it runs from a fresh clone and prints a reply and one JSON log line with a `correlation_id` and the cost.

- [ ] **10. Tag a release** (medium)  
  Add a `CHANGELOG.md` with a `0.2.0` entry that says what you added, set the version to `0.2.0` in `pyproject.toml` and `src/fdekit/__init__.py`, run `uv lock` so the lock file matches, commit, then:

  ```bash
  git tag v0.2.0 && git push origin main v0.2.0
  ```

  **Done when:** the tag shows on GitHub, and a fresh clone of that tag passes `make check`.

### TypeScript track

This week's module reads the TypeScript Claude client, then adds a method that only returns data that matches a schema.

- [ ] **11. Read module TS2 and trace one call** (medium)  
  Read [TS2: a typed Claude client](typescript/ts2-typed-claude-client.md) with [`toolkit-ts/src/llm.ts`](../toolkit-ts/src/llm.ts) and its tests open.  
  **Done when:** you can say why the client reads `content` by block type, and why it adds no retry loop.

- [ ] **12. Build `completeJson`** (medium)  
  Write it in [the exercise file](../toolkit-ts/exercises/ts2-complete-json/complete-json.ts), then run its tests:

  ```bash
  cd ~/code/FDE/toolkit-ts && npm run test:exercises -- ts2
  ```

  **Done when:** all 5 tests pass. Then compare with `solution.ts` and write one difference in your field notes.

- [ ] **13. Call Claude from TypeScript once** (short)  
  With the `ANTHROPIC_API_KEY` from step 2 exported in this shell (or after `ant auth login`, which the TypeScript client also reads), run the Claude target on the 16 example letters. It makes 16 small calls, which cost a few cents.

  ```bash
  cd ~/code/FDE/toolkit-ts
  node src/evals/cli.ts --dataset examples/denials/cases.jsonl \
    --target examples/denials/target.ts:claudeClassify --scorer exact_match --no-trace
  ```

  **Done when:** the report shows a pass rate and a cost above $0.

### Practice engagement

- [ ] **14. Run the observed session with Marcus and write map 1** (long)  
  Run an interview with [Marcus Bell](../discovery/mock-customer/personas.md), the utilization review nurse, using the [role-play prompt](../discovery/mock-customer/README.md#role-play-with-claude) and the [observed session questions](../discovery/interview-guide.md#2-end-users-the-people-who-do-the-work). Ask him to walk you through the last request he worked, step by step. Take notes in the [session notes template](../discovery/templates/session-notes.md), then write a [discovery map](../discovery/templates/discovery-map.md) from all four conversations so far. Start a [risk log](../discovery/templates/risk-log.md) from the [risks and data access checklist](../discovery/risks-and-data-access.md): data access and the security review take longest, so they go at the top.  
  **Done when:** the notes, map 1 and the risk log are in `~/fde-notes/kestrel/`, and the top risk has an owner and a lead time.

### Wrap-up

- [ ] **15. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 1](week-01.md#self-check) without looking.  
  **Done when:** you got at least 4 of 5 self-check questions right, or reread the parts you missed.

### Optional: interview rep

- [ ] **16.** [Coding problem 1](../interview-prep/coding/01_lru_cache/README.md), all stages, timed and recorded: `uv run --with pytest pytest 01_lru_cache`. Story bank: a time you stayed calm when something went wrong.  
  **Done when:** all stages pass and the story is written.

### Bash track

- [ ] **Module B2: pipes, redirection and the text tools** (medium)  
  Read [module B2](bash/b2-pipes-redirection.md), try its commands, then do its exercise in `toolkit-bash`. The [Bash track](bash/README.md) runs at its own pace: it can move a week or two later, and you can skip a module whose self-check and exercise you can already do without reading it.

  ```bash
  cd ~/code/FDE/toolkit-bash && ./run-tests.sh 02_triage
  ```

  **Done when:** `./run-tests.sh 02_triage` prints `5 passed, 0 failed` and you've answered the module's self-check.

## Lesson: what makes a starter kit production-grade

*Background for the steps above. Read it in step 1.*

A starter kit earns its place when a teammate can install it in minutes and trust it under pressure. Four habits get it there. The course toolkit already has the third; this week you add the first two yourself and prove the fourth.

### 1. Configuration in layers, secrets out of code

The same code has to run on your laptop, in CI and in a customer's cloud, so settings come from layers, each overriding the one before. Your kit's order, from the settings exercise, is:

1. Defaults in code
2. `config/default.toml`, then `config/{environment}.toml`, where the environment comes from `FDEKIT_ENV` (default `dev`)
3. Environment variables, prefixed `FDEKIT_`, with `__` for nesting (`FDEKIT_DB__HOST`)
4. Values passed to `load_settings()` in code

TOML files need no extra package, because Python reads them with `tomllib` from version 3.11. The [Twelve-Factor App](https://12factor.net/config) makes the case for the third layer: config that changes between deploys belongs in the environment, so the same build runs everywhere.

Two rules follow. Secrets (API keys, passwords) come from the environment or a secrets manager, never from a committed file. And a later layer always wins, so when a value surprises you, check the layers from the highest priority down.

### 2. Logs a machine can read, with an ID that follows the request

When something fails at a customer site, you'll read logs you didn't watch being written. Structured logs (one JSON object per line) can be searched and filtered; free-text logs can only be read. A **correlation ID** is a value attached to every log line for one request, so you can pull out everything that happened to that request across modules. Python's [`contextvars`](https://docs.python.org/3/library/contextvars.html) module holds one value per thread or asyncio task, which is what keeps two requests' IDs apart.

### 3. An LLM client that fails politely and counts the cost

Every model call can be slow, fail, or cost more than expected. A good client:

- **Times out** instead of hanging.
- **Retries only what might succeed next time:** network errors, rate limits (HTTP 429) and server errors (5xx), with a growing wait between tries. Retrying a bad request (most other 4xx codes) just fails again, slower.
- **Counts tokens and cost** on every call, because a customer will ask what the system costs to run.
- **Has a fake for tests**, so tests never call the API, never need a key, and never flake.

The toolkit's `ClaudeClient` in `src/fdekit/llm.py` sets a timeout and lets the official SDK do the retries, which it already does for exactly those errors, so it adds no retry loop of its own. Each reply carries its token counts and an estimated cost from the price table at the top of the file. `FakeClient` returns canned replies for tests.

### 4. The fresh-clone test and a real release

The test that matters is whether someone else can use it. Run it literally: a clean folder, the install commands from the README, no help from you. Every step that needs a manual fix is a bug in the docs or the package.

Then **tag a release**: a version number in `pyproject.toml`, a matching Git tag, and a changelog entry that says what changed. A tag gives every project a fixed version to start from, so a change to the kit next month can't silently change a project you've already shipped. The [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format is a good default for the entry.

### Worked example: a config value that won't change

You set `log_format = "console"` in `config/default.toml`, but your logs are JSON. Work through the layers from the highest priority down:

1. **Code:** does anything call `load_settings(..., overrides={"log_format": "json"})`? Search for `log_format`. No.
2. **Environment:** `env | grep FDEKIT_` shows `FDEKIT_LOG_FORMAT=json`, left over from a CI experiment in your shell profile. Found it.
3. **Fix:** remove it from your shell profile, open a new terminal, and confirm by printing what the app resolved, with secrets hidden:

    ```bash
    uv run python -c "from fdekit.settings import load_settings, masked; print(masked(load_settings({'log_format': 'console'}, config_dir='config')))"
    ```

The lesson isn't the fix. It's the method: list the layers, check from the highest priority down, and confirm with a command that prints what the app actually resolved.

## Self-check

1. A teammate's API key ends up in `config/default.toml` and gets committed. Name two things wrong, and the fix.

    <details><summary>Answer</summary>

    The secret is now in Git history, where anyone with repo access can read it, and it's shared across every environment. Revoke the key now, then load it from an environment variable or a secrets manager. Deleting the line doesn't remove it from history.

    </details>

2. Your LLM client retries every error three times. Which of these should it not retry: a timeout, a 429, a 400 for a malformed request, a 503?

    <details><summary>Answer</summary>

    The 400. The request itself is wrong, so it fails the same way every time. Timeouts, 429s and 503s are transient and may succeed after a wait.

    </details>

3. Two requests run at the same time in different threads, each inside its own `correlation()` block. Why don't their log lines get each other's IDs?

    <details><summary>Answer</summary>

    The ID lives in a `ContextVar`, which holds a separate value for each thread and each asyncio task. A plain global variable would be shared, so one request could overwrite the other's ID.

    </details>

4. What does a Git tag on a release protect against?

    <details><summary>Answer</summary>

    A project that starts from the tag gets the same code every time, so later changes to the kit can't silently change or break it. It also gives the changelog a fixed point to describe.

    </details>

5. What's the fastest way to see which value a layered config actually resolved?

    <details><summary>Answer</summary>

    Run a command that prints the resolved settings, with secrets masked, instead of reading the files and guessing which layer won.

    </details>

Next: [Week 3: error analysis before metrics](week-03.md)
