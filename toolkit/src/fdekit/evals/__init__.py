"""Eval harness: datasets, binary scorers, a runner with a trace store, and a CI gate."""

from fdekit.evals.dataset import Case, load_cases
from fdekit.evals.report import EvalReport, build_report
from fdekit.evals.runner import CaseResult, TargetOutput, run_eval
from fdekit.evals.scorers import Score, Scorer, get_scorer, llm_judge

__all__ = [
    "Case",
    "CaseResult",
    "EvalReport",
    "Score",
    "Scorer",
    "TargetOutput",
    "build_report",
    "get_scorer",
    "llm_judge",
    "load_cases",
    "run_eval",
]
