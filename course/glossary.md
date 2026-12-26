# Glossary

*[Course home](README.md) · [Setup details](00-before-you-start.md)*

The terms this course uses, in plain words, with the week that teaches each one.

| Term | Meaning | Taught in |
|---|---|---|
| **Agent** | A system where the model decides which tools to call, in a loop, until it's done. Compare *workflow*. | [Week 5](week-05.md), [week 10](week-10.md) |
| **Audit log** | An append-only record of who read which data, when. Required for trust in clinical systems. | [Week 8](week-08.md) |
| **Axial coding** | Grouping open-coding notes into named failure categories with counts. | [Week 3](week-03.md) |
| **BAA** | Business associate agreement: the contract a vendor must sign before it handles protected health information for a covered entity. | [Week 6](week-06.md) |
| **Baseline** | The score before you start improving. Every gain is measured against it. | [Week 4](week-04.md) |
| **Binary check** | An eval check that returns pass or fail, not a score on a scale. | [Week 4](week-04.md) |
| **Citation (grounding)** | A source record ID attached to a generated line, so the line can be traced and checked. | [Week 7](week-07.md) |
| **Code check** | A binary check a program can decide, such as "the output is valid JSON." | [Week 4](week-04.md) |
| **Confusion matrix** | A table of true labels against predicted labels, showing which labels get mixed up. | [Week 4](week-04.md) |
| **Correlation ID** | A value attached to every log line for one request, so you can follow it across modules. | [Week 2](week-02.md) |
| **DE-SynPUF** | Synthetic Medicare claims from CMS for 2008 to 2010, used for the claims agent. | [Week 9](week-09.md) |
| **Dev set** | The cases you look at while improving a system. Compare *test set*. | [Week 3](week-03.md) |
| **Discovery** | Finding the customer's real problem by observing their work, before building. | [Week 1](week-01.md), the [discovery kit](../discovery/README.md) |
| **Discovery map** | A one-page "nouns and verbs" map of a customer's workflow, built from observation. | The [discovery kit](../discovery/templates/discovery-map.md) |
| **Discriminated union** | A TypeScript union whose members share a literal field, such as `kind`, so a check on that field tells the checker which member you have. | [TS1](typescript/ts1-for-python-developers.md) |
| **Error analysis** | Reading real outputs and categorizing failures before writing checks. | [Week 3](week-03.md) |
| **Eval (evaluation)** | A repeatable test of an AI system's outputs, with a score you can compare over time. | [Weeks 3 and 4](week-03.md) |
| **Eval gate** | An eval run in CI that blocks a change when the score drops below a threshold. | [Week 11](week-11.md) |
| **Excessive agency** | Giving a model more functions, permissions or autonomy than it needs (OWASP LLM06). | [Week 10](week-10.md) |
| **FDE** | Forward deployed engineer: an engineer who works inside a customer's environment to ship a system that solves their problem. | [Week 1](week-01.md) |
| **FHIR** | HL7's standard for exchanging health data as typed records called resources. | [Week 6](week-06.md) |
| **Field notes** | Your weekly three lines: what broke, what was really needed, what's reusable. | [Week 1](week-01.md) |
| **Gold question** | A test question paired with an answer you wrote and checked, such as gold SQL. | [Week 9](week-09.md) |
| **Ground truth** | The correct answer for each case, defined before measuring, such as SQL-computed active medications. | [Week 6](week-06.md) |
| **Held-out set** | Another name for the *test set*. | [Week 3](week-03.md) |
| **Hill-climbing** | Improving one change at a time and keeping only changes that raise the dev score. | [Week 4](week-04.md) |
| **LLM judge** | A model call that grades another model's output against one criterion. Must be checked against your labels. | [Week 4](week-04.md) |
| **LTS** | Long-term support: a Node.js release line kept up for production use. The course uses Node 26. | [TS6](typescript/ts6-shipping-typescript.md) |
| **MCP** | Model Context Protocol: a standard way for AI applications to use tools, resources and prompts that a server exposes. | [Week 5](week-05.md) |
| **Micro-average** | Adding up counts across all cases before dividing, so every item counts equally. | [Week 7](week-07.md) |
| **Minimum necessary** | The HIPAA standard that limits use and disclosure of protected health information to what each purpose needs. | [Week 6](week-06.md), [week 8](week-08.md) |
| **Mython** | The learner's Python toolkit for FDE work (package `fde`, CLI `fde`), in its own repo. Hardened in weeks 1 and 2. | [Week 1](week-01.md) |
| **NPI** | National Provider Identifier: a 10-digit ID for US healthcare providers, ending in a check digit. | [Week 5](week-05.md) |
| **npm ci** | Install exactly what `package-lock.json` says, failing if it disagrees with `package.json`. The TypeScript version of `uv sync --frozen`. | [TS6](typescript/ts6-shipping-typescript.md) |
| **Open coding** | Writing a free-form note about each output's problems, without sorting yet. | [Week 3](week-03.md) |
| **Parse, don't validate** | Turn outside data into a typed value at the boundary, instead of checking it and carrying on with an unchecked value. | [TS3](typescript/ts3-boundary-and-evals.md) |
| **PHI** | Protected health information: health data tied to an identifiable person, covered by HIPAA. | [Week 6](week-06.md) |
| **Precision** | Of the items a system listed, the share that are correct. | [Week 7](week-07.md) |
| **Prompt injection** | Input crafted to make a model do something it shouldn't (OWASP LLM01). | [Week 10](week-10.md) |
| **RBAC** | Role-based access control: permissions attached to roles, and roles to users. | [Week 8](week-08.md) |
| **Readout** | A one-page summary for an executive that opens with the decision you want. | [Week 8](week-08.md) |
| **Recall** | Of the items that should have been listed, the share the system listed. For a judge, the same as *TPR*. | [Week 7](week-07.md) |
| **Refusal case** | A test question the system should decline, because the data can't answer it. | [Week 9](week-09.md) |
| **Replay (evals)** | Rescoring outputs saved in a trace, without calling a model, to test new scorers or check two harnesses agree. | [TS3](typescript/ts3-boundary-and-evals.md) |
| **Resource (FHIR)** | One typed FHIR record, such as Patient or MedicationRequest. | [Week 6](week-06.md) |
| **Resource (MCP)** | Read-only data an MCP server offers, which the application decides to include. | [Week 5](week-05.md) |
| **Result-set matching** | Scoring SQL by comparing what two queries return, not their text. | [Week 9](week-09.md) |
| **Retrieval practice** | Answering from memory before looking, as in the self-checks. One of the best-supported study methods. | [How this course teaches](how-this-course-teaches.md) |
| **Saturation** | The point in error analysis where new outputs stop showing new kinds of failure. | [Week 3](week-03.md) |
| **Scoping doc** | A one-page agreement on the workflow, users, definition of done, eval and risks. | [Week 6](week-06.md), the [template](../toolkit/templates/engagement/scoping.md) |
| **Semantic layer** | Documented views and a data dictionary that make a database readable by a model and a person. | [Week 9](week-09.md) |
| **Slip rule** | What to drop when you fall behind the planned dates: polish first, then eval size, never the eval itself. | [Course home](README.md#how-each-week-runs) |
| **Spaced review** | Coming back to earlier material after a gap. The wrap-up step asks one question each from earlier weeks. | [How this course teaches](how-this-course-teaches.md) |
| **Structural typing** | Checking a value by its shape, not its declared name. TypeScript works this way, like Python's `Protocol`. | [TS1](typescript/ts1-for-python-developers.md) |
| **Synthea** | An open-source generator of synthetic patients with FHIR export. | [Week 6](week-06.md) |
| **Test set** | Cases scored only to report results, never looked at while improving. | [Week 3](week-03.md) |
| **TNR** | True negative rate: of the outputs you marked as passing, the share a judge also passed. | [Week 4](week-04.md) |
| **Tool (MCP)** | A function an MCP server offers that the model can decide to call. | [Week 5](week-05.md) |
| **TPR** | True positive rate: of the outputs you marked as failing, the share a judge also failed. | [Week 4](week-04.md) |
| **Trace** | The record of one run: the input, the output, and anything in between, such as tool calls, cost and latency. | [Week 3](week-03.md) |
| **Type stripping** | How Node runs a `.ts` file: it deletes the types and runs the rest, without checking them. `tsc --noEmit` does the checking. | [TS1](typescript/ts1-for-python-developers.md) |
| **`unknown`** | The TypeScript type for a value you haven't checked yet. Unlike `any`, you can't use it until you narrow it. | [TS1](typescript/ts1-for-python-developers.md) |
| **Worked example** | A fully solved example studied before solving a similar problem yourself. Every lesson has one. | [How this course teaches](how-this-course-teaches.md) |
| **Workflow** | A system where your code fixes the steps and calls the model at set points. Compare *agent*. | [Week 5](week-05.md) |
| **Zod** | A TypeScript library for schemas that check data at runtime and give you the matching type. | [TS3](typescript/ts3-boundary-and-evals.md) |
