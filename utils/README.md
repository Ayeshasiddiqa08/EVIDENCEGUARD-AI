# 🛡️ EvidenceGuard AI 2.0
## NBA Accreditation Intelligence Platform

> **Source:** NBA Manual for Accreditation of Undergraduate Engineering Programs (Tier-I), May 2026 Edition / GAPC V4.0
> **Platform:** Streamlit Community Cloud (free deployment)
> **AI Engine:** Local TF-IDF RAG + optional IBM Granite (ibm/granite-13b-instruct-v2 via IBM watsonx.ai)

---

## ⚠️ Responsible Use Notice

EvidenceGuard AI 2.0 is an **AI assistance tool** — not an official NBA publication.

- Items marked **[VERIFY-SOURCE]** in answers **must be confirmed** from the official May 2026 Manual at [https://www.nbaind.org/](https://www.nbaind.org/) before making eligibility or compliance decisions.
- The AI **never certifies** that a programme or institution is NBA-compliant or accredited.
- Only the **NBA Peer Team and EAC** determine accreditation status.
- The 80/20 direct/indirect attainment split is **not a universal NBA mandate** — it is an institution's documented method.

---

## 📌 Problem Statement

Engineering college faculty and NBA coordinators in India struggle to:
- Navigate the complex 9-criterion Tier-I GAPC V4.0 framework (May 2026 Manual).
- Prepare complete, consistent SAR evidence across CAY/CAYm1/CAYm2.
- Correctly distinguish C5 (Faculty Information) from C6 (Faculty Contributions).
- Understand CO-PO attainment requirements without fabricating NBA mandates.
- Identify evidence gaps before the peer team visit.

EvidenceGuard AI 2.0 provides **grounded, source-traceable guidance** to address these challenges.

---

## 🎯 Key Features

| Feature | Description |
|---|---|
| 💬 Knowledge Assistant | Natural-language Q&A grounded in 26 NBA KB chunks |
| 📊 Criteria Explorer | Full Tier-I 9-criterion marks table with guidance |
| 📋 Evidence Checklist | Criterion-wise evidence requirements (P.1–P.28) |
| 🔍 Gap Analysis | 3-tier evidence gap detection per criterion |
| 📐 CO-PO Calculator | 11 POs, mapping scale, attainment calculator |
| 🛡️ Guardrails | 7 safety rules: scope, fabrication, compliance |
| 🤖 IBM Granite | Optional LLM augmentation via IBM watsonx.ai |
| ⚡ Local Fallback | Full TF-IDF RAG works without any API credentials |

---

## 🏗️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit (Python) |
| RAG Engine | TF-IDF + Cosine Similarity (pure Python, no API) |
| LLM (optional) | IBM Granite (`ibm/granite-13b-instruct-v2`) via IBM watsonx.ai |
| Knowledge Base | 26 chunked NBA knowledge documents (May 2026 Manual) |
| Guardrails | Custom Python rules engine |
| Secrets | python-dotenv (local) + Streamlit Cloud Secrets (cloud) |
| Python | 3.11.x |

---

## 📐 NBA Tier-I Criterion Structure (GAPC V4.0, May 2026)

| Criterion | Title | Marks | Level |
|---|---|---|---|
| C1 | Vision, Mission and PEOs | 120 | Programme |
| C2 | Curriculum and Teaching-Learning | 120 | Programme |
| C3 | COs, POs, PSOs and Attainment | 120 | Programme |
| C4 | Students' Performance | 120 | Programme |
| C5 | Faculty Information | 100 | Programme |
| C6 | Faculty Contributions | 120 | Programme |
| C7 | Facilities and Technical Support | 100 | Programme |
| C8 | Continuous Quality Improvement | 80 | Programme |
| C9 | Institutional Support and Governance | 120 | Institution |
| **TOTAL** | | **1,000** | |

> ⚠️ [VERIFY-SOURCE]: Confirm all marks from the official May 2026 Manual before SAR submission.

---

## 📂 Project Structure

```
EvidenceGuard_AI_2.0/
│
├── app.py                          ← Streamlit entry point (run this)
├── requirements.txt                ← Python dependencies
├── runtime.txt                     ← Python 3.11.0 (Streamlit Cloud)
├── .env.example                    ← Copy to .env for local IBM setup
├── gitignore_rules.py              ← .gitignore content (rename to .gitignore)
│
├── config/
│   ├── __init__.py
│   └── settings.py                 ← Environment variable loader (safe)
│
├── knowledge_base/
│   ├── __init__.py
│   └── nba_knowledge_base.py       ← 26 NBA KB chunks (corrected V2)
│
├── engines/
│   ├── __init__.py
│   ├── rag_engine.py               ← TF-IDF RAG + response formatter
│   ├── ibm_granite_engine.py       ← IBM Granite integration (optional)
│   ├── retrieval_engine.py         ← Backward-compat wrapper
│   └── guardrails.py               ← 7 safety rules
│
├── modules/
│   ├── __init__.py
│   ├── accreditation_assistant.py  ← Central query coordinator
│   ├── evidence_checker.py         ← Criterion evidence checker
│   ├── gap_analysis.py             ← 9-criterion gap analysis
│   └── copo_mapping.py             ← CO-PO guidance + calculator
│
├── utils/
│   ├── __init__.py
│   ├── source_citations.py         ← Citation formatter
│   └── helpers.py                  ← Text utilities
│
├── tests/
│   ├── __init__.py
│   ├── test_knowledge_base.py      ← 26 chunks, fields, marks
│   ├── test_rag_engine.py          ← TF-IDF retrieval tests
│   ├── test_retrieval.py           ← Guardrails + modules tests
│   └── test_app.py                 ← Integration + security tests
│
└── .streamlit/
    └── config.toml                 ← Streamlit theme and server config
```

---

## 🚀 Local Installation (Step-by-Step for Beginners)

### Step 1: Check Python version

Open **PowerShell** or **Command Prompt**:
```
python --version
```
You need **Python 3.9 or higher**. Download from [python.org](https://www.python.org/downloads/) if needed.

### Step 2: Download/clone the project

If you have Git:
```
git clone https://github.com/YOUR_USERNAME/EvidenceGuard_AI_2.0.git
cd EvidenceGuard_AI_2.0
```

Or download the ZIP from GitHub and extract it. Then open a terminal inside the `EvidenceGuard_AI_2.0` folder.

### Step 3: Create a virtual environment (recommended)

```
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # Mac/Linux
```

### Step 4: Install dependencies

```
pip install -r requirements.txt
```

This installs `streamlit` and `python-dotenv`. No other packages are needed for local TF-IDF mode.

### Step 5: Configure environment (optional — for IBM Granite)

Copy `.env.example` to `.env`:
```
copy .env.example .env     # Windows
# cp .env.example .env     # Mac/Linux
```

Open `.env` in any text editor and fill in your IBM credentials:
```
IBM_CLOUD_API_KEY=your_actual_key_here
WATSONX_PROJECT_ID=your_actual_project_id_here
```

**Leave blank to run in local TF-IDF mode (fully functional without IBM).**

### Step 6: Run the application

```
streamlit run app.py
```

The application opens at `http://localhost:8501`. All 6 tabs work immediately.

---

## 🧪 Running Tests

Install pytest first:
```
pip install pytest
```

Run all tests:
```
python -m pytest tests/ -v
```

Expected output: **all tests pass** (IBM Granite tests will show "not configured" — that is correct behavior).

---

## ☁️ Streamlit Community Cloud Deployment (Free)

### Prerequisites
- A free [GitHub account](https://github.com)
- A free [Streamlit Community Cloud account](https://streamlit.io/cloud)

### Step 1: Create a GitHub repository

1. Go to [github.com/new](https://github.com/new)
2. Name it `EvidenceGuard_AI_2.0`
3. Set to **Public** (required for free Streamlit Cloud)
4. Click **Create repository**

### Step 2: Upload project files

Upload all files in the `EvidenceGuard_AI_2.0/` folder to GitHub.

**Using Git (recommended):**
```
git init
git add .
git commit -m "Initial commit: EvidenceGuard AI 2.0"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/EvidenceGuard_AI_2.0.git
git push -u origin main
```

**CRITICAL:** Before uploading, rename `gitignore_rules.py` → `.gitignore` and ensure `.env` is listed in it. Never upload `.env` with real API keys.

### Step 3: Deploy on Streamlit Community Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click **New app**
4. Fill in:
   - **Repository:** `YOUR_USERNAME/EvidenceGuard_AI_2.0`
   - **Branch:** `main`
   - **Main file path:** `app.py`
5. Click **Deploy**

### Step 4: Add IBM Secrets (optional)

If you want IBM Granite on Streamlit Cloud:

1. In your deployed app, click **⋮ (three dots)** → **Settings** → **Secrets**
2. Add exactly:
```toml
IBM_CLOUD_API_KEY = "your_actual_key"
WATSONX_PROJECT_ID = "your_actual_project_id"
WATSONX_URL = "https://us-south.ml.cloud.ibm.com"
IBM_MODEL_ID = "ibm/granite-13b-instruct-v2"
```
3. Click **Save** — the app restarts automatically

**Without these secrets, the app runs in local TF-IDF mode (fully functional).**

### Step 5: Test the deployment

Your app will be available at:
```
https://YOUR_USERNAME-evidenceguard-ai-2-0-app-XXXXX.streamlit.app
```

Test all 6 tabs. The Knowledge Assistant should answer NBA questions immediately.

---

## 🔧 Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError: streamlit` | Run `pip install -r requirements.txt` |
| `ModuleNotFoundError: knowledge_base` | Run from project root: `streamlit run app.py` |
| IBM Granite not connecting | Check `.env` has correct `IBM_CLOUD_API_KEY` and `WATSONX_PROJECT_ID` |
| Streamlit Cloud: app crashes on start | Check App logs; ensure `app.py` is in repo root |
| Streamlit Cloud: IBM not working | Add secrets via App Settings → Secrets (not `.env`) |
| Tests failing with import errors | Run `python -m pytest tests/ -v` from project root |

---

## ⚠️ Known Limitations

1. **Knowledge base is not auto-updated.** When NBA publishes a new manual or SAR, the KB must be manually updated.
2. **[VERIFY-SOURCE] items:** Several marks, thresholds, and process details require confirmation from the official May 2026 PDF, which was not available as a readable attachment during KB generation.
3. **IBM Granite is optional.** The app does not confirm IBM integration is active without actual credentials and a live connection test.
4. **No official NBA system integration.** This app does not connect to the e-NBA portal or any official NBA database.
5. **Tier-I only.** Tier-II criteria, marks, and requirements are not covered.
6. **Free Streamlit Cloud limits:** Memory (1 GB), CPU (1 core), and concurrent users are limited on the free tier. For production use, upgrade to a paid plan.

---

## 🔮 Future Improvements

- Semantic embedding retrieval (IBM watsonx.ai embeddings) for better relevance
- Automatic KB update from official NBA portal announcements
- Criterion-wise SAR completeness scoring
- Multi-programme support (compare criteria across programmes)
- PDF upload for automatic evidence indexing

---

## 📞 Project Information

- **Source:** NBA Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026 / GAPC V4.0
- **Comparison Reference:** SAR Format for UG Engineering, Tier-I, GAPC V4.0, July/August 2024
- **Framework:** IBM AICTE Agentic AI Internship
- **Official NBA Portal:** [https://www.nbaind.org/](https://www.nbaind.org/)
