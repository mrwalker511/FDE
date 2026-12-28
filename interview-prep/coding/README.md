# Python coding set

*Part of the [interview prep kit](../README.md)* · [Loop overview](../loop-overview.md)

Eleven timed problems shaped like the coding rounds FDE candidates report: multi-stage exercises where each stage adds a requirement, a debugging round, and SQL. Problems 7 to 11 go deeper on the skills in [weeks 13 to 18](../../course/README.md#unit-5-depth). Each has stage-by-stage tests and a reference answer. Every dataset is synthetic.

| # | Problem | Time | Shaped like |
|---|---|---|---|
| 1 | [An LRU cache that keeps changing](01_lru_cache/README.md) | 45 min | Anthropic's reported multi-stage round (an LRU cache extended with new constraints) |
| 2 | [Fetch every page from a flaky API](02_paginated_client/README.md) | 45 min | Palantir's reported technical screen; OpenAI's reliability questions |
| 3 | [HL7 messages to hospital stays](03_hl7_timeline/README.md) | 50 min | A multi-stage round in your domain; a learning round if HL7 is new to you |
| 4 | [Chunk a document with exact citations](04_chunker/README.md) | 40 min | The code under every RAG system |
| 5 | [Debug the weekly denial report](05_debug_tally/README.md) | 30 min | Palantir's reported re-engineering round |
| 6 | [A billing team's questions in SQL](06_claims_sql/README.md) | 45 min | Palantir's reported SQL screen; [project 5](../../projects/05-claims-analytics-agent/README.md) warm-up |
| 7 | [Window functions and a query plan](07_sql_windows/README.md) | 45 min | A harder SQL round: frames, ties, and proving an index helps |
| 8 | [Read an 835 remittance](08_x12_835/README.md) | 50 min | A multi-stage round in your domain: X12 parsing and balancing |
| 9 | [Hybrid search and how to measure it](09_hybrid_search/README.md) | 50 min | The retrieval half of RAG, with recall@k and MRR |
| 10 | [Check a bearer token and log the decision](10_token_check/README.md) | 45 min | A security round: JWT checks, scopes, 401 versus 403, audit logs |
| 11 | [What each request cost, and how slow it was](11_trace_costs/README.md) | 45 min | An observability round: cost per request, p95, SLOs |

## Setup

You need Python 3.11 or newer and pytest. Nothing else.

```bash
cd interview-prep/coding
uv run --with pytest pytest -k stage1      # or: pip install pytest && pytest -k stage1
```

Your code goes in each problem's own file (`01_lru_cache/lru_cache.py` and so on), which starts as stubs, so its tests fail until you write it. Problem 5 starts as buggy code instead, so two of its tests already pass. To check the tests themselves against the reference answers:

```bash
uv run --with pytest pytest --solutions    # all 129 should pass
```

Run one problem or one stage at a time:

```bash
pytest 02_paginated_client
pytest 01_lru_cache -k stage2
```

## How to practice

Practice the way the round runs, or the reps won't transfer.

1. **Timer on, AI off.** Anthropic's [candidate guidance](https://www.anthropic.com/candidate-ai-guidance) says live interviews are done without AI unless they tell you otherwise, and OpenAI's [guide](https://openai.com/interview-guide/) says it varies by interview. Practice without it so you're ready either way.
2. **Read only the stage you're on.** The real round reveals requirements one at a time. Looking ahead lets you design for stage 4 in stage 1, which the interview won't let you do.
3. **Talk out loud the whole time.** Say your plan and its complexity before typing, and narrate as you go. Record yourself once a week and listen back.
4. **Run the tests yourself before saying "done."** Interviewers notice who checks.
5. **Then compare with the reference answer**, and write down one thing to do differently. Redo the problem from scratch a week later, faster.

Once you've done a problem twice without AI, do it once more with Claude allowed, and practice explaining every line it writes. Some loops now run AI-enabled coding rounds, where that explanation is what's scored (reported for OpenAI in the [loop overview](../loop-overview.md#openai)).

**For a learning round:** do problem 3 with the HL7 explanation in its README as your only documentation, and a friend answering your questions as the "interviewer." Practice asking precise questions instead of guessing.

## Rubric

Score each attempt from 1 to 4.

| Row | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Correctness | Stage 1 doesn't pass | Some stages pass | All stages pass in time | All pass, and you found an edge case the tests don't cover |
| Adaptability | Later stages forced a rewrite | Later stages were painful patches | Later stages were small changes | You named the change your design made easy before the stage asked |
| Code quality | Hard to read | Readable but tangled | Clear names, small functions, no dead code | Something a teammate would merge as is |
| Testing | Never ran anything | Ran the given tests at the end | Ran tests after each stage | Added a test of your own when something was unclear |
| Communication | Silent | Explained only when asked | Narrated plan and trade-offs | Asked the right clarifying question at the right time |

## Rules

- These problems were written for this kit. The "shaped like" column points to reported rounds in the [loop overview](../loop-overview.md); they aren't copies of real questions.
- All data is synthetic: fictional patients, providers, payers and claims.
