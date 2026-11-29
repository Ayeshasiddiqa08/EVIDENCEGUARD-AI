"""
EvidenceGuard AI 2.0 – CO-PO Mapping Guidance Module
======================================================
Provides CO-PO mapping guidance based on GAPC V4.0 (11 POs).
"""

import sys
import os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from engines.rag_engine import query_knowledge_base

# GAPC V4.0 — 11 Programme Outcomes
GAPC_V4_POS = [
    {"id": "PO1",  "name": "Engineering Knowledge",
     "summary": "Apply mathematics, science, and engineering fundamentals."},
    {"id": "PO2",  "name": "Problem Analysis",
     "summary": "Identify, formulate, and analyse complex engineering problems."},
    {"id": "PO3",  "name": "Design/Development of Solutions",
     "summary": "Design solutions considering health, safety, and sustainability."},
    {"id": "PO4",  "name": "Conduct Investigations",
     "summary": "Research-based investigation of complex problems."},
    {"id": "PO5",  "name": "Modern Tool Usage",
     "summary": "Create, select, and apply appropriate engineering tools."},
    {"id": "PO6",  "name": "The Engineer and Society",
     "summary": "Assess societal, health, safety, legal, cultural issues."},
    {"id": "PO7",  "name": "Environment and Sustainability",
     "summary": "Understand impact of engineering solutions on society and environment."},
    {"id": "PO8",  "name": "Ethics",
     "summary": "Apply ethical principles and professional responsibilities."},
    {"id": "PO9",  "name": "Individual and Team Work",
     "summary": "Function effectively as individual and team member/leader."},
    {"id": "PO10", "name": "Communication",
     "summary": "Communicate effectively on complex engineering activities."},
    {"id": "PO11", "name": "Project Management and Finance",
     "summary": "Apply engineering management principles to projects."},
]

# CO-PO mapping scale
MAPPING_SCALE = {
    0: "No Correlation",
    1: "Low/Slight Correlation",
    2: "Moderate Correlation",
    3: "High/Substantial Correlation",
}


def get_pos() -> list[dict]:
    """Return the 11 GAPC V4.0 Programme Outcomes."""
    return GAPC_V4_POS


def get_mapping_scale() -> dict:
    """Return the 4-level CO-PO mapping scale."""
    return MAPPING_SCALE


def calculate_co_attainment(
    direct_attainment: float, indirect_attainment: float,
    direct_weight: float = 0.80, indirect_weight: float = 0.20
) -> dict:
    """
    Calculate total CO attainment using the NBA formula.
    Default weights: 80% direct + 20% indirect.

    Args:
        direct_attainment:  Direct attainment value (0.0–3.0 scale).
        indirect_attainment: Indirect (exit survey) attainment value (0.0–3.0 scale).
        direct_weight:      Weight for direct attainment (default 0.80).
        indirect_weight:    Weight for indirect attainment (default 0.20).

    Returns:
        dict with total, direct_component, indirect_component, target_met_examples.
    """
    if abs(direct_weight + indirect_weight - 1.0) > 0.001:
        raise ValueError("direct_weight + indirect_weight must equal 1.0")

    direct_component   = round(direct_weight   * direct_attainment,   4)
    indirect_component = round(indirect_weight * indirect_attainment, 4)
    total              = round(direct_component + indirect_component, 4)

    return {
        "direct_attainment":   direct_attainment,
        "indirect_attainment": indirect_attainment,
        "direct_weight":       direct_weight,
        "indirect_weight":     indirect_weight,
        "direct_component":    direct_component,
        "indirect_component":  indirect_component,
        "total_attainment":    total,
        "formula": (
            f"({direct_weight} × {direct_attainment}) + "
            f"({indirect_weight} × {indirect_attainment}) = "
            f"{direct_component} + {indirect_component} = {total}"
        ),
        "note": "Scale is 0–3.0. Typical target threshold is set course-specifically.",
    }


def get_copo_guidance() -> dict:
    """Return KB-grounded CO-PO mapping and attainment guidance."""
    result = query_knowledge_base("CO-PO mapping attainment formula 11 POs GAPC V4.0", top_k=3)
    return {
        "pos":        GAPC_V4_POS,
        "scale":      MAPPING_SCALE,
        "guidance":   result.get("answer", ""),
        "sources":    result.get("sources", []),
    }
