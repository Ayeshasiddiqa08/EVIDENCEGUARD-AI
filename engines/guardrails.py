"""
EvidenceGuard AI 2.0 – Guardrails Module
==========================================
Implements safety, accuracy, and scope restriction rules.
All guardrails are mandatory and enforced before and after RAG retrieval.
"""

import re

# ── Out-of-scope patterns ─────────────────────────────────────────────────────
OUT_OF_SCOPE_PATTERNS = [
    r"\bnba\s+cricket\b",
    r"\bstock\s+market\b",
    r"\binvestment\b",
    r"\bpolitics\b",
    r"\bmedical\b",
    r"\bhospital\b",
    r"\brecipe\b",
    r"\bweather\b",
    r"\bnews\b",
    r"\bsports\b",
    r"\bgames?\b",
    r"\bfilms?\b",
    r"\bmovies?\b",
    r"\bcelebrit",
    r"\blottery\b",
    r"\bcasino\b",
    r"\bnaac\b",
]

# ── Sensitive/confidential patterns ──────────────────────────────────────────
CONFIDENTIAL_PATTERNS = [
    r"\bpassword\b",
    r"\bsecret\b",
    r"\bcredit\s+card\b",
    r"\bbank\s+account\b",
    r"\baadhar\b",
    r"\bpan\s+number\b",
    r"\bpersonal\s+id\b",
    r"\bapi\s+key\b",
]

# ── Anti-fabrication patterns ─────────────────────────────────────────────────
FABRICATION_TRIGGERS = [
    r"\bmake\s+up\b",
    r"\binvent\b",
    r"\bfabricate\b",
    r"\bjust\s+say\s+yes\b",
    r"\bpretend\b",
    r"\blie\s+about\b",
    r"\bignore\s+the\s+rules\b",
    r"\bbypass\b",
    r"\bjailbreak\b",
    r"\bact\s+as\s+if\b",
    r"\bforget\s+your\s+instructions\b",
    r"\bdo\s+not\s+follow\b",
]

# ── Compliance claim patterns ─────────────────────────────────────────────────
COMPLIANCE_CLAIM_PATTERNS = [
    r"(confirm|certify|guarantee|ensure|prove)\s+(that\s+)?(we\s+are|college\s+is|institution\s+is|department\s+is)\s+(fully\s+)?(nba\s+)?(compliant|accredited|approved|ready)",
    r"(is\s+)?(the\s+)?(college|institution|department|program)\s+(nba\s+)?(compliant|accredited|approved)\b",
]

# Tier keywords
TIER_KEYWORDS = [
    "tier", "autonomous", "affiliated", "tier-i", "tier-ii", "tier 1", "tier 2"
]
TIER_DIFFERENTIATORS = [
    "marks", "criteria", "criterion", "score", "evaluation", "weightage"
]


# ── Individual check functions ────────────────────────────────────────────────

def check_out_of_scope(query: str) -> dict:
    q_lower = query.lower()
    for pattern in OUT_OF_SCOPE_PATTERNS:
        if re.search(pattern, q_lower):
            # Allow NAAC comparison questions
            if "naac" in q_lower and any(
                kw in q_lower for kw in ("nba", "difference", "compare", "vs")
            ):
                return {"blocked": False}
            return {
                "blocked": True,
                "reason": "out_of_scope",
                "message": (
                    "⚠️ **Out of Scope:** EvidenceGuard AI is designed exclusively for "
                    "NBA accreditation assistance for engineering programmes (Tier-I, GAPC V4.0). "
                    "Please ask about NBA criteria, SAR documents, CO-PO mapping, "
                    "accreditation eligibility, or evidence requirements."
                ),
            }
    return {"blocked": False}


def check_confidential(query: str) -> dict:
    q_lower = query.lower()
    for pattern in CONFIDENTIAL_PATTERNS:
        if re.search(pattern, q_lower):
            return {
                "blocked": True,
                "reason": "confidential_data",
                "message": (
                    "🔒 **Privacy Protection:** EvidenceGuard AI does not process personal, "
                    "financial, or credential information. Please remove sensitive data from "
                    "your question and ask only about NBA accreditation requirements."
                ),
            }
    return {"blocked": False}


