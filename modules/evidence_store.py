"""
EvidenceGuard AI 2.0 — Evidence Store Module
=============================================
Manages document uploads, text extraction, criterion mapping and status tracking.
All data is held in Streamlit session_state (no database required).
Supports PDF, TXT, DOCX (text extraction) with security validation.

Evidence Statuses: Uploaded | Pending Review | Verified | Missing | Needs Improvement
"""

import os
import io
import hashlib
import datetime
from typing import Optional

# Optional PDF extraction
try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

# Optional DOCX extraction
try:
    import docx as python_docx
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False


# ── Constants ─────────────────────────────────────────────────────────────────

ALLOWED_EXTENSIONS = {".pdf", ".txt", ".docx", ".doc"}
MAX_FILE_SIZE_MB   = 10
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024

EVIDENCE_STATUSES = ["Uploaded", "Pending Review", "Verified", "Missing", "Needs Improvement"]

STATUS_COLOURS = {
    "Verified":          "#53D9B5",
    "Uploaded":          "#39D8F2",
    "Pending Review":    "#F5B95C",
    "Needs Improvement": "#FF9B6B",
    "Missing":           "#FF7B7B",
}

# Criterion codes to labels (Tier-I GAPC V4.0)
CRITERION_OPTIONS = [
    "C1 — Vision, Mission and PEOs",
    "C2 — Curriculum and Teaching-Learning",
    "C3 — COs, POs, PSOs and Attainment",
    "C4 — Students' Performance",
    "C5 — Faculty Information",
    "C6 — Faculty Contributions",
    "C7 — Facilities and Technical Support",
    "C8 — Continuous Quality Improvement",
    "C9 — Institutional Support and Governance",
    "General / Multiple Criteria",
]

# Keyword-to-criterion auto-mapping heuristics
_CRITERION_KEYWORDS = {
    "C1": ["vision", "mission", "peo", "objective"],
    "C2": ["curriculum", "syllabus", "lesson plan", "teaching", "learning", "mooc", "nptel", "swayam", "internship"],
    "C3": ["course outcome", "co-po", "attainment", "po mapping", "pso", "bloom"],
    "C4": ["student", "placement", "cgpa", "pass rate", "graduation", "enroll"],
    "C5": ["faculty", "sfr", "phd", "qualification", "cadre", "designation"],
    "C6": ["publication", "fdp", "research", "patent", "consultancy", "sponsored", "sttp"],
    "C7": ["lab", "equipment", "library", "software", "facility", "infrastructure"],
    "C8": ["cqi", "feedback", "atr", "action taken", "audit", "gap analysis"],
    "C9": ["governance", "finance", "budget", "board", "iqac", "scholarship", "hostel"],
}


# ── Security validation ────────────────────────────────────────────────────────

def validate_upload(uploaded_file) -> dict:
    """
    Validate a Streamlit UploadedFile object before processing.
    Returns {"valid": bool, "error": str|None}.
    """
    if uploaded_file is None:
        return {"valid": False, "error": "No file provided."}

    name = uploaded_file.name or ""
    ext  = os.path.splitext(name)[1].lower()

    # Extension check
    if ext not in ALLOWED_EXTENSIONS:
        return {
            "valid": False,
            "error": (
                f"File type '{ext}' is not supported. "
                f"Allowed: {', '.join(sorted(ALLOWED_EXTENSIONS))}"
            ),
        }

    # Size check
    content = uploaded_file.read()
    uploaded_file.seek(0)  # reset for downstream reads
    if len(content) > MAX_FILE_SIZE_BYTES:
        return {
            "valid": False,
            "error": (
                f"File size ({len(content) / (1024*1024):.1f} MB) exceeds "
                f"the {MAX_FILE_SIZE_MB} MB limit."
            ),
        }

    if len(content) == 0:
        return {"valid": False, "error": "File is empty."}

    return {"valid": True, "error": None}


# ── Text extraction ────────────────────────────────────────────────────────────

def extract_text(uploaded_file, max_chars: int = 8000) -> str:
    """
    Extract plain text from an uploaded file.
    Returns up to max_chars characters. Returns empty string on failure.
    """
    name = uploaded_file.name or ""
    ext  = os.path.splitext(name)[1].lower()

    try:
        content = uploaded_file.read()
        uploaded_file.seek(0)

        if ext == ".txt":
            return content.decode("utf-8", errors="replace")[:max_chars]

        if ext == ".pdf":
            if not PDF_AVAILABLE:
                return "[PDF extraction unavailable — install PyPDF2: pip install PyPDF2]"
            reader = PyPDF2.PdfReader(io.BytesIO(content))
            pages  = []
            for page in reader.pages:
                pages.append(page.extract_text() or "")
            return "\n".join(pages)[:max_chars]

        if ext in (".docx", ".doc"):
            if not DOCX_AVAILABLE:
                return "[DOCX extraction unavailable — install python-docx: pip install python-docx]"
            doc    = python_docx.Document(io.BytesIO(content))
            paras  = [p.text for p in doc.paragraphs if p.text.strip()]
            return "\n".join(paras)[:max_chars]

    except Exception as e:
        return f"[Text extraction failed: {e}]"

    return ""


