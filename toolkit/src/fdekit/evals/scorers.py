"""Binary pass/fail scorers.

Each scorer takes a case and the target's output and returns a Score. Keep scorers binary:
a pass/fail per failure mode is easier to trust, explain to a customer and gate on than a
1-to-10 scale. Write code checks first, and add an LLM judge only for what code can't check.

Scorers can be named in the CLI as `name` or `name:arg`, for example `field_match:label`.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

from fdekit.evals.dataset import Case
from fdekit.llm import LLMClient


@dataclass(frozen=True)
class Score:
    name: str
    passed: bool
    detail: str = ""


Scorer = Callable[[Case, Any], Score]


def _as_text(value: Any) -> str:
    if isinstance(value, str):
        return value
    return json.dumps(value, sort_keys=True)


def _normalize(value: Any) -> str:
    return " ".join(_as_text(value).strip().lower().split())


def _parse_json(value: Any) -> Any:
    if isinstance(value, (dict, list)):
        return value
    text = _as_text(value).strip()
    # Tolerate a fenced ```json block, which models often return.
    fenced = re.search(r"```(?:json)?\s*(.*?)```", text, re.DOTALL)
    if fenced:
        text = fenced.group(1).strip()
    return json.loads(text)


def exact_match(case: Case, output: Any) -> Score:
    """Output equals expected, ignoring case and surrounding whitespace."""
    passed = _normalize(output) == _normalize(case.expected)
    detail = "" if passed else f"expected {case.expected!r}, got {_as_text(output)[:80]!r}"
    return Score("exact_match", passed, detail)


def contains(case: Case, output: Any) -> Score:
    """Expected text appears somewhere in the output, ignoring case."""
    passed = _normalize(case.expected) in _normalize(output)
    return Score("contains", passed, "" if passed else f"missing {case.expected!r}")


def json_valid(case: Case, output: Any) -> Score:
    """Output is JSON (or already a dict or list)."""
    try:
        _parse_json(output)
    except (json.JSONDecodeError, TypeError) as exc:
        return Score("json_valid", False, f"not JSON: {exc}")
    return Score("json_valid", True)


def field_match(field_name: str) -> Scorer:
    """Output is JSON and output[field_name] equals the expected value for that field."""
    name = f"field_match:{field_name}"

    def scorer(case: Case, output: Any) -> Score:
        try:
            parsed = _parse_json(output)
        except (json.JSONDecodeError, TypeError):
            return Score(name, False, "output is not JSON")
        if not isinstance(parsed, dict) or field_name not in parsed:
            return Score(name, False, f"output has no {field_name!r} field")
        want = case.expected.get(field_name) if isinstance(case.expected, dict) else case.expected
        got = parsed[field_name]
        passed = _normalize(got) == _normalize(want)
        return Score(name, passed, "" if passed else f"expected {want!r}, got {got!r}")

    return scorer


def regex(pattern: str) -> Scorer:
    """Output matches a regular expression."""
    compiled = re.compile(pattern, re.IGNORECASE | re.DOTALL)
    name = f"regex:{pattern}"

    def scorer(case: Case, output: Any) -> Score:
        passed = compiled.search(_as_text(output)) is not None
        return Score(name, passed, "" if passed else "no match")

    return scorer


JUDGE_PROMPT = """You are grading one output from an AI system against one criterion.

Criterion: {criterion}

Input given to the system:
<input>
{input}
</input>

Reference answer (may be empty):
<reference>
{expected}
</reference>

System output:
<output>
{output}
</output>

Reply with PASS or FAIL on the first line, then one sentence explaining why."""


def llm_judge(client: LLMClient, criterion: str, *, name: str = "llm_judge") -> Scorer:
    """An LLM-as-judge scorer for one binary criterion.

    Check the judge against your own labels before trusting it, with `judge_alignment`, and
    report its true positive and true negative rates next to the score.
    """

    def scorer(case: Case, output: Any) -> Score:
        prompt = JUDGE_PROMPT.format(
            criterion=criterion,
            input=_as_text(case.input),
            expected="" if case.expected is None else _as_text(case.expected),
            output=_as_text(output),
        )
        reply = client.complete(prompt).text.strip()
        first, _, rest = reply.partition("\n")
        verdict = first.strip().upper()
        if verdict.startswith("PASS"):
            return Score(name, True, rest.strip())
        if verdict.startswith("FAIL"):
            return Score(name, False, rest.strip())
        return Score(name, False, f"unparseable judge reply: {reply[:80]!r}")

    return scorer


@dataclass(frozen=True)
class JudgeAlignment:
    """How well a judge matches human labels, with failure as the positive class."""

    tpr: float | None  # share of human-labeled failures the judge also failed
    tnr: float | None  # share of human-labeled passes the judge also passed
    failures: int
    passes: int


def judge_alignment(human: Sequence[bool], judge: Sequence[bool]) -> JudgeAlignment:
    """Compare a judge's pass/fail verdicts with human labels on the same cases.

    Overall agreement hides a judge that passes everything when most outputs are good, so
    report the two rates separately. A rate is None when the labels hold no case of that kind.
    """
    if len(human) != len(judge):
        raise ValueError("human and judge need one verdict per case")
    on_failures = [j for h, j in zip(human, judge, strict=True) if not h]
    on_passes = [j for h, j in zip(human, judge, strict=True) if h]
    tpr = sum(not j for j in on_failures) / len(on_failures) if on_failures else None
    tnr = sum(on_passes) / len(on_passes) if on_passes else None
    return JudgeAlignment(tpr, tnr, len(on_failures), len(on_passes))


_SIMPLE: dict[str, Scorer] = {
    "exact_match": exact_match,
    "contains": contains,
    "json_valid": json_valid,
}
_FACTORIES: dict[str, Callable[[str], Scorer]] = {
    "field_match": field_match,
    "regex": regex,
}


def get_scorer(spec: str) -> Scorer:
    """Build a scorer from a CLI spec such as `exact_match` or `field_match:label`."""
    name, sep, arg = spec.partition(":")
    if name in _SIMPLE and not sep:
        return _SIMPLE[name]
    if name in _FACTORIES and arg:
        return _FACTORIES[name](arg)
    known = sorted([*_SIMPLE, *(f"{n}:<arg>" for n in _FACTORIES)])
    raise ValueError(f"unknown scorer {spec!r}; choose from {', '.join(known)}")
