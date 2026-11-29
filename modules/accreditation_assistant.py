"""
EvidenceGuard AI 2.0 – Accreditation Assistant Module
=======================================================
Central coordinator that ties RAG, guardrails, IBM Granite,
evidence checking, and gap analysis into a single query interface.
"""

import sys
import os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from engines.rag_engine import query_knowledge_base, TIER1_CRITERIA
from engines.guardrails import (
    run_input_guardrails,
    run_output_guardrails,
    validate_query_length,
)

# IBM Granite (graceful fallback if unavailable)
try:
    from engines.ibm_granite_engine import generate_response as granite_generate
    from engines.ibm_granite_engine import check_granite_connection
except ImportError:
    def granite_generate(q, chunks):
        return {"answer": None, "model": "tfidf_local", "fallback": True, "sources": []}
    def check_granite_connection():
        return {"sdk_installed": False, "connected": False, "error": "Module not available"}


def ask(question: str, top_k: int = 3, use_ibm: bool = True) -> dict:
    """
    Main query function for EvidenceGuard AI.

    Pipeline:
      1. Validate query length.
      2. Run input guardrails.
      3. TF-IDF RAG retrieval.
      4. IBM Granite augmentation (if available and use_ibm=True).
      5. Output guardrails.
      6. Return structured response.

    Args:
        question: Faculty member's question (natural language).
        top_k:    Number of chunks to retrieve (1–5).
        use_ibm:  Whether to attempt IBM Granite augmentation.

    Returns:
        dict with: success, answer, sources, criteria, confidence,
                   retrieved_count, model, warnings, clarifications.
    """
    top_k = min(max(top_k, 1), 5)

    # Step 1: Length validation
    length_check = validate_query_length(question)
    if not length_check["valid"]:
        return {
            "success":   False,
            "blocked":   False,
            "error":     length_check["message"],
            "answer":    length_check["message"],
            "sources":   [],
            "criteria":  [],
            "confidence": "blocked",
            "retrieved_count": 0,
            "model":     "none",
        }

    # Step 2: Input guardrails
    guard = run_input_guardrails(question)
    if not guard["pass"]:
        return {
            "success":   False,
            "blocked":   True,
            "answer":    guard["message"],
            "sources":   [],
            "criteria":  [],
            "confidence": "blocked",
            "retrieved_count": 0,
            "model":     "none",
            "warnings":  [],
            "clarifications": [],
        }

    warnings       = guard.get("warnings", [])
    clarifications = guard.get("clarifications", [])

    # Step 3: RAG retrieval
    rag_result = query_knowledge_base(question, top_k=top_k)

    # Step 4: IBM Granite augmentation (optional)
    if use_ibm:
        granite_result = granite_generate(question, rag_result.get("_chunks", []))
        if granite_result.get("answer"):
            rag_result["answer"] = granite_result["answer"]
            rag_result["model"]  = granite_result["model"]
        else:
            rag_result["model"] = "tfidf_local"
    else:
        rag_result["model"] = "tfidf_local"

    # Step 5: Output guardrails
    rag_result = run_output_guardrails(rag_result)

    # Step 6: Assemble response
    answer_parts = []
    if clarifications:
        answer_parts.extend(clarifications)
    if warnings:
        answer_parts.extend(warnings)
    answer_parts.append(rag_result["answer"])

    return {
        "success":         True,
        "blocked":         False,
        "query":           question,
        "answer":          "\n\n".join(answer_parts),
        "sources":         rag_result.get("sources", []),
        "rich_sources":    rag_result.get("rich_sources", []),
        "criteria":        rag_result.get("criteria", []),
        "confidence":      rag_result.get("confidence", "unknown"),
        "retrieved_count": rag_result.get("retrieved_count", 0),
        "model":           rag_result.get("model", "tfidf_local"),
        "warnings":        warnings,
        "clarifications":  clarifications,
    }


def get_system_status() -> dict:
    """Return a safe (non-secret) system status summary."""
    granite_status = check_granite_connection()
    from knowledge_base.nba_knowledge_base import NBA_CHUNKS
    return {
        "kb_chunks":       len(NBA_CHUNKS),
        "kb_edition":      "NBA May 2026 / GAPC V4.0",
        "tier":            "Tier-I",
        "criteria_count":  len(TIER1_CRITERIA),
        "rag_engine":      "TF-IDF Cosine Similarity (local, no API needed)",
        "ibm_sdk":         granite_status.get("sdk_installed", False),
        "ibm_connected":   granite_status.get("connected", False),
        "ibm_model":       granite_status.get("model_id", "ibm/granite-13b-instruct-v2"),
        "ibm_error":       granite_status.get("error"),
        "mode":            "ibm_granite" if granite_status.get("connected") else "tfidf_local",
    }
