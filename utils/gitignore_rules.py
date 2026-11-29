"""
EvidenceGuard AI 2.0 — gitignore content (rename to .gitignore)
Add these rules to your .gitignore file:

.env
__pycache__/
*.py[cod]
venv/
.venv/
.streamlit/secrets.toml
*.log
logs/
.DS_Store
Thumbs.db
"""
# This file documents what belongs in .gitignore.
# Rename this file to .gitignore (or create .gitignore with the same content).
GITIGNORE_CONTENT = """
# EvidenceGuard AI 2.0 .gitignore

# CRITICAL — never commit secrets
.env

# Python
__pycache__/
*.py[cod]
*.egg-info/
dist/
build/

# Virtual environments
venv/
.venv/
env/

# Streamlit secrets (use Streamlit Cloud Secrets UI instead)
.streamlit/secrets.toml

# Logs
logs/
*.log

# OS
.DS_Store
Thumbs.db
"""
