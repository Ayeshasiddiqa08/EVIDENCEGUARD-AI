"""
EvidenceGuard AI 2.0 – Evidence Checker Module
================================================
Provides criterion-wise evidence completeness checking
based on the NBA Knowledge Base.
"""

import sys
import os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from engines.rag_engine import query_knowledge_base
from engines.guardrails import run_output_guardrails

# Criterion-wise evidence keywords for targeted retrieval
CRITERION_EVIDENCE_MAP = {
    "C1": "vision mission PEO stakeholder consultation documents criterion 1",
    "C2": "curriculum teaching learning ICT LMS academic calendar lesson plan criterion 2",
    "C3": "CO-PO mapping attainment course outcome program outcome ATR criterion 3",
    "C4": "student performance enrollment placement offer letters criterion 4",
    "C5": "faculty SFR research publications FDP patent criterion 5",
    "C6": "laboratories facilities lab manual stock register criterion 6",
    "C7": "CQI continuous quality improvement feedback ATR DAB PAC criterion 7",
    "C8": "first year academics anti-ragging mentoring criterion 8",
    "C9": "governance financial resources student support placement criterion 9",
}


def check_evidence_requirements(criterion_code: str, submitted_docs: list = None) -> dict:
    """
    Return evidence requirements for a given criterion based on the KB.

    Args:
        criterion_code: e.g., "C1", "C3", "C5"
        submitted_docs: Optional list of document names already prepared.

    Returns:
        dict with 'criterion', 'requirements', 'submitted', 'notes', 'sources'
    """
    code = criterion_code.strip().upper()
    query = CRITERION_EVIDENCE_MAP.get(
        code,
        f"documents required evidence checklist {criterion_code}"
    )

    rag_result = query_knowledge_base(query, top_k=3)
    rag_result = run_output_guardrails(rag_result)

    submitted = submitted_docs or []
    notes = []

    if submitted:
        notes.append(
            f"✅ You listed {len(submitted)} document(s): "
            + ", ".join(f"`{d}`" for d in submitted[:5])
            + ("..." if len(submitted) > 5 else "")
        )
        notes.append(
            "⚠️ Compare your documents against the requirements below. "
            "EvidenceGuard AI provides guidance only — only an NBA Peer Team "
            "can verify actual compliance."
        )
    else:
        notes.append(
            "ℹ️ No documents listed. Showing all requirements for this criterion."
        )

    return {
        "criterion":    code,
        "requirements": rag_result.get("answer", ""),
        "submitted":    submitted,
        "notes":        notes,
        "sources":      rag_result.get("sources", []),
        "confidence":   rag_result.get("confidence", "unknown"),
    }
