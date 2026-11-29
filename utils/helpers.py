"""
EvidenceGuard AI 2.0 — General Helpers
"""
import re


def clean_text(text: str) -> str:
    """Remove excess whitespace."""
    return re.sub(r"\s+", " ", text).strip()


def truncate(text: str, max_chars: int = 300) -> str:
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "…"
