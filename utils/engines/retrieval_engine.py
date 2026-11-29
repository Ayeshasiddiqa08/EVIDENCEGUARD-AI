"""
EvidenceGuard AI 2.0 — Retrieval Engine (thin wrapper for backward compatibility)
"""
from engines.rag_engine import (  # noqa: F401 — re-export
    TFIDFVectorStore,
    tokenize,
    _vector_store,
    query_knowledge_base,
    get_all_criteria_summary,
    get_chunk_by_criteria,
    get_chunk_by_id,
    TIER1_CRITERIA,
)
