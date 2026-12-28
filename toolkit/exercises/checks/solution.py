"""Reference answer for the checks exercise. Read it only after your tests pass.

`judge_alignment` is the toolkit's own (src/fdekit/evals/scorers.py).
"""

from __future__ import annotations

import json
from collections.abc import Collection
from typing import Any

from fdekit.evals.dataset import Case
from fdekit.evals.scorers import JudgeAlignment, Score, Scorer, judge_alignment

__all__ = ["JudgeAlignment", "judge_alignment", "label_allowed"]


def _parse(output: Any) -> Any:
    if isinstance(output, dict):
        return output
    text = str(output).strip()
    if text.startswith("```"):
        text = text.strip("`").removeprefix("json").strip()
    return json.loads(text)


def label_allowed(allowed: Collection[str], *, field: str = "label") -> Scorer:
    allowed_set = frozenset(allowed)

    def scorer(case: Case, output: Any) -> Score:
        try:
            parsed = _parse(output)
        except (json.JSONDecodeError, TypeError):
            return Score("label_allowed", False, "output is not JSON")
        if not isinstance(parsed, dict) or field not in parsed:
            return Score("label_allowed", False, f"output has no {field!r} field")
        value = parsed[field]
        if value in allowed_set:
            return Score("label_allowed", True)
        return Score("label_allowed", False, f"{value!r} is not an allowed label")

    return scorer
