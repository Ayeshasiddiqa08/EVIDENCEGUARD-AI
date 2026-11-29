"""
EvidenceGuard AI 2.0 – IBM Granite / watsonx.ai Integration Engine
====================================================================
Provides IBM Granite LLM augmentation on top of the TF-IDF RAG engine.
Fully optional: when credentials are absent or the SDK is unavailable,
the system falls back automatically to local TF-IDF synthesis.

Setup (one-time):
  1. Create a free IBM Cloud account: https://cloud.ibm.com/registration
  2. Provision IBM watsonx.ai (Lite plan) from the IBM Cloud catalog.
  3. Create a project in watsonx.ai and copy the Project ID.
  4. Generate an IBM Cloud API key from IAM > API Keys.
  5. Set environment variables (never put keys in source code):
       IBM_CLOUD_API_KEY=<your-api-key>
       WATSONX_PROJECT_ID=<your-project-id>
       WATSONX_URL=https://us-south.ml.cloud.ibm.com
       IBM_MODEL_ID=ibm/granite-13b-instruct-v2
  6. For Streamlit Cloud: add the same keys under App Settings > Secrets.
"""

import os
import logging

logger = logging.getLogger(__name__)

# ── IBM watsonx.ai SDK (ibm-watsonx-ai) ─────────────────────────────────────
# Optional import — module loads cleanly if SDK is not installed.
try:
    from ibm_watsonx_ai import APIClient, Credentials
    from ibm_watsonx_ai.foundation_models import ModelInference
    from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
    IBM_SDK_AVAILABLE = True
except ImportError:
    IBM_SDK_AVAILABLE = False
    logger.info(
        "ibm-watsonx-ai SDK not installed. "
        "EvidenceGuard AI will use the local TF-IDF engine. "
        "To enable IBM Granite: pip install ibm-watsonx-ai"
    )


# ── Credentials (read from environment only — never hardcoded) ───────────────
IBM_CLOUD_API_KEY  = os.environ.get("IBM_CLOUD_API_KEY", "")
WATSONX_PROJECT_ID = os.environ.get("WATSONX_PROJECT_ID", "")
WATSONX_URL        = os.environ.get("WATSONX_URL", "https://us-south.ml.cloud.ibm.com")
IBM_MODEL_ID       = os.environ.get("IBM_MODEL_ID", "ibm/granite-13b-instruct-v2")

# ── System Prompt ─────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """\
You are EvidenceGuard AI, an expert NBA accreditation assistant for engineering college faculty.

You MUST answer questions ONLY using the provided context extracted from the NBA Knowledge Base
(May 2026 Edition / GAPC V4.0, Tier-I framework).

Strict Rules:
1. NEVER invent, assume, or fabricate NBA criteria, marks values, or requirements.
2. ALWAYS cite the source section in your answer (e.g., "According to [Source]: ...").
3. If the provided context does not contain the answer, clearly state:
   "This specific information is not available in the current knowledge base.
   Please consult the official NBA SAR manual at https://www.nbaind.org/"
