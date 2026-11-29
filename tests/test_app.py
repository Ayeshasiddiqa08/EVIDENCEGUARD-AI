"""
tests/test_app.py
Integration tests: imports, IBM fallback, secrets not exposed.
Run:  python -m pytest tests/ -v
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


def test_all_modules_import():
    """All project modules must import without errors."""
    from knowledge_base.nba_knowledge_base import NBA_CHUNKS, TIER1_CRITERIA
    from engines.rag_engine import query_knowledge_base, _vector_store
    from engines.guardrails import run_input_guardrails, validate_query_length
    from engines.ibm_granite_engine import check_granite_connection, IBM_SDK_AVAILABLE
    from config.settings import settings
    from modules.accreditation_assistant import ask, get_system_status
    from modules.evidence_checker import check_evidence_requirements
    from modules.gap_analysis import run_gap_analysis
    from modules.copo_mapping import calculate_co_attainment, get_pos
    assert True  # If we reach here, all imports succeeded


def test_ibm_fallback_without_credentials():
    """With no IBM credentials, generate_response must return fallback=True, answer=None."""
    # Temporarily ensure no IBM credentials
    import os
    orig_key = os.environ.pop("IBM_CLOUD_API_KEY", None)
    orig_pid = os.environ.pop("WATSONX_PROJECT_ID", None)

    try:
        # Re-import to pick up empty env vars
        import importlib
        import engines.ibm_granite_engine as ibm_mod
        importlib.reload(ibm_mod)

        # _is_configured must return False
        assert not ibm_mod._is_configured(), (
            "IBM engine should not be configured without credentials"
        )

        from engines.rag_engine import _vector_store
        chunks = _vector_store.retrieve("NBA criteria", top_k=2)
        result = ibm_mod.generate_response("What is NBA?", chunks)
        assert result["fallback"] is True
        assert result["answer"] is None
        assert result["model"] == "tfidf_local"
    finally:
        # Restore env vars
        if orig_key:
            os.environ["IBM_CLOUD_API_KEY"] = orig_key
        if orig_pid:
            os.environ["WATSONX_PROJECT_ID"] = orig_pid


def test_no_secrets_in_source_files():
    """Scan all Python source files for hardcoded secret patterns."""
    import re
    secret_patterns = [
        r'api_key\s*=\s*["\'][A-Za-z0-9\-_]{20,}["\']',
        r'IBM_CLOUD_API_KEY\s*=\s*["\'][A-Za-z0-9\-_]{20,}["\']',
        r'WATSONX_PROJECT_ID\s*=\s*["\'][A-Za-z0-9\-_]{20,}["\']',
    ]
    root = os.path.join(os.path.dirname(__file__), "..")
    violations = []

    for dirpath, _, filenames in os.walk(root):
        # Skip test files themselves, __pycache__, and .env
        if "__pycache__" in dirpath or ".git" in dirpath:
            continue
        for fname in filenames:
            if not fname.endswith(".py"):
                continue
            fpath = os.path.join(dirpath, fname)
            try:
                with open(fpath, encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                for pattern in secret_patterns:
                    if re.search(pattern, content, re.IGNORECASE):
                        violations.append(f"{fpath}: matches '{pattern}'")
            except Exception:
                pass

    assert violations == [], f"Potential hardcoded secrets found:\n" + "\n".join(violations)


def test_linux_compatible_paths():
    """File paths in source code must not use Windows backslash separators."""
    import re
    root = os.path.join(os.path.dirname(__file__), "..")
    violations = []

    for dirpath, _, filenames in os.walk(root):
        if "__pycache__" in dirpath or ".git" in dirpath:
            continue
        for fname in filenames:
            if not fname.endswith(".py"):
                continue
            fpath = os.path.join(dirpath, fname)
            try:
                with open(fpath, encoding="utf-8", errors="ignore") as f:
                    for lineno, line in enumerate(f, 1):
                        # Skip comments and strings with Windows paths
                        if re.search(r'[A-Z]:\\\\', line) or re.search(r'[A-Z]:\\[A-Za-z]', line):
                            if "WINDOWS" not in line.upper() and "example" not in line.lower():
                                violations.append(f"{fpath}:{lineno}: {line.rstrip()[:80]}")
            except Exception:
                pass

    assert violations == [], (
        f"Windows-specific paths found in source:\n" + "\n".join(violations[:10])
    )


def test_settings_does_not_log_secrets():
    """Settings status_summary must not expose actual credential values."""
    from config.settings import settings
    summary = settings.status_summary()
    # Must have boolean flags, not actual values
    assert isinstance(summary["api_key_set"], bool)
    assert isinstance(summary["project_id_set"], bool)
    # Must not contain actual key strings
    for val in summary.values():
        if isinstance(val, str):
            assert len(val) < 100, f"Suspicious long value in status: {val[:30]}..."


def test_ask_returns_structured_response():
    """ask() must always return a structured dict."""
    from modules.accreditation_assistant import ask
    result = ask("What is the NBA Tier-I criteria structure?", top_k=2, use_ibm=False)
    assert isinstance(result, dict)
    assert "success" in result
    assert "answer" in result
    assert "sources" in result
    assert "confidence" in result


def test_ask_blocked_query_returns_safe_response():
    from modules.accreditation_assistant import ask
    result = ask("What is the weather today?", top_k=2, use_ibm=False)
    assert isinstance(result, dict)
    assert result.get("blocked") is True or not result.get("success")
    assert len(result.get("answer", "")) > 10  # Has a meaningful message