# ── Criterion auto-mapping ─────────────────────────────────────────────────────

def auto_map_criterion(text: str, filename: str = "") -> str:
    """
    Heuristically map a document to the most likely criterion based on keywords.
    Returns a string from CRITERION_OPTIONS or "General / Multiple Criteria".
    """
    combined = (text[:2000] + " " + filename).lower()
    scores   = {code: 0 for code in _CRITERION_KEYWORDS}

    for code, keywords in _CRITERION_KEYWORDS.items():
        for kw in keywords:
            if kw in combined:
                scores[code] += 1

    best_code  = max(scores, key=scores.get)
    best_score = scores[best_code]

    if best_score == 0:
        return "General / Multiple Criteria"

    # Find matching option string
    for opt in CRITERION_OPTIONS:
        if opt.startswith(best_code):
            return opt
    return "General / Multiple Criteria"


# ── Evidence record creation ───────────────────────────────────────────────────

def create_evidence_record(
    uploaded_file,
    criterion: str = "",
    status: str = "Uploaded",
) -> dict:
    """
    Create an evidence record dict from an uploaded file.
    Does NOT store file bytes — only metadata and extracted text preview.
    """
    validation = validate_upload(uploaded_file)
    if not validation["valid"]:
        return {"error": validation["error"]}

    text_preview = extract_text(uploaded_file, max_chars=1500)

    # Compute content hash for duplicate detection
    uploaded_file.seek(0)
    raw = uploaded_file.read()
    file_hash = hashlib.md5(raw).hexdigest()
    uploaded_file.seek(0)

    # Auto-map criterion if not provided
    if not criterion or criterion == "Auto-detect":
        criterion = auto_map_criterion(text_preview, uploaded_file.name)

    return {
        "id":           file_hash[:12],
        "filename":     uploaded_file.name,
        "size_kb":      round(len(raw) / 1024, 1),
        "ext":          os.path.splitext(uploaded_file.name)[1].lower(),
        "criterion":    criterion,
        "status":       status if status in EVIDENCE_STATUSES else "Uploaded",
        "text_preview": text_preview[:500] if text_preview else "",
        "has_text":     bool(text_preview and not text_preview.startswith("[")),
        "uploaded_at":  datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "file_hash":    file_hash,
    }


# ── Evidence store helpers (operate on session_state list) ────────────────────

def add_evidence(store: list, record: dict) -> tuple[list, str]:
    """
    Add a record to the store, checking for duplicates by file_hash.
    Returns (updated_store, message).
    """
    if "error" in record:
        return store, f"❌ Upload failed: {record['error']}"

    # Duplicate check
    for existing in store:
        if existing.get("file_hash") == record.get("file_hash"):
            return store, f"⚠️ Duplicate: '{record['filename']}' was already uploaded."

    store.append(record)
    return store, f"✅ '{record['filename']}' uploaded and mapped to {record['criterion']}."


def update_status(store: list, file_id: str, new_status: str) -> list:
    """Update the status of a record by its id."""
    for rec in store:
        if rec.get("id") == file_id:
            rec["status"] = new_status
    return store


def update_criterion(store: list, file_id: str, new_criterion: str) -> list:
    """Update the criterion mapping of a record by its id."""
    for rec in store:
        if rec.get("id") == file_id:
            rec["criterion"] = new_criterion
    return store


def remove_evidence(store: list, file_id: str) -> list:
    """Remove a record from the store by its id."""
    return [r for r in store if r.get("id") != file_id]


# ── Analytics helpers ─────────────────────────────────────────────────────────

def get_evidence_stats(store: list) -> dict:
    """Compute evidence statistics from the store."""
    total      = len(store)
    verified   = sum(1 for r in store if r.get("status") == "Verified")
    pending    = sum(1 for r in store if r.get("status") == "Pending Review")
    uploaded   = sum(1 for r in store if r.get("status") == "Uploaded")
    needs_imp  = sum(1 for r in store if r.get("status") == "Needs Improvement")
    missing    = sum(1 for r in store if r.get("status") == "Missing")

    # Count per criterion
    by_crit: dict = {}
    for r in store:
        c = r.get("criterion", "Unknown")
        by_crit[c] = by_crit.get(c, 0) + 1

    # Coverage: which of the 9 criteria have at least one document
    covered = set()
    for r in store:
        c = r.get("criterion", "")
        for code in ["C1","C2","C3","C4","C5","C6","C7","C8","C9"]:
            if c.startswith(code):
                covered.add(code)

    return {
        "total":           total,
        "verified":        verified,
        "pending":         pending,
        "uploaded":        uploaded,
        "needs_improvement": needs_imp,
        "missing_status":  missing,
        "by_criterion":    by_crit,
        "criteria_covered": sorted(covered),
        "criteria_missing": [
            c for c in ["C1","C2","C3","C4","C5","C6","C7","C8","C9"]
            if c not in covered
        ],
    }
