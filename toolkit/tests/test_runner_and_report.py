from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from fdekit.evals import Case, Score, TargetOutput, build_report, run_eval
from fdekit.evals.scorers import exact_match

CASES = [
    Case(id="a", input="x", expected="X", tags=("t1",)),
    Case(id="b", input="y", expected="nope", tags=("t1", "t2")),
    Case(id="c", input="boom", expected="z", tags=("t2",)),
]


def target(value: str) -> Any:
    if value == "boom":
        raise RuntimeError("target crashed")
    return TargetOutput(output=value.upper(), cost_usd=0.01)


def broken_scorer(case: Case, output: Any) -> Score:
    raise KeyError("oops")


def test_run_eval_scores_cases_and_isolates_failures(tmp_path: Path) -> None:
    results = run_eval(CASES, target, [exact_match], trace_dir=tmp_path, run_name="demo")
    assert [r.case.id for r in results] == ["a", "b", "c"]
    assert [r.passed for r in results] == [True, False, False]
    assert results[2].error == "RuntimeError: target crashed"
    assert results[0].cost_usd == pytest.approx(0.01)

    (trace,) = tmp_path.glob("*-demo.jsonl")
    rows = [json.loads(line) for line in trace.read_text().splitlines()]
    assert [row["case_id"] for row in rows] == ["a", "b", "c"]
    assert rows[0]["output"] == "X" and rows[0]["passed"] is True
    assert rows[2]["error"] == "RuntimeError: target crashed"


def test_scorer_errors_count_as_failures() -> None:
    (result,) = run_eval(CASES[:1], target, [broken_scorer], concurrency=1)
    assert not result.passed
    assert "scorer error: KeyError" in result.scores[0].detail


def test_run_eval_needs_a_scorer() -> None:
    with pytest.raises(ValueError):
        run_eval(CASES, target, [])


def test_report_totals_slices_and_gate() -> None:
    results = run_eval(CASES, target, [exact_match])
    report = build_report(results, name="demo")
    assert (report.total, report.passed, report.errors) == (3, 1, 1)
    assert report.pass_rate == pytest.approx(1 / 3)
    assert report.cost_usd == pytest.approx(0.02)
    assert {s.name: (s.passed, s.total) for s in report.by_tag} == {"t1": (1, 2), "t2": (0, 2)}
    assert report.meets(0.3) and not report.meets(0.5)

    markdown = report.to_markdown(threshold=0.5)
    assert "## Eval: demo" in markdown
    assert "33.3% (1/3) (FAIL), threshold 50%" in markdown
    assert "| c | RuntimeError: target crashed |" in markdown
    assert "| b | exact_match: expected 'nope', got 'Y' |" in markdown


def test_report_truncates_long_failure_lists() -> None:
    cases = [Case(id=str(i), input="x", expected="no") for i in range(4)]
    report = build_report(run_eval(cases, target, [exact_match]))
    assert "| ... | 2 more in the trace |" in report.to_markdown(max_failures=2)


def test_empty_report_never_meets_a_threshold() -> None:
    report = build_report([])
    assert report.pass_rate == 0.0 and not report.meets(0.0)
