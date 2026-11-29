"""
EvidenceGuard AI 2.0 – Gap Analysis Module
============================================
Provides criterion-wise gap analysis against NBA Tier-I requirements.
Based on the 3-Tier Verification Model in the NBA Knowledge Base.
C5 = Faculty Information | C6 = Faculty Contributions | C7 = Facilities |
C8 = CQI/ATRs | C9 = Institutional Support and Governance
"""

import sys
import os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from engines.rag_engine import query_knowledge_base


# High-risk gap categories per criterion — corrected for GAPC V4.0 May 2026
# [VERIFY-SOURCE]: All items sourced from NBA KB gap_analysis and criterion chunks.
CRITERION_RISK_AREAS = {
    "C1": [
        "Missing stakeholder consultation logs for PEO revision",
        "Vision/Mission mismatch between website and course files",
        "PEO-PO mapping matrix absent",
        "PSOs not defined (minimum 2 required [VERIFY-SOURCE])",
        "PEO review not documented across evaluation years",
    ],
    "C2": [
        "Board of Studies/Academic Council approval minutes absent",
        "SDG integration evidence (C2.7) missing",
        "LMS/NPTEL usage logs absent",
        "Lesson plans missing or not updated date-wise",
        "Project rubrics absent or generic (not CO-linked)",
    ],
    "C3": [
        "Using legacy 12-PO structure instead of 11-PO GAPC V4.0",
        "ATRs missing when CO/PO attainment targets not met",
        "Using '0' or blank instead of '-' in CO-PO matrix",
        "Blanket attainment target used for all courses (not course-specific)",
        "SDG integration evidence (C3.6) missing",
        "Indirect feedback not collected or not analysed",
    ],
    "C4": [
        "Student enrollment figures not matching central admission registers",
        "Placement offer letters absent for claimed placed students",
        "Backlog statistics understated or inaccurately reported",
        "CGPA distribution charts missing",
        "C4.2 formula version discrepancy — verify current Manual",
    ],
    "C5": [
        "PoP (Professor of Practice) percentage exceeding 20% cap [VERIFY-SOURCE]",
        "Faculty retention formula version mismatch (2026 vs 2024 SAR)",
        "Wrong SFR scoring table used (use 2026 Manual, not 2024 SAR)",
        "PhD faculty percentage below minimum threshold",
        "Faculty data not reconciled across C5, C6 and C9 first-year SFR",
        "Cadre ratio documentation missing or incomplete",
    ],
    "C6": [
        "Research records placed under C5 instead of C6",
        "Non-indexed or predatory journal papers listed",
        "DOI or indexing proof (Scopus/WoS) absent for listed publications",
        "Author affiliation with current institution not verified",
        "FDP/STTP certificates shorter than required duration",
        "PhD supervision records incomplete or absent",
    ],
    "C7": [
        "Lab manuals without CO statements at each experiment setup",
        "Safety equipment present but service/calibration logs absent",
        "Software licenses expired during the evaluation period",
        "Equipment calibration logs missing",
        "Adequacy of facilities not demonstrated (mere ownership claimed)",
    ],
    "C8": [
        "Feedback forms collected but not tabulated or analysed",
        "ATRs missing for every CO/PO attainment target-miss year",
        "Close-the-loop effectiveness evidence absent",
        "DAB/PAC minutes without evidence of follow-up actions",
        "Academic audit records not compiled under C8.2",
    ],
    "C9": [
        "Financial figures inconsistent with audited balance sheets",
        "First-year SFR formula using wrong Manual version (2024 vs 2026)",
        "FPADS records incomplete or absent",
        "Governance body meeting minutes absent or unsigned",
        "IQAC activity reports not compiled",
        "CapEx/OpEx budget utilisation records incomplete",
    ],
}


def run_gap_analysis(
    criteria_codes: list = None,
    evidence_store: list = None,
) -> dict:
    """
    Run a gap analysis for specified criteria (or all if none specified).

    Args:
        criteria_codes:  List like ["C3", "C5", "C7"]. Pass None for all 9.
        evidence_store:  Optional list of evidence records from session_state.
                         When provided, analysis includes actual evidence coverage.

    Returns:
        dict with per-criterion risk areas, evidence coverage and KB guidance.
    """
    if criteria_codes is None:
        criteria_codes = list(CRITERION_RISK_AREAS.keys())

    # Build criterion → evidence coverage map from uploaded docs
    covered_criteria: set = set()
    docs_by_criterion: dict = {}
    if evidence_store:
        for rec in evidence_store:
            criterion = rec.get("criterion", "")
            for code in ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9"]:
                if criterion.startswith(code):
                    covered_criteria.add(code)
                    docs_by_criterion.setdefault(code, []).append({
                        "filename": rec.get("filename", ""),
                        "status":   rec.get("status", "Uploaded"),
                    })

    results = {}
    for code in criteria_codes:
        code = code.strip().upper()
        risk_areas = CRITERION_RISK_AREAS.get(code, [])

        # KB-grounded guidance
        rag = query_knowledge_base(
            f"evidence gap missing documents {code} criterion requirements",
            top_k=2,
        )

        evidence_docs = docs_by_criterion.get(code, [])
        has_evidence  = bool(evidence_docs)
        verified_docs = [d for d in evidence_docs if d["status"] == "Verified"]

        results[code] = {
            "criterion":       code,
            "risk_areas":      risk_areas,
            "kb_guidance":     rag.get("answer", ""),
            "sources":         rag.get("sources", []),
            "evidence_docs":   evidence_docs,
            "has_evidence":    has_evidence,
            "verified_count":  len(verified_docs),
            "total_docs":      len(evidence_docs),
            "coverage_status": (
                "No Evidence" if not has_evidence else
                "Verified"    if verified_docs else
                "Uploaded — Pending Review"
            ),
        }

    return {
        "gap_analysis":     results,
        "criteria_checked": criteria_codes,
        "covered_criteria": sorted(covered_criteria),
        "note": (
            "This gap analysis is based on the NBA Knowledge Base "
            "(May 2026 Edition / GAPC V4.0, Tier-I) and your uploaded evidence. "
            "It identifies common risk areas — it does NOT replace a mock peer visit "
            "or official NBA Peer Team evaluation."
        ),
    }
