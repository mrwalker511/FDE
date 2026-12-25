from __future__ import annotations

import pytest

from fdekit.evals.dataset import Case
from fdekit.evals.scorers import (
    contains,
    exact_match,
    field_match,
    get_scorer,
    json_valid,
    judge_alignment,
    llm_judge,
    regex,
)
from fdekit.llm import FakeClient


def case(expected: object = "wrong_code", input: object = "letter") -> Case:
    return Case(id="c1", input=input, expected=expected)


def test_exact_match_ignores_case_and_whitespace() -> None:
    assert exact_match(case(), "  Wrong_Code\n").passed
    result = exact_match(case(), "eligibility")
    assert not result.passed and "expected" in result.detail


def test_exact_match_compares_structures() -> None:
    assert exact_match(case({"a": 1, "b": 2}), {"b": 2, "a": 1}).passed


def test_contains() -> None:
    assert contains(case("CPT 27447"), "missing the cpt 27447 report").passed
    assert not contains(case("CPT 27447"), "nothing here").passed


def test_json_valid_accepts_fenced_json_and_dicts() -> None:
    assert json_valid(case(), '```json\n{"label": "x"}\n```').passed
    assert json_valid(case(), {"label": "x"}).passed
    assert not json_valid(case(), "label: x").passed


def test_field_match() -> None:
    scorer = field_match("label")
    assert scorer(case("wrong_code"), '{"label": "wrong_code"}').passed
    assert scorer(case({"label": "eligibility"}), {"label": "Eligibility"}).passed
    assert "not JSON" in scorer(case(), "nope").detail
    assert "no 'label'" in scorer(case(), '{"other": 1}').detail
    assert not scorer(case(), '{"label": "other"}').passed


def test_regex() -> None:
    scorer = regex(r"npi\s+\d{10}")
    assert scorer(case(), "NPI 1234567893").passed
    assert not scorer(case(), "no number").passed


def test_llm_judge_parses_pass_fail_and_garbage() -> None:
    client = FakeClient(replies=["PASS\nQuotes the reason.", "fail\nNo quote.", "maybe"])
    judge = llm_judge(client, "The explanation quotes the denial reason.")
    first, second, third = (judge(case(), "out") for _ in range(3))
    assert first.passed and first.detail == "Quotes the reason."
    assert not second.passed and second.detail == "No quote."
    assert not third.passed and "unparseable" in third.detail
    assert "The explanation quotes the denial reason." in client.calls[0]
    assert "<output>\nout\n</output>" in client.calls[0]


def test_get_scorer_builds_named_and_parameterized_scorers() -> None:
    assert get_scorer("exact_match") is exact_match
    assert get_scorer("field_match:label")(case(), {"label": "wrong_code"}).passed
    assert get_scorer("regex:^wrong")(case(), "wrong_code").passed


@pytest.mark.parametrize("spec", ["nope", "field_match", "exact_match:x", "regex:"])
def test_get_scorer_rejects_unknown_specs(spec: str) -> None:
    with pytest.raises(ValueError, match="unknown scorer"):
        get_scorer(spec)


def test_judge_alignment_reports_failure_and_pass_rates_separately() -> None:
    # Humans: two failures, three passes. The judge catches one failure and passes all passes.
    human = [False, False, True, True, True]
    judge = [False, True, True, True, True]
    a = judge_alignment(human, judge)
    assert (a.tpr, a.tnr, a.failures, a.passes) == (0.5, 1.0, 2, 3)


def test_judge_alignment_handles_one_sided_labels_and_bad_input() -> None:
    assert judge_alignment([True, True], [True, False]).tpr is None
    assert judge_alignment([False], [False]).tnr is None
    with pytest.raises(ValueError):
        judge_alignment([True], [True, False])
