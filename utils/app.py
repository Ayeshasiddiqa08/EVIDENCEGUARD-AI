"""
EvidenceGuard AI 2.0 — Streamlit Application (v3.0 Professional)
=================================================================
NBA Accreditation Intelligence Platform
Source: NBA Manual May 2026 Edition / GAPC V4.0 / Tier-I

7-tab enterprise dashboard:
  1. Overview
  2. AI Accreditation Assistant
  3. NBA Criteria Intelligence
  4. Evidence Management
  5. Gap Analysis
  6. Report Generator
  7. System Status

Theme: White + Dark Navy + Professional Blue (enterprise SaaS)
Run:   streamlit run app.py
"""

import sys
import os
import datetime

_ROOT = os.path.dirname(os.path.abspath(__file__))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from config.settings import settings  # noqa: E402
import streamlit as st  # noqa: E402

st.set_page_config(
    page_title="EvidenceGuard AI 2.0 — NBA Accreditation",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://www.nbaind.org/",
        "Report a bug": None,
        "About": (
            "EvidenceGuard AI 2.0 | NBA Tier-I UG Engineering | GAPC V4.0 | May 2026 Manual\n"
            "AI assistance tool — not an official NBA publication."
        ),
    },
)

# ── Project module imports ─────────────────────────────────────────────────────
from modules.accreditation_assistant import ask, get_system_status
from knowledge_base.nba_knowledge_base import NBA_CHUNKS, TIER1_CRITERIA, validate_knowledge_base
from modules.copo_mapping import get_pos, get_mapping_scale, calculate_co_attainment
from modules.gap_analysis import run_gap_analysis
from modules.evidence_checker import check_evidence_requirements
from modules.evidence_store import (
    validate_upload, create_evidence_record, add_evidence,
    update_status, update_criterion, remove_evidence, get_evidence_stats,
    EVIDENCE_STATUSES, CRITERION_OPTIONS, STATUS_COLOURS,
)
from modules.report_generator import (
    generate_text_report, generate_pdf_report, report_available_as_pdf,
)

# ── Design tokens — White + Dark Navy + Professional Blue ─────────────────────
# Exact palette from brief:
NAVY         = "#123B66"   # dark navy — main headings
BLUE         = "#2457A7"   # primary buttons / links
LIGHT_BLUE   = "#3986C8"   # subheadings / secondary accents
TEAL         = "#159A9C"   # success states / highlights
WHITE        = "#FFFFFF"   # main background
CARD_BG      = "#F2F7FC"   # light blue card background
CARD_BORDER  = "#C9D9E9"   # card borders
BODY_TEXT    = "#303846"   # main body text
SEC_TEXT     = "#536579"   # secondary / muted text
INPUT_BG     = "#F8FAFD"   # input background
SUCCESS      = "#21875D"   # success
WARNING      = "#C58A25"   # warning / amber
ERROR        = "#C74747"   # error / critical
SURFACE      = "#EAF2FA"   # hover / subtle surface
BORDER       = "#C9D9E9"   # general border (same as CARD_BORDER)
MUTED        = "#536579"   # alias for inline use

