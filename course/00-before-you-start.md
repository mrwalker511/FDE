# Setup details

*[Course home](README.md) · The setup steps are in the [README](../README.md#start-here-about-1-hour) · Next: [Week 1](week-01.md)*

The six setup steps live in the [README](../README.md#start-here-about-1-hour). This page answers the questions they raise.

## Accounts you'll need, and when

| Account | Used for | First needed |
|---|---|---|
| GitHub | Your project repos, and Mython's | Week 1 |
| Claude API (Claude Console) | Real model calls in your projects | Week 2 |
| Claude Desktop | Running your MCP server in a real app | Week 5 |
| One cloud provider (the toolkit's script uses Google Cloud Run) | The week 11 deploy | Week 11 |

Every test in this repo runs without an API key, so you can start before your API account is ready.

## Tool versions

| Tool | Version | Check with |
|---|---|---|
| Git | Any recent | `git --version` |
| uv | Any recent | `uv --version` |
| Python | 3.12 or newer (Mython needs 3.12; uv installs it for you) | `uv python list` |
| Docker | Any recent | `docker run --rm hello-world` |
| make | Any | `make --version` |

On Windows, `make` isn't installed by default. Mython's README gives the uv commands that do the same thing.

You'll add Postgres (in Docker) and Synthea in week 6, and DuckDB in week 9. Those weeks' steps include the commands.

## The folders the course assumes

| Folder | What's in it | Made in |
|---|---|---|
| `~/code/FDE` | This repo | README step 2 |
| `~/code/Mython` | Mython, for reading and running | README step 4 |
| `~/code/mython-fresh` | A clean clone for the week 1 baseline and your week 2 changes | Week 1, step 4 |
| `~/code/denials_eval`, `~/code/provider-lookup`, `~/code/patient_summaries`, `~/code/claims-agent` | One repo per project | Weeks 3, 5, 6 and 9 |
| `~/fde-notes` | Your private notes: self-assessment, field notes, baselines | README step 5 |

## If something fails

- **`make check` fails in the toolkit:** run `uv --version` and `uv python list` first. Most failures are a missing Python version, which `uv python install 3.13` fixes.
- **`docker run hello-world` fails:** open Docker Desktop and wait until it says it's running, then try again.
- **Mython's `make check` has failures:** that's fine for now. Write them down; week 1, step 4 records them as your baseline.

## GitHub's automatic checks

GitHub Actions won't run on an account whose billing or spending limit blocks it. If your workflows never start, run `make check` by hand before every merge. In this course, "checks pass" means "`make check` passes on a fresh clone".

## Spending

Model calls and cloud services cost money. Before week 2, decide on a monthly budget for API calls and check the cost your runs print each week. Tear down cloud resources the day you finish with them; week 11's steps include the teardown.

## How a week page is laid out

1. **Goal and time:** what you'll finish, and the hours.
2. **Steps:** numbered, in order, grouped into weeknight 1, weeknight 2, the weekend, at work, Friday, and an optional interview rep. Each step has a time and a **Done when** line.
3. **Lesson:** the background for the week, with a worked example. Step 1 always says to read it.
4. **Self-check:** five questions with answers you reveal after trying. Friday's step uses it.

Next: [Week 1](week-01.md)
