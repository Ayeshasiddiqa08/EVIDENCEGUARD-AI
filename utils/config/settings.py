"""
EvidenceGuard AI 2.0 – Configuration and Settings
====================================================
Loads environment variables safely for both local development
(via .env file / python-dotenv) and Streamlit Community Cloud
(via st.secrets).

Usage:
    from config.settings import settings
    api_key = settings.IBM_CLOUD_API_KEY  # None if not set
"""

import os
import logging

logger = logging.getLogger(__name__)

# ── Load .env for local development ──────────────────────────────────────────
# python-dotenv is optional — Streamlit Cloud uses secrets directly.
try:
    from dotenv import load_dotenv
    _env_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        ".env"
    )
    if os.path.isfile(_env_path):
        load_dotenv(_env_path)
        logger.debug("Loaded .env from: %s", _env_path)
except ImportError:
    logger.debug("python-dotenv not installed; relying on system environment variables.")


# ── Streamlit Cloud secrets bridge ───────────────────────────────────────────
# If running on Streamlit Cloud, secrets are stored in st.secrets.
# This bridge copies them into os.environ so the rest of the code
# can use os.environ.get() uniformly — no other code change needed.
def _load_streamlit_secrets() -> None:
    """Copy Streamlit secrets into os.environ (safe no-op outside Streamlit)."""
    try:
        import streamlit as st
        secret_keys = [
            "IBM_CLOUD_API_KEY",
            "WATSONX_PROJECT_ID",
            "WATSONX_URL",
            "IBM_MODEL_ID",
        ]
        for key in secret_keys:
            if key in st.secrets and not os.environ.get(key):
                os.environ[key] = st.secrets[key]
    except Exception:
        pass  # Not running in Streamlit, or secrets not configured — that's fine.


_load_streamlit_secrets()


# ── Settings Class ────────────────────────────────────────────────────────────

class _Settings:
    """
    Central settings accessor. All values are read from environment variables.
    Never stores secrets in source code or logs.
    """

    @property
    def IBM_CLOUD_API_KEY(self) -> str | None:
        return os.environ.get("IBM_CLOUD_API_KEY") or None

    @property
    def WATSONX_PROJECT_ID(self) -> str | None:
        return os.environ.get("WATSONX_PROJECT_ID") or None

    @property
    def WATSONX_URL(self) -> str:
        return os.environ.get(
            "WATSONX_URL", "https://us-south.ml.cloud.ibm.com"
        )

    @property
    def IBM_MODEL_ID(self) -> str:
        return os.environ.get(
            "IBM_MODEL_ID", "ibm/granite-13b-instruct-v2"
        )

    @property
    def ibm_configured(self) -> bool:
        """True when both required IBM credentials are present."""
        return bool(self.IBM_CLOUD_API_KEY and self.WATSONX_PROJECT_ID)

    def status_summary(self) -> dict:
        """Return a safe (non-secret) summary of configuration status."""
        return {
            "ibm_configured":    self.ibm_configured,
            "watsonx_url":       self.WATSONX_URL,
            "model_id":          self.IBM_MODEL_ID,
            "api_key_set":       bool(self.IBM_CLOUD_API_KEY),
            "project_id_set":    bool(self.WATSONX_PROJECT_ID),
            "kb_edition":        "NBA May 2026 / GAPC V4.0",
            "tier":              "Tier-I",
        }


# Singleton instance
settings = _Settings()
