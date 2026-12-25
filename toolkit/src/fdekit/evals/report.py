"""Summarize an eval run as a results table, and decide pass or fail for CI."""

from __future__ import annotations

import statistics
from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass, field

from fdekit.evals.runner import CaseResult


@dataclass(frozen=True)
class SliceStat:
    name: str
    passed: int
    total: int

    @property
    def rate(self) -> float:
        return self.passed / self.total if self.total else 0.0


@dataclass(frozen=True)
class EvalReport:
    name: str
    total: int
    passed: int
    errors: int
    cost_usd: float
    p50_latency_ms: float
    by_scorer: tuple[SliceStat, ...] = ()
    by_tag: tuple[SliceStat, ...] = ()
    failures: tuple[CaseResult, ...] = field(default=(), repr=False)

    @property
    def pass_rate(self) -> float:
        return self.passed / self.total if self.total else 0.0

    def meets(self, threshold: float) -> bool:
        return self.total > 0 and self.pass_rate >= threshold

    def to_markdown(self, *, threshold: float | None = None, max_failures: int = 10) -> str:
        lines = [f"## Eval: {self.name}", ""]
        verdict = ""
        if threshold is not None:
            verdict = " (PASS)" if self.meets(threshold) else " (FAIL)"
            verdict += f", threshold {threshold:.0%}"
        lines += [
            "| Metric | Value |",
            "|---|---|",
            f"| Pass rate | {self.pass_rate:.1%} ({self.passed}/{self.total}){verdict} |",
            f"| Errors | {self.errors} |",
            f"| Cost | ${self.cost_usd:.4f} |",
            f"| p50 latency | {self.p50_latency_ms:.0f} ms |",
            "",
        ]
        for title, stats in (("Scorer", self.by_scorer), ("Tag", self.by_tag)):
            if not stats:
                continue
            lines += [f"| {title} | Pass rate | Passed |", "|---|---|---|"]
            lines += [f"| {s.name} | {s.rate:.1%} | {s.passed}/{s.total} |" for s in stats]
            lines.append("")
        if self.failures:
            lines += ["### Failures", "", "| Case | Why |", "|---|---|"]
            for r in self.failures[:max_failures]:
                why = r.error or "; ".join(
                    f"{s.name}: {s.detail}" for s in r.scores if not s.passed
                )
                lines.append(f"| {r.case.id} | {why.replace('|', '/')} |")
            if len(self.failures) > max_failures:
                lines.append(f"| ... | {len(self.failures) - max_failures} more in the trace |")
            lines.append("")
        return "\n".join(lines)


def build_report(results: Sequence[CaseResult], *, name: str = "eval") -> EvalReport:
    scorer_counts: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    tag_counts: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for r in results:
        for s in r.scores:
            scorer_counts[s.name][0] += int(s.passed)
            scorer_counts[s.name][1] += 1
        for tag in r.case.tags:
            tag_counts[tag][0] += int(r.passed)
            tag_counts[tag][1] += 1
    latencies = [r.latency_ms for r in results]
    return EvalReport(
        name=name,
        total=len(results),
        passed=sum(r.passed for r in results),
        errors=sum(r.error is not None for r in results),
        cost_usd=sum(r.cost_usd for r in results),
        p50_latency_ms=statistics.median(latencies) if latencies else 0.0,
        by_scorer=tuple(SliceStat(n, p, t) for n, (p, t) in sorted(scorer_counts.items())),
        by_tag=tuple(SliceStat(n, p, t) for n, (p, t) in sorted(tag_counts.items())),
        failures=tuple(r for r in results if not r.passed),
    )
