"""Stage-by-stage tests for problem 11. Run one stage at a time with -k stage1, -k stage2..."""

from pathlib import Path

import pytest

TEXT = (Path(__file__).parent / "spans.jsonl").read_text()


@pytest.fixture
def t(load):
    return load(__file__, "traces")


@pytest.fixture
def summaries(t):
    return t.summarize(t.load_spans(TEXT))


# Stage 1: spans into traces


def test_stage1_load(t):
    spans = t.load_spans(TEXT + "\n\n")
    assert len(spans) == 23
    with pytest.raises(ValueError, match="line 2"):
        t.load_spans('{"trace_id": "a"}\nnot json\n')


def test_stage1_group_and_root(t):
    traces = t.group_traces(t.load_spans(TEXT))
    assert sorted(traces) == [f"t{i:02d}" for i in range(1, 11)]
    assert t.root_span(traces["t06"])["span_id"] == "t06-root"  # the file is shuffled
    with pytest.raises(ValueError):
        t.root_span(traces["t06"] + traces["t07"])  # two roots


# Stage 2: what one call cost


def test_stage2_cache_reads_are_inside_input_tokens(t):
    attrs = {
        "gen_ai.request.model": "claude-haiku-5-5",
        "gen_ai.usage.input_tokens": 1200,
        "gen_ai.usage.cache_read.input_tokens": 1000,
        "gen_ai.usage.output_tokens": 20,
    }
    # 200 uncached at $0.10, 1,000 cached at $0.01, 20 out at $0.50, per million
    assert t.call_cost(attrs) == pytest.approx(40 / 1_000_000)


def test_stage2_cache_writes(t):
    attrs = {
        "gen_ai.request.model": "claude-opus-5-6",
        "gen_ai.usage.input_tokens": 8000,
        "gen_ai.usage.cache_write.input_tokens": 6000,
        "anthropic.usage.cache_creation.ephemeral_5m_input_tokens": 6000,
        "gen_ai.usage.output_tokens": 900,
    }
    assert t.call_cost(attrs) == pytest.approx((2000 * 4 + 6000 * 5 + 900 * 20) / 1_000_000)
    one_hour = dict(attrs)
    one_hour["anthropic.usage.cache_creation.ephemeral_5m_input_tokens"] = 0
    one_hour["anthropic.usage.cache_creation.ephemeral_1h_input_tokens"] = 6000
    assert t.call_cost(one_hour) == pytest.approx((2000 * 4 + 6000 * 8 + 900 * 20) / 1_000_000)


def test_stage2_price_the_model_that_answered(t):
    attrs = {
        "gen_ai.request.model": "claude-opus-5-6",
        "gen_ai.response.model": "claude-opus-4-8",
        "gen_ai.usage.input_tokens": 8100,
        "gen_ai.usage.output_tokens": 700,
    }
    assert t.call_cost(attrs) == pytest.approx((8100 * 5 + 700 * 25) / 1_000_000)


def test_stage2_failed_and_unknown(t):
    assert t.call_cost({"gen_ai.request.model": "claude-haiku-5-5"}) == 0.0
    with pytest.raises(KeyError):
        t.call_cost({"gen_ai.request.model": "made-up-model", "gen_ai.usage.input_tokens": 1})


# Stage 3: one row per request


def test_stage3_summaries(t, summaries):
    by_id = {s.trace_id: s for s in summaries}
    assert [s.trace_id for s in summaries] == sorted(by_id)
    t06 = by_id["t06"]
    assert (t06.route, t06.duration_ms, t06.llm_calls, t06.error) == (
        "POST /draft-appeal",
        9200,
        1,
        False,
    )
    assert t06.cost == pytest.approx(0.056)
    assert by_id["t07"].cost == pytest.approx(0.027)  # same prompt, read from cache
    assert by_id["t05"].error and by_id["t05"].cost == 0.0


def test_stage3_unpriced_models_are_reported(t):
    spans = t.load_spans(TEXT)
    no_48 = {m: p for m, p in t.PRICES.items() if m != "claude-opus-4-8"}
    t08 = next(s for s in t.summarize(spans, no_48) if s.trace_id == "t08")
    assert t08.unpriced_models == ["claude-opus-4-8"]


# Stage 4: per-route report


def test_stage4_percentile(t):
    assert t.percentile([5, 1, 4, 2, 3], 50) == 3
    assert t.percentile(list(range(1, 101)), 95) == 95
    assert t.percentile([7], 99) == 7
    with pytest.raises(ValueError):
        t.percentile([], 50)


def test_stage4_route_report(t, summaries):
    classify, appeal = t.route_report(summaries)
    assert (classify.route, classify.requests, classify.p50_ms, classify.p95_ms) == (
        "POST /classify",
        6,
        420,
        3100,
    )
    assert classify.error_rate == pytest.approx(1 / 6)
    assert appeal.cost_total == pytest.approx(0.1814)
    assert appeal.cost_per_request == pytest.approx(0.04535)
    # the average hides the slow tail: p95 is far above p50
    assert classify.p95_ms > 5 * classify.p50_ms


# Stage 5: an SLO and its error budget


def test_stage5_slo_missed(t, summaries):
    result = t.slo(summaries, "POST /classify", threshold_ms=1000, target=0.9)
    assert (result.good, result.total, result.met) == (4, 6, False)
    assert result.budget_remaining == pytest.approx(1 - (2 / 6) / 0.1)


def test_stage5_slo_exactly_met(t, summaries):
    result = t.slo(summaries, "POST /draft-appeal", threshold_ms=10_000, target=0.75)
    assert result.met and result.budget_remaining == pytest.approx(0.0)
    with pytest.raises(ValueError):
        t.slo(summaries, "POST /nowhere", 1000, 0.9)