# ── Global CSS — Professional White Theme ──────────────────────────────────────
CSS = f"""
<style>
/* ── Root / body ── */
html, body,
[data-testid="stAppViewContainer"],
[data-testid="stApp"] {{
    background-color: {WHITE} !important;
    color: {BODY_TEXT};
    font-family: "Inter", "Segoe UI", system-ui, sans-serif;
}}

/* ── Sidebar ── */
[data-testid="stSidebar"] {{
    background: {CARD_BG} !important;
    border-right: 1px solid {CARD_BORDER};
}}
[data-testid="stSidebar"] * {{ color: {BODY_TEXT} !important; }}

/* ── Main container ── */
.main .block-container {{
    max-width: 1200px;
    padding: 1.4rem 2rem 3rem;
    background: {WHITE};
}}

/* ── App header ── */
.eg-header {{
    background: {WHITE};
    border: 1px solid {CARD_BORDER};
    border-left: 5px solid {NAVY};
    border-radius: 10px;
    padding: 1.2rem 1.8rem 1rem;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 1.2rem;
    box-shadow: 0 1px 4px rgba(18,59,102,0.08);
}}
.eg-shield {{ font-size: 2.4rem; line-height: 1; }}
.eg-title h1 {{
    margin: 0 0 2px;
    font-size: 1.65rem;
    font-weight: 800;
    color: {NAVY};
    letter-spacing: -0.01em;
}}
.eg-title p {{
    margin: 0;
    font-size: 0.78rem;
    color: {LIGHT_BLUE};
    font-weight: 500;
    letter-spacing: 0.03em;
}}
.eg-badge {{
    margin-left: auto;
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 5px;
}}

/* ── Disclaimer bar ── */
.disclaimer-bar {{
    background: #FFF8EC;
    border: 1px solid #E8C97A;
    border-left: 4px solid {WARNING};
    border-radius: 8px;
    padding: 0.5rem 1rem;
    font-size: 0.76rem;
    color: #6B4A0F;
    margin-bottom: 0.9rem;
    line-height: 1.55;
}}
.disclaimer-bar a {{ color: {BLUE}; text-decoration: underline; }}

/* ════════════════════════════════════════════════════════════
   TAB STYLING
   ════════════════════════════════════════════════════════════ */
[data-testid="stTabs"] [data-baseweb="tab-list"],
div[data-baseweb="tab-list"] {{
    background-color: {WHITE} !important;
    border-bottom: 2px solid {CARD_BORDER} !important;
    padding: 0 !important;
    gap: 0 !important;
    overflow-x: auto !important;
    flex-wrap: nowrap !important;
}}
[data-testid="stTabs"] [data-baseweb="tab"],
div[data-baseweb="tab-list"] button[role="tab"] {{
    color: {SEC_TEXT} !important;
    font-weight: 600 !important;
    font-size: 0.84rem !important;
    padding: 11px 18px !important;
    background-color: transparent !important;
    border: none !important;
    border-bottom: 3px solid transparent !important;
    border-radius: 0 !important;
    white-space: nowrap !important;
    min-width: max-content !important;
    transition: color 0.15s, border-color 0.15s !important;
    opacity: 1 !important;
    cursor: pointer !important;
}}
[data-testid="stTabs"] [data-baseweb="tab"] *,
div[data-baseweb="tab-list"] button[role="tab"] * {{
    color: {SEC_TEXT} !important;
    font-size: 0.84rem !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}}
[data-testid="stTabs"] [data-baseweb="tab"]:hover,
div[data-baseweb="tab-list"] button[role="tab"]:hover {{
    color: {BLUE} !important;
    border-bottom-color: {LIGHT_BLUE}88 !important;
    background-color: {SURFACE} !important;
}}
[data-testid="stTabs"] [data-baseweb="tab"]:hover *,
div[data-baseweb="tab-list"] button[role="tab"]:hover * {{
    color: {BLUE} !important;
}}
[data-testid="stTabs"] [aria-selected="true"],
div[data-baseweb="tab-list"] button[role="tab"][aria-selected="true"] {{
    color: {BLUE} !important;
    font-weight: 800 !important;
    border-bottom: 3px solid {BLUE} !important;
    background-color: {SURFACE} !important;
}}
[data-testid="stTabs"] [aria-selected="true"] *,
div[data-baseweb="tab-list"] button[role="tab"][aria-selected="true"] * {{
    color: {BLUE} !important;
    font-weight: 800 !important;
}}
[data-baseweb="tab-highlight"] {{
    background-color: {BLUE} !important;
    height: 3px !important;
}}
[data-testid="stTabs"] [data-baseweb="tab-panel"],
div[data-baseweb="tab-panel"] {{
    background-color: {WHITE} !important;
    padding-top: 1.2rem !important;
}}

/* ── Section headings ── */
.section-heading {{
    font-size: 1.15rem;
    font-weight: 700;
    color: {NAVY};
    margin: 0 0 0.2rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}}
.section-sub {{
    font-size: 0.8rem;
    color: {LIGHT_BLUE};
    font-weight: 500;
    margin-bottom: 1rem;
}}

/* ── Stat / metric cards ── */
.stat-card {{
    background: {CARD_BG};
    border: 1px solid {CARD_BORDER};
    border-radius: 10px;
    padding: 1rem 1.1rem;
    text-align: center;
    min-height: 90px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}}
.stat-label {{
    font-size: 0.63rem;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: {SEC_TEXT};
    margin-bottom: 6px;
    font-weight: 600;
}}
.stat-value {{
    font-size: 1.75rem;
    font-weight: 800;
    color: {NAVY};
    line-height: 1.1;
}}
.stat-card-accent {{ border-top: 3px solid {BLUE}; }}

/* ── Buttons ── */
.stButton > button {{
    background: {WHITE} !important;
    color: {NAVY} !important;
    border: 1px solid {CARD_BORDER} !important;
    border-radius: 7px !important;
    font-size: 0.78rem !important;
    font-weight: 500 !important;
    padding: 6px 14px !important;
    transition: all 0.15s ease !important;
    white-space: normal !important;
    text-align: left !important;
}}
.stButton > button:hover {{
    background: {SURFACE} !important;
    border-color: {BLUE} !important;
    color: {BLUE} !important;
}}
.stButton > button:active, .stButton > button:focus {{
    background: {SURFACE} !important;
    border-color: {NAVY} !important;
    color: {NAVY} !important;
    box-shadow: 0 0 0 2px {BLUE}33 !important;
}}
/* Primary button */
[data-testid="baseButton-primary"] > button,
button[kind="primary"],
.stButton > button[kind="primary"] {{
    background: {BLUE} !important;
    color: {WHITE} !important;
    border: none !important;
    font-weight: 700 !important;
    border-radius: 7px !important;
    padding: 8px 22px !important;
    font-size: 0.84rem !important;
    box-shadow: 0 2px 6px rgba(36,87,167,0.25) !important;
}}
[data-testid="baseButton-primary"] > button:hover,
button[kind="primary"]:hover,
.stButton > button[kind="primary"]:hover {{
    background: {NAVY} !important;
    box-shadow: 0 4px 12px rgba(18,59,102,0.3) !important;
}}

/* ── Chat messages ── */
.chat-user {{
    background: {SURFACE};
    border: 1px solid {CARD_BORDER};
    border-right: 3px solid {BLUE};
    border-radius: 12px 4px 12px 12px;
    padding: 0.8rem 1rem;
    margin: 0.6rem 0 0.3rem auto;
    max-width: 88%;
    font-size: 0.88rem;
    color: {BODY_TEXT};
    line-height: 1.6;
}}
.chat-user-label {{
    font-size: 0.62rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: {BLUE};
    margin-bottom: 5px;
    font-weight: 700;
}}
.chat-ai {{
    background: {CARD_BG};
    border: 1px solid {CARD_BORDER};
    border-left: 3px solid {TEAL};
    border-radius: 4px 12px 12px 12px;
    padding: 0.9rem 1.1rem;
    margin: 0.3rem 0 0.6rem;
    max-width: 92%;
    font-size: 0.87rem;
    color: {BODY_TEXT};
    line-height: 1.65;
}}
.chat-ai-label {{
    font-size: 0.62rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: {TEAL};
    margin-bottom: 6px;
    font-weight: 700;
    display: flex;
    align-items: center;
    gap: 6px;
}}
.chat-meta {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin: 6px 0 2px;
    align-items: center;
}}
.chat-divider {{
    border: none;
    border-top: 1px solid {CARD_BORDER};
    margin: 1rem 0;
}}

/* ── Badges ── */
.badge {{
    display: inline-block;
    padding: 2px 10px;
    border-radius: 999px;
    font-size: 0.67rem;
    font-weight: 700;
    letter-spacing: 0.03em;
}}
.badge-cyan   {{ background: rgba(21,154,156,0.12); color: {TEAL};    border: 1px solid rgba(21,154,156,0.3); }}
.badge-mint   {{ background: rgba(33,135,93,0.12);  color: {SUCCESS}; border: 1px solid rgba(33,135,93,0.3); }}
.badge-violet {{ background: rgba(36,87,167,0.1);   color: {BLUE};    border: 1px solid rgba(36,87,167,0.25); }}
.badge-gold   {{ background: rgba(197,138,37,0.1);  color: {WARNING}; border: 1px solid rgba(197,138,37,0.3); }}
.badge-muted  {{ background: {SURFACE};             color: {SEC_TEXT}; border: 1px solid {CARD_BORDER}; }}
.badge-red    {{ background: rgba(199,71,71,0.1);   color: {ERROR};   border: 1px solid rgba(199,71,71,0.3); }}

/* ── Info / warning / verify bars ── */
.verify-bar {{
    background: #FFF8EC;
    border: 1px solid #E8C97A;
    border-radius: 6px;
    padding: 0.4rem 0.9rem;
    font-size: 0.76rem;
    color: #6B4A0F;
    margin: 0.4rem 0;
}}
.info-bar {{
    background: #EEF6FF;
    border: 1px solid {CARD_BORDER};
    border-left: 3px solid {LIGHT_BLUE};
    border-radius: 6px;
    padding: 0.45rem 0.9rem;
    font-size: 0.79rem;
    color: {NAVY};
    margin: 0.4rem 0;
}}
.success-bar {{
    background: #EDFAF4;
    border: 1px solid #A3D9C0;
    border-radius: 6px;
    padding: 0.45rem 0.9rem;
    font-size: 0.79rem;
    color: {SUCCESS};
    margin: 0.4rem 0;
}}

/* ── Criteria table rows ── */
.crit-row {{
    display: flex;
    align-items: center;
    padding: 0.55rem 0.9rem;
    border-radius: 8px;
    margin-bottom: 3px;
    gap: 0.9rem;
    border: 1px solid transparent;
    transition: background 0.12s, border-color 0.12s;
}}
.crit-row:hover {{
    background: {SURFACE};
    border-color: {CARD_BORDER};
}}
.crit-code  {{ font-size: 0.84rem; font-weight: 800; color: {NAVY};     min-width: 36px; }}
.crit-name  {{ flex: 1; font-size: 0.84rem; color: {BODY_TEXT}; }}
.crit-marks {{ font-size: 0.78rem; font-weight: 700; color: {TEAL};     min-width: 70px; text-align: right; }}
.crit-level {{ font-size: 0.68rem; color: {SEC_TEXT}; min-width: 90px; text-align: right; }}

/* ── Evidence card ── */
.ev-card {{
    background: {CARD_BG};
    border: 1px solid {CARD_BORDER};
    border-radius: 10px;
    padding: 0.75rem 1rem;
    margin-bottom: 6px;
}}
.ev-filename {{ font-size: 0.85rem; font-weight: 700; color: {NAVY}; margin-bottom: 2px; }}
.ev-meta     {{ font-size: 0.73rem; color: {SEC_TEXT}; }}

/* ── Source citation ── */
.source-citation {{
    background: #EEF6FF;
    border: 1px solid {CARD_BORDER};
    border-radius: 6px;
    padding: 0.4rem 0.8rem;
    font-size: 0.74rem;
    color: {SEC_TEXT};
    margin: 3px 0;
}}

/* ── Inputs / textareas / selectboxes ── */
[data-testid="stTextArea"] textarea,
[data-testid="stTextInput"] input,
[data-baseweb="select"] {{
    background: {INPUT_BG} !important;
    border: 1px solid {CARD_BORDER} !important;
    color: {BODY_TEXT} !important;
    border-radius: 7px !important;
    font-size: 0.86rem !important;
}}
[data-testid="stTextArea"] textarea:focus,
[data-testid="stTextInput"] input:focus {{
    border-color: {BLUE} !important;
    box-shadow: 0 0 0 3px rgba(36,87,167,0.15) !important;
}}
[data-baseweb="popover"] li,
[data-baseweb="menu"] li {{
    color: {BODY_TEXT} !important;
    background: {WHITE} !important;
}}
[data-baseweb="popover"] li:hover,
[data-baseweb="menu"] li:hover {{
    background: {SURFACE} !important;
    color: {BLUE} !important;
}}
[data-baseweb="select"] span {{ color: {BODY_TEXT} !important; }}

/* ── Expander ── */
[data-testid="stExpander"] {{
    background: {CARD_BG} !important;
    border: 1px solid {CARD_BORDER} !important;
    border-radius: 9px !important;
}}
[data-testid="stExpander"] summary {{
    color: {NAVY} !important;
    font-weight: 600 !important;
    font-size: 0.87rem !important;
}}
[data-testid="stExpander"] summary:hover {{ color: {BLUE} !important; }}

/* ── File uploader ── */
[data-testid="stFileUploader"] {{
    background: {INPUT_BG} !important;
    border: 1px dashed {BLUE} !important;
    border-radius: 9px !important;
}}
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] small {{
    color: {SEC_TEXT} !important;
}}

/* ── Metric widget ── */
[data-testid="stMetric"] label {{
    color: {SEC_TEXT} !important;
    font-size: 0.72rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.06em !important;
}}
[data-testid="stMetric"] [data-testid="stMetricValue"] {{
    color: {NAVY} !important;
    font-weight: 800 !important;
    font-size: 1.5rem !important;
}}

/* ── Alerts ── */
[data-testid="stAlert"] {{ border-radius: 9px !important; font-size: 0.85rem !important; }}

/* ── Caption / markdown ── */
[data-testid="stCaptionContainer"] p {{
    color: {SEC_TEXT} !important;
    font-size: 0.76rem !important;
}}
.stMarkdown p {{ color: {BODY_TEXT}; font-size: 0.88rem; line-height: 1.6; }}

/* ── Slider ── */
[data-testid="stSlider"] [role="slider"] {{
    background: {BLUE} !important;
    border-color: {BLUE} !important;
}}

/* ── Sidebar rows ── */
.sidebar-status-row {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 5px 0;
    font-size: 0.77rem;
    border-bottom: 1px solid {CARD_BORDER};
    color: {BODY_TEXT};
}}
.sidebar-crit-row {{
    padding: 3px 0;
    font-size: 0.73rem;
    color: {SEC_TEXT};
    display: flex;
    justify-content: space-between;
    gap: 4px;
}}
.sidebar-crit-code  {{ color: {NAVY}; font-weight: 700; }}
.sidebar-crit-marks {{ color: {TEAL}; font-size: 0.69rem; font-weight: 600; }}

/* ── Code blocks ── */
code {{
    background: {SURFACE} !important;
    color: {NAVY} !important;
    border-radius: 4px !important;
    padding: 1px 5px !important;
    font-size: 0.83rem !important;
    border: 1px solid {CARD_BORDER} !important;
}}
pre {{
    background: {SURFACE} !important;
    border: 1px solid {CARD_BORDER} !important;
    border-radius: 8px !important;
}}

/* ── HR ── */
hr {{ border: none; border-top: 1px solid {CARD_BORDER} !important; margin: 1rem 0; }}

/* ── Misc ── */
label {{ color: {SEC_TEXT} !important; font-size: 0.8rem !important; }}
footer {{ display: none !important; }}
#MainMenu {{ visibility: hidden !important; }}
</style>
"""


