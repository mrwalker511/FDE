# Week 11: Shipping with an eval gate

*[Course home](README.md) · Unit 4: Ship and prove it · Mon, Mar 8 to Sun, Mar 14 · Previous: [Week 10](week-10.md) · Next: [Week 12](week-12.md)*

## This week

You take the patient summaries from week 8 out of your laptop and into a managed cloud service, with secrets in a secrets manager and an eval gate that stops a worse prompt from merging. It's the one-week version of project 6; the full version, with infrastructure as code, dashboards and a game day, comes after week 12. This is one of the fullest weeks.

By Sunday you'll have:

- A multi-stage Docker image that runs locally with Postgres.
- One deploy to a managed container service, with managed Postgres and a secrets manager.
- An eval gate in CI, and proof that it blocks a worse prompt.
- A demo recording, the cost written down, and the stack torn down.

## Lesson: what "in production" means for an LLM system

### Four things a deploy has to answer

An FDE's system is "in production" when it runs in the customer's environment and someone else can operate it. For a first deploy, that means answering four questions:

1. **What runs?** A container image, built the same way every time.
2. **Where do secrets live?** In a secrets manager, injected at runtime, never in the image or the repo.
3. **How do we know a change is safe?** Tests and an eval gate run before anything merges or deploys.
4. **How do we undo it?** Roll back to the previous image with one command.

### Multi-stage images

A multi-stage Dockerfile builds in one stage, with the compilers and package tools it needs, and copies only the finished environment into a small runtime stage. The image is smaller, has fewer things an attacker can use, and runs as a non-root user. The toolkit's [Dockerfile](../toolkit/deploy/Dockerfile) is a working pattern: a `build` stage that runs `uv sync --frozen`, then a `runtime` stage that copies the virtual environment, creates an unprivileged `app` user, and starts the server. It also says, in its header, that secrets come from the runtime, never from the file or the image.

### The eval gate

Unit tests catch broken code. They don't catch a prompt change that makes summaries worse, because nothing crashes. An **eval gate** runs your eval suite on every pull request and fails the build when the score drops below a threshold. The toolkit's [workflow](../.github/workflows/toolkit.yml) shows the shape: a check job (lint, types, tests), then an eval job that runs `make eval`, posts the results table to the run summary, and keeps the trace as an artifact.

Two practical points:

- **Pick the threshold from your numbers.** Set it a little below your current held-out score, so normal variation doesn't block every change but a real regression does.
- **If CI can't run on your account** (a billing or spending limit blocks GitHub Actions), run the same command by hand before every merge and say so in the README. The gate is the command, not the CI service.

### Cost and teardown

Managed databases and always-on containers bill by the hour whether anyone uses them. Note what the deploy cost for the week, record the demo, and delete the resources the same day. The toolkit's deploy script deploys to Cloud Run without public access and supports `--dry-run`, and its README says to delete the service when the demo is over.

### Worked example: proving the gate works

A gate you've never seen fail is a gate you hope works. Prove it:

1. On a branch, make the prompt worse on purpose. For example, delete the instruction to cite a source ID on every line.
2. Open a pull request. The eval job runs, the citation check drops from 100% to, say, 41%, and the pass rate falls below the threshold.
3. The job exits non-zero and the pull request shows a failed check. Take a screenshot of the failure and the results table for the README.
4. Close the pull request without merging.

Now the readout from week 8 can honestly say: "A change that weakens citations can't reach production."

And the rollback, written down before you need it. For Cloud Run, traffic can be sent back to the previous revision; for any container service, the idea is the same: redeploy the last known good image tag. Write the exact command in the README, and run it once while the stack is up.

## Build

Project page: [6. Production deploy](../projects/06-patient-summaries-production/README.md), one-week version

- [ ] Build a multi-stage Docker image that runs locally with Postgres.
- [ ] Deploy to one managed container service with managed Postgres and a secrets manager.
- [ ] Add the eval gate to CI, and show that a worse prompt in a pull request is blocked.
- [ ] Record a demo, note the cost, and tear the stack down.

Reuse the toolkit's [Dockerfile](../toolkit/deploy/Dockerfile), [deploy script](../toolkit/deploy/deploy-cloud-run.sh) and [workflow](../.github/workflows/toolkit.yml).

## At work

Record the deployment's final eval score, against the same eval set version as the week 5 baseline.

## Practice rep

[Role-play 5: the CFO readout](../interview-prep/role-plays/scenarios.md#5-the-cfo-readout), as practice for your readout at work next week. Story bank: your deploy story, and a failure story from your field notes.

## Self-check

1. Why does a multi-stage image matter for a customer deploy?

    <details><summary>Answer</summary>

    The runtime image holds only what's needed to run, so it's smaller and has less for an attacker to use, and it runs as a non-root user. The build tools stay in the build stage.

    </details>

2. Where should the Claude API key live in this deploy?

    <details><summary>Answer</summary>

    In the cloud's secrets manager, injected into the container at runtime. Never in the Dockerfile, the image, or the repo.

    </details>

3. Your held-out pass rate is 91%. Where would you set the gate's threshold, and why?

    <details><summary>Answer</summary>

    A little below, such as 88%, so normal run-to-run variation doesn't block every change but a real regression does. Revisit it when the score moves.

    </details>

4. How do you know your eval gate works?

    <details><summary>Answer</summary>

    Make a deliberately worse change in a pull request and watch the gate fail it. A gate you've never seen fail is untested.

    </details>

5. GitHub Actions won't run on your account. Do you still have an eval gate?

    <details><summary>Answer</summary>

    Yes, if you run the same eval command by hand before every merge and record the result. The gate is the command and the rule; CI only automates it. Say so in the README.

    </details>

## Done when

- The image runs locally with Postgres, and the cloud deploy answered real requests.
- A pull request with a worse prompt was blocked, with a screenshot in the README.
- The demo is recorded, the week's cost is in the README, and nothing is still running.

Next: [Week 12: publish and prove it](week-12.md)
