"""Reference solution: cost and latency from exported trace spans."""

from __future__ import annotations

import json
import math
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any

# US dollars per million tokens, from https://platform.claude.com/docs/en/about-claude/pricing
# (read December 2026). Haiku 5.5's prices here are for prompts of 100,000 tokens or fewer.
PRICES = {
    "claude-opus-5-6": {
        "input": 4.0,
        "output": 20.0,
        "cache_write_5m": 5.0,
        "cache_write_1h": 8.0,
        "cache_read": 0.20,
    },
    "claude-sonnet-5-6": {
        "input": 2.0,
        "output": 10.0,
        "cache_write_5m": 2.50,
        "cache_write_1h": 4.0,
        "cache_read": 0.10,
    },
    "claude-haiku-5-5": {
        "input": 0.10,
        "output": 0.50,
        "cache_write_5m": 0.125,
        "cache_write_1h": 0.20,
        "cache_read": 0.01,
    },
    "claude-opus-4-8": {
        "input": 5.0,
        "output": 25.0,
        "cache_write_5m": 6.25,
        "cache_write_1h": 10.0,
        "cache_read": 0.50,
    },
}

LLM_SPAN = "anthropic.messages.create"


@dataclass
class TraceSummary:
    trace_id: str
    route: str
    duration_ms: float
    llm_calls: int
    cost: float
    error: bool
    unpriced_models: list[str] = field(default_factory=list)


@dataclass
class RouteStats:
    route: str
    requests: int
    p50_ms: float
    p95_ms: float
    cost_total: float
    cost_per_request: float
    error_rate: float


@dataclass
class SloResult:
    good: int
    total: int
    ratio: float
    met: bool
    budget_remaining: float  # 1.0 = untouched, 0 = used up, below 0 = overspent


# Stage 1 -------------------------------------------------------------------


def load_spans(text: str) -> list[dict[str, Any]]:
    spans = []
    for number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        try:
            spans.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"line {number} is not JSON") from exc
    return spans


def group_traces(spans: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    traces: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for span in spans:
        traces[span["trace_id"]].append(span)
    return dict(traces)


def root_span(trace: list[dict[str, Any]]) -> dict[str, Any]:
    ids = {s["span_id"] for s in trace}
    roots = [s for s in trace if s.get("parent_span_id") not in ids]
    if len(roots) != 1:
        raise ValueError(f"expected one root span, found {len(roots)}")
    return roots[0]


# Stage 2 -------------------------------------------------------------------


def call_cost(attributes: dict[str, Any], prices: dict[str, dict[str, float]] = PRICES) -> float:
    if "gen_ai.usage.input_tokens" not in attributes:
        return 0.0  # the request failed before any usage came back
    model = attributes.get("gen_ai.response.model") or attributes["gen_ai.request.model"]
    price = prices[model]  # KeyError for a model we have no price for
    total_in = attributes["gen_ai.usage.input_tokens"]
    read = attributes.get("gen_ai.usage.cache_read.input_tokens", 0)
    write = attributes.get("gen_ai.usage.cache_write.input_tokens", 0)
    write_1h = attributes.get("anthropic.usage.cache_creation.ephemeral_1h_input_tokens", 0)
    write_5m = attributes.get(
        "anthropic.usage.cache_creation.ephemeral_5m_input_tokens", write - write_1h
    )
    uncached = total_in - read - write  # input_tokens already includes cache reads and writes
    dollars = (
        uncached * price["input"]
        + read * price["cache_read"]
        + write_5m * price["cache_write_5m"]
        + write_1h * price["cache_write_1h"]
        + attributes.get("gen_ai.usage.output_tokens", 0) * price["output"]
    )
    return dollars / 1_000_000


# Stage 3 -------------------------------------------------------------------


def summarize(
    spans: list[dict[str, Any]], prices: dict[str, dict[str, float]] = PRICES
) -> list[TraceSummary]:
    out = []
    for trace_id, trace in sorted(group_traces(spans).items()):
        root = root_span(trace)
        cost, calls, unpriced = 0.0, 0, []
        for span in trace:
            if span["name"] != LLM_SPAN:
                continue
            calls += 1
            try:
                cost += call_cost(span["attributes"], prices)
            except KeyError as missing:
                unpriced.append(str(missing.args[0]))
        out.append(
            TraceSummary(
                trace_id=trace_id,
                route=root["name"],
                duration_ms=(root["end_time_unix_nano"] - root["start_time_unix_nano"]) / 1_000_000,
                llm_calls=calls,
                cost=cost,
                error=any(s.get("status") == "ERROR" for s in trace),
                unpriced_models=sorted(set(unpriced)),
            )
        )
    return out


# Stage 4 -------------------------------------------------------------------


def percentile(values: list[float], p: float) -> float:
    """Nearest-rank percentile: the smallest value with at least p percent at or below it."""
    if not values:
        raise ValueError("no values")
    ordered = sorted(values)
    rank = max(1, math.ceil(p / 100 * len(ordered)))
    return ordered[rank - 1]


def route_report(summaries: list[TraceSummary]) -> list[RouteStats]:
    by_route: dict[str, list[TraceSummary]] = defaultdict(list)
    for s in summaries:
        by_route[s.route].append(s)
    report = []
    for route, rows in sorted(by_route.items()):
        durations = [r.duration_ms for r in rows]
        total = sum(r.cost for r in rows)
        report.append(
            RouteStats(
                route=route,
                requests=len(rows),
                p50_ms=percentile(durations, 50),
                p95_ms=percentile(durations, 95),
                cost_total=total,
                cost_per_request=total / len(rows),
                error_rate=sum(r.error for r in rows) / len(rows),
            )
        )
    return report


# Stage 5 -------------------------------------------------------------------


def slo(summaries: list[TraceSummary], route: str, threshold_ms: float, target: float) -> SloResult:
    rows = [s for s in summaries if s.route == route]
    if not rows:
        raise ValueError(f"no requests for {route}")
    good = sum(not s.error and s.duration_ms <= threshold_ms for s in rows)
    ratio = good / len(rows)
    allowed_bad = 1 - target
    bad = 1 - ratio
    remaining = 1 - bad / allowed_bad if allowed_bad else (1.0 if bad == 0 else -math.inf)
    return SloResult(
        good=good, total=len(rows), ratio=ratio, met=ratio >= target, budget_remaining=remaining
    )
