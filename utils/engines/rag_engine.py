"""
EvidenceGuard AI 2.0 – RAG Engine
===================================
Retrieval-Augmented Generation using TF-IDF + cosine similarity.
No external API required for retrieval. Response synthesis is template-based,
grounded in retrieved knowledge-base chunks.

Primary knowledge source: NBA Manual May 2026 Edition / GAPC V4.0
Covers: Tier-I UG Engineering, 9-criterion framework, 1000 marks.
"""

from __future__ import annotations

import math
import re
import sys
import os

# Allow import from project root when running directly
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from knowledge_base.nba_knowledge_base import NBA_CHUNKS


# ─────────────────────────────────────────────────────────────────────────────
# Text Preprocessing
# ─────────────────────────────────────────────────────────────────────────────

STOP_WORDS = {
    "a", "an", "the", "is", "it", "in", "on", "of", "for", "to", "and",
    "or", "but", "with", "this", "that", "are", "was", "be", "as", "at",
    "by", "from", "do", "does", "what", "how", "which", "can", "i", "me",
    "my", "we", "you", "he", "she", "they", "us", "our", "your", "its",
    "have", "has", "had", "not", "no", "if", "then", "so", "about", "than",
    "should", "would", "could", "will", "need", "want", "tell", "give",
    "please", "explain", "describe", "list", "show", "get", "make",
}


def tokenize(text: str) -> list[str]:
    """Lowercase, strip punctuation, remove stop words."""
    tokens = re.findall(r"[a-zA-Z0-9]+", text.lower())
    return [t for t in tokens if t not in STOP_WORDS and len(t) > 1]


# ─────────────────────────────────────────────────────────────────────────────
# TF-IDF Vector Store
# ─────────────────────────────────────────────────────────────────────────────

class TFIDFVectorStore:
    """
    In-memory TF-IDF vector store built at import time over NBA_CHUNKS.
    Provides cosine-similarity-based retrieval with no external dependencies.
    """

    def __init__(self, chunks: list[dict]) -> None:
        self.chunks = chunks
        # Tokenise title + content (title weighted 2x for relevance)
        self.doc_tokens = [
            tokenize(c["title"] + " " + c["title"] + " " + c["content"])
            for c in chunks
        ]
        self.vocab = self._build_vocab()
        self.idf = self._compute_idf()
        self.tfidf_matrix = [self._tfidf(tokens) for tokens in self.doc_tokens]

    def _build_vocab(self) -> list[str]:
        vocab_set: set[str] = set()
        for tokens in self.doc_tokens:
            vocab_set.update(tokens)
        return sorted(vocab_set)

    def _compute_idf(self) -> dict[str, float]:
        N = len(self.doc_tokens)
        idf: dict[str, float] = {}
        for term in self.vocab:
            df = sum(1 for tokens in self.doc_tokens if term in tokens)
            idf[term] = math.log((N + 1) / (df + 1)) + 1  # smoothed IDF
        return idf

    def _tf(self, tokens: list[str]) -> dict[str, float]:
        tf: dict[str, int] = {}
        for t in tokens:
            tf[t] = tf.get(t, 0) + 1
        total = max(len(tokens), 1)
        return {t: count / total for t, count in tf.items()}

    def _tfidf(self, tokens: list[str]) -> dict[str, float]:
        tf = self._tf(tokens)
        return {t: tf.get(t, 0) * self.idf.get(t, 0) for t in self.vocab}

    def _cosine_similarity(self, vec_a: dict, vec_b: dict) -> float:
        dot = sum(vec_a[t] * vec_b[t] for t in self.vocab)
        norm_a = math.sqrt(sum(v * v for v in vec_a.values()))
        norm_b = math.sqrt(sum(v * v for v in vec_b.values()))
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return dot / (norm_a * norm_b)

    def retrieve(
        self, query: str, top_k: int = 3, min_score: float = 0.01
    ) -> list[dict]:
        """
        Retrieve top-k most relevant chunks for the query.
        Returns enriched chunk dicts with 'relevance_score' added.
        """
        query_tokens = tokenize(query)
        # Build query TF-IDF using existing vocab
        query_tf = self._tf(query_tokens)
        query_vec = {t: query_tf.get(t, 0) * self.idf.get(t, 0) for t in self.vocab}

        scores = [
            (i, self._cosine_similarity(query_vec, doc_vec))
            for i, doc_vec in enumerate(self.tfidf_matrix)
        ]
        scores.sort(key=lambda x: x[1], reverse=True)

        results = []
        for idx, score in scores[:top_k]:
            if score >= min_score:
                results.append({**self.chunks[idx], "relevance_score": round(score, 4)})
        return results

    def retrieve_by_criteria(self, criteria_keyword: str) -> list[dict]:
        """Return all chunks whose 'criteria' field contains the keyword."""
        kw = criteria_keyword.lower()
        return [
            c for c in self.chunks
            if kw in c.get("criteria", "").lower()
        ]


# Build the vector store once at module load time
_vector_store = TFIDFVectorStore(NBA_CHUNKS)


# ─────────────────────────────────────────────────────────────────────────────
# Response Formatter
# ─────────────────────────────────────────────────────────────────────────────

