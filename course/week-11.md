# Week 11: Shipping with an eval gate

*[Course home](README.md) · Unit 4: Ship and prove it · Mon, Mar 8 to Sun, Mar 14 · Previous: [Week 10](week-10.md) · Next: [Week 12](week-12.md)*

**Goal:** the patient summaries running in a managed cloud service, with an eval gate that blocks a worse prompt. This is one of the fullest weeks.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-what-in-production-means-for-an-llm-system) below.  
  **Done when:** you can answer the four questions every deploy has to answer.

- [ ] **2. Build the image and run it locally** (medium)  
  The project already has your kit's Dockerfile in `deploy/` (the [toolkit's](../toolkit/deploy/Dockerfile), unless you've changed it). Change its start command to your app, then:

  ```bash
  docker build -f deploy/Dockerfile -t summaries .
  # On Linux, add --add-host=host.docker.internal:host-gateway
  docker run --rm -p 8000:8000 -e DATABASE_URL="postgresql://postgres:dev@host.docker.internal:5432/postgres" -e ANTHROPIC_API_KEY summaries
  ```

  **Done when:** one summary request works against the container.

### Part 2: build

- [ ] **3. Add the eval gate** (long)  
  Copy the `eval-gate` job from the toolkit's [workflow](../.github/workflows/toolkit.yml) and point it at your eval command. Set the threshold a little below your held-out score. If GitHub Actions doesn't run on your account, run the same command before every merge and say so in the README.  
  **Done when:** the gate passes on your current code.

### Part 3: the main build

- [ ] **4. Deploy** (long)  
  One managed container service, managed Postgres, and the API key in a secrets manager. On Google Cloud, copy the toolkit's [deploy script](../toolkit/deploy/deploy-cloud-run.sh) into `deploy/`, create the secret as its header shows, and run it with `--dry-run` first. `SECRETS` mounts the key as an environment variable, pinned to a version:

  ```bash
  PROJECT_ID=your-project REGION=us-central1 SERVICE=summaries \
    SECRETS=ANTHROPIC_API_KEY=anthropic-api-key:1 deploy/deploy-cloud-run.sh --dry-run
  ```

  **Done when:** the deployed service returns a summary, and the key is nowhere in the image or repo.

- [ ] **5. Prove the gate works** (medium)  
  On a branch, delete the instruction to cite sources, open a pull request (or run the gate by hand), and screenshot the failure.  
  **Done when:** the screenshot is in the README and the branch is closed unmerged.

- [ ] **6. Record a demo and note the cost** (medium).

- [ ] **7. Tear it all down** (short)  
  Delete the service, the database and anything else billing by the hour, for example `gcloud run services delete summaries --region us-central1`.  
  **Done when:** your cloud console shows nothing running for this project.

### TypeScript track

This week's module ships the review screen next to the summaries service.

- [ ] **8. Read module TS6 and run its worked example** (medium)  
  Read [TS6: shipping TypeScript](typescript/ts6-shipping-typescript.md), and time `docker stop` on the toolkit's image with and without the `SIGTERM` handler, as its worked example shows.  
  **Done when:** you've seen the stop take under a second with the handler and about ten seconds without it.

- [ ] **9. Containerize the review screen** (medium)  
  Copy [`toolkit-ts/deploy/Dockerfile`](../toolkit-ts/deploy/Dockerfile) into `review/deploy/`, copy `web/dist` into the image, and point `CMD` at the compiled server. Handle `SIGTERM` in the server.  
  **Done when:** the container serves the page on your machine, runs as `node`, and `docker stop` returns at once with exit code 0.

- [ ] **10. Deploy it, private** (medium)  
  Copy the toolkit-ts [deploy script](../toolkit-ts/deploy/deploy-cloud-run.sh) into `review/deploy/` and run it with `SERVICE=summaries-review`, `--dry-run` first. It deploys with `--no-allow-unauthenticated`. Open it through `gcloud run services proxy summaries-review --region us-central1`, which signs requests as you.  
  **Done when:** the page works through the proxy, a plain `curl` to the service URL gets a 403, and step 7's teardown includes this service.

### Practice engagement

- [ ] **11. Write the one-page exec readout for Dana** (medium)  
  Open with the decision you want, as in [week 8](week-08.md#the-exec-readout): the slice, its one number, the eval targets, the top risks with owners, what it takes and by when, and the slices you didn't pick as the expansion story.  
  **Done when:** it fits on one page and its first sentence is the decision.

### Wrap-up

- [ ] **12. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 10](week-10.md#self-check) and [week 8](week-08.md#self-check) without looking.

### Optional: interview rep

- [ ] **13.** [Role-play 5: the CFO readout](../interview-prep/role-plays/scenarios.md#5-the-cfo-readout), as practice for next week's readout. Story bank: your deploy story, and a failure story from your field notes.

## Lesson: what "in production" means for an LLM system

*Background for the steps above. Read it in step 1.*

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

Next: [Week 12: publish and prove it](week-12.md)
