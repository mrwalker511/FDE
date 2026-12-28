from __future__ import annotations

from collections.abc import Callable
from types import ModuleType

import pytest

from fdekit.evals.dataset import Case

REASONS = (
    "missing_documentation",
    "not_medically_necessary",
    "wrong_code",
    "out_of_network",
    "eligibility",
    "other",
)
CASE = Case(id="d-001", input="letter", expected="eligibility")


@pytest.fixture
def mod(load: Callable[[str, str], ModuleType]) -> ModuleType:
    return load(__file__, "checks")


@pytest.mark.parametrize(
    "output",
    [
        '{"label": "eligibility", "quote": "Coverage ended."}',
        {"label": "wrong_code"},
        '```json\n{"label": "other"}\n```',
    ],
)
def test_allowed_label_passes(mod: ModuleType, output: object) -> None:
    score = mod.label_allowed(REASONS)(CASE, output)
    assert score.passed and score.name == "label_allowed"


@pytest.mark.parametrize(
    "output",
    [
        '{"label": "duplicate_claim"}',
        '{"label": "Eligibility"}',
        '{"reason": "eligibility"}',
        "It's eligibility.",
        "[1, 2]",
    ],
)
def test_label_anything_else_fails(mod: ModuleType, output: object) -> None:
    score = mod.label_allowed(REASONS)(CASE, output)
    assert not score.passed and score.detail


def test_label_allowed_ignores_expected(mod: ModuleType) -> None:
    wrong_but_allowed = Case(id="d-002", input="letter", expected="out_of_network")
    assert mod.label_allowed(REASONS)(wrong_but_allowed, '{"label": "eligibility"}').passed


def test_label_allowed_other_field(mod: ModuleType) -> None:
    check = mod.label_allowed(["yes", "no"], field="answer")
    assert check(CASE, '{"answer": "yes"}').passed
    assert not check(CASE, '{"label": "yes"}').passed


def test_alignment_from_the_week_4_example(mod: ModuleType) -> None:
    # 12 human failures: judge failed 9. 18 human passes: judge passed 16.
    human = [False] * 12 + [True] * 18
    judge = [False] * 9 + [True] * 3 + [False] * 2 + [True] * 16
    a = mod.judge_alignment(human, judge)
    assert a.tpr == pytest.approx(0.75) and a.tnr == pytest.approx(16 / 18)
    assert (a.failures, a.passes) == (12, 18)


def test_alignment_judge_that_passes_everything(mod: ModuleType) -> None:
    human = [False, False] + [True] * 38
    a = mod.judge_alignment(human, [True] * 40)
    assert a.tpr == 0.0 and a.tnr == 1.0


def test_alignment_none_without_cases_of_that_kind(mod: ModuleType) -> None:
    a = mod.judge_alignment([True, True], [True, False])
    assert a.tpr is None and a.tnr == 0.5 and a.failures == 0


def test_alignment_lengths_must_match(mod: ModuleType) -> None:
    with pytest.raises(ValueError):
        mod.judge_alignment([True], [True, False])
