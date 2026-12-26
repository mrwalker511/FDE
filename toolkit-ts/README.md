# FDE toolkit, TypeScript

*[Course home](../course/README.md) · [TypeScript track](../course/typescript/README.md) · Python twin: [toolkit](../toolkit/README.md) · Start with the [quickstart](#quickstart)*

The TypeScript twin of the [Python toolkit](../toolkit/README.md): the same eval harness, Claude client and MCP server, written to match, plus a small demo app with a front end. Everything is tested, runs without an API key, and uses only synthetic data. The course's [TypeScript track](../course/typescript/README.md) uses each piece as a worked example.

| Piece | What it gives you | Where |
|---|---|---|
| Claude client | A typed wrapper on the official SDK with timeouts, retries, refusal fallbacks, token counts and cost, plus a fake for tests | `src/llm.ts` |
| Eval harness | JSONL datasets checked with zod, binary scorers, an LLM judge, judge alignment, run traces, a results table, a CI gate, and `--replay` to rescore saved outputs | `src/evals/` |
| MCP server | The official MCP TypeScript SDK (v2, spec 2026-07-28), one example tool (`validate_npi`), stdio or stateless HTTP | `src/mcp/` |
| Demo app | A denial-letter triage screen in React, with one zod contract shared by the server and the browser | `src/demo/`, `web/` |
| Deploy | A multi-stage Dockerfile, a smoke test and the Cloud Run deploy script | `deploy/`, `scripts/` |
| Worked example | The 16 synthetic denial letters from the Python toolkit, with the same keyword baseline | `examples/denials/` |
| Exercise | Module TS2's `completeJson`, as a stub with tests and a reference answer | `exercises/` |

## Quickstart

You need Node 24.12 or newer; the course uses Node 26, the current LTS line (see `.nvmrc`). npm comes with Node.

```bash
cd toolkit-ts
npm ci            # installs exactly what package-lock.json says
npm run check     # tsc --noEmit (strict), then vitest with an 80% line coverage floor
npm run eval      # the denial-letter eval, which fails below 80%
```

`npm run eval` prints the same numbers as the Python toolkit's `make eval`:

```
| Pass rate | 93.8% (15/16) (PASS), threshold 80% |
```

Node runs the `.ts` files directly, with no build step ([Running TypeScript natively](https://nodejs.org/api/typescript.html)). It strips the types without checking them, which is why `npm run check` runs `tsc` first.

## Evals

The dataset format is the Python toolkit's, so the two share files. A target is any exported function that takes a case's `input`; return `targetOutput(output, costUsd)` to report cost.

```bash
node src/evals/cli.ts --dataset examples/denials/cases.jsonl \
  --target examples/denials/target.ts:keywordClassify \
  --scorer exact_match --split test --threshold 0.8 --report eval-report.md
```

Scorers: `exact_match`, `contains`, `json_valid`, `field_match:<field>`, `regex:<pattern>`, and `llmJudge(client, criterion)` from code. `judgeAlignment(human, judge)` gives a judge's true positive and true negative rates. Exit codes: 0 pass, 1 below threshold, 2 bad arguments or data.

To rescore saved outputs without calling a model, for example a trace from the Python toolkit's `runs/` folder, use `--replay` in place of `--target`:

```bash
node src/evals/cli.ts --dataset examples/denials/cases.jsonl \
  --replay ../toolkit/runs/<trace>.jsonl --scorer exact_match
```

## MCP server

```bash
npm run mcp                                    # stdio, for Claude Desktop or Claude Code
npm run mcp:http                               # HTTP on 127.0.0.1:8000/mcp
scripts/smoke-mcp.sh http://127.0.0.1:8000/mcp # server/discover, then validate_npi
```

To use it from Claude Desktop, add it to the app's MCP config with `"command": "node"` and `"args": ["/full/path/to/toolkit-ts/src/mcp/main.ts"]`. Over HTTP the server is stateless: a fresh `McpServer` per request, so any copy behind a load balancer can answer.

**Token checks (week 17).** Set `FDEKIT_MCP_AUTH=hs256` with `FDEKIT_AUTH_SECRET`, `FDEKIT_AUTH_ISSUER`, `FDEKIT_MCP_RESOURCE` (this server's public `/mcp` URL) and optionally `FDEKIT_MCP_SCOPES`, and every HTTP request needs a bearer token issued for that URL. `src/mcp/auth.ts` checks the token, the SDK's `requireBearerAuth` answers 401 or 403 with a `WWW-Authenticate` challenge, the server publishes its protected resource metadata, and each decision goes to stderr as one JSON audit line without the token. HS256 with a shared secret keeps practice simple; with a real identity provider, verify its signed tokens against its published keys instead. [Week 17](../course/week-17.md#worked-example-one-request-with-and-without-a-token) walks through it.

## Demo app

```bash
npm run demo            # builds the page, then serves it and the API on 127.0.0.1:5174
DEMO_USE_CLAUDE=1 npm run demo   # use Claude instead of the keyword baseline
npm run web:dev         # for front-end work: Vite with live reload, forwarding /api to the demo server
```

Paste a denial letter and it shows the reason and the sentence it rests on. The request and response shapes live in one file, `src/demo/contract.ts`, imported by both the server and the browser.

**Tracing (week 18).** With `FDEKIT_TRACE_FILE=traces.jsonl`, the demo registers an OpenTelemetry tracer provider, wraps each API request in a span, and appends finished spans to that file as JSON lines. The Anthropic SDK's own `anthropic.messages.create` span, with model and token counts, nests under each request. The file's shape is the one [coding problem 11](../interview-prep/coding/11_trace_costs/README.md) reads. The code is in `src/tracing.ts`.

## Deploy

```bash
npm run docker-build                       # docker build -f deploy/Dockerfile -t fdekit-ts:local .
docker run --rm -p 8000:8000 fdekit-ts:local
PROJECT_ID=your-project REGION=us-central1 deploy/deploy-cloud-run.sh --dry-run
```

The image compiles to JavaScript in a build stage and ships only `dist/` and production dependencies, runs as the unprivileged `node` user, and stops cleanly on `SIGTERM`. The deploy script is the Python toolkit's, with `fdekit-ts-mcp` as the default service name; it deploys with `--no-allow-unauthenticated`.

## Start a project from it

```bash
scripts/new-ts-project.sh ~/code/provider-lookup/ts
cd ~/code/provider-lookup/ts && npm ci && npm run check
```

That copies everything except installed packages, build output and the exercises. Delete what the project doesn't need.

## Continuous integration

`../.github/workflows/toolkit-ts.yml` runs `npm run check`, the eval gate, the exercise and drill reference tests, the Docker build and the MCP smoke test. If GitHub Actions doesn't run on your account, run the same commands by hand before each merge.
