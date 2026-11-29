"""
tests/test_knowledge_base.py
Tests for the NBA Knowledge Base: all 26 IDs, fields, content, marks.
Run:  python -m pytest tests/ -v
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from knowledge_base.nba_knowledge_base import (
    NBA_CHUNKS, REQUIRED_CHUNK_IDS, REQUIRED_FIELDS,
    TIER1_CRITERIA, validate_knowledge_base,
)


def test_chunk_count():
    assert len(NBA_CHUNKS) == 26, f"Expected 26 chunks, got {len(NBA_CHUNKS)}"


def test_all_required_ids_present():
    actual = {c["id"] for c in NBA_CHUNKS}
    missing = [cid for cid in REQUIRED_CHUNK_IDS if cid not in actual]
    assert missing == [], f"Missing chunk IDs: {missing}"


def test_no_duplicate_ids():
    ids = [c["id"] for c in NBA_CHUNKS]
    seen, dups = set(), []
    for i in ids:
        if i in seen:
            dups.append(i)
        seen.add(i)
    assert dups == [], f"Duplicate IDs: {dups}"


def test_all_required_fields_present():
    bad = [c["id"] for c in NBA_CHUNKS if not REQUIRED_FIELDS.issubset(c.keys())]
    assert bad == [], f"Chunks missing required fields: {bad}"


def test_no_empty_content():
    empty = [c["id"] for c in NBA_CHUNKS if not c.get("content", "").strip()]
    assert empty == [], f"Chunks with empty content: {empty}"


def test_validate_knowledge_base_passes():
    result = validate_knowledge_base()
    assert result["valid"], (
        f"KB validation failed: missing_ids={result['missing_ids']}, "
        f"missing_fields={result['missing_fields']}, empty={result['empty_content']}"
    )


def test_criteria_overview_correct_marks():
    """criteria_overview must reference the correct Tier-I marks."""
    chunk = next((c for c in NBA_CHUNKS if c["id"] == "criteria_overview"), None)
    assert chunk is not None, "criteria_overview chunk not found"
    content = chunk["content"]
    # Must contain all 9 correct marks
    for mark in ["120", "100", "80"]:
        assert mark in content, f"Mark '{mark}' missing from criteria_overview"
    # Must NOT contain wrong old marks
    assert "175" not in content, "Old incorrect mark 175 found in criteria_overview"
    assert "200" not in content, "Old incorrect mark 200 found in criteria_overview"


def test_c5_is_faculty_information():
    chunk = next((c for c in NBA_CHUNKS if c["id"] == "crit5_docs"), None)
    assert chunk is not None
    assert "Faculty Information" in chunk["title"], (
        f"C5 title should be Faculty Information, got: {chunk['title']}"
    )


def test_c6_is_faculty_contributions():
    chunk = next((c for c in NBA_CHUNKS if c["id"] == "crit6_docs"), None)
    assert chunk is not None
    assert "Contributions" in chunk["title"] or "contributions" in chunk["content"].lower(), (
        f"C6 should cover Faculty Contributions, got: {chunk['title']}"
    )


def test_c8_is_cqi_not_facilities():
    chunk = next((c for c in NBA_CHUNKS if c["id"] == "crit8_10"), None)
    assert chunk is not None
    content_lower = chunk["content"].lower()
    assert "continuous quality" in content_lower or "cqi" in content_lower, (
        "C8 should cover CQI/ATRs"
    )


def test_11_pos_in_copomap():
    chunk = next((c for c in NBA_CHUNKS if c["id"] == "copomap_01"), None)
    assert chunk is not None
    content = chunk["content"]
    # All 11 POs must be referenced
    for po in [f"PO{i}" for i in range(1, 12)]:
        assert po in content, f"{po} missing from copomap_01"
    # 12-PO legacy structure must NOT be present
    assert "PO12" not in content, "Legacy PO12 found in copomap_01"


def test_80_20_not_presented_as_universal_rule():
    """The 80/20 split must NOT be presented as a universal NBA mandate."""
    chunk = next((c for c in NBA_CHUNKS if c["id"] == "copomap_02"), None)
    assert chunk is not None
    content = chunk["content"]
    # Must contain a disclaimer that 80/20 is NOT a fixed/universal NBA rule
    # Use ASCII-safe check to avoid encoding issues with em-dash characters
    content_ascii = content.encode("ascii", errors="ignore").decode("ascii").lower()
    assert (
        "not a universal" in content_ascii
        or "not a fixed" in content_ascii
        or "no universal" in content_ascii
    ), "copomap_02 must clarify that 80/20 is not a fixed/universal NBA mandate"


def test_tier1_criteria_marks_sum_to_1000():
    total = sum(c["marks"] for c in TIER1_CRITERIA)
    assert total == 1000, f"Tier-I criteria marks should sum to 1000, got {total}"


def test_tier1_criteria_count():
    assert len(TIER1_CRITERIA) == 9, f"Expected 9 Tier-I criteria, got {len(TIER1_CRITERIA)}"


def test_source_metadata_present():
    """All chunks should have source_metadata with required keys."""
    required_meta = {"document_name", "edition", "applicability"}
    missing_meta = [
        c["id"] for c in NBA_CHUNKS
        if not required_meta.issubset(c.get("source_metadata", {}).keys())
    ]
    assert missing_meta == [], f"Chunks missing source_metadata fields: {missing_meta}"
