"""Problem 9: keyword search, vector search, rank fusion, and retrieval metrics.

Read README.md in this folder one stage at a time, then run:

    pytest 09_hybrid_search -k stage1

The data loader at the top is given. Write the functions.
"""

from __future__ import annotations

import importlib.util
import sys
from collections.abc import Callable
from pathlib import Path

# Load the shared data from the problem folder, whichever copy of this file runs.
_path = Path(__file__).resolve().parent.parent / "09_hybrid_search" / "policy_data.py"
_spec = importlib.util.spec_from_file_location("_policy_data", _path)
assert _spec and _spec.loader
data = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = data
_spec.loader.exec_module(data)


# Stage 1 -------------------------------------------------------------------


def tokenize(text: str) -> list[str]:
    raise NotImplementedError


def bm25_rank(query: str, docs: dict[str, str], k1: float = 1.5, b: float = 0.75) -> list[str]:
    raise NotImplementedError


# Stage 2 -------------------------------------------------------------------


def cosine(a: list[float], b: list[float]) -> float:
    raise NotImplementedError


def vector_rank(query: str, docs: dict[str, str]) -> list[str]:
    raise NotImplementedError


# Stage 3 -------------------------------------------------------------------


def rrf(rankings: list[list[str]], k: int = 60) -> list[str]:
    raise NotImplementedError


def hybrid_rank(query: str, docs: dict[str, str]) -> list[str]:
    raise NotImplementedError


# Stage 4 -------------------------------------------------------------------


def recall_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    raise NotImplementedError


def reciprocal_rank(ranked: list[str], relevant: set[str]) -> float:
    raise NotImplementedError


def evaluate(
    rank: Callable[[str, dict[str, str]], list[str]],
    eval_set: list[tuple[str, set[str]]],
    docs: dict[str, str],
    k: int = 3,
) -> dict[str, float]:
    raise NotImplementedError
