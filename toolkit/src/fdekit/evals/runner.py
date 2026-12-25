"""Run a target over a dataset, score every output, and save a trace of the run.

A target is any callable that takes a case's input and returns an output. To report cost,
return a TargetOutput instead of a bare value.
"""

from __future__ import annotations

import json
import time
from collections.abc import Callable, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from fdekit.evals.dataset import Case
from fdekit.evals.scorers import Score, Scorer


@dataclass(frozen=True)
class TargetOutput:
    output: Any
    cost_usd: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class CaseResult:
    case: Case
    output: Any
    scores: tuple[Score, ...]
    latency_ms: float
    cost_usd: float = 0.0
    error: str | None = None

    @property
    def passed(self) -> bool:
        """A case passes only when the target ran and every scorer passed."""
        return self.error is None and all(s.passed for s in self.scores)


Target = Callable[[Any], Any]


def _run_one(case: Case, target: Target, scorers: Sequence[Scorer]) -> CaseResult:
    start = time.perf_counter()
    try:
        raw = target(case.input)
    except Exception as exc:  # a crashing case is a failed case, not a crashed run
        latency = (time.perf_counter() - start) * 1000
        return CaseResult(case, None, (), latency, error=f"{type(exc).__name__}: {exc}")
    latency = (time.perf_counter() - start) * 1000
    output, cost = (raw.output, raw.cost_usd) if isinstance(raw, TargetOutput) else (raw, 0.0)
    scores: list[Score] = []
    for scorer in scorers:
        try:
            scores.append(scorer(case, output))
        except Exception as exc:
            name = getattr(scorer, "__name__", "scorer")
            scores.append(Score(name, False, f"scorer error: {type(exc).__name__}: {exc}"))
    return CaseResult(case, output, tuple(scores), latency, cost)


def run_eval(
    cases: Sequence[Case],
    target: Target,
    scorers: Sequence[Scorer],
    *,
    concurrency: int = 4,
    trace_dir: str | Path | None = None,
    run_name: str = "eval",
) -> list[CaseResult]:
    """Run every case, in parallel threads, and return results in dataset order.

    When `trace_dir` is set, every result is also written to
    `<trace_dir>/<timestamp>-<run_name>.jsonl` so you can diff runs and read raw outputs.
    """
    if not scorers:
        raise ValueError("run_eval needs at least one scorer")
    with ThreadPoolExecutor(max_workers=max(1, concurrency)) as pool:
        results = list(pool.map(lambda c: _run_one(c, target, scorers), cases))
    if trace_dir is not None:
        write_trace(results, trace_dir, run_name)
    return results


def write_trace(results: Sequence[CaseResult], trace_dir: str | Path, run_name: str) -> Path:
    directory = Path(trace_dir)
    directory.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    path = directory / f"{stamp}-{run_name}.jsonl"
    with path.open("w", encoding="utf-8") as fh:
        for r in results:
            row = {
                "case_id": r.case.id,
                "tags": list(r.case.tags),
                "split": r.case.split,
                "input": r.case.input,
                "expected": r.case.expected,
                "output": r.output,
                "passed": r.passed,
                "scores": [asdict(s) for s in r.scores],
                "latency_ms": round(r.latency_ms, 2),
                "cost_usd": r.cost_usd,
                "error": r.error,
            }
            fh.write(json.dumps(row, default=str) + "\n")
    return path
