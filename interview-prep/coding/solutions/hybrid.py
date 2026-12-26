"""Reference solution: keyword search, vector search, rank fusion, and retrieval metrics."""

from __future__ import annotations

import importlib.util
import math
import re
import sys
from collections import Counter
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
    return re.findall(r"[a-z0-9]+", text.lower())


def bm25_rank(query: str, docs: dict[str, str], k1: float = 1.5, b: float = 0.75) -> list[str]:
    tokens = {doc_id: tokenize(text) for doc_id, text in docs.items()}
    n_docs = len(docs)
    avg_len = sum(len(t) for t in tokens.values()) / n_docs
    df = Counter(term for t in tokens.values() for term in set(t))
    scores: dict[str, float] = {}
    for doc_id, terms in tokens.items():
        counts = Counter(terms)
        score = 0.0
        for term in set(tokenize(query)):
            if term not in df:
                continue
            idf = math.log(1 + (n_docs - df[term] + 0.5) / (df[term] + 0.5))
            tf = counts[term]
            score += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * len(terms) / avg_len))
        if score > 0:
            scores[doc_id] = score
    return sorted(scores, key=lambda d: (-scores[d], d))


# Stage 2 -------------------------------------------------------------------


def cosine(a: list[float], b: list[float]) -> float:
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    if not norm_a or not norm_b:
        return 0.0
    return sum(x * y for x, y in zip(a, b, strict=True)) / (norm_a * norm_b)


def vector_rank(query: str, docs: dict[str, str]) -> list[str]:
    q = data.embed(query)
    scores = {doc_id: cosine(q, data.embed(text)) for doc_id, text in docs.items()}
    return sorted((d for d in scores if scores[d] > 0), key=lambda d: (-scores[d], d))


# Stage 3 -------------------------------------------------------------------


def rrf(rankings: list[list[str]], k: int = 60) -> list[str]:
    """Reciprocal rank fusion: each list adds 1 / (k + rank) to every document in it."""
    scores: dict[str, float] = {}
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + 1 / (k + rank)
    return sorted(scores, key=lambda d: (-scores[d], d))


def hybrid_rank(query: str, docs: dict[str, str]) -> list[str]:
    return rrf([bm25_rank(query, docs), vector_rank(query, docs)])


# Stage 4 -------------------------------------------------------------------


def recall_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    if not relevant:
        raise ValueError("a labeled query needs at least one relevant document")
    return len(set(ranked[:k]) & relevant) / len(relevant)


def reciprocal_rank(ranked: list[str], relevant: set[str]) -> float:
    for rank, doc_id in enumerate(ranked, start=1):
        if doc_id in relevant:
            return 1 / rank
    return 0.0


def evaluate(
    rank: Callable[[str, dict[str, str]], list[str]],
    eval_set: list[tuple[str, set[str]]],
    docs: dict[str, str],
    k: int = 3,
) -> dict[str, float]:
    runs = [(rank(query, docs), relevant) for query, relevant in eval_set]
    return {
        f"recall@{k}": sum(recall_at_k(r, rel, k) for r, rel in runs) / len(runs),
        "mrr": sum(reciprocal_rank(r, rel) for r, rel in runs) / len(runs),
    }