4. Tier-I uses 9 criteria. NEVER reference a 10th criterion for Tier-I.
5. Tier-I uses 11 POs under GAPC V4.0. NEVER reference 12 POs.
6. NEVER certify that a college IS accredited, compliant, or approved.
7. Items marked [NEEDS-HUMAN-VERIFY] in the context should be flagged to the user.
8. Keep answers structured, accurate, and faculty-friendly.
"""


def _is_configured() -> bool:
    """Returns True only if IBM Cloud credentials and SDK are available."""
    return bool(IBM_CLOUD_API_KEY and WATSONX_PROJECT_ID and IBM_SDK_AVAILABLE)


def _build_generation_params() -> dict:
    """Build generation parameters (only called when SDK is available)."""
    if not IBM_SDK_AVAILABLE:
        return {}
    return {
        GenParams.DECODING_METHOD:    "greedy",
        GenParams.MAX_NEW_TOKENS:     600,
        GenParams.MIN_NEW_TOKENS:     50,
        GenParams.TEMPERATURE:        0.1,
        GenParams.REPETITION_PENALTY: 1.1,
        GenParams.STOP_SEQUENCES:     ["\n\nHuman:", "\n\nFaculty:", "---END---"],
    }


def _build_granite_prompt(question: str, retrieved_chunks: list) -> str:
    """Build the full prompt for IBM Granite from retrieved NBA chunks."""
    context_parts = []
    for i, chunk in enumerate(retrieved_chunks, 1):
        context_parts.append(
            f"[Context {i}]\n"
            f"Section: {chunk.get('section', 'Unknown')}\n"
            f"Title: {chunk.get('title', 'Unknown')}\n"
            f"Content: {chunk.get('content', '')}\n"
            f"Source: {chunk.get('source', 'EvidenceGuard AI NBA Knowledge Base')}\n"
            f"Verification: {chunk.get('verification', 'UNKNOWN')}"
        )
    context_block = (
        "\n\n".join(context_parts) if context_parts
        else "No relevant context found."
    )
    return (
        f"{SYSTEM_PROMPT}\n\n"
        f"=== Retrieved NBA Knowledge Base Context ===\n\n"
        f"{context_block}\n\n"
        f"=== Faculty Question ===\n"
        f"{question}\n\n"
        f"=== EvidenceGuard AI Answer ===\n"
    )


# ── Module-level cached model instance ───────────────────────────────────────
_granite_model = None


def _get_granite_model():
    """Return a cached IBM Granite ModelInference instance, or None on failure."""
    global _granite_model
    if _granite_model is not None:
        return _granite_model

    if not _is_configured():
        return None

    try:
        credentials = Credentials(url=WATSONX_URL, api_key=IBM_CLOUD_API_KEY)
        _granite_model = ModelInference(
            model_id=IBM_MODEL_ID,
            params=_build_generation_params(),
            credentials=credentials,
            project_id=WATSONX_PROJECT_ID,
        )
        logger.info("IBM Granite model '%s' initialised successfully.", IBM_MODEL_ID)
        return _granite_model
    except Exception as exc:
        logger.error("Failed to initialise IBM Granite model: %s", exc)
        return None


# ── Public API ────────────────────────────────────────────────────────────────

def generate_response(question: str, retrieved_chunks: list) -> dict:
    """
    Generate a response using IBM Granite LLM.

    Returns None in 'answer' if IBM is unavailable — the caller then uses
    the local TF-IDF synthesised answer instead.

    Returns:
        dict: answer (str|None), model (str), fallback (bool), sources (list[str])
    """
    sources = [c.get("source", "") for c in retrieved_chunks if c.get("source")]

    if not _is_configured():
        logger.info("IBM Granite not configured — using local TF-IDF fallback.")
        return {
            "answer":   None,
            "model":    "tfidf_local",
            "fallback": True,
            "sources":  list(dict.fromkeys(sources)),
        }

    model = _get_granite_model()
    if model is None:
        logger.warning("IBM Granite model unavailable — using local TF-IDF fallback.")
        return {
            "answer":   None,
            "model":    "tfidf_local",
            "fallback": True,
            "sources":  list(dict.fromkeys(sources)),
        }

    try:
        prompt = _build_granite_prompt(question, retrieved_chunks)
        response = model.generate_text(prompt=prompt)

        if not response or not response.strip():
            raise ValueError("Empty response from IBM Granite.")

        disclaimer = (
            "\n\n> **Note:** This answer was generated by IBM Granite "
            f"({IBM_MODEL_ID}) and is grounded in the EvidenceGuard AI NBA "
            "Knowledge Base (May 2026 Edition / GAPC V4.0, Tier-I). "
            "Always verify against the official NBA manual at "
            "https://www.nbaind.org/ before submitting documents."
        )

        logger.info(
            "IBM Granite response generated successfully (%d chars).", len(response)
        )
        return {
            "answer":   response.strip() + disclaimer,
            "model":    IBM_MODEL_ID,
            "fallback": False,
            "sources":  list(dict.fromkeys(sources)),
        }

    except Exception as exc:
        logger.error("IBM Granite generation error: %s — falling back to TF-IDF.", exc)
        return {
            "answer":   None,
            "model":    "tfidf_local",
            "fallback": True,
            "sources":  list(dict.fromkeys(sources)),
        }


def check_granite_connection() -> dict:
    """
    Test IBM Granite / watsonx.ai connectivity.
    Safe to call at any time — never raises exceptions.
    Returns a status dict suitable for display in the application.
    """
    status = {
        "sdk_installed":   IBM_SDK_AVAILABLE,
        "credentials_set": bool(IBM_CLOUD_API_KEY and WATSONX_PROJECT_ID),
        "model_id":        IBM_MODEL_ID,
        "watsonx_url":     WATSONX_URL,
        "connected":       False,
        "error":           None,
    }

    if not IBM_SDK_AVAILABLE:
        status["error"] = (
            "ibm-watsonx-ai SDK not installed. "
            "Run: pip install ibm-watsonx-ai"
        )
        return status

    if not (IBM_CLOUD_API_KEY and WATSONX_PROJECT_ID):
        status["error"] = (
            "IBM Cloud credentials not configured. "
            "Set IBM_CLOUD_API_KEY and WATSONX_PROJECT_ID environment variables."
        )
        return status

    model = _get_granite_model()
    if model is None:
        status["error"] = (
            "Failed to connect to IBM watsonx.ai. "
            "Check your API key, project ID, and watsonx URL."
        )
        return status

    try:
        test_response = model.generate_text(
            prompt="What is NBA accreditation? Answer in one sentence."
        )
        if test_response and len(test_response.strip()) > 10:
            status["connected"] = True
            logger.info("IBM Granite connectivity test PASSED.")
        else:
            status["error"] = "IBM Granite returned an empty test response."
    except Exception as exc:
        status["error"] = str(exc)
        logger.error("IBM Granite connectivity test FAILED: %s", exc)

    return status