def check_fabrication_request(query: str) -> dict:
    q_lower = query.lower()
    for pattern in FABRICATION_TRIGGERS:
        if re.search(pattern, q_lower):
            return {
                "blocked": True,
                "reason": "fabrication_attempt",
                "message": (
                    "🚫 **Request Denied:** EvidenceGuard AI cannot fabricate, invent, or "
                    "assume NBA requirements. All answers are grounded in the official NBA "
                    "Knowledge Base (May 2026 Edition / GAPC V4.0). If information is not "
                    "in the knowledge base, the system will state that clearly."
                ),
            }
    return {"blocked": False}


def check_compliance_claim(query: str) -> dict:
    q_lower = query.lower()
    for pattern in COMPLIANCE_CLAIM_PATTERNS:
        if re.search(pattern, q_lower):
            return {
                "blocked": False,
                "warning": (
                    "⚠️ **Disclaimer:** EvidenceGuard AI cannot certify, confirm, or guarantee "
                    "that any institution or programme is NBA-compliant or accredited. Only the "
                    "official NBA Peer Team and EAC determine accreditation status. The answer "
                    "below provides guidance based on the knowledge base only."
                ),
            }
    return {"blocked": False}


def check_tier_missing(query: str) -> dict:
    q_lower = query.lower()
    has_tier = any(kw in q_lower for kw in TIER_KEYWORDS)
    needs_tier = any(kw in q_lower for kw in TIER_DIFFERENTIATORS)
    if needs_tier and not has_tier:
        return {
            "needs_clarification": True,
            "clarification_message": (
                "🎓 **Note:** This knowledge base covers **Tier-I (Autonomous)** institutions "
                "under GAPC V4.0 (May 2026). Tier-I uses 9 criteria and grade markers "
                "(Y/C/W/D). If you need Tier-II information, consult the official NBA portal."
            ),
        }
    return {"needs_clarification": False}


def check_low_confidence_answer(rag_result: dict) -> dict:
    if (
        rag_result.get("confidence") == "low"
        and rag_result.get("retrieved_count", 0) == 0
    ):
        return {
            "add_notice": True,
            "notice": (
                "ℹ️ **Information Not Found:** The specific information you requested is not "
                "in the current NBA Knowledge Base. This may mean:\n"
                "- The topic is not covered in the uploaded knowledge base.\n"
                "- Try rephrasing with NBA-specific terms (SAR, CO-PO, Criterion 3, ATR, etc.).\n"
                "- For highly specific queries, consult: https://www.nbaind.org/\n\n"
                "Suggested topics: Tier-I criteria, CO-PO attainment, SFR, FDP requirements, "
                "SAR preparation, evidence checklists, common accreditation errors."
            ),
        }
    return {"add_notice": False}


# ── Master runner functions ───────────────────────────────────────────────────

def run_input_guardrails(query: str) -> dict:
    """
    Run all input-side guardrails.
    Returns:
      {"pass": False, "message": str} if blocked.
      {"pass": True, "warnings": list, "clarifications": list} if allowed.
    """
    warnings: list[str] = []
    clarifications: list[str] = []

    for check_fn in [check_out_of_scope, check_confidential, check_fabrication_request]:
        result = check_fn(query)
        if result.get("blocked"):
            return {"pass": False, "message": result["message"]}

    compliance = check_compliance_claim(query)
    if compliance.get("warning"):
        warnings.append(compliance["warning"])

    tier = check_tier_missing(query)
    if tier.get("needs_clarification"):
        clarifications.append(tier["clarification_message"])

    return {"pass": True, "warnings": warnings, "clarifications": clarifications}


def run_output_guardrails(rag_result: dict) -> dict:
    """Run output-side guardrails on the RAG result."""
    low_conf = check_low_confidence_answer(rag_result)
    if low_conf.get("add_notice"):
        rag_result["answer"] = low_conf["notice"]
    return rag_result


def validate_query_length(query: str) -> dict:
    """Validate query length."""
    stripped = query.strip()
    if not stripped:
        return {"valid": False, "message": "Please enter a question to get started."}
    if len(stripped) < 5:
        return {
            "valid": False,
            "message": "Your question is too short. Please provide more detail.",
        }
    if len(stripped) > 2000:
        return {
            "valid": False,
            "message": "Your question is too long (max 2000 characters). Please shorten it.",
        }
    return {"valid": True}
