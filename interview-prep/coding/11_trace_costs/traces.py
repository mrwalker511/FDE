"""Problem 11: cost and latency from exported trace spans.

Read README.md in this folder one stage at a time, then run:

    pytest 11_trace_costs -k stage1

The price table and dataclasses are given. Write the functions.
"""

from __future__ import annotations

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
    raise NotImplementedError


def group_traces(spans: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    raise NotImplementedError


def root_span(trace: list[dict[str, Any]]) -> dict[str, Any]:
    raise NotImplementedError


# Stage 2 -------------------------------------------------------------------


def call_cost(attributes: dict[str, Any], prices: dict[str, dict[str, float]] = PRICES) -> float:
    raise NotImplementedError


# Stage 3 -------------------------------------------------------------------


def summarize(
    spans: list[dict[str, Any]], prices: dict[str, dict[str, float]] = PRICES
) -> list[TraceSummary]:
    raise NotImplementedError


# Stage 4 -------------------------------------------------------------------


def percentile(values: list[float], p: float) -> float:
    raise NotImplementedError


def route_report(summaries: list[TraceSummary]) -> list[RouteStats]:
    raise NotImplementedError


# Stage 5 -------------------------------------------------------------------


def slo(summaries: list[TraceSummary], route: str, threshold_ms: float, target: float) -> SloResult:
    raise NotImplementedError
