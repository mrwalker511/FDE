# toolkit-bash

*[Course home](../course/README.md) · Lessons: [the Bash track](../course/bash/README.md)*

The code for the course's Bash track: nine exercises with tests, two production scripts you can copy into your own starter kit, a template for new scripts, and a test runner written in plain Bash, so the track needs nothing but Bash 5, [ShellCheck](https://www.shellcheck.net/) and [jq](https://jqlang.org/).

## Quickstart

```bash
cd ~/code/FDE/toolkit-bash
./run-tests.sh --solutions      # every reference answer: 87 passed
./run-tests.sh 01_explore       # your answer to exercise 01: fails until you write it
make check                      # what CI runs: ShellCheck, every reference answer, the template
```

Install the tools first if you haven't: [the Bash track's setup](../course/bash/README.md#before-you-start).

## What's here

| Path | What it is |
|---|---|
| [`exercises/`](exercises/) | One folder per module. Each has a stub with the requirements in its header (`<name>.sh`), the tests (`test.sh`), sometimes sample data, and a reference answer (`solution.sh`). |
| [`bin/fetch.sh`](bin/fetch.sh) | Download a file safely: retries with backoff, an atomic write, an optional SHA-256 check, cleanup on any exit. The reference answer to exercise 07. |
| [`bin/preflight.sh`](bin/preflight.sh) | Check a customer's machine before an install: tools and versions, settings (never printed), disk, writable folders, endpoints. The reference answer to exercise 09. |
| [`templates/script.sh`](templates/script.sh) | The starting point for a production script: strict mode, logging, `-h`, `-n` dry run, cleanup trap, `main "$@"`. |
| [`run-tests.sh`](run-tests.sh) | Runs the tests: `./run-tests.sh [--solutions] [exercise...] [-k word]`. |
| [`test/lib.sh`](test/lib.sh) | The test helpers: `run`, which captures stdout, stderr and the exit status, and a few `assert_` functions. |

## The exercises

| Exercise | Module | You write | Tests |
|---|---|---|---|
| [`01_explore`](exercises/01_explore/explore.sh) | [B1](../course/bash/b1-terminal-files-help.md) | Four one-line answers about a handoff folder | 7 |
| [`02_triage`](exercises/02_triage/triage.sh) | [B2](../course/bash/b2-pipes-redirection.md) | A pipeline that ranks a log's errors | 5 |
| [`03_names`](exercises/03_names/names.sh) | [B3](../course/bash/b3-variables-quoting.md) | Quoting-safe functions for names and paths | 12 |
| [`04_gate`](exercises/04_gate/gate.sh) | [B4](../course/bash/b4-tests-loops-exit-status.md) | An eval gate with exact threshold math and exit statuses | 12 |
| [`05_envcheck`](exercises/05_envcheck/envcheck.sh) | [B5](../course/bash/b5-functions-arguments.md) | A `getopts` script that checks settings without printing secrets | 9 |
| [`06_report`](exercises/06_report/report.sh) | [B6](../course/bash/b6-data-tools.md) | `awk`, `jq` and portable `sed` reports on CSV, JSON Lines and notes | 10 |
| [`07_fetch`](exercises/07_fetch/fetch.sh) | [B7](../course/bash/b7-production-scripts.md) | A download step with retries, an atomic write and cleanup | 12 |
| [`08_batch`](exercises/08_batch/batch.sh) | [B8](../course/bash/b8-processes-portability.md) | Parallel jobs with a limit, per-file results and clean shutdown | 7 |
| [`09_preflight`](exercises/09_preflight/preflight.sh) | [B9](../course/bash/b9-capstone-preflight.md) | The capstone: a preflight check for a customer's machine | 13 |

## How the tests work

A test file defines functions named `test_...`. The runner runs each one in its own subshell, in a fresh temporary folder, with `TARGET` set to your script (or to `solution.sh` with `--solutions`). A test calls `run "$TARGET" args...`, then checks `$out`, `$err` and `$status` with the helpers in `test/lib.sh`. Tests for retries and parallel jobs put fake commands first on `PATH`, which is how you test a script's logic without a network or a real slow job. Read a test file when its failure message isn't enough: the tests are part of the spec.

## Versions

- **Bash 5 or newer.** The runner stops with a message on older versions. macOS's `/bin/bash` is 3.2; install Bash 5 with Homebrew and open a new terminal.
- **Linux and macOS.** Everything here uses only what works with both the GNU and the BSD versions of the standard tools. CI runs the tests on Ubuntu and macOS.
- **ShellCheck.** Every script passes ShellCheck 0.9 (Ubuntu 24.04's package) and 0.12.
