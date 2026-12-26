# Before you start

*[Course home](README.md) · About 1 hour, before Monday, Dec 28 · Next: [Week 1](week-01.md)*

This page gets your machine, accounts and habits ready so week 1 starts with real work instead of installs. Do it in one sitting.

## What you'll have at the end

- Every tool the course uses, installed and checked.
- The toolkit's and the coding set's tests passing on your machine, which proves your setup works.
- A place for your field notes and a 15-minute Friday review on your calendar.

## 1. Accounts

| Account | Why | When you first need it |
|---|---|---|
| GitHub | Your project repos, and Mython's | Week 1 |
| Claude API (Claude Console) | Real model calls in your projects and evals | Week 2 |
| Claude Desktop or Claude Code | Running your MCP server in a real client | Week 5 |
| One cloud provider (the toolkit's script targets Google Cloud Run) | The week 11 deploy | Week 11 |

Every test in this repo runs without an API key, so you can start before the API account is ready.

**Spending:** model calls and cloud services cost money. Decide on a monthly budget before week 2, read the cost column your eval runs print, and tear down cloud resources the day you finish with them (week 11 says so again).

## 2. Tools

Install these, then check each version.

| Tool | Version | Check with |
|---|---|---|
| Git | any recent | `git --version` |
| [uv](https://docs.astral.sh/uv/) | any recent | `uv --version` |
| Python | 3.12 or newer (Mython needs 3.12; the toolkit needs 3.11) | `uv python list` |
| Docker | any recent | `docker run --rm hello-world` |
| make | any | `make --version` (on Windows, use the uv commands in Mython's README) |

You'll add Postgres (in Docker, week 6), DuckDB (week 9) and Synthea (week 6) when the lessons ask for them.

## 3. Prove your setup works

Run these from the root of this repo. All three should pass.

```bash
# The toolkit: lint, strict types, and 54 tests with a coverage floor
cd toolkit && make install && make check && cd ..

# The interview coding set, against the reference answers
cd interview-prep/coding && uv run --with pytest pytest --solutions -q && cd ../..

# The toolkit's eval gate on the denial-letter example (passes at 80%)
cd toolkit && make eval && cd ..
```

Then clone Mython next to this repo and check it the same way:

```bash
git clone https://github.com/mrwalker511/Mython.git
cd Mython && make dev && make check
```

If anything fails, fix it now or write it down; week 1 starts by recording Mython's baseline anyway.

**About CI:** GitHub Actions won't run on an account whose billing or spending limit blocks it. If your workflows never start, run `make check` by hand before every merge, and treat "checks green" in this course as "`make check` passes on a fresh clone".

## 4. How to read a lesson page

Every weekly lesson has the same parts, in the same order:

| Part | What it's for | Time |
|---|---|---|
| **This week** | The outcome, the dates, and how the 10 hours split | 1 minute |
| **Lesson** | The idea behind the week's work, in plain words, with sources | 20 to 30 minutes |
| **Worked example** | The idea applied to this week's project, step by step | Included above |
| **Build** | The week's checklist, linked to the project page | Most of the week |
| **At work** | The one line for your deployment at work, with the discovery kit page to use | Work hours |
| **Practice rep** | The interview prep rep for the week | 90 minutes, extra |
| **Self-check** | Five questions with answers you reveal after trying | 10 minutes, Friday |
| **Done when** | How you know the week is finished, and what to carry forward | Friday |

Read the lesson at the start of your first weeknight session. Try the self-check before you open each answer; if you miss two or more, reread that part of the lesson before the weekend block.

## 5. Habits to set up now

- **Field notes:** make a private notes file outside this repo. Every Friday, write three lines: what broke, what the customer (or the clinic in the project) really needed, and what you could reuse. Keep anything from your job out of public repos.
- **Friday review, 15 minutes:** tick the week's boxes, do the self-check, write the field note, and glance at the [week 12 scorecard](../docs/3-month-plan.md#where-you-are-at-week-12).
- **Calendar:** block the two weeknights and the weekend block for all 12 weeks now. Put the checkpoints on Jan 24, Feb 21 and Mar 21 in the calendar too.
- **One repo per project:** create a private repo for each project when its week starts. Make it public only after you've checked your employer's policy.

## You're ready when

- [ ] All three checks in step 3 pass, and Mython's `make check` has been run once.
- [ ] You know your monthly spending limit for API calls.
- [ ] Your field notes file exists and the Friday review is on your calendar.
- [ ] You've skimmed the [glossary](glossary.md), so terms like eval, judge, MCP and FHIR aren't new on Monday.

Next: [Week 1, Dec 28: baseline and a tour of Mython](week-01.md)
