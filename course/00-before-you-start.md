# Setup details

*[Course home](README.md) · The setup steps are in the [README](../README.md#start-here) · Next: [Week 1](week-01.md)*

The six setup steps live in the [README](../README.md#start-here). This page answers the questions they raise.

## Accounts you'll need, and when

| Account | Used for | First needed |
|---|---|---|
| GitHub | Your starter kit and project repos | Week 2 |
| Claude API (Claude Console) | Real model calls in your projects | Week 2 |
| Claude Desktop | Running your MCP server in a real app | Week 5 |
| One cloud provider (the toolkit's script uses Google Cloud Run) | The week 11 deploy, and the Terraform version in week 16 | Week 11 |
| An embedding provider, optional (Anthropic points to Voyage AI) | Vector search in week 15; a local open model works instead | Week 15 |

Every test in this repo runs without an API key, so you can start before your API account is ready.

## Tool versions

| Tool | Version | Check with |
|---|---|---|
| Git | Any recent | `git --version` |
| uv | Any recent | `uv --version` |
| Python | 3.11 or newer (uv installs it for you) | `uv python list` |
| Docker | Any recent | `docker run --rm hello-world` |
| make | Any | `make --version` |
| Node.js | 26, the newest LTS line (24.12 or newer works) | `node --version` |
| npm | The one that comes with Node | `npm --version` |
| Bash | 5 or newer, for the Bash track (macOS's `/bin/bash` is 3.2; install Bash 5 with Homebrew) | `bash --version` |
| ShellCheck | Any recent, for the Bash track | `shellcheck --version` |
| jq | 1.6 or newer, for the Bash track | `jq --version` |

On Windows, `make` isn't installed by default. Each target in `toolkit/Makefile` is one or two `uv run` commands you can type instead.

Node 26 is an LTS release, the kind Node.js says to use in production ([Node.js releases](https://nodejs.org/en/about/previous-releases)); the TypeScript code needs 24.12 or newer because that's when running `.ts` files directly became stable ([Running TypeScript natively](https://nodejs.org/api/typescript.html)). Each TypeScript folder has a `.nvmrc` that says `26`, so a version manager such as nvm or fnm picks it up.

You'll add Postgres (in Docker) and Synthea in week 6, DuckDB in week 9, and Terraform 1.7 or newer in week 16. Those weeks' steps include the commands.

## The folders the course assumes

| Folder | What's in it | Made in |
|---|---|---|
| `~/code/FDE` | This repo | README step 2 |
| `~/code/toolkit-fresh` | A clean copy of the toolkit for the week 1 baseline | Week 1, step 4 |
| `~/code/fde-starter` | Your starter kit, copied from the toolkit; every project starts from it | Week 2, step 3 |
| `~/code/denials_eval`, `~/code/provider-lookup`, `~/code/patient_summaries`, `~/code/claims-agent`, `~/code/policy_search` | One repo per project | Weeks 3, 5, 6, 9 and 15 |
| `ts/` inside `denials_eval` and `provider-lookup`, `review/` inside `patient_summaries` | The TypeScript track's code, in the project it belongs to | Weeks 4, 5 and 8 |
| `~/fde-notes` | Your private notes: self-assessment, field notes, baselines, and the practice engagement in `kestrel/` | README step 5 |

## If something fails

- **`make check` fails in the toolkit:** run `uv --version` and `uv python list` first. Most failures are a missing Python version, which `uv python install 3.13` fixes.
- **`docker run hello-world` fails:** open Docker Desktop and wait until it says it's running, then try again.
- **`npm ci` fails:** check `node --version` is 24.12 or newer, and that you ran it in a folder with a `package-lock.json` (`toolkit-ts` or `interview-prep/coding-ts`).
- **`run-tests.sh` says it needs Bash 5:** on a Mac, run `brew install bash`, open a new terminal, and check that `bash --version` says 5 or newer. If it still says 3.2, Homebrew's folder isn't first on your `PATH`: follow the lines `brew` printed when it was installed.
- **An exercise's tests fail before you've started:** that's expected. Each stub raises `NotImplementedError` until you write the code (in the Bash track, each stub prints "not written yet"); `make exercises` in `toolkit/`, or `./run-tests.sh --solutions` in `toolkit-bash/`, runs the reference answers to show the tests themselves pass.

## GitHub's automatic checks

GitHub Actions won't run on an account whose billing or spending limit blocks it. If your workflows never start, run `make check` by hand before every merge. In this course, "checks pass" means "`make check` (or `npm run check` for TypeScript) passes on a fresh clone".

## Spending

Model calls and cloud services cost money. Before week 2, decide on a monthly budget for API calls and check the cost your runs print each week. Tear down cloud resources the day you finish with them; weeks 11 and 16 include the teardown. Weeks 15 and 18 make a few small billed calls, and say so in the step.

## How a week page is laid out

1. **Goal and pace:** what you'll finish. There's no time limit; take as long as the week needs.
2. **Steps:** numbered, in order, grouped into parts 1 to 3, the TypeScript track (in most weeks), the practice engagement, the wrap-up, an optional interview rep, and in nine weeks a Bash track step at the end. Each step is tagged short, medium or long, so you can plan, and has a **Done when** line.
3. **Lesson:** the background for the week, with a worked example. Step 1 always says to read it.
4. **Self-check:** five questions with answers you reveal after trying. The wrap-up step uses it, plus one question each from earlier weeks, for [spaced review](how-this-course-teaches.md#2-spaced-review).

Next: [Week 1](week-01.md)
