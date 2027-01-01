# Forward Deployed Engineer: the 18-week course

A hands-on course for becoming a forward deployed engineer (FDE): an engineer who works with a customer, finds their real problem, and ships an AI system that solves it. Over the first 12 weeks you build six projects on synthetic healthcare data, in Python with a TypeScript track alongside, and finish with four public repos, three write-ups and a mock interview loop. Weeks 13 to 18 then go deeper on six skills FDE teams expect: SQL, healthcare data standards, retrieval, cloud infrastructure, auth and security, and observability. A Bash track runs alongside, from your first command to tested shell scripts you'd run on a customer's machine. Go at your own pace: there are no time limits, and the order of the steps matters more than the calendar.

## Start here

Do these six steps once, before Monday, Dec 28, 2026. Tick each box when its **Done when** line is true.

- [ ] **1. Install the tools** (short)  
  You need Git, [uv](https://docs.astral.sh/uv/) (runs Python and installs packages), Docker, make, and Node.js 26 with npm (runs TypeScript and installs its packages). On a Mac:

  ```bash
  brew install git uv bash shellcheck jq
  ```

  The last three are for the [Bash track](course/bash/README.md): Bash 5 (macOS keeps an old Bash 3.2), [ShellCheck](https://www.shellcheck.net/) and jq. Open a new terminal after installing them. On Debian or Ubuntu, Bash 5 is already there: `sudo apt-get install shellcheck jq`.

  Install Node.js 26, the newest LTS release, from the [official download page](https://nodejs.org/en/download); npm comes with it.

  Then install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and open it once. On Windows or Linux, follow the install page for each tool.  
  **Done when:** all of these print a version or a hello message, with no errors, and `node --version` starts with `v26`:

  ```bash
  git --version && uv --version && node --version && npm --version && docker run --rm hello-world
  bash --version | head -n 1 && shellcheck --version | sed -n 2p && jq --version
  ```

  The `bash` line should say version 5 or newer.

  If you use a Node version manager such as nvm, `nvm install 26` works too; each TypeScript folder has a `.nvmrc` that says `26`.

- [ ] **2. Get this repo** (short)

  ```bash
  mkdir -p ~/code && cd ~/code
  git clone https://github.com/mrwalker511/FDE.git && cd FDE
  ```

  **Done when:** `ls` shows `course`, `docs`, `projects`, `toolkit`, `toolkit-ts`, `toolkit-bash`, `discovery` and `interview-prep`.

- [ ] **3. Check that the Python toolkit runs** (short)

  ```bash
  cd ~/code/FDE/toolkit && make install && make check && make eval
  ```

  **Done when:** you see `54 passed` and then a pass rate with `(PASS)`.

- [ ] **4. Check that the TypeScript toolkit runs** (short)

  ```bash
  cd ~/code/FDE/toolkit-ts && npm ci && npm run check && npm run eval
  cd ~/code/FDE/interview-prep/coding-ts && npm ci && npm run test:solutions
  ```

  `npm ci` installs exactly the versions in `package-lock.json`.  
  **Done when:** the toolkit's tests pass, its eval prints `93.8% (15/16) (PASS)`, the same as the Python one, and the drills print `49 passed`.

- [ ] **5. Make your notes folder** (short)

  ```bash
  mkdir -p ~/fde-notes/kestrel && touch ~/fde-notes/field-notes.md
  ```

  Keep these notes private and out of every repo.  
  **Done when:** the folder exists.

- [ ] **6. Plan your weeks** (short)  
  Put regular time for the course on your calendar, whatever fits your life. A week has a lesson, a few builds, one practice engagement step and a short wrap-up; plan more time for the steps tagged long. Add the four checkpoints: Sun, Jan 24; Sun, Feb 21; Sun, Mar 21; Sun, May 2. They're for re-scoring, not deadlines: move them if a week takes longer.  
  **Done when:** the time and checkpoints are on your calendar.

**Then, on Monday, Dec 28:** open [Week 1](course/week-01.md) and do step 1.

Stuck on setup? [Setup details](course/00-before-you-start.md) covers accounts, versions, costs and what to do if GitHub's automatic checks don't run.

## Every week after that

1. **Monday:** open that week's page from the table below.
2. **During the week:** do its numbered steps in order, including the TypeScript track block when the week has one. Each step is tagged short, medium or long and has a **Done when** line.
3. **At the end:** do the wrap-up step: the self-check, one field note, a spaced-review question from earlier weeks, and tick the boxes.
4. **Then:** click **Next** at the bottom of the page. Start the next week when this one is done, not when the calendar says so.

| Week | Starts | You'll finish with |
|---|---|---|
| [1](course/week-01.md) | Dec 28 | A self-assessment, and a written guide to how the course toolkit works |
| [2](course/week-02.md) | Jan 4 | Your own starter kit, with settings and logs you wrote, installable by a teammate, with a release |
| [3](course/week-03.md) | Jan 11 | 100 labeled denial letters and a list of how the classifier fails |
| [4](course/week-04.md) | Jan 18 | A before-and-after score you can prove |
| [5](course/week-05.md) | Jan 25 | An MCP server that lets Claude look up providers |
| [6](course/week-06.md) | Feb 1 | Synthetic patient data in Postgres, and the right answers in SQL |
| [7](course/week-07.md) | Feb 8 | Patient summaries that cite their sources, with a baseline score |
| [8](course/week-08.md) | Feb 15 | Finished summaries with access control and an exec readout |
| [9](course/week-09.md) | Feb 22 | Claims data, 40 test questions and a baseline to beat |
| [10](course/week-10.md) | Mar 1 | A SQL agent that beats the baseline and can't write data |
| [11](course/week-11.md) | Mar 8 | A cloud deploy with an automatic quality gate |
| [12](course/week-12.md) | Mar 15 | Four finished repos, three write-ups, a mock interview loop |
| [13](course/week-13.md) | Mar 22 | Window functions, query plans, and a faster claims agent |
| [14](course/week-14.md) | Mar 29 | An 835 parser that checks balancing, and remittances in the claims agent |
| [15](course/week-15.md) | Apr 5 | Hybrid search over payer policies, measured on questions you labeled |
| [16](course/week-16.md) | Apr 12 | The deploy as tested Terraform, with least-privilege access |
| [17](course/week-17.md) | Apr 19 | The MCP server behind token checks, with an audit log and a threat model |
| [18](course/week-18.md) | Apr 26 | Traces with cost and latency per request, and a target you can report |

## What's in this repo

You don't need to read these folders front to back. Each week's steps link to the exact page you need.

| Folder | What it is |
|---|---|
| [course/](course/README.md) | Setup details, the 18 weekly pages, the [TypeScript track](course/typescript/README.md), the [Bash track](course/bash/README.md), [how the course teaches](course/how-this-course-teaches.md), and a [glossary](course/glossary.md) of every term |
| [docs/](docs/3-month-plan.md) | The [syllabus](docs/3-month-plan.md) (all 18 weeks on one page) and the long-term [FDE plan](docs/fde-plan.md) (skills map and self-assessment) |
| [projects/](projects/README.md) | The full spec for each of the seven practice projects |
| [toolkit/](toolkit/README.md) | Tested Python starter code you copy into your own starter kit: eval harness, Claude client, MCP server, Docker, a deploy script and Terraform module, and the [exercises](toolkit/exercises/README.md) for weeks 2 to 4 |
| [toolkit-ts/](toolkit-ts/README.md) | The same in TypeScript, plus a small demo front end, token checks for the MCP server, and tracing |
| [toolkit-bash/](toolkit-bash/README.md) | The Bash track's exercises and tests, a safe download script, a preflight check for customer machines, and a template for production scripts |
| [discovery/](discovery/README.md) | Guides, templates and the Kestrel Valley Health practice engagement for the customer half of the job |
| [interview-prep/](interview-prep/README.md) | Interview practice, one exercise a week, with [Python](interview-prep/coding/README.md) and [TypeScript](interview-prep/coding-ts/README.md) coding drills |

<details>
<summary><strong>About the course:</strong> who it's for, what you'll learn, pace, and rules</summary>

### Who it's for

- You work with customers or stakeholders and want to move into an FDE role.
- You can read and write Python and SQL, and you use Git. You don't need experience shipping AI systems, or any TypeScript: the track starts from Python. If the terminal is new to you, do the Bash track's [first module](course/bash/b1-terminal-files-help.md) before week 1.

Everything runs from this repo and public tools: the data is synthetic or public, and the customer work is a role-played engagement with a fictional health system. The projects use healthcare data, and the course teaches the healthcare terms as they come up, so no healthcare background is needed.

### What you'll be able to do

1. **Run discovery:** turn a vague customer request into a signed, measurable scope.
2. **Prove an AI system works:** find how it fails, write pass or fail checks, and check an AI grader against your own judgment.
3. **Build tools and agents:** an MCP server, and a SQL agent that refuses what it can't answer.
4. **Work with clinical data safely:** summaries that cite their sources, with access control and an audit log.
5. **Ship it:** a cloud deploy with an automatic check that blocks a worse prompt.
6. **Tell the story:** an exec readout, public write-ups with numbers, and a two-minute interview story per project.
7. **Work in TypeScript too:** a typed Claude client, an eval gate that agrees with the Python one, an MCP server and a review screen a clinician can use.
8. **Go deeper where FDE teams look:** window functions and query plans, X12 and FHIR, measured retrieval, Terraform with least privilege, token checks and audit logs, and traces with cost per request.
9. **Script a customer's machine safely:** Bash that quotes correctly, fails loudly, cleans up, retries, runs in parallel, works on Linux and macOS, passes ShellCheck and has tests.

### Pace

- There are no time limits. Each step is tagged short, medium or long so you can plan, and a week takes as long as it takes.
- Weeks 4, 5, 8 and 11 have the most steps. If you fall behind the dates, drop polish first, then the size of the test set, but never the test itself.
- The course's methods (self-checks, spaced review, worked examples, practice with tests) are chosen for their research support; [how this course teaches](course/how-this-course-teaches.md) gives the sources.

### Rules

- Data is synthetic or public. Keep employer and customer data, code and prompts out of every repo.
- Every project ends with a baseline, a final score and a results table.
- Use AI to build and to run mock interviews, never to answer a real interview or take-home unless the company allows it.
- Nothing here is for clinical use.

### How the projects connect

In week 2 you copy the course [toolkit](toolkit/README.md) into a repo of your own, `fde-starter`, and add layered settings and structured logs you wrote yourself. Every project after that starts from your kit with its `new-engagement.sh` script, and anything you reuse twice goes back into the kit, so by week 12 it's a starter kit shaped by real work.

</details>
