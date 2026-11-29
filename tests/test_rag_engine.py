"""
tests/test_rag_engine.py
Tests for the TF-IDF RAG engine: retrieval, scoring, format.
Run:  python -m pytest tests/ -v
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from engines.rag_engine import (
    tokenize, TFIDFVectorStore, query_knowledge_base,
    get_all_criteria_summary, get_chunk_by_id, _vector_store,
)
from knowledge_base.nba_knowledge_base import NBA_CHUNKS


def test_tokenize_basic():
    tokens = tokenize("What is NBA accreditation SAR?")
    assert "nba" in tokens
    assert "accreditation" in tokens
    assert "sar" in tokens
    # stop words must be excluded
    assert "what" not in tokens
    assert "is" not in tokens


def test_vector_store_built():
    assert len(_vector_store.chunks) == 26
    assert len(_vector_store.vocab) > 100
    assert len(_vector_store.tfidf_matrix) == 26


def test_retrieve_returns_results():
    results = _vector_store.retrieve("CO-PO mapping attainment", top_k=3)
    assert len(results) > 0
    for r in results:
        assert "relevance_score" in r
        assert r["relevance_score"] >= 0.0


def test_retrieve_criteria_overview():
    results = _vector_store.retrieve("9 criteria 1000 marks tier-I", top_k=5)
    ids = [r["id"] for r in results]
    assert "criteria_overview" in ids, (
        f"criteria_overview not found in top-5 results: {ids}"
    )


def test_retrieve_crit5_for_faculty_sfr():
    results = _vector_store.retrieve("faculty SFR information criterion 5", top_k=5)
    ids = [r["id"] for r in results]
    assert "crit5_docs" in ids, f"crit5_docs not in top-5: {ids}"


def test_retrieve_copo_for_mapping():
    results = _vector_store.retrieve("CO-PO mapping formula 11 POs", top_k=5)
    ids = [r["id"] for r in results]
    assert any(i in ids for i in ["copomap_01", "copomap_02"]), (
        f"Neither copomap_01 nor copomap_02 in top-5: {ids}"
    )


def test_retrieve_sar_guide():
    results = _vector_store.retrieve("SAR preparation DCS e-NBA submission", top_k=5)
    ids = [r["id"] for r in results]
    assert "sar_guide" in ids, f"sar_guide not in top-5: {ids}"


def test_retrieve_gap_analysis():
    results = _vector_store.retrieve("evidence gap missing documents analysis", top_k=5)
    ids = [r["id"] for r in results]
    assert "gap_analysis" in ids, f"gap_analysis not in top-5: {ids}"


def test_query_returns_answer_with_sources():
    result = query_knowledge_base("What are the NBA Tier-I criteria?", top_k=3)
    assert result.get("answer", "")
    assert len(result.get("sources", [])) > 0
    assert "nbaind.org" in result["answer"]


def test_query_no_result_returns_safe_message():
    result = query_knowledge_base("xyzzy irrelevant completely nonsense query", top_k=3)
    answer = result.get("answer", "")
    # Must give a helpful message, not an empty string
    assert len(answer) > 20


def test_query_includes_rich_sources():
    result = query_knowledge_base("SAR preparation steps", top_k=2)
    rich = result.get("rich_sources", [])
    assert len(rich) > 0
    assert any("id:" in s for s in rich)
    assert any("relevance:" in s for s in rich)


def test_get_all_criteria_summary_returns_chunk():
    chunk = get_all_criteria_summary()
    assert chunk.get("id") == "criteria_overview"


def test_get_chunk_by_id():
    chunk = get_chunk_by_id("tier_01")
    assert chunk is not None
    assert chunk["id"] == "tier_01"
    # Must be None for non-existent ID
    assert get_chunk_by_id("not_a_real_id") is None


def test_query_confidence_field():
    result = query_knowledge_base("faculty SFR requirements NBA", top_k=3)
    assert result.get("confidence") in ("high", "medium", "low")


def test_query_top_k_respected():
    result = query_knowledge_base("accreditation criteria marks", top_k=2)
    assert result.get("retrieved_count", 0) <= 2