# ── Helpers ───────────────────────────────────────────────────────────────────

def _b(label: str, style: str = "muted") -> str:
    return f'<span class="badge badge-{style}">{label}</span>'

def _conf_badge(conf: str) -> str:
    m = {
        "high":    ("HIGH", "mint"),
        "medium":  ("MED",  "cyan"),
        "low":     ("LOW",  "gold"),
        "blocked": ("BLOCKED", "gold"),
    }
    lb, st = m.get(conf, (conf.upper(), "muted"))
    return _b(lb, st)

def _model_badge(model: str) -> str:
    return (
        _b("🤖 IBM Granite", "mint") if "granite" in model.lower()
        else _b("⚡ TF-IDF Local", "muted")
    )

def _status_badge(status: str) -> str:
    s_map = {
        "Verified":          "mint",
        "Uploaded":          "cyan",
        "Pending Review":    "gold",
        "Needs Improvement": "gold",
        "Missing":           "red",
    }
    return _b(status, s_map.get(status, "muted"))

@st.cache_data(ttl=3600)
def _sys_status():
    return get_system_status()

@st.cache_data(ttl=3600)
def _kb_validation():
    return validate_knowledge_base()

def _process_question(question: str):
    with st.spinner("🔍 Searching NBA Knowledge Base…"):
        result = ask(question, top_k=3, use_ibm=True)
    st.session_state.chat_history.append({"q": question, "r": result})

def _hr():
    st.markdown("<hr>", unsafe_allow_html=True)

def _card(label: str, value: str, colour: str = NAVY, accent: bool = False) -> str:
    accent_css = "border-top:3px solid " + BLUE + ";" if accent else ""
    return (
        f'<div class="stat-card" style="{accent_css}">'
        f'<div class="stat-label">{label}</div>'
        f'<div class="stat-value" style="color:{colour};">{value}</div>'
        f'</div>'
    )


# ── Session state init ────────────────────────────────────────────────────────

