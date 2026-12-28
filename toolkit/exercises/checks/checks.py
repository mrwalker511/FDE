"""Week 4 exercise: one code check, and a test for your judge.

1. `label_allowed(allowed, field="label")` returns a scorer, a function that takes a case
   and an output and returns a `Score` named "label_allowed". It passes when the output is
   a JSON object (a dict, a JSON string, or a ```json fenced block) whose `field` value is
   exactly one of `allowed`. It fails, with a short reason in `detail`, when the output
   isn't JSON, has no such field, or holds any other value. The expected label doesn't
   matter here; `field_match` checks that.

2. `judge_alignment(human, judge)` compares a judge's verdicts with your labels on the same
   cases (True means pass). Failure is the positive class, because catching failures is the
   judge's job:
   - `tpr`: of the cases you failed, the share the judge also failed.
   - `tnr`: of the cases you passed, the share the judge also passed.
   - `failures` and `passes`: how many of each your labels hold.
   A rate is None when your labels hold no case of that kind. Lists of different lengths
   raise ValueError.

Run the tests from toolkit/:  uv run pytest exercises/checks
"""

from __future__ import annotations

from collections.abc import Collection, Sequence
from dataclasses import dataclass

from fdekit.evals.scorers import Scorer


def label_allowed(allowed: Collection[str], *, field: str = "label") -> Scorer:
    raise NotImplementedError("write label_allowed")


@dataclass(frozen=True)
class JudgeAlignment:
    tpr: float | None
    tnr: float | None
    failures: int
    passes: int


def judge_alignment(human: Sequence[bool], judge: Sequence[bool]) -> JudgeAlignment:
    raise NotImplementedError("write judge_alignment")
