# FDE toolkit

*[Course home](../course/README.md) · Used in weeks 1 to 11 and 16 · Start with the [quickstart](#quickstart)*

A starter kit to copy at the start of every customer engagement, so evals, MCP servers and
deploys don't start from scratch. Everything here is tested, runs without an API key, and uses
only synthetic data.

| Piece | What it gives you | Where |
|---|---|---|
| Eval harness | JSONL datasets, binary scorers, an LLM judge, a trace of every run, a results table and a pass/fail gate for CI | `src/fdekit/evals/`, `fdekit eval run` |
| Claude client | One wrapper with timeouts, retries, refusal fallbacks, token counts and cost, plus a fake for tests | `src/fdekit/llm.py` |
| MCP server skeleton | A working server with one example tool (`validate_npi`), stdio or HTTP | `src/fdekit/mcp_server/` |
| Deploy | Multi-stage Dockerfile, a Cloud Run deploy script and a CI workflow with the eval gate | `deploy/`, `../.github/workflows/toolkit.yml` |
| Engagement templates | Scoping doc, success metrics sheet and readout | `templates/engagement/` |
| Worked example | 16 synthetic payer denial letters with a keyword baseline and a Claude classifier | `examples/denials/` |
| Course exercises | Settings, logs, the case loader and two eval checks to write yourself from tests, in weeks 2 to 4; `make exercises` checks the reference answers | [`exercises/`](exercises/README.md) |

## Quickstart

You need [uv](https://docs.astral.sh/uv/) and Python 3.11 or newer.

```bash
cd toolkit
make install      # uv sync --frozen
make check        # ruff, mypy --strict, pytest with an 80% coverage floor
make eval         # the denial-letter eval, which fails below 80%
```

`make eval` prints a table like this and writes it to `eval-report.md`:

```
| Pass rate | 93.8% (15/16) (PASS), threshold 80% |
| Errors    | 0                                   |
```

The keyword baseline misses one letter on purpose. That is the number a Claude target has to beat.

## Start a new engagement

```bash
scripts/new-engagement.sh ../acme-referrals "Acme Health"
cd ../acme-referrals && make install && make check
```

That copies the toolkit and fills in the customer's name in `docs/scoping.md`,
`docs/success-metrics.md` and `docs/readout.md`. Then work in this order:

1. Fill in the scoping doc and success metrics with the customer before writing code.
2. Write 30 or more cases in a JSONL file and hold some out with `"split": "test"`.
3. Read raw outputs and write down failure categories before writing scorers.
4. Record a baseline, improve, and report the held-out score with `--split test`.
5. Put the eval gate in CI so a worse prompt can't merge.

## Evals

A dataset is one JSON object per line:

```json
{"id": "d-001", "input": "Claim 4471 is denied...", "expected": "missing_documentation", "tags": ["orthopedics"], "split": "dev"}
```

A target is any Python function that takes `input` and returns an output. Return a
`TargetOutput(output=..., cost_usd=...)` to get cost in the report.

```bash
uv run fdekit eval run \
  --dataset examples/denials/cases.jsonl \
  --target examples/denials/target.py:keyword_classify \
  --scorer exact_match \
  --split test --threshold 0.8 --report eval-report.md
```

| Scorer | Passes when |
|---|---|
| `exact_match` | Output equals expected, ignoring case and spacing |
| `contains` | Expected text appears in the output |
| `json_valid` | Output is JSON (a fenced ```json block is fine) |
| `field_match:<field>` | Output is JSON and that field equals the expected value |
| `regex:<pattern>` | Output matches the pattern |
| `llm_judge(client, criterion)` | A model says the output meets one criterion (use from Python) |

Every case gets a line in `runs/<timestamp>-<name>.jsonl` with its input, output, scores,
latency, cost and any error, so you can read raw outputs and diff runs. A target that raises
counts as a failed case, not a crashed run. The CLI exits 1 below `--threshold`, which is
what makes it a CI gate.

Keep scorers binary, write code checks before LLM judges, and check any judge against your
own labels before trusting it. Report its true positive rate (failures it catches) and true
negative rate (passes it passes) separately, because overall agreement hides a judge that
passes everything when most outputs are good. `judge_alignment` computes both:

```python
from fdekit.evals import judge_alignment

a = judge_alignment(human=[True, False, True, False], judge=[True, False, True, True])
print(a.tpr, a.tnr)   # 0.5 1.0  (failures caught, passes passed)
```

Use labels you didn't look at while writing the judge prompt. The
[AI evals FAQ](https://hamel.dev/blog/posts/evals-faq/) explains why, and suggests planning
for 100 to 200 labels per failure mode.

## Calling Claude

```python
from fdekit.llm import ClaudeClient

client = ClaudeClient(effort="low")          # model from FDEKIT_MODEL, default claude-opus-5-6
reply = client.complete("Classify this letter...", system="Reply with JSON only.")
print(reply.text, reply.input_tokens, reply.output_tokens, reply.cost_usd)
```

Credentials come from the environment, never from code:

```bash
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
```

- Server-side refusal fallbacks are on by default, so a declined request is retried on a
  fallback model in the same call. Pass `fallbacks=False` on Claude Platform on AWS, Bedrock,
  Vertex or Foundry, which don't support them.
- The default model, Claude Opus 5.6, needs 30-day data retention unless your organization
  qualifies to use it under zero data retention. If it doesn't, set `FDEKIT_MODEL=claude-opus-5-5`.
- For PHI, the customer needs a signed BAA and a HIPAA-enabled organization, and the BAA is the
  source of truth for covered features. Fallbacks are a beta that Anthropic's
  [eligibility table](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)
  doesn't list, so confirm they're covered or pass `fallbacks=False`.
- Use `FakeClient` in tests so CI never calls the API or needs a key.

To run the denial example against Claude (this spends API credit):

```bash
uv run fdekit eval run --dataset examples/denials/cases.jsonl \
  --target examples/denials/target.py:claude_classify --scorer exact_match
```

## MCP server

```bash
make mcp                                                   # stdio, for Claude Desktop or Claude Code
FDEKIT_MCP_TRANSPORT=streamable-http PORT=8000 make mcp    # HTTP at http://127.0.0.1:8000/mcp
```

Over HTTP the server is stateless, so it scales out on Cloud Run, and it answers clients on
both the 2025-11-25 and the current 2026-07-28 MCP protocol. It uses MCP Python SDK 2.4.

To add it to Claude Desktop, put this in `claude_desktop_config.json`, with your own path:

```json
{
  "mcpServers": {
    "fde-toolkit": {
      "command": "uv",
      "args": ["--directory", "/path/to/FDE/toolkit", "run", "fdekit-mcp"]
    }
  }
}
```

To build a customer's server, copy `src/fdekit/mcp_server/server.py`, rename the server and
replace `validate_npi` with their tools. Write each tool's docstring for the model: when to
use it, what each argument means and what comes back. `tests/test_mcp_server.py` shows how
to test tools in-process with the MCP client, with no network.

## Deploy

```bash
make docker-build                     # multi-stage image, runs as a non-root user
make docker-run                       # serves the MCP server on port 8000, reads .env
PROJECT_ID=my-project REGION=us-central1 make deploy-dry-run
```

`deploy/deploy-cloud-run.sh` builds, pushes to Artifact Registry and deploys to Cloud Run
without public access. Secrets go in Secret Manager and reach the service through
`SECRETS=ANTHROPIC_API_KEY=anthropic-api-key:1`, pinned to a version. Drop `--dry-run` to deploy
for real, and delete the service when the demo is over.

`deploy/terraform/` is the same deployment as Terraform, with its own least-privilege service
account, read access to only the secrets it uses, and invokers you name. Its tests use a mock
provider, so they need no cloud account: `terraform init -backend=false && terraform test`. See its
[README](deploy/terraform/README.md).

The GitHub Actions workflow runs on any change under `toolkit/`:

1. **Lint, types and tests:** `make check`.
2. **Eval gate:** `make eval`, with the results table in the run summary and the trace kept
   as an artifact. A drop below the threshold fails the build.
3. **Docker image:** builds the image, then calls `server/discover` and `validate_npi` over HTTP
   and fails unless both return the expected result.

## How it maps to the course

| Week | Project | What to reuse |
|---|---|---|
| 1 to 2 | [Your starter kit](../projects/01-starter-kit/README.md) | All of it: week 1 reads and traces it, week 2 copies it into your own `fde-starter` repo and adds settings and logs from the [exercises](exercises/README.md) |
| 3 to 4 | [Denial-letter evals](../projects/02-denial-letter-evals/README.md) | The eval harness and the denial-letter example, grown to 100 letters. You write `load_cases`, `label_allowed` and `judge_alignment` once from the [exercises](exercises/README.md) first |
| 5 | [Provider lookup MCP server](../projects/03-provider-lookup-mcp-server/README.md) | The server skeleton and `validate_npi`; add `search_providers` and `get_provider` |
| 6 to 8 | [FHIR patient summaries](../projects/04-fhir-patient-summaries/README.md) | `field_match`, `llm_judge` and tag slices for recall and citation checks |
| 9 to 10 | [Claims analytics agent](../projects/05-claims-analytics-agent/README.md) | The harness for gold SQL questions and refusal cases |
| 11 | [Production deploy](../projects/06-patient-summaries-production/README.md) | The Dockerfile, deploy script and the eval gate in CI |
| 16 | [Production deploy](../projects/06-patient-summaries-production/README.md), as code | The Terraform module in `deploy/terraform/` and its offline tests |

## Rules

- Data is synthetic or public only. Keep employer and customer data, code and prompts out.
- No secrets in the repo. `.env` is ignored; copy `.env.example` to start.
- Nothing here is for clinical use.