def _init_state():
    defaults = {
        "chat_history":     [],
        "pending_question": "",
        "evidence_store":   [],
        "gap_results":      None,
        "institution_name": "",
        "programme_name":   "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


# ── Sidebar ───────────────────────────────────────────────────────────────────

def render_sidebar():
    status   = _sys_status()
    kb_valid = _kb_validation()
    kb_ok    = kb_valid.get("valid", False)
    ibm_conn = status.get("ibm_connected", False)
    ev_stats = get_evidence_stats(st.session_state.evidence_store)

    with st.sidebar:
        st.markdown(
            f"""<div style="text-align:center;padding:1rem 0 0.6rem;">
              <div style="font-size:2.2rem;">🛡️</div>
              <div style="font-size:1.05rem;font-weight:800;color:{NAVY};margin-top:4px;">
                EvidenceGuard AI 2.0</div>
              <div style="font-size:0.65rem;color:{LIGHT_BLUE};margin-top:3px;font-weight:500;">
                NBA Tier-I · GAPC V4.0 · May 2026</div>
            </div>""",
            unsafe_allow_html=True,
        )
        st.markdown(f"<hr>", unsafe_allow_html=True)

        st.markdown(
            f"""<div style="font-size:0.65rem;text-transform:uppercase;
                letter-spacing:0.08em;color:{SEC_TEXT};margin-bottom:6px;font-weight:600;">
                System Status</div>
            <div class="sidebar-status-row">
              <span>📚 Knowledge Base</span>
              <span style="color:{SUCCESS if kb_ok else WARNING};font-weight:600;">
                {'✓ ' + str(status['kb_chunks']) + ' chunks' if kb_ok else '⚠ issues'}</span>
            </div>
            <div class="sidebar-status-row">
              <span>🤖 AI Engine</span>
              <span style="color:{TEAL if ibm_conn else SEC_TEXT};font-weight:600;">
                {'IBM Granite' if ibm_conn else 'TF-IDF Local'}</span>
            </div>
            <div class="sidebar-status-row">
              <span>📄 Evidence</span>
              <span style="color:{NAVY};font-weight:600;">
                {ev_stats['total']} docs · {ev_stats['verified']} verified</span>
            </div>""",
            unsafe_allow_html=True,
        )

        st.markdown("<hr>", unsafe_allow_html=True)
        st.markdown(
            f"<div style='font-size:0.65rem;text-transform:uppercase;letter-spacing:0.08em;"
            f"color:{SEC_TEXT};margin-bottom:5px;font-weight:600;'>Tier-I Criteria</div>",
            unsafe_allow_html=True,
        )
        for c in TIER1_CRITERIA:
            icon = "🏛" if c["level"] == "Institution" else "📝"
            st.markdown(
                f"""<div class="sidebar-crit-row">
                  <span>{icon} <span class="sidebar-crit-code">{c['code']}</span>
                  — {c['name'][:26]}{'…' if len(c['name'])>26 else ''}</span>
                  <span class="sidebar-crit-marks">{c['marks']}m</span>
                </div>""",
                unsafe_allow_html=True,
            )
        st.markdown("<hr>", unsafe_allow_html=True)
        st.markdown(
            f"<div style='font-size:0.72rem;color:{SEC_TEXT};line-height:1.55;'>"
            "⚠️ Assistance tool only. Items marked [VERIFY-SOURCE] must be confirmed at "
            f"<a href='https://www.nbaind.org/' style='color:{BLUE};'>nbaind.org</a>. "
            "Only the NBA Peer Team and EAC determine accreditation status.</div>",
            unsafe_allow_html=True,
        )


# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 — OVERVIEW
# ══════════════════════════════════════════════════════════════════════════════

def render_overview_tab():
    st.markdown(
        f'<div class="section-heading">📊 Platform Overview</div>'
        f'<div class="section-sub">Live session statistics · NBA May 2026 / GAPC V4.0 / Tier-I</div>',
        unsafe_allow_html=True,
    )

    status   = _sys_status()
    ev_stats = get_evidence_stats(st.session_state.evidence_store)
    ibm_conn = status.get("ibm_connected", False)

    # Row 1 — KB and engine metrics
    c1, c2, c3, c4 = st.columns(4)
    for col, label, val, colour, accent in [
        (c1, "KB CHUNKS",  str(status["kb_chunks"]),                           TEAL,     True),
        (c2, "CRITERIA",   f"{status['criteria_count']} · 1 000m",             NAVY,     True),
        (c3, "AI ENGINE",  "IBM Granite" if ibm_conn else "TF-IDF Local",
                           TEAL if ibm_conn else SEC_TEXT,                                True),
        (c4, "EDITION",    "May 2026",                                         LIGHT_BLUE, True),
    ]:
        col.markdown(_card(label, val, colour, accent), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Row 2 — Evidence metrics
    c1, c2, c3, c4, c5 = st.columns(5)
    for col, label, val, colour in [
        (c1, "TOTAL DOCS",       str(ev_stats["total"]),                        NAVY),
        (c2, "VERIFIED",         str(ev_stats["verified"]),                     SUCCESS),
        (c3, "PENDING",          str(ev_stats["pending"]),                      WARNING),
        (c4, "UPLOADED",         str(ev_stats["uploaded"]),                     SEC_TEXT),
        (c5, "CRITERIA COVERED", str(len(ev_stats["criteria_covered"])) + "/9", TEAL),
    ]:
        col.markdown(_card(label, val, colour), unsafe_allow_html=True)

    _hr()

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown(
            f'<div style="font-size:0.85rem;font-weight:700;color:{NAVY};margin-bottom:0.5rem;">📋 Criteria Coverage</div>',
            unsafe_allow_html=True,
        )
        for c in TIER1_CRITERIA:
            covered = c["code"] in ev_stats["criteria_covered"]
            dot_col = SUCCESS if covered else ERROR
            dot_sym = "●" if covered else "○"
            st.markdown(
                f'<div style="padding:4px 0;font-size:0.82rem;">'
                f'<span style="color:{dot_col};">{dot_sym}</span> '
                f'<span style="color:{NAVY};font-weight:600;">{c["code"]}</span> '
                f'<span style="color:{BODY_TEXT};">{c["name"]}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

    with col_b:
        st.markdown(
            f'<div style="font-size:0.85rem;font-weight:700;color:{NAVY};margin-bottom:0.5rem;">🏗️ Getting Started</div>',
            unsafe_allow_html=True,
        )
        steps = [
            ("💬", "Ask questions in the AI Assistant tab"),
            ("📐", "Review criteria marks in NBA Criteria Intelligence"),
            ("📁", "Upload evidence documents in Evidence Management"),
            ("🔍", "Run criterion-wise gap analysis"),
            ("📄", "Generate a readiness report for download"),
            ("⚙️", "Check system and KB status"),
        ]
        for icon, step in steps:
            st.markdown(
                f'<div style="padding:5px 0;font-size:0.82rem;color:{BODY_TEXT};">'
                f'<span style="margin-right:6px;">{icon}</span>{step}</div>',
                unsafe_allow_html=True,
            )

    _hr()
    st.markdown(
        f'<div class="disclaimer-bar">⚠️ All statistics are session-only. '
        f'No data is persisted between app restarts. '
        f'This is an AI assistance tool — not an official NBA accreditation system.</div>',
        unsafe_allow_html=True,
    )


# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 — AI ACCREDITATION ASSISTANT
# ══════════════════════════════════════════════════════════════════════════════

QUICK_QUESTIONS = [
    "What are the 9 criteria in Tier-I GAPC V4.0?",
    "What documents are required for C5 (Faculty Information)?",
    "What is the difference between C5 and C6?",
    "How is CO attainment calculated?",
    "What are the 11 Programme Outcomes under GAPC V4.0?",
    "What is the SFR scoring table for C5.1?",
    "What evidence is needed for Criterion C8 (CQI)?",
    "How do I prepare the SAR for NBA Tier-I?",
    "What are common accreditation errors to avoid?",
    "What are Y, C, W, D grade bands in Tier-I?",
]

def _qq_callback(question: str):
    st.session_state.pending_question = question

def render_chatbot_tab():
    st.markdown(
        f'<div class="section-heading">💬 AI Accreditation Assistant</div>'
        f'<div class="section-sub">Ask anything about NBA Tier-I · SAR preparation · CO-PO mapping · Evidence · Eligibility</div>',
        unsafe_allow_html=True,
    )

    # Suggested questions
    st.markdown(
        f"<div style='font-size:0.72rem;text-transform:uppercase;letter-spacing:0.07em;"
        f"color:{SEC_TEXT};margin:0.5rem 0 0.4rem;font-weight:600;'>⚡ Suggested Questions</div>",
        unsafe_allow_html=True,
    )
    cols = st.columns(5)
    for i, q in enumerate(QUICK_QUESTIONS):
        label = q[:36] + ("…" if len(q) > 36 else "")
        cols[i % 5].button(
            label, key=f"qq_{i}", use_container_width=True,
            on_click=_qq_callback, args=(q,),
        )

    # Consume pending quick question
    pending = st.session_state.get("pending_question", "")
    if pending:
        st.session_state.pending_question = ""
        _process_question(pending)
        st.rerun()

    _hr()

    # Manual form
    with st.form("qa_form", clear_on_submit=True):
        question_input = st.text_area(
            "Your question:",
            placeholder="e.g. What documents are required for Criterion C3?",
            height=72, key="qa_input",
        )
        c1, c2 = st.columns([2, 8])
        submitted = c1.form_submit_button("🔍 Ask", use_container_width=True, type="primary")
        c2.form_submit_button(
            "🗑️ Clear History", use_container_width=False,
            on_click=lambda: st.session_state.update(chat_history=[]),
        )

    if submitted and question_input.strip():
        _process_question(question_input.strip())

    # Chat history
    history = st.session_state.get("chat_history", [])
    if not history:
        st.markdown(
            f"""<div style="text-align:center;padding:2.5rem 0;color:{SEC_TEXT};font-size:0.87rem;">
              <div style="font-size:2.2rem;margin-bottom:0.5rem;">🛡️</div>
              <div style="font-weight:600;color:{NAVY};">Ask a question or click a Suggested Question to start.</div>
              <div style="font-size:0.74rem;margin-top:0.4rem;color:{SEC_TEXT};">
                TF-IDF RAG · NBA May 2026 · GAPC V4.0 · 26 KB Chunks</div>
            </div>""",
            unsafe_allow_html=True,
        )
        return

    for entry in reversed(history):
        q, r = entry["q"], entry["r"]
        st.markdown(
            f'<div class="chat-user"><div class="chat-user-label">🙋 You</div>{q}</div>',
            unsafe_allow_html=True,
        )
        if not r.get("success"):
            st.markdown(
                f'<div class="chat-ai"><div class="chat-ai-label">🛡️ EvidenceGuard AI</div>'
                f'<div style="color:{WARNING};">{r.get("answer", "An error occurred.")}</div></div>',
                unsafe_allow_html=True,
            )
        else:
            conf_b  = _conf_badge(r.get("confidence", "low"))
            model_b = _model_badge(r.get("model", "tfidf_local"))
            ret_b   = _b(f"{r.get('retrieved_count', 0)} chunks", "muted")
            crit_bs = " ".join(_b(c, "violet") for c in r.get("criteria", []))
            meta    = (
                f'<div class="chat-meta">{conf_b} {model_b} {ret_b}'
                f'{"&nbsp;" + crit_bs if crit_bs else ""}</div>'
            )
            answer_h = r.get("answer", "").replace("\n", "<br>")
            st.markdown(
                f'<div class="chat-ai">'
                f'<div class="chat-ai-label">🛡️ EvidenceGuard AI {meta}</div>'
                f'{answer_h}</div>',
                unsafe_allow_html=True,
            )
            rich = r.get("rich_sources", [])
            if rich:
                with st.expander("📚 Source Citations"):
                    for s in rich:
                        st.markdown(
                            f'<div class="source-citation">📄 {s}</div>',
                            unsafe_allow_html=True,
                        )
        st.markdown('<hr class="chat-divider">', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 — NBA CRITERIA INTELLIGENCE
# ══════════════════════════════════════════════════════════════════════════════

def render_criteria_tab():
    st.markdown(
        f'<div class="section-heading">📐 NBA Criteria Intelligence</div>'
        f'<div class="section-sub">9 criteria · 1 000 marks · C1–C8 programme-level · C9 institution-level</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="verify-bar">⚠️ [VERIFY-SOURCE] Confirm all marks from the official May 2026 Manual before SAR submission.</div>',
        unsafe_allow_html=True,
    )

    total_marks = sum(c["marks"] for c in TIER1_CRITERIA)
    prog_marks  = sum(c["marks"] for c in TIER1_CRITERIA if c["level"] == "Programme")
    inst_marks  = sum(c["marks"] for c in TIER1_CRITERIA if c["level"] == "Institution")

    c1, c2, c3, c4 = st.columns(4)
    for col, label, val, colour in [
        (c1, "TOTAL MARKS",  str(total_marks), NAVY),
        (c2, "CRITERIA",     str(len(TIER1_CRITERIA)), NAVY),
        (c3, "PROGRAMME",    f"{prog_marks}m", TEAL),
        (c4, "INSTITUTION",  f"{inst_marks}m", LIGHT_BLUE),
    ]:
        col.markdown(_card(label, val, colour, True), unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    # Column headers
    st.markdown(
        f'<div style="display:flex;gap:0.8rem;padding:0.4rem 0.9rem;'
        f'font-size:0.63rem;text-transform:uppercase;letter-spacing:0.07em;'
        f'color:{SEC_TEXT};background:{SURFACE};border-radius:6px;margin-bottom:4px;">'
        f'<span style="min-width:36px;">CODE</span>'
        f'<span style="flex:1;">CRITERION</span>'
        f'<span style="min-width:65px;text-align:right;">MARKS</span>'
        f'<span style="min-width:90px;text-align:right;">LEVEL</span></div>',
        unsafe_allow_html=True,
    )
    for c in TIER1_CRITERIA:
        icon = "🏛" if c["level"] == "Institution" else "📝"
        st.markdown(
            f'<div class="crit-row">'
            f'<span class="crit-code">{c["code"]}</span>'
            f'<span class="crit-name">{c["name"]}</span>'
            f'<span class="crit-marks">{c["marks"]}</span>'
            f'<span class="crit-level">{icon} {c["level"]}</span>'
            f'</div>',
            unsafe_allow_html=True,
        )
    st.markdown(
        f'<div style="font-size:0.72rem;color:{SEC_TEXT};margin-top:0.6rem;">'
        f'Grade bands: <span style="color:{SUCCESS};">Y ≥ 75 %</span> · '
        f'<span style="color:{LIGHT_BLUE};">C 60–75 %</span> · '
        f'<span style="color:{WARNING};">W 40–60 %</span> · '
        f'<span style="color:{ERROR};">D &lt; 40 %</span> '
        f'[VERIFY-SOURCE: pp. 203–241]</div>',
        unsafe_allow_html=True,
    )

    _hr()
    st.markdown(
        f'<div class="section-heading" style="font-size:0.98rem;">🔍 Criterion Evidence Requirements</div>',
        unsafe_allow_html=True,
    )
    sel = st.selectbox(
        "Select a criterion:",
        [f"{c['code']} — {c['name']}" for c in TIER1_CRITERIA],
        key="crit_select",
    )
    if st.button("Get Evidence Requirements", key="crit_btn", type="primary"):
        code = sel.split(" ")[0]
        with st.spinner(f"Retrieving requirements for {code}…"):
            result = check_evidence_requirements(code)
        st.markdown(result.get("requirements", ""))
        if result.get("sources"):
            with st.expander("📚 Sources"):
                for s in result["sources"]:
                    st.markdown(f'<div class="source-citation">📄 {s}</div>', unsafe_allow_html=True)

    _hr()
    st.markdown(
        f'<div class="section-heading" style="font-size:0.98rem;">📏 CO-PO Mapping & Attainment</div>',
        unsafe_allow_html=True,
    )
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            f'<div style="font-size:0.82rem;font-weight:700;color:{NAVY};margin-bottom:0.4rem;">11 Programme Outcomes (GAPC V4.0)</div>',
            unsafe_allow_html=True,
        )
        st.warning("⚠️ Reference summaries only — use exact wording from the May 2026 Manual for formal documents.")
        for po in get_pos():
            st.markdown(
                f'<div style="padding:4px 0;font-size:0.8rem;border-bottom:1px solid {CARD_BORDER};">'
                f'<span style="color:{NAVY};font-weight:700;">{po["id"]}</span> '
                f'— <span style="color:{BODY_TEXT};">{po["name"]}</span>: '
                f'<span style="color:{SEC_TEXT};font-style:italic;">{po["summary"]}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )
    with col2:
        st.markdown(
            f'<div style="font-size:0.82rem;font-weight:700;color:{NAVY};margin-bottom:0.4rem;">Correlation Scale</div>',
            unsafe_allow_html=True,
        )
        for k, v in sorted(get_mapping_scale().items()):
            kl = "'-'" if k == 0 else str(k)
            st.markdown(
                f'<div style="padding:4px 0;font-size:0.8rem;">'
                f'<span style="color:{TEAL};font-weight:700;">{kl}</span>'
                f' → <span style="color:{BODY_TEXT};">{v}</span></div>',
                unsafe_allow_html=True,
            )
        st.markdown(
            f'<div class="verify-bar" style="margin-top:0.4rem;">Use "-" for no correlation — not "0" or blank.</div>',
            unsafe_allow_html=True,
        )
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            f'<div style="font-size:0.82rem;font-weight:700;color:{NAVY};margin-bottom:0.3rem;">CO Attainment Calculator</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="verify-bar">80/20 split is NOT a universal NBA mandate — use your institution\'s approved method.</div>',
            unsafe_allow_html=True,
        )
        da = st.slider("Direct Attainment (0–3.0):", 0.0, 3.0, 2.4, 0.01, key="da")
        ia = st.slider("Indirect Attainment (0–3.0):", 0.0, 3.0, 2.8, 0.01, key="ia")
        dw = st.slider("Direct Weight:", 0.5, 1.0, 0.80, 0.05, key="dw")
        iw = round(1.0 - dw, 2)
        st.caption(f"Indirect Weight: {iw}")
        try:
            res = calculate_co_attainment(da, ia, direct_weight=dw, indirect_weight=iw)
            st.markdown(
                f'<div style="margin-top:0.5rem;padding:0.8rem 1rem;background:{CARD_BG};'
                f'border:1px solid {CARD_BORDER};border-left:4px solid {TEAL};border-radius:8px;">'
                f'<div style="font-size:1rem;font-weight:800;color:{SUCCESS};">'
                f'Attainment = {res["total_attainment"]:.4f} / 3.0</div>'
                f'<div style="font-size:0.74rem;color:{SEC_TEXT};margin-top:4px;">Formula: {res["formula"]}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        except Exception as e:
            st.error(f"Calculation error: {e}")


# ══════════════════════════════════════════════════════════════════════════════
# TAB 4 — EVIDENCE MANAGEMENT
# ══════════════════════════════════════════════════════════════════════════════

def render_evidence_tab():
    st.markdown(
        f'<div class="section-heading">📁 Evidence Management</div>'
        f'<div class="section-sub">Upload, map and track NBA accreditation evidence (PDF, TXT, DOCX · max 10 MB each)</div>',
        unsafe_allow_html=True,
    )

    with st.expander("📤 Upload New Evidence", expanded=len(st.session_state.evidence_store) == 0):
        col1, col2 = st.columns([2, 1])
        with col1:
            uploaded_files = st.file_uploader(
                "Select files:",
                type=["pdf", "txt", "docx"],
                accept_multiple_files=True,
                key="ev_uploader",
                help="PDF, TXT or DOCX · max 10 MB each",
            )
        with col2:
            crit_map = st.selectbox(
                "Map to criterion:",
                ["Auto-detect"] + CRITERION_OPTIONS,
                key="ev_crit_map",
            )
            init_status = st.selectbox(
                "Initial status:",
                EVIDENCE_STATUSES,
                key="ev_init_status",
            )
        if st.button("📤 Upload Selected Files", type="primary", key="ev_upload_btn"):
            if not uploaded_files:
                st.warning("Please select at least one file first.")
            else:
                uploaded_count = 0
                for f in uploaded_files:
                    with st.spinner(f"Processing {f.name}…"):
                        crit   = None if crit_map == "Auto-detect" else crit_map
                        record = create_evidence_record(f, criterion=crit or "", status=init_status)
                        store, msg = add_evidence(st.session_state.evidence_store, record)
                        st.session_state.evidence_store = store
                        if "✅" in msg:
                            uploaded_count += 1
                        st.markdown(msg)
                if uploaded_count:
                    st.success(f"✅ {uploaded_count} file(s) uploaded successfully.")

    _hr()
    store = st.session_state.evidence_store
    stats = get_evidence_stats(store)

    c1, c2, c3, c4, c5 = st.columns(5)
    for col, label, val, colour in [
        (c1, "TOTAL",    str(stats["total"]),                          NAVY),
        (c2, "VERIFIED", str(stats["verified"]),                       SUCCESS),
        (c3, "PENDING",  str(stats["pending"]),                        WARNING),
        (c4, "COVERED",  f"{len(stats['criteria_covered'])}/9",        TEAL),
        (c5, "MISSING",  str(len(stats["criteria_missing"])),          ERROR),
    ]:
        col.markdown(_card(label, val, colour), unsafe_allow_html=True)

    if stats["criteria_missing"]:
        st.markdown(
            f'<div class="verify-bar" style="margin-top:0.7rem;">⚠️ No evidence uploaded for: '
            f'{", ".join(stats["criteria_missing"])}</div>',
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    if not store:
        st.markdown(
            f'<div style="text-align:center;padding:2.5rem 0;color:{SEC_TEXT};font-size:0.87rem;">'
            f'<div style="font-size:2.2rem;margin-bottom:0.5rem;">📂</div>'
            f'<div style="font-weight:600;color:{NAVY};">No evidence uploaded yet.</div>'
            f'<div style="margin-top:4px;">Use the upload panel above to add PDF, TXT or DOCX files.</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
        return

    st.markdown(
        f'<div style="font-size:0.84rem;font-weight:700;color:{NAVY};margin-bottom:0.6rem;">📄 Uploaded Documents ({len(store)})</div>',
        unsafe_allow_html=True,
    )

    for rec in store:
        with st.expander(f"📄 {rec['filename']} — {_status_badge(rec['status'])}", expanded=False):
            col_a, col_b = st.columns([2, 1])
            with col_a:
                st.markdown(
                    f'<div class="ev-meta">'
                    f'ID: <code>{rec["id"]}</code> · '
                    f'Size: {rec["size_kb"]} KB · '
                    f'Uploaded: {rec["uploaded_at"]}</div>',
                    unsafe_allow_html=True,
                )
                if rec.get("text_preview"):
                    st.markdown(
                        f'<div style="font-size:0.77rem;color:{BODY_TEXT};margin-top:0.4rem;'
                        f'background:{INPUT_BG};border:1px solid {CARD_BORDER};border-radius:6px;'
                        f'padding:0.5rem;max-height:120px;overflow:hidden;">'
                        f'{rec["text_preview"][:300]}…</div>',
                        unsafe_allow_html=True,
                    )
                elif not rec.get("has_text"):
                    st.caption("Text extraction not available for this file type/format.")
            with col_b:
                new_status = st.selectbox(
                    "Status:", EVIDENCE_STATUSES,
                    index=EVIDENCE_STATUSES.index(rec["status"]) if rec["status"] in EVIDENCE_STATUSES else 0,
                    key=f"status_{rec['id']}",
                )
                new_crit = st.selectbox(
                    "Criterion:", CRITERION_OPTIONS,
                    index=CRITERION_OPTIONS.index(rec["criterion"]) if rec["criterion"] in CRITERION_OPTIONS else len(CRITERION_OPTIONS)-1,
                    key=f"crit_{rec['id']}",
                )
                if st.button("💾 Update", key=f"update_{rec['id']}", type="primary"):
                    st.session_state.evidence_store = update_status(
                        st.session_state.evidence_store, rec["id"], new_status)
                    st.session_state.evidence_store = update_criterion(
                        st.session_state.evidence_store, rec["id"], new_crit)
                    st.success("Updated.")
                    st.rerun()
                if st.button("🗑️ Remove", key=f"del_{rec['id']}"):
                    st.session_state.evidence_store = remove_evidence(
                        st.session_state.evidence_store, rec["id"])
                    st.rerun()

    _hr()
    st.markdown(
        f'<div class="section-heading" style="font-size:0.98rem;">📋 Criterion Evidence Checklist</div>',
        unsafe_allow_html=True,
    )
    crit_choice = st.selectbox(
        "Check requirements:",
        [f"{c['code']} — {c['name']}" for c in TIER1_CRITERIA],
        key="ev_crit_check",
    )
    if st.button("🔍 Check Requirements", key="ev_check_btn", type="primary"):
        code = crit_choice.split(" ")[0]
        docs = [r["filename"] for r in store if r.get("criterion", "").startswith(code)]
        with st.spinner(f"Retrieving requirements for {code}…"):
            result = check_evidence_requirements(code, submitted_docs=docs)
        for note in result.get("notes", []):
            st.info(note) if not note.startswith("⚠️") else st.warning(note)
        st.markdown(result.get("requirements", ""))


# ══════════════════════════════════════════════════════════════════════════════
# TAB 5 — GAP ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════

PRIORITY_COLOURS = {"HIGH": ERROR, "MEDIUM": WARNING, "LOW": SUCCESS}

_GAP_PRIORITIES = {
    "C1": [
        ("HIGH",   "Missing stakeholder consultation logs for PEO revision"),
        ("HIGH",   "Vision/Mission mismatch across sources"),
        ("MEDIUM", "PEO-PO mapping matrix absent"),
        ("MEDIUM", "PSOs not defined"),
    ],
    "C2": [
        ("HIGH",   "Board of Studies minutes absent"),
        ("MEDIUM", "Delivery plans not updated"),
        ("MEDIUM", "SDG integration evidence (C2.7) missing"),
        ("LOW",    "LMS/NPTEL records absent"),
    ],
    "C3": [
        ("HIGH",   "Legacy 12-PO matrix used instead of 11-PO GAPC V4.0"),
        ("HIGH",   "ATRs missing when CO/PO attainment targets not met"),
        ("HIGH",   "Using '0' instead of '-' in CO-PO matrix"),
        ("MEDIUM", "Blanket attainment targets — not course-specific"),
        ("MEDIUM", "SDG integration evidence (C3.6) missing"),
        ("LOW",    "Indirect feedback not collected or not analysed"),
    ],
    "C4": [
        ("HIGH",   "Student enrollment not reconciled with admission records"),
        ("HIGH",   "Placement claimed without offer letters"),
        ("MEDIUM", "Backlog statistics understated"),
        ("LOW",    "CGPA distribution charts missing"),
    ],
    "C5": [
        ("HIGH",   "PoP percentage exceeding 20% cap"),
        ("HIGH",   "Retention formula version mismatch (2026 vs 2024 SAR)"),
        ("MEDIUM", "Wrong SFR scoring table used (2024 SAR vs 2026 Manual)"),
        ("LOW",    "Faculty qualification records incomplete"),
    ],
    "C6": [
        ("HIGH",   "Research records misplaced under C5 instead of C6"),
        ("HIGH",   "Non-indexed journal papers listed"),
        ("MEDIUM", "DOI/indexing proof absent"),
        ("LOW",    "Author affiliation not verified"),
    ],
    "C7": [
        ("HIGH",   "Lab manuals without CO statements"),
        ("HIGH",   "Safety service logs absent"),
        ("MEDIUM", "Software license expiry during evaluation period"),
        ("LOW",    "Equipment calibration logs missing"),
    ],
    "C8": [
        ("HIGH",   "Feedback collected but not tabulated/analysed"),
        ("HIGH",   "ATRs missing for target-miss years"),
        ("HIGH",   "Close-the-loop effectiveness evidence absent"),
        ("MEDIUM", "DAB/PAC minutes without evidence of follow-up"),
    ],
    "C9": [
        ("HIGH",   "Financial figures inconsistent with audited balance sheets"),
        ("HIGH",   "First-year SFR formula using wrong Manual version"),
        ("MEDIUM", "FPADS records incomplete"),
        ("LOW",    "IQAC activity reports not compiled"),
    ],
}


def render_gap_tab():
    st.markdown(
        f'<div class="section-heading">🔍 Gap Analysis</div>'
        f'<div class="section-sub">Identify and prioritise evidence gaps per criterion. '
        f'Does NOT replace a mock peer visit.</div>',
        unsafe_allow_html=True,
    )

    sel_criteria = st.multiselect(
        "Select criteria (leave empty for all 9):",
        [f"{c['code']} — {c['name']}" for c in TIER1_CRITERIA],
        key="gap_sel",
    )

    if st.button("🔍 Run Gap Analysis", type="primary", key="gap_btn"):
        codes = (
            [s.split(" ")[0] for s in sel_criteria]
            if sel_criteria else [c["code"] for c in TIER1_CRITERIA]
        )
        with st.spinner("Analysing evidence gaps…"):
            analysis = run_gap_analysis(
                codes,
                evidence_store=st.session_state.evidence_store,
            )
        st.session_state.gap_results = analysis
        st.success(f"✅ Gap analysis completed for {len(codes)} criteria.")

    if not st.session_state.gap_results:
        st.markdown(
            f'<div style="text-align:center;padding:2.5rem 0;color:{SEC_TEXT};font-size:0.87rem;">'
            f'<div style="font-size:2.2rem;margin-bottom:0.5rem;">🔍</div>'
            f'<div style="font-weight:600;color:{NAVY};">Click Run Gap Analysis to begin.</div>'
            f'<div style="margin-top:4px;">Select criteria above or leave empty to analyse all 9.</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
        return

    analysis = st.session_state.gap_results
    st.markdown(
        f'<div class="info-bar">ℹ️ {analysis.get("note", "")}</div>',
        unsafe_allow_html=True,
    )

    # Priority summary cards
    total_high = total_med = total_low = 0
    for code in analysis["gap_analysis"]:
        prios = _GAP_PRIORITIES.get(code, [])
        total_high += sum(1 for p, _ in prios if p == "HIGH")
        total_med  += sum(1 for p, _ in prios if p == "MEDIUM")
        total_low  += sum(1 for p, _ in prios if p == "LOW")

    c1, c2, c3 = st.columns(3)
    for col, label, val, colour in [
        (c1, "HIGH PRIORITY",   str(total_high), ERROR),
        (c2, "MEDIUM PRIORITY", str(total_med),  WARNING),
        (c3, "LOW PRIORITY",    str(total_low),  SUCCESS),
    ]:
        col.markdown(_card(label, val, colour, True), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    for code, data in analysis["gap_analysis"].items():
        prios        = _GAP_PRIORITIES.get(code, [])
        high_cnt     = sum(1 for p, _ in prios if p == "HIGH")
        total_docs   = data.get("total_docs", 0)
        verified_cnt = data.get("verified_count", 0)
        cov_status   = data.get("coverage_status", "No Evidence")
        cov_col      = SUCCESS if verified_cnt > 0 else (WARNING if total_docs > 0 else ERROR)
        label = f"**{code}** — {len(prios)} risk areas ({high_cnt} HIGH) · Evidence: {total_docs} doc(s)"
        with st.expander(label, expanded=high_cnt > 0):
            # Evidence banner
            st.markdown(
                f'<div style="font-size:0.76rem;padding:4px 0 8px;color:{cov_col};font-weight:600;">'
                f'📁 Evidence coverage: {cov_status}'
                f'{" — " + str(total_docs) + " doc(s) uploaded, " + str(verified_cnt) + " verified" if total_docs else ""}'
                f'</div>',
                unsafe_allow_html=True,
            )
            if prios:
                for priority, risk in prios:
                    dot_col = PRIORITY_COLOURS.get(priority, SEC_TEXT)
                    st.markdown(
                        f'<div style="padding:5px 0;font-size:0.82rem;color:{BODY_TEXT};">'
                        f'<span style="color:{dot_col};font-weight:700;font-size:0.7rem;">[{priority}]</span>'
                        f'&nbsp; {risk}</div>',
                        unsafe_allow_html=True,
                    )
            else:
                st.markdown(
                    f'<div style="color:{SEC_TEXT};font-size:0.82rem;">No predefined risk areas.</div>',
                    unsafe_allow_html=True,
                )

    _hr()
    st.markdown(
        f'<div class="section-heading" style="font-size:0.98rem;">📋 Suggested Action Plan</div>',
        unsafe_allow_html=True,
    )
    actions = [
        ("1", "HIGH",   "Update all CO-PO matrices to 11 POs (GAPC V4.0). Remove legacy 12-PO structure."),
        ("2", "HIGH",   "Collect and file offer letters for all placement-claimed students."),
        ("3", "HIGH",   "Generate signed ATRs for every CO/PO attainment target miss (C8 CQI)."),
        ("4", "HIGH",   "Verify financial figures against audited balance sheets (C9)."),
        ("5", "MEDIUM", "Conduct a mock internal peer-team visit 60–90 days before the actual NBA visit."),
        ("6", "MEDIUM", "Tabulate and analyse all feedback forms; link results to PAC minutes."),
        ("7", "MEDIUM", "Confirm SFR scoring table version: use 2026 Manual, not 2024 SAR."),
        ("8", "LOW",    "Ensure lab manuals display CO statements at each experiment setup."),
        ("9", "LOW",    "Verify journal indexing (Scopus/WoS) for all listed research publications."),
    ]
    for num, prio, action in actions:
        pc = PRIORITY_COLOURS.get(prio, SEC_TEXT)
        st.markdown(
            f'<div style="padding:5px 0;font-size:0.82rem;color:{BODY_TEXT};'
            f'display:flex;gap:0.6rem;align-items:flex-start;">'
            f'<span style="color:{SEC_TEXT};min-width:18px;">{num}.</span>'
            f'<span style="color:{pc};font-weight:700;font-size:0.68rem;min-width:52px;padding-top:2px;">[{prio}]</span>'
            f'<span>{action}</span></div>',
            unsafe_allow_html=True,
        )


# ══════════════════════════════════════════════════════════════════════════════
# TAB 6 — REPORT GENERATOR
# ══════════════════════════════════════════════════════════════════════════════

def render_report_tab():
    st.markdown(
        f'<div class="section-heading">📄 Report Generator</div>'
        f'<div class="section-sub">Generate a downloadable NBA accreditation readiness report.</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="disclaimer-bar">⚠️ Reports are AI-generated assistance documents — '
        f'NOT official NBA accreditation certificates. All findings require human review '
        f'and verification against the official NBA SAR Manual.</div>',
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        inst_name = st.text_input(
            "Institution Name:",
            value=st.session_state.institution_name,
            placeholder="e.g. Govt. Engineering College, City",
            key="inst_name_input",
        )
        st.session_state.institution_name = inst_name
    with col2:
        prog_name = st.text_input(
            "Programme Name:",
            value=st.session_state.programme_name,
            placeholder="e.g. B.Tech Computer Science and Engineering",
            key="prog_name_input",
        )
        st.session_state.programme_name = prog_name

    st.markdown("<br>", unsafe_allow_html=True)

    ev_count  = len(st.session_state.evidence_store)
    gap_ready = st.session_state.gap_results is not None

    c1, c2 = st.columns(2)
    c1.markdown(_card("EVIDENCE DOCS", str(ev_count), NAVY, True), unsafe_allow_html=True)
    c2.markdown(_card("GAP ANALYSIS", "Ready" if gap_ready else "Not run",
                      SUCCESS if gap_ready else WARNING, True), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_txt, col_pdf = st.columns(2)
    with col_txt:
        if st.button("📄 Generate & Download Text Report", type="primary",
                     key="txt_report_btn", use_container_width=True):
            with st.spinner("Generating report…"):
                report_text = generate_text_report(
                    inst_name, prog_name,
                    st.session_state.evidence_store,
                    st.session_state.gap_results,
                )
            filename = f"EvidenceGuard_Report_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}.txt"
            st.download_button(
                label="⬇️ Download Text Report (.txt)",
                data=report_text.encode("utf-8"),
                file_name=filename,
                mime="text/plain",
                key="txt_download",
            )
            with st.expander("📋 Report Preview"):
                st.code(
                    report_text[:3000] + ("\n…(truncated)…" if len(report_text) > 3000 else ""),
                    language="text",
                )

    with col_pdf:
        if report_available_as_pdf():
            if st.button("📑 Generate & Download PDF Report", type="primary",
                         key="pdf_report_btn", use_container_width=True):
                with st.spinner("Generating PDF…"):
                    pdf_bytes = generate_pdf_report(
                        inst_name, prog_name,
                        st.session_state.evidence_store,
                        st.session_state.gap_results,
                    )
                if pdf_bytes:
                    filename = f"EvidenceGuard_Report_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}.pdf"
                    st.download_button(
                        label="⬇️ Download PDF Report (.pdf)",
                        data=pdf_bytes,
                        file_name=filename,
                        mime="application/pdf",
                        key="pdf_download",
                    )
                else:
                    st.error("PDF generation failed. Use the text report instead.")
        else:
            st.markdown(
                f'<div class="verify-bar" style="margin-top:0.3rem;">ℹ️ PDF generation requires reportlab. '
                f'Install it: <code>pip install reportlab</code>. '
                f'The text report is always available.</div>',
                unsafe_allow_html=True,
            )
            st.button("📑 PDF Report (install reportlab to enable)",
                      disabled=True, key="pdf_disabled_btn", use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 7 — SYSTEM STATUS
# ══════════════════════════════════════════════════════════════════════════════

def render_status_tab():
    st.markdown(
        f'<div class="section-heading">⚙️ System Status & Knowledge Base</div>',
        unsafe_allow_html=True,
    )

    status   = _sys_status()
    kb_valid = _kb_validation()
    valid    = kb_valid.get("valid", False)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            f'<div style="font-size:0.82rem;font-weight:700;color:{NAVY};margin-bottom:0.5rem;">🧠 System Status</div>',
            unsafe_allow_html=True,
        )
        st.json({
            "kb_chunks":      status["kb_chunks"],
            "kb_edition":     status["kb_edition"],
            "tier":           status["tier"],
            "criteria_count": status["criteria_count"],
            "rag_engine":     status["rag_engine"],
            "ai_mode":        status["mode"],
            "ibm_sdk":        status["ibm_sdk"],
            "ibm_connected":  status["ibm_connected"],
        })
    with col2:
        st.markdown(
            f'<div style="font-size:0.82rem;font-weight:700;color:{NAVY};margin-bottom:0.5rem;">✅ KB Validation</div>',
            unsafe_allow_html=True,
        )
        if valid:
            st.success(
                f"✅ All {kb_valid['total_chunks']} chunks loaded. "
                "26 required IDs present. All fields verified."
            )
        else:
            st.error("❌ KB validation failed.")
        st.json({k: v for k, v in kb_valid.items() if k != "valid"})

    if not status.get("ibm_connected"):
        st.markdown(
            f'<div class="info-bar" style="margin-top:0.9rem;">ℹ️ <strong>IBM Granite not connected.</strong> '
            f'Running in <strong>Local TF-IDF mode</strong> — all features work. '
            f'To enable IBM Granite: add <code>IBM_CLOUD_API_KEY</code> and '
            f'<code>WATSONX_PROJECT_ID</code> to <code>.env</code> or Streamlit Cloud Secrets.</div>',
            unsafe_allow_html=True,
        )

    _hr()
    st.markdown(
        f'<div style="font-size:0.82rem;font-weight:700;color:{NAVY};margin-bottom:0.5rem;">📚 All 26 KB Chunks</div>',
        unsafe_allow_html=True,
    )
    for c in NBA_CHUNKS:
        st.markdown(
            f'<div style="padding:3px 0;font-size:0.75rem;border-bottom:1px solid {CARD_BORDER};">'
            f'<code style="color:{NAVY};font-size:0.71rem;">{c["id"]}</code>'
            f' — <span style="color:{BODY_TEXT};">{c["title"][:72]}</span>'
            f' <span style="color:{SEC_TEXT};font-size:0.67rem;">| {c.get("criteria","?")}</span>'
            f'</div>',
            unsafe_allow_html=True,
        )


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════

def main():
    _init_state()
    st.markdown(CSS, unsafe_allow_html=True)

    # Header
    status   = _sys_status()
    ibm_conn = status.get("ibm_connected", False)
    st.markdown(
        f"""<div class="eg-header">
          <div class="eg-shield">🛡️</div>
          <div class="eg-title">
            <h1>EvidenceGuard AI 2.0</h1>
            <p>NBA ACCREDITATION INTELLIGENCE PLATFORM &nbsp;·&nbsp;
               TIER-I UG ENGINEERING &nbsp;·&nbsp; GAPC V4.0 &nbsp;·&nbsp; MAY 2026</p>
          </div>
          <div class="eg-badge">
            <span class="badge badge-cyan">26 KB Chunks</span>
            <span class="badge badge-{'mint' if ibm_conn else 'muted'}">
              {'🤖 IBM Granite' if ibm_conn else '⚡ TF-IDF Local'}</span>
          </div>
        </div>""",
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="disclaimer-bar">⚠️ AI assistance tool — not an official NBA publication. '
        f'[VERIFY-SOURCE] items must be confirmed at '
        f'<a href="https://www.nbaind.org/">nbaind.org</a>. '
        f'Only the NBA Peer Team and EAC determine accreditation status.</div>',
        unsafe_allow_html=True,
    )

    render_sidebar()

    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "🏠 Overview",
        "💬 AI Assistant",
        "📐 Criteria Intelligence",
        "📁 Evidence",
        "🔍 Gap Analysis",
        "📄 Report",
        "⚙️ Status",
    ])

    with tab1: render_overview_tab()
    with tab2: render_chatbot_tab()
    with tab3: render_criteria_tab()
    with tab4: render_evidence_tab()
    with tab5: render_gap_tab()
    with tab6: render_report_tab()
    with tab7: render_status_tab()


if __name__ == "__main__":
    main()
