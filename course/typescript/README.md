# The TypeScript track

*[Course home](../README.md) · [Glossary](../glossary.md) · Reference code: [toolkit-ts](../../toolkit-ts/README.md) · Drills: [TypeScript coding drills](../../interview-prep/coding-ts/README.md)*

The course teaches Python first, because Python is the main language FDE job posts ask for. This track adds TypeScript alongside it, in the same weeks, so by week 12 you can ship the same kinds of things in both: a typed Claude client, an eval gate, an MCP server and a small front end a customer can use.

You don't follow this track on separate days. Each week page has a **TypeScript track** block of steps, with the same short, medium or long tags and **Done when** lines as the rest. The lessons live here, one page per module.

## Why TypeScript, and how much

What the job posts say, read on Dec 26, 2026:

| Team | What the post asks for | Source |
|---|---|---|
| Anthropic, Forward Deployed Engineer | "Strong programming skills with proficiency in Python (and ideally in one or more additional languages like Typescript, Java...)". Also: deliver "MCP servers, sub-agents, and agent skills". | [Job post (Greenhouse)](https://job-boards.greenhouse.io/anthropic/jobs/4985877008); same wording in the [Custom Agents post](https://www.builtinnyc.com/job/forward-deployed-engineer-custom-agents/8430251), which was taken down Mar 10, 2026 |
| Palantir, Forward Deployed Software Engineer | "Proficiency with one or more programming languages, such as Python, Java, C++, TypeScript/JavaScript, or similar." | [Job post (Lever)](https://jobs.lever.co/palantir/5168e8fd-fec1-4fea-b7a1-81bdaea65850) |
| Palantir, Front End Forward Deployed Software Engineer | "Typescript and React are central to our front-end development." | [Job post (Built In NYC)](https://www.builtinnyc.com/job/engineer/front-end-forward-deployed-software-engineer/26652), posting date not shown, so treat it as older |
| OpenAI, Forward Deployed Software Engineer | Names no language. Asks for "full-stack solutions" and "7+ years of professional full stack engineering experience". | [Job post](https://openai.com/careers/forward-deployed-software-engineer-sf/) |

Two facts from outside job posts:

- **The tools you'll ship with have first-class TypeScript SDKs.** The official MCP TypeScript SDK's v2 line is "the stable release line implementing the 2026-07-28 spec" ([MCP TypeScript SDK docs](https://ts.sdk.modelcontextprotocol.io/v2/)), and Anthropic publishes an official TypeScript SDK for the Claude API (`@anthropic-ai/sdk`).
- **Customers' code is often TypeScript.** By GitHub's count of monthly contributors, TypeScript became the most used language on GitHub in August 2025, while "Python remains dominant for AI and data science workloads" ([GitHub Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/)). GitHub notes that other indexes, measured differently, still rank Python and JavaScript higher.

**What this means for you:** Python stays the main language. TypeScript is the strong second language the Anthropic post asks for "ideally", and the full-stack depth the OpenAI and Palantir posts point to. So the track aims at the four things an FDE is most likely to write in TypeScript: a typed API client, validation of data at the edges, an MCP server, and a small front end a customer can click through. It doesn't try to make you a front-end specialist.

## The six modules

| Module | Week | You'll build | Reference code |
|---|---|---|---|
| [TS1. TypeScript for Python developers](ts1-for-python-developers.md) | 1 | A working setup and your first drill | [toolkit-ts quickstart](../../toolkit-ts/README.md#quickstart) |
| [TS2. A typed Claude client](ts2-typed-claude-client.md) | 2 | `completeJson`, a method that checks the model's JSON against a schema | [`src/llm.ts`](../../toolkit-ts/src/llm.ts) |
| [TS3. Data at the boundary, and the eval gate](ts3-boundary-and-evals.md) | 4 | Project 2's eval running in TypeScript and agreeing with Python | [`src/evals/`](../../toolkit-ts/src/evals/) |
| [TS4. An MCP server in TypeScript](ts4-mcp-server.md) | 5 | Project 3's `get_provider` tool, ported, with fixture tests | [`src/mcp/`](../../toolkit-ts/src/mcp/) |
| [TS5. A front end a customer can use](ts5-customer-front-end.md) | 8 | A review screen for project 4's summaries, with citations | [`src/demo/`, `web/`](../../toolkit-ts/src/demo/) |
| [TS6. Shipping TypeScript](ts6-shipping-typescript.md) | 11 | The review screen in a container, deployed next to the summaries | [`deploy/Dockerfile`](../../toolkit-ts/deploy/Dockerfile) |

Weeks 3, 6, 7, 9, 10 and 12 have no TypeScript build. Their optional interview reps include a [TypeScript drill](../../interview-prep/coding-ts/README.md) instead, so the language stays in use between modules, which is [spaced practice](../how-this-course-teaches.md#2-spaced-review). In the depth unit, weeks 16 to 18 each add one short TypeScript step that reuses this track's code.

## How each module works

Each module page has the same parts as a week's lesson: a short lesson with sources, a worked example from [toolkit-ts](../../toolkit-ts/README.md), and five self-check questions. The steps that go with it are in that week's **TypeScript track** block. The order is always the same: read the worked example, then build your own version without looking, then compare with the reference. That's the [worked example, then a problem](../how-this-course-teaches.md#3-worked-examples-then-a-problem-of-your-own) pattern.

## Main references

You don't need to read these front to back. Each module links the sections it uses.

- [The TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html), the official guide.
- [Running TypeScript natively](https://nodejs.org/api/typescript.html), Node.js's own docs on running `.ts` files.
- [Zod](https://zod.dev/), the schema library the toolkit uses to check data at runtime.
- [MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/) and [Claude API docs](https://platform.claude.com/docs/).
- [React](https://react.dev/learn), [Vite](https://vite.dev/guide/) and [Vitest](https://vitest.dev/guide/).
