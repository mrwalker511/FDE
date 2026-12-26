# Forward Deployed Engineer: the 12-week course

A hands-on course for becoming a forward deployed engineer (FDE): an engineer who works with a customer, finds their real problem, and ships an AI system that solves it. Over 12 weeks, about 10 hours a week, you build six projects on synthetic healthcare data and finish with four public repos, three write-ups and a mock interview loop.

## Start here (about 1 hour)

Do these six steps once, before Monday, Dec 28, 2026. Tick each box when its **Done when** line is true.

- [ ] **1. Install the tools** (15 min)  
  You need Git, [uv](https://docs.astral.sh/uv/) (runs Python and installs packages), Docker, and make. On a Mac:

  ```bash
  brew install git uv
  ```

  Then install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and open it once. On Windows or Linux, follow the install page for each tool.  
  **Done when:** all three of these print a version or a hello message, with no errors:

  ```bash
  git --version && uv --version && docker run --rm hello-world
  ```

- [ ] **2. Get this repo** (5 min)

  ```bash
  mkdir -p ~/code && cd ~/code
  git clone https://github.com/mrwalker511/FDE.git && cd FDE
  ```

  **Done when:** `ls` shows `course`, `docs`, `projects`, `toolkit`, `discovery` and `interview-prep`.

- [ ] **3. Check that everything runs** (10 min)

  ```bash
  cd ~/code/FDE/toolkit && make install && make check && make eval
  ```

  **Done when:** you see `54 passed` and then a pass rate with `(PASS)`.

- [ ] **4. Get Mython, your Python toolkit** (10 min)

  ```bash
  cd ~/code && git clone https://github.com/mrwalker511/Mython.git
  cd Mython && make dev && make check
  ```

  **Done when:** the command finishes. If any tests fail, write down which ones; week 1 starts by recording them.

- [ ] **5. Make your notes folder** (5 min)

  ```bash
  mkdir -p ~/fde-notes && touch ~/fde-notes/field-notes.md
  ```

  Keep these notes private and out of every repo.  
  **Done when:** the folder exists.

- [ ] **6. Block your calendar** (15 min)  
  For all 12 weeks: two weeknight sessions of 2 hours, one weekend block of 6 hours, and 15 minutes on Friday. Add the three checkpoints: Sun, Jan 24; Sun, Feb 21; Sun, Mar 21.  
  **Done when:** the blocks are on your calendar.

**Then, on Monday, Dec 28:** open [Week 1](course/week-01.md) and do step 1.

Stuck on setup? [Setup details](course/00-before-you-start.md) covers accounts, versions, costs and what to do if GitHub's automatic checks don't run.

## Every week after that

1. **Monday:** open that week's page from the table below.
2. **During the week:** do its numbered steps in order. Each has a time and a **Done when** line.
3. **Friday:** do the week's last step: the self-check, one field note, and tick the boxes.
4. **Next Monday:** click **Next** at the bottom of the page.

| Week | Starts | You'll finish with |
|---|---|---|
| [1](course/week-01.md) | Dec 28 | A self-assessment, and a written guide to how Mython works |
| [2](course/week-02.md) | Jan 4 | Mython calling Claude, installable by a teammate, with a release |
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

## What's in this repo

You don't need to read these folders front to back. Each week's steps link to the exact page you need.

| Folder | What it is |
|---|---|
| [course/](course/README.md) | Setup details, the 12 weekly pages, and a [glossary](course/glossary.md) of every term |
| [docs/](docs/3-month-plan.md) | The [syllabus](docs/3-month-plan.md) (all 12 weeks on one page) and the long-term [FDE plan](docs/fde-plan.md) (skills map and self-assessment) |
| [projects/](projects/README.md) | The full spec for each of the seven practice projects |
| [toolkit/](toolkit/README.md) | Tested starter code you copy: eval harness, Claude client, MCP server, Docker and deploy |
| [discovery/](discovery/README.md) | Guides and templates for the customer work at your job |
| [interview-prep/](interview-prep/README.md) | Interview practice, one 90-minute exercise a week |

<details>
<summary><strong>About the course:</strong> who it's for, what you'll learn, time, and rules</summary>

### Who it's for

- You work with customers or stakeholders and want to move into an FDE role.
- You can read and write Python and SQL, and you're comfortable in a terminal and with Git. You don't need experience shipping AI systems.
- You have about 10 hours a week for 12 weeks, plus about 90 minutes a week if you're preparing for interviews.

The course was written for one learner with a healthcare background and a job that includes a real deployment, so some pages speak to "you" directly.

### What you'll be able to do

1. **Run discovery:** turn a vague customer request into a signed, measurable scope.
2. **Prove an AI system works:** find how it fails, write pass or fail checks, and check an AI grader against your own judgment.
3. **Build tools and agents:** an MCP server, and a SQL agent that refuses what it can't answer.
4. **Work with clinical data safely:** summaries that cite their sources, with access control and an audit log.
5. **Ship it:** a cloud deploy with an automatic check that blocks a worse prompt.
6. **Tell the story:** an exec readout, public write-ups with numbers, and a two-minute interview story per project.

### Time

- About 10 hours a week. The lesson and self-check take about 40 minutes of that.
- About 90 minutes more for interview practice, or 45 on the lighter option in the [schedule](interview-prep/schedule.md).
- Weeks 4, 8 and 11 are the fullest. If a week runs over, drop polish first, then the size of the test set, but never the test itself.

### Rules

- Data is synthetic or public. Keep employer and customer data, code and prompts out of every repo.
- Every project ends with a baseline, a final score and a results table.
- Use AI to build and to run mock interviews, never to answer a real interview or take-home unless the company allows it.
- Nothing here is for clinical use.

### About Mython

Mython, the Python toolkit in weeks 1 to 4, lives in its own repo. It already has config, logging, an LLM client, an evals module and more, so the course hardens it and extends its evals rather than building it from scratch.

</details>
