"""Stage-by-stage tests for problem 9. Run one stage at a time with -k stage1, -k stage2..."""

import math

import pytest


@pytest.fixture
def h(load):
    return load(__file__, "hybrid")


# Stage 1: keyword search with BM25


def test_stage1_tokenize(h):
    assert h.tokenize("Lumbar MRI (CPT 72148)!") == ["lumbar", "mri", "cpt", "72148"]


def test_stage1_bm25_finds_an_exact_code(h):
    assert h.bm25_rank("27447", h.data.DOCS) == ["D5"]


def test_stage1_bm25_score_by_hand(h):
    docs = {"a": "prior auth", "b": "auth auth form", "c": "billing"}
    ranked = h.bm25_rank("auth", docs, k1=1.5, b=0.75)
    assert ranked == ["b", "a"]  # more mentions, despite the longer document
    assert "c" not in ranked  # no match, no score, not listed


def test_stage1_bm25_misses_synonyms(h):
    # "prior auth" never appears in the policy that says "precertification".
    assert h.bm25_rank("prior auth for a back mri", h.data.DOCS)[:3].count("D1") == 0


# Stage 2: vector search


def test_stage2_cosine(h):
    assert h.cosine([1.0, 0.0], [1.0, 0.0]) == pytest.approx(1.0)
    assert h.cosine([1.0, 0.0], [0.0, 2.0]) == pytest.approx(0.0)
    assert h.cosine([1.0, 1.0], [1.0, 0.0]) == pytest.approx(1 / math.sqrt(2))
    assert h.cosine([0.0, 0.0], [1.0, 0.0]) == 0.0  # no divide-by-zero


def test_stage2_vector_search_finds_synonyms(h):
    assert h.vector_rank("prior auth for a back mri", h.data.DOCS)[0] == "D1"


def test_stage2_vector_search_misses_exact_codes(h):
    assert h.vector_rank("27447", h.data.DOCS) == []


# Stage 3: reciprocal rank fusion


def test_stage3_rrf_by_hand(h):
    fused = h.rrf([["a", "b", "c"], ["c", "a"]], k=60)
    # a: 1/61 + 1/62, c: 1/63 + 1/61, b: 1/62
    assert fused == ["a", "c", "b"]


def test_stage3_rrf_breaks_ties_by_id(h):
    assert h.rrf([["b"], ["a"]]) == ["a", "b"]


def test_stage3_hybrid_keeps_both_wins(h):
    docs = h.data.DOCS
    assert h.hybrid_rank("27447", docs)[0] == "D5"
    assert "D1" in h.hybrid_rank("prior auth for a back mri", docs)[:3]


# Stage 4: measure it


def test_stage4_metrics(h):
    assert h.recall_at_k(["x", "a", "y", "b"], {"a", "b"}, k=3) == 0.5
    assert h.reciprocal_rank(["x", "y", "a"], {"a"}) == pytest.approx(1 / 3)
    assert h.reciprocal_rank(["x"], {"a"}) == 0.0
    with pytest.raises(ValueError):
        h.recall_at_k(["a"], set(), k=1)


def test_stage4_hybrid_beats_either_alone(h):
    d, ev = h.data.DOCS, h.data.EVAL
    keyword = h.evaluate(h.bm25_rank, ev, d, k=3)
    vector = h.evaluate(h.vector_rank, ev, d, k=3)
    hybrid = h.evaluate(h.hybrid_rank, ev, d, k=3)
    assert keyword["recall@3"] == pytest.approx(4 / 6)
    assert vector["recall@3"] == pytest.approx(5 / 6)
    assert hybrid["recall@3"] == pytest.approx(1.0)
    assert hybrid["mrr"] > max(keyword["mrr"], vector["mrr"])
