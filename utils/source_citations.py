"""
EvidenceGuard AI 2.0 — Source Citations Utility
"""

def format_source_citation(chunk: dict, ref_num: int = 1) -> str:
    score = chunk.get("relevance_score", 0.0)
    conf  = "HIGH" if score > 0.10 else "MED" if score > 0.03 else "LOW"
    return (
        f"[{ref_num}] {chunk.get('source', 'NBA KB')}  "
        f"(id: {chunk.get('id', '?')} | relevance: {score:.3f} | {conf})"
    )


def format_all_citations(chunks: list) -> list[str]:
    return [format_source_citation(c, i + 1) for i, c in enumerate(chunks)]
