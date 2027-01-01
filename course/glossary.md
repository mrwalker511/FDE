# Glossary

*[Course home](README.md) · [Setup details](00-before-you-start.md)*

The terms this course uses, in plain words, with the week that teaches each one.

| Term | Meaning | Taught in |
|---|---|---|
| **835** | The X12 claim payment and remittance advice a payer sends after it decides a claim: what it paid, and why it adjusted the rest. | [Week 14](week-14.md) |
| **837** | The X12 claim a provider sends to a payer. | [Week 14](week-14.md) |
| **Agent** | A system where the model decides which tools to call, in a loop, until it's done. Compare *workflow*. | [Week 5](week-05.md), [week 10](week-10.md) |
| **Atomic write** | Writing a file under a temporary name in the same folder, then renaming it into place, so readers see the old version or the new one, never half of one. | [B7](bash/b7-production-scripts.md) |
| **Audience (token)** | The `aud` claim: which service a token was issued for. A server must refuse tokens issued for anyone else. | [Week 17](week-17.md) |
| **Audit log** | An append-only record of who read which data, when. Required for trust in clinical systems. | [Week 8](week-08.md), [week 17](week-17.md) |
| **Axial coding** | Grouping open-coding notes into named failure categories with counts. | [Week 3](week-03.md) |
| **BAA** | Business associate agreement: the contract a vendor must sign before it handles protected health information for a covered entity. | [Week 6](week-06.md) |
| **Balancing (835)** | The rule that charges minus payment equal the adjustments, at the service, claim and provider levels. | [Week 14](week-14.md) |
| **Baseline** | The score before you start improving. Every gain is measured against it. | [Week 4](week-04.md) |
| **Binary check** | An eval check that returns pass or fail, not a score on a scale. | [Week 4](week-04.md) |
| **BM25** | A keyword ranking formula: rare query terms count more, repeats count less and less, and long documents are penalized. | [Week 15](week-15.md) |
| **CARC** | Claim adjustment reason code: the X12 code for why part of a claim wasn't paid, such as 45 (over the fee schedule). | [Week 14](week-14.md) |
| **Citation (grounding)** | A source record ID attached to a generated line, so the line can be traced and checked. | [Week 7](week-07.md) |
| **Code check** | A binary check a program can decide, such as "the output is valid JSON." | [Week 4](week-04.md) |
| **Confusion matrix** | A table of true labels against predicted labels, showing which labels get mixed up. | [Week 4](week-04.md) |
| **Contextual retrieval** | Adding a short note on where each chunk sits in its document before indexing it, so the chunk can be found out of context. | [Week 15](week-15.md) |
| **Correlation ID** | A value attached to every log line for one request, so you can follow it across modules. | [Week 2](week-02.md) |
| **DE-SynPUF** | Synthetic Medicare claims from CMS for 2008 to 2010, used for the claims agent. | [Week 9](week-09.md) |
| **Dev set** | The cases you look at while improving a system. Compare *test set*. | [Week 3](week-03.md) |
| **Discovery** | Finding the customer's real problem by observing their work, before building. | [Week 1](week-01.md), the [discovery kit](../discovery/README.md) |
| **Discovery map** | A one-page "nouns and verbs" map of a customer's workflow, built from observation. | The [discovery kit](../discovery/templates/discovery-map.md) |
| **Discriminated union** | A TypeScript union whose members share a literal field, such as `kind`, so a check on that field tells the checker which member you have. | [TS1](typescript/ts1-for-python-developers.md) |
| **Embedding** | A list of numbers that stands for a piece of text, placed so that similar meanings land close together. | [Week 15](week-15.md) |
| **Error analysis** | Reading real outputs and categorizing failures before writing checks. | [Week 3](week-03.md) |
| **Error budget** | 100% minus the SLO: the share of requests allowed to fail before reliability work comes first. | [Week 18](week-18.md) |
| **Eval (evaluation)** | A repeatable test of an AI system's outputs, with a score you can compare over time. | [Weeks 3 and 4](week-03.md) |
| **Eval gate** | An eval run in CI that blocks a change when the score drops below a threshold. | [Week 11](week-11.md) |
| **Excessive agency** | Giving a model more functions, permissions or autonomy than it needs (OWASP LLM06). | [Week 10](week-10.md) |
| **Exit status** | The number from 0 to 255 a command ends with: 0 means success, anything else failure. It's how CI, `make` and `&&` decide whether a step worked. | [B4](bash/b4-tests-loops-exit-status.md) |
| **FDE** | Forward deployed engineer: an engineer who works inside a customer's environment to ship a system that solves their problem. | [Week 1](week-01.md) |
| **FHIR** | HL7's standard for exchanging health data as typed records called resources. | [Week 6](week-06.md) |
| **Field notes** | Your weekly three lines: what broke, what was really needed, what's reusable. | [Week 1](week-01.md) |
| **Gold question** | A test question paired with an answer you wrote and checked, such as gold SQL. | [Week 9](week-09.md) |
| **Ground truth** | The correct answer for each case, defined before measuring, such as SQL-computed active medications. | [Week 6](week-06.md) |
| **Group code (X12)** | Who carries an adjusted amount on an 835: CO (the provider writes it off), PR (the patient owes it), OA or PI. | [Week 14](week-14.md) |
| **Held-out set** | Another name for the *test set*. | [Week 3](week-03.md) |
| **Hill-climbing** | Improving one change at a time and keeping only changes that raise the dev score. | [Week 4](week-04.md) |
| **Hybrid search** | Running keyword and vector search together and fusing their rankings. | [Week 15](week-15.md) |
| **Idempotent** | Safe to run twice: running it again gives the same end state, with no errors or duplicates. | [B7](bash/b7-production-scripts.md) |
| **Infrastructure as code** | Cloud resources described in reviewable files, such as Terraform, instead of console clicks or scripts. | [Week 16](week-16.md) |
| **Ingress (Cloud Run)** | The setting for which network traffic can reach a service at all. It's checked before IAM. | [Week 16](week-16.md) |
| **Layered settings** | Config built from several sources, each overriding the one before: defaults, files, environment variables, then code. | [Week 2](week-02.md) |
| **Least privilege** | Giving each person, service or token only the access its job needs. | [Week 16](week-16.md), [week 17](week-17.md) |
| **LLM judge** | A model call that grades another model's output against one criterion. Must be checked against your labels. | [Week 4](week-04.md) |
| **LTS** | Long-term support: a Node.js release line kept up for production use. The course uses Node 26. | [TS6](typescript/ts6-shipping-typescript.md) |
| **MCP** | Model Context Protocol: a standard way for AI applications to use tools, resources and prompts that a server exposes. | [Week 5](week-05.md) |
| **Micro-average** | Adding up counts across all cases before dividing, so every item counts equally. | [Week 7](week-07.md) |
| **Minimum necessary** | The HIPAA standard that limits use and disclosure of protected health information to what each purpose needs. | [Week 6](week-06.md), [week 8](week-08.md) |
| **Mock provider** | A Terraform test stand-in for a cloud provider, so tests run with no account or credentials. | [Week 16](week-16.md) |
| **MRR** | Mean reciprocal rank: the average of 1 over the rank of the first relevant result. | [Week 15](week-15.md) |
| **NPI** | National Provider Identifier: a 10-digit ID for US healthcare providers, ending in a check digit. | [Week 5](week-05.md) |
| **npm ci** | Install exactly what `package-lock.json` says, failing if it disagrees with `package.json`. The TypeScript version of `uv sync --frozen`. | [TS6](typescript/ts6-shipping-typescript.md) |
| **Open coding** | Writing a free-form note about each output's problems, without sorting yet. | [Week 3](week-03.md) |
| **OpenID Connect** | An identity layer on top of OAuth 2.0. Its ID token says who signed in. Used for single sign-on. | [Week 17](week-17.md) |
| **Parse, don't validate** | Turn outside data into a typed value at the boundary, instead of checking it and carrying on with an unchecked value. | [TS3](typescript/ts3-boundary-and-evals.md) |
| **Percentile (p50, p95)** | The value that a given share of requests come in at or under. p95 shows the slow tail that an average hides. | [Week 18](week-18.md) |
| **PHI** | Protected health information: health data tied to an identifiable person, covered by HIPAA. | [Week 6](week-06.md) |
| **Pipeline (shell)** | Commands joined with `\|`, each one's output feeding the next one's input. Its exit status is the last command's, unless `pipefail` is set. | [B2](bash/b2-pipes-redirection.md) |
| **POSIX** | The standard that defines a portable shell (`sh`) and its utilities. Bash, zsh, dash and BusyBox all follow it, with extras of their own. | [B8](bash/b8-processes-portability.md) |
| **Practice engagement** | The course's role-played engagement with Kestrel Valley Health, a fictional health system: one step a week, from first call to readout. | [Week 1](week-01.md) |
| **Precision** | Of the items a system listed, the share that are correct. | [Week 7](week-07.md) |
| **Prompt injection** | Input crafted to make a model do something it shouldn't (OWASP LLM01). | [Week 10](week-10.md) |
| **Protected resource metadata** | A small JSON document (RFC 9728) where a server says which authorization server issues its tokens. | [Week 17](week-17.md) |
| **Query plan** | The database's recipe for running a query. `EXPLAIN` shows it; `EXPLAIN ANALYZE` runs the query and adds real times and row counts. | [Week 13](week-13.md) |
| **RBAC** | Role-based access control: permissions attached to roles, and roles to users. | [Week 8](week-08.md) |
| **Readout** | A one-page summary for an executive that opens with the decision you want. | [Week 8](week-08.md) |
| **Recall** | Of the items that should have been listed, the share the system listed. For a judge, the same as *TPR*. | [Week 7](week-07.md) |
| **Recall@k** | The share of the relevant results that appear in the top k. | [Week 15](week-15.md) |
| **Reciprocal rank fusion** | Combining rankings by giving each result 1 / (k + rank) from each list, with k = 60 by default. | [Week 15](week-15.md) |
| **Refusal case** | A test question the system should decline, because the data can't answer it. | [Week 9](week-09.md) |
| **Replay (evals)** | Rescoring outputs saved in a trace, without calling a model, to test new scorers or check two harnesses agree. | [TS3](typescript/ts3-boundary-and-evals.md) |
| **Resource (FHIR)** | One typed FHIR record, such as Patient or MedicationRequest. | [Week 6](week-06.md) |
| **Resource (MCP)** | Read-only data an MCP server offers, which the application decides to include. | [Week 5](week-05.md) |
| **Result-set matching** | Scoring SQL by comparing what two queries return, not their text. | [Week 9](week-09.md) |
| **Retrieval practice** | Answering from memory before looking, as in the self-checks. One of the best-supported study methods. | [How this course teaches](how-this-course-teaches.md) |
| **Saturation** | The point in error analysis where new outputs stop showing new kinds of failure. | [Week 3](week-03.md) |
| **Scope (OAuth)** | A named permission carried in a token, such as `npi:read`. A good token without the needed scope gets 403. | [Week 17](week-17.md) |
| **Scoping doc** | A one-page agreement on the workflow, users, definition of done, eval and risks. | [Week 6](week-06.md), the [template](../toolkit/templates/engagement/scoping.md) |
| **Semantic layer** | Documented views and a data dictionary that make a database readable by a model and a person. | [Week 9](week-09.md) |
| **Service account** | An identity for a program, not a person. Each Cloud Run service should have its own, with only the roles it needs. | [Week 16](week-16.md) |
| **Shebang** | The first line of a script, like `#!/usr/bin/env bash`, which says which program runs it. | [B3](bash/b3-variables-quoting.md) |
| **ShellCheck** | A linter for shell scripts that finds bugs such as unquoted variables before you run them. Each warning has a code and a wiki page. | [B7](bash/b7-production-scripts.md) |
| **Signal** | A message the system sends a process, such as TERM (please stop) or INT (Ctrl-C). A script can catch most signals with `trap`; KILL can't be caught. | [B8](bash/b8-processes-portability.md) |
| **SLI** | Service level indicator: the share of good events, such as requests that succeeded fast enough. | [Week 18](week-18.md) |
| **Slip rule** | What to drop when you fall behind the planned dates: polish first, then eval size, never the eval itself. | [Course home](README.md#how-each-week-runs) |
| **SLO** | Service level objective: the target for an SLI, such as 95% of requests under 8 seconds. | [Week 18](week-18.md) |
| **Spaced review** | Coming back to earlier material after a gap. The wrap-up step asks one question each from earlier weeks. | [How this course teaches](how-this-course-teaches.md) |
| **Span** | One step inside a trace, with a start, an end, a status, attributes and a parent. | [Week 18](week-18.md) |
| **SSO** | Single sign-on: signing in once with a company's identity provider, which every app then trusts. | [Week 17](week-17.md) |
| **Standard streams** | Every program's three open channels: standard input (0), standard output (1) for results, and standard error (2) for errors and progress. | [B2](bash/b2-pipes-redirection.md) |
| **Starter kit** | Your own copy of the course toolkit, `fde-starter`, which every project starts from and which grows as you reuse code. | [Week 2](week-02.md) |
| **Strict mode** | `set -euo pipefail` at the top of a script: stop on a failed command, treat unset variables as errors, and fail a pipeline if any part fails. Useful, with exceptions to know. | [B7](bash/b7-production-scripts.md) |
| **Structural typing** | Checking a value by its shape, not its declared name. TypeScript works this way, like Python's `Protocol`. | [TS1](typescript/ts1-for-python-developers.md) |
| **Structured logs** | Logs written as one JSON object per line, so they can be searched and filtered. | [Week 2](week-02.md) |
| **Synthea** | An open-source generator of synthetic patients with FHIR export. | [Week 6](week-06.md) |
| **Terraform state** | Terraform's record of which real resources match your code. It can hold sensitive values, so keep it in a remote backend. | [Week 16](week-16.md) |
| **Test set** | Cases scored only to report results, never looked at while improving. | [Week 3](week-03.md) |
| **TNR** | True negative rate: of the outputs you marked as passing, the share a judge also passed. | [Week 4](week-04.md) |
| **Token passthrough** | Forwarding a client's token to another service. Forbidden for MCP servers. | [Week 17](week-17.md) |
| **Tool (MCP)** | A function an MCP server offers that the model can decide to call. | [Week 5](week-05.md) |
| **TPR** | True positive rate: of the outputs you marked as failing, the share a judge also failed. | [Week 4](week-04.md) |
| **Trace** | The record of one run: the input, the output, and anything in between, such as tool calls, cost and latency. In tracing tools, one request made of spans. | [Week 3](week-03.md), [week 18](week-18.md) |
| **Trap** | A Bash command, `trap`, that runs code when the script exits or gets a signal, used to clean up temporary files. | [B7](bash/b7-production-scripts.md) |
| **Type stripping** | How Node runs a `.ts` file: it deletes the types and runs the rest, without checking them. `tsc --noEmit` does the checking. | [TS1](typescript/ts1-for-python-developers.md) |
| **`unknown`** | The TypeScript type for a value you haven't checked yet. Unlike `any`, you can't use it until you narrow it. | [TS1](typescript/ts1-for-python-developers.md) |
| **Window frame** | Which rows around the current one a window function can see. The default with `ORDER BY` is `RANGE`, which groups ties. | [Week 13](week-13.md) |
| **Window function** | A SQL function computed over related rows without collapsing them, written with `OVER (PARTITION BY ... ORDER BY ...)`. | [Week 13](week-13.md) |
| **Word splitting** | What Bash does to an unquoted `$variable`: splits its value into separate words on spaces, then expands wildcards. Double quotes turn it off. | [B3](bash/b3-variables-quoting.md) |
| **Worked example** | A fully solved example studied before solving a similar problem yourself. Every lesson has one. | [How this course teaches](how-this-course-teaches.md) |
| **Workflow** | A system where your code fixes the steps and calls the model at set points. Compare *agent*. | [Week 5](week-05.md) |
| **X12** | The family of standards for health care transactions such as claims (837) and payments (835), required under HIPAA. | [Week 14](week-14.md) |
| **Zod** | A TypeScript library for schemas that check data at runtime and give you the matching type. | [TS3](typescript/ts3-boundary-and-evals.md) |
