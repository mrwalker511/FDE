# The Bash track

*[Course home](../README.md) · [Glossary](../glossary.md) · Code and tests: [toolkit-bash](../../toolkit-bash/README.md) · [How this course teaches](../how-this-course-teaches.md)*

Nine modules that take you from your first command to shell scripts you'd run in a customer's production environment. Each module has a lesson with worked examples, commands to try, an exercise with automated tests, and five self-check questions. The last one is a capstone you add to your own starter kit.

## Why Bash, and how much

An FDE works on machines they didn't set up: a customer's servers, their containers, their CI runners. The shell is the one tool that's already there. You use it to look around, read logs, move data files, and glue steps together, and this course already leans on it: `new-engagement.sh` in week 2, every `make` target, every CI step and every `RUN` line in a Dockerfile are shell.

The track also teaches where Bash stops. Google's shell style guide says shell "should only be used for small utilities or simple wrapper scripts" and "if performance matters, use something other than shell" ([Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html)). So the aim is small, safe, tested scripts, and the judgment to switch to Python when a script outgrows that. Module B8 covers when.

## Before you start

You need Bash 5 or newer, [ShellCheck](https://www.shellcheck.net/) (a linter that catches most shell bugs before you run them), and [jq](https://jqlang.org/) (for JSON).

- **Mac:** `brew install bash shellcheck jq`, then open a new terminal. macOS keeps Bash 3.2 at `/bin/bash`, the last version released under the GPL v2 license, while newer versions use GPL v3 ([Julio Merino, 2019](https://jmmv.dev/2019/11/macos-bash-baggage.html)). Since macOS Catalina, your interactive shell is zsh ([Apple: change the default shell](https://support.apple.com/guide/terminal/trml113/mac)). That's fine: you can keep typing in zsh. Scripts in this track start with `#!/usr/bin/env bash`, which runs the first `bash` on your `PATH`, and Homebrew's goes first.
- **Linux:** your distribution's Bash is almost certainly 5 already (Ubuntu 24.04 ships 5.2). Install the other two: `sudo apt-get install shellcheck jq` on Debian or Ubuntu.
- **Windows:** use WSL with Ubuntu, then follow the Linux line.

**Done when:** these print Bash 5 or newer, a ShellCheck version and a jq version, then `87 passed, 0 failed`:

```bash
bash --version | head -n 1 && shellcheck --version | sed -n 2p && jq --version
cd ~/code/FDE/toolkit-bash && ./run-tests.sh --solutions | tail -n 1
```

## The nine modules

Each module sits in one week of the course, as a **Bash track** step on that week's page, and its examples use what you're building that week. It's a separate track, so it can move a week or two later without breaking anything.

| Module | Week | You'll learn | Exercise (tests) |
|---|---|---|---|
| [B1. The terminal, files and help](b1-terminal-files-help.md) | 1 | Paths, moving around, looking at files, finding things, reading help | `01_explore` (7) |
| [B2. Pipes, redirection and the text tools](b2-pipes-redirection.md) | 2 | Standard input, output and error, `>`, `\|`, and `grep`, `cut`, `sort`, `uniq`, `head`, `wc` | `02_triage` (5) |
| [B3. Variables, quoting and expansion](b3-variables-quoting.md) | 3 | Why unquoted variables break, `"$@"`, `${var%.*}` and friends, `printf` | `03_names` (12) |
| [B4. Tests, branches, loops and exit status](b4-tests-loops-exit-status.md) | 4 | Exit status as the contract with CI, `if`, `[[ ]]`, `case`, `while read`, arithmetic | `04_gate` (12) |
| [B5. Functions, arguments and scripts others can use](b5-functions-arguments.md) | 6 | Script layout, functions and `local`, arrays, `getopts`, help text, standard error | `05_envcheck` (9) |
| [B6. Data on the command line: grep, sed, awk and jq](b6-data-tools.md) | 7 | Regular expressions, `sed`, `awk` on CSV, `jq` on JSON lines, locale traps | `06_report` (10) |
| [B7. Production scripts: fail safely, clean up, retry](b7-production-scripts.md) | 9 | Strict mode and its limits, `trap`, temporary files, atomic writes, retries, idempotence, ShellCheck | `07_fetch` (12) |
| [B8. Processes, parallel jobs and portability](b8-processes-portability.md) | 10 | Background jobs, `wait`, signals, `xargs -P`, Linux versus macOS, when to switch to Python | `08_batch` (7) |
| [B9. Capstone: a preflight check for customer environments](b9-capstone-preflight.md) | 13 | Putting it together: a tested, linted script in your starter kit, checked in CI | `09_preflight` (13) |

**Already know some Bash?** Start each module with its [self-check](#how-each-module-works) and its exercise. If you get 5 of 5 and the tests pass without help, skip the lesson and move on. Answering before you read is [retrieval practice](../how-this-course-teaches.md#1-retrieval-practice-answer-before-you-look), so the attempt isn't wasted even when you get something wrong.

## How each module works

Every module page has the same parts, in the same order as the rest of the course:

1. **Lesson:** short sections, each with a worked example you can paste into a terminal. Type them, don't just read them.
2. **Try it:** a few small tasks to do in a terminal before the exercise.
3. **Exercise:** a script to write in [`toolkit-bash/exercises/`](../../toolkit-bash/exercises/). Each one starts as a stub with the requirements in its header comment, and its tests fail until your script is right. Run one exercise's tests with `./run-tests.sh 04_gate` from `toolkit-bash/`. When they pass, open its `solution.sh` and note one difference from yours in your field notes.
4. **Self-check:** five questions, answers folded away. From B2 on, the last question reviews an earlier module, which is [spaced review](../how-this-course-teaches.md#2-spaced-review).
5. **Sources:** where the facts on the page come from.

This is the course's usual pattern: [worked examples, then a problem of your own](../how-this-course-teaches.md#3-worked-examples-then-a-problem-of-your-own), [tests that say exactly what's wrong](../how-this-course-teaches.md#5-practice-with-fast-specific-feedback), and self-checks that ask [why, not just what](../how-this-course-teaches.md#4-deep-explanatory-questions).

## Linux and macOS

Customer machines are mostly Linux; your laptop may be a Mac. Where a command behaves differently, the lesson has a **Linux and macOS** note. The exercises only use what works on both, and the course's CI runs the tests on both. The short list of differences that bite most often is in [B8](b8-processes-portability.md#linux-and-macos-the-differences-that-bite).

## Main references

You don't need to read these front to back. Each module links the sections it uses.

- [The GNU Bash manual](https://www.gnu.org/software/bash/manual/bash.html), the authority on what Bash does.
- [BashGuide](https://mywiki.wooledge.org/BashGuide), [BashFAQ](https://mywiki.wooledge.org/BashFAQ) and [BashPitfalls](https://mywiki.wooledge.org/BashPitfalls), a community wiki that's the standard place to check Bash advice.
- [ShellCheck's wiki](https://www.shellcheck.net/wiki/): every warning has a page that explains it.
- [The POSIX shell and utilities standard](https://pubs.opengroup.org/onlinepubs/9799919799/), for what's portable across systems.
- [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html), one team's rules for shell in production.
- [The jq manual](https://jqlang.org/manual/).