def _format_answer(query: str, retrieved: list[dict]) -> dict:
    """
    Synthesise a structured answer from retrieved chunks with rich source citations.

    Returns a dict with keys:
      answer, sources, rich_sources, criteria, confidence, retrieved_count.
    """
    if not retrieved:
        return {
            "answer": (
                "ℹ️ **Information Not Found in Knowledge Base**\n\n"
                "No relevant information was found in the NBA Knowledge Base "
                "for your question. This may mean:\n"
                "- The topic is not covered in the current knowledge base.\n"
                "- Try rephrasing using NBA-specific terms "
                "(e.g., SAR, CO-PO, SFR, Criterion 3, ATR, GAPC V4.0).\n"
                "- For official requirements, consult: https://www.nbaind.org/\n\n"
                "**Suggested topics:** NBA Tier-I criteria, SAR documents, CO-PO mapping, "
                "SFR requirements, FDP, Tier-I vs Tier-II, ATR, accreditation process."
            ),
            "sources": [],
            "rich_sources": [],
            "criteria": [],
            "confidence": "low",
            "retrieved_count": 0,
        }

    sections: list[str] = []
    sources: list[str] = []
    rich_sources: list[str] = []
    criteria_set: set[str] = set()

    for ref_num, chunk in enumerate(retrieved, start=1):
        score = chunk.get("relevance_score", 0.0)
        conf_label = "HIGH" if score > 0.10 else "MED" if score > 0.03 else "LOW"
        cid = chunk.get("id", f"chunk_{ref_num}")
        title = chunk.get("title", "Untitled")
        source = chunk.get("source", "EvidenceGuard AI NBA Knowledge Base")

        sections.append(
            f"### [{ref_num}] {title}\n\n{chunk['content']}"
        )
        sources.append(source)
        rich_sources.append(
            f"[{ref_num}] {source}  "
            f"(id: {cid} | relevance: {score:.3f} | {conf_label})"
        )

        crit = chunk.get("criteria", "")
        if crit and crit not in ("General", "General – SAR", "General – Audit"):
            criteria_set.add(crit)

    answer_body = "\n\n---\n\n".join(sections)

    confidence = (
        "high" if retrieved[0].get("relevance_score", 0) > 0.10 else
        "medium" if retrieved[0].get("relevance_score", 0) > 0.03 else
        "low"
    )

    disclaimer = (
        "\n\n---\n\n"
        "> 📚 **Sources:** "
        + " | ".join(
            f"[{i + 1}] {c.get('source', '')}"
            for i, c in enumerate(retrieved)
        )
        + "\n\n"
        "> ⚠️ **Disclaimer:** This answer is grounded in the EvidenceGuard AI NBA "
        "Knowledge Base (May 2026 Edition / GAPC V4.0, Tier-I). Items marked "
        "[NEEDS-HUMAN-VERIFY] should be confirmed against the official NBA SAR "
        "manual. Always verify requirements at **https://www.nbaind.org/** before "
        "submitting any documents to NBA."
    )

    return {
        "answer": answer_body + disclaimer,
        "sources": list(dict.fromkeys(sources)),
        "rich_sources": rich_sources,
        "criteria": sorted(criteria_set),
        "confidence": confidence,
        "retrieved_count": len(retrieved),
    }


# ─────────────────────────────────────────────────────────────────────────────
# Public API
# ─────────────────────────────────────────────────────────────────────────────

def query_knowledge_base(question: str, top_k: int = 3) -> dict:
    """
    Main RAG query function.

    Args:
        question: Natural-language question from a faculty member.
        top_k: Number of chunks to retrieve (default 3, max 5).

    Returns:
        dict with keys:
          answer, sources, rich_sources, criteria, confidence,
          retrieved_count, query, _chunks (raw retrieved dicts for IBM augmentation).
    """
    top_k = min(max(top_k, 1), 5)
    retrieved = _vector_store.retrieve(question, top_k=top_k)
    result = _format_answer(question, retrieved)
    result["query"] = question
    result["_chunks"] = retrieved  # exposed for IBM Granite; not sent to frontend
    return result


def get_all_criteria_summary() -> dict:
    """Return the criteria overview chunk for sidebar display."""
    for c in NBA_CHUNKS:
        if c["id"] == "criteria_overview":
            return c
    return {}


def get_chunk_by_criteria(criteria_keyword: str) -> list[dict]:
    """Return all chunks matching a specific criterion keyword."""
    return _vector_store.retrieve_by_criteria(criteria_keyword)


def get_chunk_by_id(chunk_id: str) -> dict | None:
    """Return a specific chunk by its ID."""
    for c in NBA_CHUNKS:
        if c["id"] == chunk_id:
            return c
    return None


# Tier-I 9-criteria metadata — GAPC V4.0, May 2026 Manual
# C1–C8 are programme-level (880 marks); C9 is institution-level (120 marks).
# [VERIFY-SOURCE]: Confirm all marks from the official May 2026 Manual.
TIER1_CRITERIA = [
    {"id": 1, "code": "C1", "name": "Vision, Mission and PEOs",
     "marks": 120, "level": "Programme"},
    {"id": 2, "code": "C2", "name": "Curriculum and Teaching-Learning",
     "marks": 120, "level": "Programme"},
    {"id": 3, "code": "C3", "name": "COs, POs, PSOs and Attainment",
     "marks": 120, "level": "Programme"},
    {"id": 4, "code": "C4", "name": "Students' Performance",
     "marks": 120, "level": "Programme"},
    {"id": 5, "code": "C5", "name": "Faculty Information",
     "marks": 100, "level": "Programme"},
    {"id": 6, "code": "C6", "name": "Faculty Contributions",
     "marks": 120, "level": "Programme"},
    {"id": 7, "code": "C7", "name": "Facilities and Technical Support",
     "marks": 100, "level": "Programme"},
    {"id": 8, "code": "C8", "name": "Continuous Quality Improvement",
     "marks":  80, "level": "Programme"},
    {"id": 9, "code": "C9", "name": "Institutional Support and Governance",
     "marks": 120, "level": "Institution"},
]
