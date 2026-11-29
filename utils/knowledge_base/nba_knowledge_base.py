"""
EvidenceGuard AI 2.0 — NBA Accreditation Knowledge Base
========================================================
Primary Source  : Manual for Accreditation of Undergraduate Engineering
                  Programs (Tier-I Institutions), NBA, May 2026 Edition,
                  GAPC V4.0 (249 pages). PDF page ranges per audit:
                  pp. 11–53 (framework/workflow), pp. 127–190 (SAR annexure),
                  pp. 203–241 (evaluation worksheets).
Comparison Ref  : SAR Format for Undergraduate Engineering Programs,
                  GAPC V4.0, Tier-I, July 2024 / revised 1 August 2024 (62 pp.).
Artifact        : EvidenceGuard AI 2.0 V2 (Corrected) KB PDF, 28 Nov 2026.

CORRECT TIER-I CRITERION STRUCTURE (C1–C9, 1000 marks):
  C1  Vision, Mission and PEOs              120  Programme
  C2  Curriculum and Teaching-Learning      120  Programme
  C3  COs, POs, PSOs and Attainment         120  Programme
  C4  Students' Performance                 120  Programme
  C5  Faculty Information                   100  Programme
  C6  Faculty Contributions                 120  Programme
  C7  Facilities and Technical Support      100  Programme
  C8  Continuous Quality Improvement         80  Programme
  C9  Institutional Support and Governance  120  Institution
  TOTAL                                   1,000

IMPORTANT RULES:
1. Tier-I uses 9 criteria — NEVER use a 10-criterion structure for Tier-I.
2. C5 = Faculty Information (strength/SFR/qualifications).
   C6 = Faculty Contributions (FDP/research/patents). Do NOT merge them.
3. C8 = Continuous Quality Improvement / ATRs. NOT C7.
4. C9 = Institutional Support and Governance (sole institution-level criterion).
5. 11 POs under GAPC V4.0 — legacy 12-PO structure is invalid.
6. The 80/20 direct/indirect attainment split is NOT a universal NBA mandate;
   it is an institution's documented method. Do not present it as a fixed rule.
7. Items flagged [VERIFY-SOURCE] require confirmation from the official PDF.
8. Grade bands (Y/C/W/D) are criterion-level percentage bands:
   Y ≥ 75%, C ≥ 60% and < 75%, W ≥ 40% and < 60%, D < 40%. [VERIFY-SOURCE]

Preservation: All 26 original RAG chunk IDs are preserved.
Compatibility fields preserved: id, section, title, content, source, criteria.
"""

NBA_CHUNKS = [

    # ── SECTION 1: INTRODUCTION ──────────────────────────────────────────────

    {
        "id": "intro_01",
        "section": "Section 1 – Introduction to NBA Tier-I Accreditation",
        "title": "NBA Tier-I UG Engineering Accreditation — GAPC V4.0 Overview",
        "content": (
            "NBA (National Board of Accreditation) conducts programme-level accreditation for "
            "Undergraduate Engineering programmes under the Tier-I framework using GAPC V4.0 "
            "(Graduate Attributes and Professional Competencies, Version 4.0). "
            "Tier-I applies to institutions with academic autonomy: IITs, NITs, IIITs, Centrally "
            "Funded Technical Institutions, University Departments, and Autonomous Colleges. "
            "FRAMEWORK: 9 criteria totalling 1,000 marks. C1–C8 are assessed at programme "
            "level (880 marks); C9 is assessed at institution level (120 marks). "
            "EVALUATION GRADES: Criterion outcomes are expressed as Y/C/W/D bands "
            "(Y ≥ 75%, C ≥ 60%–75%, W ≥ 40%–60%, D < 40%). [VERIFY-SOURCE: exact band "
            "definitions and decision tables — confirm in May 2026 Manual.] "
            "OBE TRACEABILITY CHAIN: Institutional/programme vision and mission → PEOs → "
            "POs/PSOs → COs → curriculum and teaching-learning → assessment → attainment "
            "→ improvement. Every link must be documented and cross-referenced in the SAR. "
            "PROGRAMME SPECIFICITY: Accreditation is programme-specific. Each B.Tech/B.E. "
            "discipline (CSE, ECE, Civil, Mechanical, etc.) is accredited individually with "
            "its own SAR. The institution as a whole is not the accreditation unit. "
            "[Source: NBA Manual May 2026, GAPC V4.0, Tier-I framework chapters]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — GAPC V4.0 Framework",
        "criteria": "General",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "comparison_document": "SAR Format July/Aug 2024",
            "criterion": "General", "verification_status": "VERIFY-SOURCE",
            "applicability": "Tier-I"
        }
    },

    {
        "id": "intro_02",
        "section": "Section 1 – Purpose and Benefits of NBA Accreditation",
        "title": "Purpose, Quality Assurance and Washington Accord Context",
        "content": (
            "PURPOSE: NBA Tier-I accreditation is an outcomes-based quality assurance process "
            "that ensures engineering programmes produce graduates with defined competencies "
            "aligned with GAPC V4.0 (Washington Accord framework). "
            "QUALITY ASSURANCE CYCLE: The accreditation process promotes continuous improvement "
            "through a structured OBE cycle — define outcomes, teach towards them, assess "
            "attainment, analyse gaps, take corrective action, and re-measure. "
            "WASHINGTON ACCORD: NBA is an associate/full member of the Washington Accord for "
            "Tier-I UG Engineering programmes. This enables mutual recognition agreements with "
            "other signatory bodies. [VERIFY-SOURCE: Confirm current member status and exact "
            "recognition implications in the May 2026 Manual.] "
            "INSTITUTIONAL BENEFITS: Accreditation demonstrates commitment to quality, supports "
            "curriculum review cycles, provides structured faculty development frameworks, and "
            "enables periodic stakeholder engagement. "
            "NOTE: This knowledge base does not guarantee specific jobs, grants, or international "
            "recognition in named countries. Benefits depend on agreements in force at the time "
            "of graduation. Always verify current Washington Accord terms at the official portal. "
            "[Source: NBA Manual May 2026 — Introduction chapters]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Introduction and Purpose",
        "criteria": "General",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "criterion": "General",
            "verification_status": "VERIFY-SOURCE", "applicability": "Tier-I"
        }
    },

    {
        "id": "intro_03",
        "section": "Section 1 – Programme-Level Accreditation Scope",
        "title": "Programme-Level Accreditation: Scope, Criteria Levels and Context",
        "content": (
            "PROGRAMME-LEVEL SCOPE: NBA Tier-I accredits individual programmes (e.g., "
            "B.Tech CSE, B.Tech ECE) — not the institution as a whole. Each programme has "
            "its own SAR, criteria evidence, and accreditation decision. "
            "CRITERION LEVELS in Tier-I: C1–C8 are programme-level (assessed per programme). "
            "C9 is institution-level (assessed once for all programmes at the visit). "
            "INSTITUTIONAL vs PROGRAMME DATA: Institution-level evidence (governance, finances, "
            "first-year support) is covered in C9. Programme-level evidence covers curriculum, "
            "COs, faculty, facilities and CQI specific to that programme. SAR must clearly "
            "segregate institution data from programme data while ensuring reconciliation. "
            "NAAC AND NBA: NBA and NAAC serve different purposes. NBA accredits specific "
            "technical programmes on outcome-based criteria. NAAC grades institutions holistically. "
            "An institution may hold both. This knowledge base covers NBA Tier-I only; NAAC "
            "criteria and grades are outside its scope. "
            "[Source: NBA Manual May 2026 — Programme Scope and C9 structure]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Programme Scope",
        "criteria": "General",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "criterion": "General",
            "verification_status": "VERIFY-SOURCE", "applicability": "Tier-I"
        }
    },

    # ── SECTION 2: TIER FRAMEWORK & ELIGIBILITY ──────────────────────────────

    {
        "id": "tier_01",
        "section": "Section 2 – Tier-I Framework and Grading",
        "title": "Tier-I: 9 Criteria, 1000 Marks and Y/C/W/D Grade Bands",
        "content": (
            "TIER-I CRITERION STRUCTURE (May 2026 / GAPC V4.0): "
            "C1  Vision, Mission and PEOs              — 120 marks (Programme) "
            "C2  Curriculum and Teaching-Learning       — 120 marks (Programme) "
            "C3  COs, POs, PSOs and Attainment          — 120 marks (Programme) "
            "C4  Students' Performance                  — 120 marks (Programme) "
            "C5  Faculty Information                    — 100 marks (Programme) "
            "C6  Faculty Contributions                  — 120 marks (Programme) "
            "C7  Facilities and Technical Support       — 100 marks (Programme) "
            "C8  Continuous Quality Improvement          —  80 marks (Programme) "
            "C9  Institutional Support and Governance   — 120 marks (Institution) "
            "TOTAL: C1–C8 = 880 programme marks + C9 = 120 institution marks = 1,000. "
            "GRADE BANDS (criterion-level percentage): "
            "Y (Yes/Adequate) ≥ 75% of criterion marks. "
            "C (Concern) ≥ 60% and < 75%. "
            "W (Weakness) ≥ 40% and < 60%. "
            "D (Deficiency) < 40%. "
            "[VERIFY-SOURCE: Confirm exact band percentages and award-decision table in "
            "May 2026 Manual pp. 203–241.] "
            "AWARD DURATION: Six-year or three-year accreditation based on SFR, PhD "
            "percentage, and grade pattern. See tier_02 for thresholds. "
            "IMPORTANT: Tier-II uses 10 criteria and direct numeric scoring. This KB covers "
            "Tier-I ONLY. Do not apply Tier-II marks or structure to Tier-I. "
            "[Source: NBA Manual May 2026 (Tier-I) — Criteria Framework, pp. 11–53]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Criteria Framework, pp. 11–53",
        "criteria": "All Criteria",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "11–53", "criterion": "All",
            "verification_status": "VERIFY-SOURCE", "applicability": "Tier-I"
        }
    },

    {
        "id": "tier_02",
        "section": "Section 2 – Eligibility and Award Thresholds",
        "title": "Eligibility Requirements and Award-Duration Conditions (Tier-I)",
        "content": (
            "ELIGIBILITY — GRADUATING BATCHES: At least two graduating student batches must "
            "have completed the programme before the year of application. The programme must "
            "have operated continuously without a break across those two batches. [VERIFY-SOURCE] "
            "NEWLY AUTONOMOUS TIER-I: Institutions that recently obtained autonomous status may "
            "apply from 1 July of their fourth academic year as an autonomous institution. "
            "[VERIFY-SOURCE: Confirm exact fourth-year / 1 July rule.] "
            "MODE: Regular full-time campus-based programmes only. "
            "AWARD-DURATION THRESHOLDS (reported from audit of May 2026 Manual): "
            "SIX-YEAR STATUS conditions: Average SFR ≤ 20:1 across CAY/CAYm1/CAYm2 AND "
            "PhD faculty ≥ 30% (averaged over CAY and CAYm1). Plus regular PhD "
            "Professor/Associate Professor and regular PhD HoD conditions. "
            "THREE-YEAR STATUS conditions: Average SFR ≤ 25:1 AND PhD faculty ≥ 20%. "
            "[VERIFY-SOURCE: Confirm exact SFR and PhD thresholds and all associated "
            "faculty conditions in May 2026 Manual before making eligibility decisions.] "
            "SFR SCORING BANDS (C5.1, from 2026 Manual audit): "
            "≤15:1 = 30 marks | ≤17 = 27 | ≤19 = 24 | ≤21 = 21 | ≤23 = 18 | ≤25 = 15 | >25 = 0. "
            "[VERIFY-SOURCE: 2024 SAR has a different scale. Use 2026 Manual table only.] "
            "[Source: NBA Manual May 2026 (Tier-I) — Eligibility and Award Conditions]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Eligibility and Award Conditions",
        "criteria": "General",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "criterion": "General",
            "verification_status": "VERIFY-SOURCE", "applicability": "Tier-I"
        }
    },

    {
        "id": "tier_03",
        "section": "Section 2 – Application and Visit Workflow",
        "title": "NBA Tier-I Accreditation Process: Registration to Award",
        "content": (
            "STEP 1 — REGISTRATION: Institution registers on the e-NBA portal. Audit reports "
            "a 15-working-day completion window from initiation. [VERIFY-SOURCE] "
            "STEP 2 — PRE-QUALIFIER (PQ): Submit application, PQ data, and 10% of the "
            "accreditation fee within 30 days from application generation. [VERIFY-SOURCE] "
            "STEP 3 — POST-PQ SAR SUBMISSION: After PQ approval, pay remaining 90% fee and "
            "upload the complete e-SAR. Also download/upload the DCS (Declaration cum Submission) "
            "report to the institution website, link it in the e-NBA profile, and attach a "
            "signed declaration by the Head of Institution with institutional seal. "
            "[VERIFY-SOURCE: Confirm exact post-PQ timeline.] "
            "STEP 4 — VISIT SCHEDULING: Institution proposes five sets of visit dates "
            "(maximum two sets per month) during active teaching periods via the e-NBA portal. "
            "Visit is three days on-site plus a Day 0 pre-visit meeting. "
            "STEP 5 — MODERATION: Audit reports a 10-day response window for Moderation "
            "Committee clarifications and a 30-day appeal window. [VERIFY-SOURCE: exact "
            "start dates and submission process.] "
            "WITHDRAWAL AND FEE CONDITIONS: "
            "— 10% deduction reported after NBA approval and fee payment. "
            "— 25% deduction reported if postponement/withdrawal occurs after visiting-team "
            "constitution. These are separate triggers. [VERIFY-SOURCE: exact clause.] "
            "REAPPLICATION BAR: One-year bar after a Not Accredited decision or withdrawal "
            "during the visit. [VERIFY-SOURCE: precise trigger and wording.] "
            "RE-ACCREDITATION WINDOWS: Compliance/re-accreditation applications reportedly "
            "within six months/five months before accreditation expiry. [VERIFY-SOURCE] "
            "[Source: NBA Manual May 2026 (Tier-I) — Process Workflow, pp. 11–53]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Process Workflow, pp. 11–53",
        "criteria": "General",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "11–53", "criterion": "General",
            "verification_status": "VERIFY-SOURCE", "applicability": "Tier-I"
        }
    },

    # ── SECTION 3: CRITERIA OVERVIEW ─────────────────────────────────────────

    {
        "id": "criteria_overview",
        "section": "Section 3 – NBA Tier-I Criteria and Marks Distribution",
        "title": "NBA Tier-I: 9 Criteria, 1000 Marks (GAPC V4.0, May 2026)",
        "content": (
            "CORRECT TIER-I GAPC V4.0 CRITERION STRUCTURE (May 2026 Manual): "
            "C1  Vision, Mission and Program Educational Objectives  — 120 marks (Programme) "
            "C2  Curriculum and Teaching-Learning Processes          — 120 marks (Programme) "
            "C3  Course Outcomes, Programme Outcomes and Attainment  — 120 marks (Programme) "
            "C4  Students' Performance                               — 120 marks (Programme) "
            "C5  Faculty Information (strength, SFR, qualifications) — 100 marks (Programme) "
            "C6  Faculty Contributions (FDP, research, patents, R&D) — 120 marks (Programme) "
            "C7  Facilities and Technical Support                    — 100 marks (Programme) "
            "C8  Continuous Quality Improvement / ATRs / Audit        —  80 marks (Programme) "
            "C9  Institutional Support and Governance                — 120 marks (Institution) "
            "TOTAL: 1,000 marks (C1–C8 = 880 programme-level; C9 = 120 institution-level). "
            "KEY DISTINCTIONS: "
            "— C5 covers faculty INFORMATION (numbers, qualifications, SFR, cadre, retention). "
            "— C6 covers faculty CONTRIBUTIONS (FDP, publications, patents, consultancy, R&D). "
            "— C8 covers CQI/ATRs (continuous improvement), NOT facilities. "
            "— C7 covers FACILITIES and technical support (labs, equipment, computing). "
            "— C9 is the ONLY institution-level criterion. "
            "GRADE SYSTEM: Tier-I uses Y/C/W/D percentage bands, not raw marks per criterion. "
            "[VERIFY-SOURCE: Confirm all marks from May 2026 Manual before SAR submission.] "
            "[Source: NBA Manual May 2026 (Tier-I) — Criteria Framework, pp. 11–53]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Criteria Framework, pp. 11–53",
        "criteria": "All Criteria",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "11–53", "criterion": "All",
            "verification_status": "VERIFY-SOURCE", "applicability": "Tier-I"
        }
    },

    # ── SECTION 5: CRITERION-WISE EVIDENCE ───────────────────────────────────

    {
        "id": "crit1_docs",
        "section": "Section 5 – C1 Vision, Mission and PEOs (120 marks)",
        "title": "C1 — Vision, Mission and PEOs: Evidence Requirements",
        "content": (
            "CRITERION 1 — VISION, MISSION AND PEOs (120 marks, Programme Level). "
            "REQUIRED EVIDENCE: "
            "(1) Approved and dated Vision and Mission statements for the institution and "
            "department. Record the process used to formulate/review them. "
            "(2) Stakeholder consultation records: inputs from faculty, students, alumni, "
            "employers, and professional bodies during PEO formulation and review. "
            "(3) PEO-to-Mission mapping with rationale: documented justification showing "
            "how each PEO is aligned to the programme mission. "
            "(4) Approval minutes: Board of Studies / Academic Council / DAB minutes approving "
            "Vision, Mission, and PEOs with dates and signatures. "
            "(5) Dissemination and awareness evidence: website screenshots, corridor/classroom "
            "displays, course file inserts — all must show identical, current-version statements. "
            "(6) Periodic review and action records: documented PEO review at defined intervals "
            "with stakeholder inputs, conclusions, and changes made. "
            "(7) PEO-PO mapping matrix: traceability from each PEO to the POs it supports. "
            "PSO DEFINITION: 2 to 4 PSOs (Programme Specific Outcomes) must be defined for the "
            "programme. [VERIFY-SOURCE: PSO count — 2024 SAR reports 'up to 3'; Manual Section "
            "3.4 reportedly says '2–4, if required'. Confirm in official source.] "
            "COMMON ERRORS: Vision/Mission mismatch across sources; PEO review not documented; "
            "no evidence of stakeholder input in PEO drafting. "
            "[Source: NBA Manual May 2026 (Tier-I) — C1, pp. 127–190; Evidence Group P.1–P.2]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — C1 Evidence, pp. 127–190; P.1–P.2",
        "criteria": "Criterion 1",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "127–190", "criterion": "C1",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    {
        "id": "crit2_docs",
        "section": "Section 5 – C2 Curriculum and Teaching-Learning (120 marks)",
        "title": "C2 — Curriculum and Teaching-Learning Processes: Evidence Requirements",
        "content": (
            "CRITERION 2 — CURRICULUM AND TEACHING-LEARNING PROCESSES (120 marks, Programme). "
            "REQUIRED EVIDENCE: "
            "(1) Curriculum structure document: programme structure, credit distribution, "
            "curriculum compliance analysis against POs/PSOs, Board of Studies/Academic "
            "Council approval minutes with dates. "
            "(2) Curriculum quality and policy alignment: relevant educational policy "
            "initiatives incorporated; curriculum gap analysis. "
            "(3) Course delivery plans (lesson plans): date-wise topic delivery for each "
            "course, mapping to COs, Bloom's taxonomy levels indicated. "
            "(4) Pedagogy evidence: student-centric and experiential learning methods; "
            "industry-institute partnerships; internship and summer training records (P.7). "
            "(5) Capstone/mini/micro project records: project allocation, assessment rubrics, "
            "evaluation sheets, and sample project reports (P.8). "
            "(6) MOOC/SWAYAM/NPTEL certifications: student enrolment and completion records; "
            "platform usage evidence (P.10). "
            "(7) SDG Integration: audit identifies C2.7 as an SDG integration sub-criterion. "
            "[VERIFY-SOURCE: Confirm exact sub-criterion title and marks in May 2026 Manual.] "
            "COMMON ERRORS: Delivery plans not updated; LMS/NPTEL records absent; identical "
            "high project marks without rubric justification; Board of Studies minutes missing. "
            "[Source: NBA Manual May 2026 (Tier-I) — C2, pp. 127–190; Evidence Groups P.3–P.11]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — C2 Evidence, pp. 127–190; P.3–P.11",
        "criteria": "Criterion 2",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "127–190", "criterion": "C2",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    {
        "id": "crit3_docs",
        "section": "Section 5 – C3 COs, POs, PSOs and Attainment (120 marks)",
        "title": "C3 — Course Outcomes, Programme Outcomes and Attainment: Evidence",
        "content": (
            "CRITERION 3 — COs, POs, PSOs AND ATTAINMENT (120 marks, Programme Level). "
            "REQUIRED EVIDENCE: "
            "(1) Measurable CO statements for each course: written with action verbs at "
            "appropriate Bloom's taxonomy levels. COs must be in course files and displayed. "
            "(2) PO/PSO articulation: programme-level PO and PSO statements. 11 POs under "
            "GAPC V4.0 (use official wording from the Manual — do not paraphrase). "
            "(3) Justified CO-PO/PSO mapping matrix: correlation scale 1 (low/slight), "
            "2 (moderate/medium), 3 (high/substantial), or '-' (no correlation). "
            "Avoid using '0' or blank where the prescribed form requires '-'. "
            "(4) Assessment tools and instruments: question papers, assignments, quizzes, "
            "lab work, projects, rubrics, student performance evidence aligned to COs. "
            "(5) CO attainment records: direct attainment computed from course assessments. "
            "Indirect attainment from exit/employer surveys. "
            "NOTE ON 80/20 SPLIT: The 80% direct / 20% indirect weighting is NOT a universal "
            "NBA mandate. It is an institution's documented methodology. Use the institution's "
            "own approved method and document it clearly. [VERIFY-SOURCE] "
            "(6) PO/PSO attainment: aggregated from CO attainment across all contributing courses. "
            "(7) Observations and Actions: gap identification and ATRs when attainment targets "
            "are not met. "
            "(8) SDG integration: audit identifies C3.6 as an SDG sub-criterion. [VERIFY-SOURCE] "
            "PSO COUNT: 2024 SAR reports 'up to 3'; Manual Section 3.4 reportedly says '2–4, "
            "if required'. Flag for human verification; do not enforce one number automatically. "
            "COMMON ERRORS: Using 12-PO legacy structure; using '0' instead of '-'; blanket "
            "attainment targets; missing ATRs when targets not met. "
            "[Source: NBA Manual May 2026 (Tier-I) — C3, pp. 127–190; Evidence Groups P.5, P.12–P.15]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — C3 Evidence, pp. 127–190; P.5, P.12–P.15",
        "criteria": "Criterion 3",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "127–190", "criterion": "C3",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    {
        "id": "crit4_docs",
        "section": "Section 5 – C4 Students' Performance (120 marks)",
        "title": "C4 — Students' Performance: Evidence Requirements",
        "content": (
            "CRITERION 4 — STUDENTS' PERFORMANCE (120 marks, Programme Level). "
            "EVALUATED YEARS: CAY (Current Academic Year), CAYm1 (CAY−1), CAYm2 (CAY−2). "
            "REQUIRED EVIDENCE: "
            "(1) Approved intake and admitted-student quality: sanctioned intake per AICTE/UGC "
            "approval; actual admissions, quota-wise seat filling, admitted-student academic "
            "quality profile (P.16). "
            "(2) Cohort-wise academic progression: year-wise enrolment, lateral entry counts; "
            "reconciled across admission records, examination results, SAR tables, and "
            "institutional reports. Clearly define cohorts and academic-year labels. "
            "(3) Academic performance: semester/year-wise pass rates, supplementary/backlog "
            "statistics, CGPA/marks distribution (P.17). "
            "(4) Success rates and graduation: programme completion rates, graduation data. "
            "FORMULA NOTE: Audit flags a typo in C4.2 — main text reportedly adjusts 'A' to "
            "'N+N2' while Annexure IX(B) prints 'B'. Do NOT silently correct the official "
            "source; flag for human verification. [VERIFY-SOURCE] "
            "(5) Placement, higher studies and entrepreneurship: offer letters for all claimed "
            "placed students; university admission letters for higher studies; entrepreneurship "
            "evidence with supporting documents (P.18). "
            "(6) Professional society memberships, events, awards, publications (P.19–P.20). "
            "COMMON ERRORS: Enrollment figures not reconciled with admission records; placement "
            "claimed without offer letters; backlog data understated. "
            "[Source: NBA Manual May 2026 (Tier-I) — C4, pp. 127–190; Evidence Groups P.16–P.20]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — C4 Evidence, pp. 127–190; P.16–P.20",
        "criteria": "Criterion 4",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "127–190", "criterion": "C4",
            "verification_status": "SOURCE-BACKED-WITH-FLAG", "applicability": "Tier-I"
        }
    },

    {
        "id": "crit5_docs",
        "section": "Section 5 – C5 Faculty Information (100 marks)",
        "title": "C5 — Faculty Information: Strength, Qualifications, SFR and Retention",
        "content": (
            "CRITERION 5 — FACULTY INFORMATION (100 marks, Programme Level). "
            "SCOPE: Faculty INFORMATION — strength, qualifications, designations, SFR, "
            "cadre, PoP appointments, retention. NOT research/publications (those are C6). "
            "REQUIRED EVIDENCE: "
            "(1) Faculty master data: appointment/joining/relieving letters, qualifications, "
            "designations, experience, workload allocation (Evidence Group P.21). "
            "(2) Cadre strength and SFR: regular, visiting, adjunct and PoP (Professor of "
            "Practice) classification. "
            "PoP formula from audit: TF = F + PoP − FF, where PoP maximum = 20% of cadre "
            "strength; 5% reservation for Women PoPs under a 3:1 ratio. "
            "[VERIFY-SOURCE: Confirm TF formula, PoP cap, and women's reservation clause.] "
            "SFR SCORING BANDS (C5.1, 2026 Manual): "
            "≤15:1 → 30 marks | ≤17 → 27 | ≤19 → 24 | ≤21 → 21 | ≤23 → 18 | ≤25 → 15 | >25 → 0. "
            "[VERIFY-SOURCE: 2024 SAR has different bands. Use 2026 Manual table only.] "
            "(3) PhD status: percentage averaged over CAY and CAYm1. "
            "(4) Faculty retention: years used are CAY/CAYm1/CAYm2 per 2026 Manual. "
            "[VERIFY-SOURCE: 2024 SAR uses CAYm1/CAYm2/CAYm3; and RF base formula DS/20 vs "
            "S/20 conflict. Flag before computing retention scores.] "
            "(5) Faculty qualification improvement and promotion records. "
            "COMMON ERRORS: Misclassifying research outputs under C5 (they go to C6); "
            "unsupported November 30 faculty cut-off rule; exceeding PoP cap. "
            "[Source: NBA Manual May 2026 (Tier-I) — C5, pp. 127–190; Evidence Group P.21]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — C5 Evidence, pp. 127–190; P.21",
        "criteria": "Criterion 5",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "127–190", "criterion": "C5",
            "verification_status": "SOURCE-BACKED-WITH-FLAG", "applicability": "Tier-I"
        }
    },

    {
        "id": "crit6_docs",
        "section": "Section 5 – C6 Faculty Contributions (120 marks)",
        "title": "C6 — Faculty Contributions: FDP, Research, Patents and Innovation",
        "content": (
            "CRITERION 6 — FACULTY CONTRIBUTIONS (120 marks, Programme Level). "
            "SCOPE: Faculty CONTRIBUTIONS — development, research, consultancy, innovation. "
            "DISTINCT FROM C5 (Faculty Information). Do not misplace evidence. "
            "REQUIRED EVIDENCE (Evidence Groups P.22–P.24): "
            "(1) Faculty development and participation: FDP/STTP attendance records, MOOCs "
            "completed, e-content developed, programmes organised (P.22). "
            "SUB-CRITERION NOTE: Audit reports C6.1.3 = 7 marks (4 MOOCs + 3 e-content); "
            "C6.1.4 = 8 marks — different from 2024 SAR split. [VERIFY-SOURCE] "
            "(2) Faculty support for student innovation and industry training/collaboration (P.23). "
            "(3) Publications: journal papers, conference papers, books/chapters. "
            "Capture DOI, publisher, publication month/year, indexing evidence (Scopus/WoS/"
            "other), and author affiliation with the current institution. "
            "NOTE: The audit flags that an unsupported SCI/SCIE-only rule should be removed. "
            "Index eligibility is defined in the official SAR scoring table — verify exact "
            "accepted indexes in the May 2026 Manual. [VERIFY-SOURCE] "
            "(4) Patents: application and grant certificates (Indian/international). "
            "(5) PhD supervision: enrolled and graduated PhD students. "
            "(6) Sponsored research / R&D: sanction letters, utilisation certificates, "
            "completion reports for funded projects. "
            "(7) Consultancy: agreement letters, revenue receipts. "
            "(8) Seed money outputs and innovation evidence. "
            "COMMON ERRORS: Placing C5 faculty information records under C6; imposing an "
            "unsupported SCI/SCIE-only or November 30 cut-off rule. "
            "[Source: NBA Manual May 2026 (Tier-I) — C6, pp. 127–190; Evidence Groups P.22–P.24]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — C6 Evidence, pp. 127–190; P.22–P.24",
        "criteria": "Criterion 6",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "127–190", "criterion": "C6",
            "verification_status": "SOURCE-BACKED-WITH-FLAG", "applicability": "Tier-I"
        }
    },

    {
        "id": "crit7_docs",
        "section": "Section 5 – C7 Facilities and Technical Support (100 marks)",
        "title": "C7 — Facilities and Technical Support: Evidence Requirements",
        "content": (
            "CRITERION 7 — FACILITIES AND TECHNICAL SUPPORT (100 marks, Programme Level). "
            "SCOPE: Laboratories, equipment, computing, library, safety, maintenance, "
            "technical staff. NOT CQI/ATRs (those are C8). "
            "REQUIRED EVIDENCE (Evidence Groups P.25–P.27): "
            "(1) Laboratory-wise equipment inventory: purchase/commissioning records, stock "
            "registers, lab manuals with CO statements displayed at each experiment setup (P.25). "
            "(2) Maintenance and calibration logs: service records for instruments; evidence "
            "of functionality, not just ownership. "
            "(3) Safety compliance: first-aid kits stocked; fire extinguishers serviced with "
            "log dates; safety procedures displayed in every lab (P.26). "
            "(4) Technical staff records: appointment letters, qualifications, skill upgrades (P.27). "
            "(5) Computing and network resources: configuration list, internet bandwidth "
            "documentation, licensed software with valid license evidence. "
            "(6) Library and digital resources: titles, volumes, print and online journals, "
            "digital library access (NPTEL, IEEE, Springer, etc.), usage statistics. "
            "(7) Project/research labs, Centres of Excellence (CoEs), industry-supported "
            "labs and facilities: budgets and actual utilisation evidence. "
            "EVIDENCE MUST DEMONSTRATE: Adequacy, availability, functionality, maintenance, "
            "safety and actual use — not merely asset ownership. "
            "COMMON ERRORS: Lab manuals without CO statements; expired software licenses; "
            "safety equipment present but service logs absent; unused equipment claimed. "
            "[Source: NBA Manual May 2026 (Tier-I) — C7, pp. 127–190; Evidence Groups P.25–P.27]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — C7 Evidence, pp. 127–190; P.25–P.27",
        "criteria": "Criterion 7",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "127–190", "criterion": "C7",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    {
        "id": "crit8_10",
        "section": "Section 5 – C8 Continuous Quality Improvement (80 marks) and C9 Institutional Support (120 marks)",
        "title": "C8 — CQI and ATRs (80 marks) | C9 — Institutional Support and Governance (120 marks)",
        "content": (
            "CRITERION 8 — CONTINUOUS QUALITY IMPROVEMENT (80 marks, Programme Level). "
            "NOTE: CQI and ATRs map to C8 in GAPC V4.0 May 2026 — NOT C7. "
            "REQUIRED EVIDENCE (Evidence Group P.28): "
            "(1) Course/programme reviews: documented review meetings, attainment analysis, "
            "conclusions and decisions. "
            "(2) Academic audits: internal audit records mapped to C8.2 and P.14, P.25–P.28. "
            "(3) Stakeholder feedback: course exit surveys, graduate/alumni surveys, employer "
            "feedback — collected, tabulated, analysed and acted upon. "
            "(4) Identified gaps and root-cause analysis: documented gap identification from "
            "attainment and feedback data. "
            "(5) Action Taken Reports (ATRs): for each identified gap, an ATR showing: "
            "measured issue → analysis → assigned action → implementation evidence → "
            "re-measurement → effectiveness conclusion. ATRs for C8.1.1, C8.1.2 and C8.2. "
            "CLOSE-THE-LOOP evidence is mandatory: showing that actions were implemented and "
            "their effectiveness was checked in a subsequent cycle. "
            "--- "
            "CRITERION 9 — INSTITUTIONAL SUPPORT AND GOVERNANCE (120 marks, Institution Level). "
            "C9 is the SOLE institution-level criterion in Tier-I. "
            "REQUIRED EVIDENCE (Institutional Groups I.1–I.10): "
            "(a) Governance: statutory/academic body composition, roles, agendas, minutes, "
            "decision/action records, policies and rules (I.3–I.6). "
            "(b) Financial resources: audited financial statements for three years; budget "
            "allocation and utilisation; delegation of financial powers. "
            "C9.7 and C9.8 map to budget/financial figures. [VERIFY-SOURCE: boundary of "
            ">16 lakh vs ≥16 lakh in C6.2.4/C6.2.5 — confirm exact boundary.] "
            "(c) First-year SFR: mapped to C9.1. [VERIFY-SOURCE: 2024 SAR example uses 0.3 "
            "where 2026 Manual reportedly uses 0.2 for NS2 — verify current Manual.] "
            "(d) FPADS: Faculty Performance Appraisal and Development System, implementation "
            "and effectiveness records (I.9). "
            "(e) E-governance, strategic plan, SDG initiatives, outreach (I.10). C9.11 = SDG. "
            "COMMON ERRORS: Financial figures inconsistent with audited statements; first-year "
            "SFR formula using wrong Manual version; FPADS records absent. "
            "[Source: NBA Manual May 2026 (Tier-I) — C8, C9, pp. 127–190; P.28; I.1–I.10]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — C8 and C9 Evidence, pp. 127–190",
        "criteria": "Criterion 8, Criterion 9",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "127–190", "criterion": "C8, C9",
            "verification_status": "SOURCE-BACKED-WITH-FLAG", "applicability": "Tier-I"
        }
    },

    # ── SECTION 4: DOCUMENTATION CHECKLISTS ─────────────────────────────────

    {
        "id": "checklist_01",
        "section": "Section 4 – Institutional Documentation Checklist (I.1–I.10)",
        "title": "Institutional Evidence Checklist: Governance, Finance, Library and E-Governance",
        "content": (
            "INSTITUTIONAL CHECKLIST (Annexure VI, I.1–I.10) — primarily supports C9. "
            "I.1–I.2: Institutional approvals, statutory recognition, programme approvals, "
            "continuity documents, and institutional profile. "
            "I.3–I.5: Governance body composition and roles; external member participation; "
            "meeting agendas, minutes and action records. "
            "I.6: Published rules, policies, procedures; service books; academic regulations; "
            "website disclosures. "
            "I.7: Programme and institution budget allocation and utilisation; audited financial "
            "statements for three years; delegation of financial powers. "
            "I.8: Library resources inventory — titles, volumes, print journals, online "
            "subscriptions, digital library access and self-learning resources. "
            "I.9: Faculty Performance Appraisal and Development System (FPADS) — policy, "
            "implementation process, evaluation records, and effectiveness evidence. "
            "I.10: E-governance systems; strategic plan documentation; SDG initiatives and "
            "reporting; innovative educational initiatives and outreach programmes. "
            "CONSISTENCY CHECK: Financial data in I.7 must reconcile with audited balance "
            "sheets. All financial figures submitted in the SAR (including across C9.7 and "
            "C9.8) must match the same audited statements. "
            "[Source: NBA Manual May 2026 (Tier-I) — Annexure VI Institutional Checklist]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Annexure VI, Institutional Checklist I.1–I.10",
        "criteria": "Criterion 9",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "127–190", "criterion": "C9",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    {
        "id": "checklist_02",
        "section": "Section 4 – Programme Documentation Checklist (P.1–P.28)",
        "title": "Programme Evidence Checklist: All 28 Programme-Specific Evidence Groups",
        "content": (
            "PROGRAMME CHECKLIST (Annexure VI, P.1–P.28). Correctly mapped to criteria: "
            "P.1–P.2 → C1 (Vision, Mission, PEOs, PSOs, dissemination). "
            "P.3–P.11 → C2 (Curriculum, delivery, pedagogy, internships, MOOCs, SDG C2.7). "
            "P.5, P.12–P.15 → C3 (COs, PO/PSO mapping, assessment, attainment, SDG C3.6). "
            "P.16–P.20 → C4 (Intake, progression, performance, placement, events). "
            "P.21 → C5 (Faculty information: SFR, qualifications, designations, retention). "
            "P.22–P.24 → C6 (Faculty contributions: FDP/STTP, MOOCs, publications, patents, "
            "PhD supervision, R&D, consultancy, seed money). "
            "P.25–P.27 → C7 (Labs, CoEs, computing, maintenance, safety, technical staff). "
            "P.28 → C8 (Academic audit, corrective measures, faculty contribution improvements). "
            "IMPORTANT: P.21 (faculty SFR and qualification records) maps to C5. "
            "P.22–P.24 (research contributions) maps to C6. Do not misclassify. "
            "P.14 (course files): delivery plans, question papers, answer scripts, assignments, "
            "lab experiments — primarily supports C3 (CIE/SEE quality) and C8 (audit evidence). "
            "P.13 (CIE/SEE quality): question papers, assignments, quizzes — supports C3 attainment. "
            "[Source: NBA Manual May 2026 (Tier-I) — Annexure VI Programme Checklist P.1–P.28]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Annexure VI, Programme Checklist P.1–P.28",
        "criteria": "All Criteria",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "127–190", "criterion": "All",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    # ── SECTION 6: SAR GUIDE ─────────────────────────────────────────────────

    {
        "id": "sar_guide",
        "section": "Section 6 – SAR and DCS Preparation Guide",
        "title": "SAR Authoring Workflow, DCS Submission and Consistency Rules",
        "content": (
            "SAR = Self-Assessment Report. Submitted via e-NBA portal covering all 9 criteria. "
            "SAR PREPARATION STEPS: "
            "1. FORM CRITERION SUB-COMMITTEES: One per criterion (C1–C9) under NBA Coordinator "
            "and HoD. Each sub-committee collects, verifies, and enters data for its criterion. "
            "2. COLLECT BASELINE DATA for CAY, CAYm1, CAYm2: student enrollment figures, "
            "faculty data, financial expenditure, research output, placement statistics. "
            "3. POPULATE e-SAR TABLES: Fill the e-NBA portal standard tables without modifying "
            "column headers, row structures, or formatting. "
            "4. PREPARE DCS REPORT: Download the DCS (Declaration cum Submission) report from "
            "the e-NBA portal after SAR completion. Upload DCS to the institution website. "
            "Link the DCS URL in the e-NBA institution profile. Attach a signed declaration by "
            "the Head of Institution with the institutional seal. "
            "5. COMPILE EVIDENCE FOLDERS: One physical evidence folder per criterion, with "
            "documents organised in the same order as SAR tables. "
            "6. CONDUCT MOCK VISITS: Run internal mock visits 60–90 days before the actual "
            "peer team visit. Document and correct all gaps found. "
            "CRITICAL CONSISTENCY CHECKPOINTS: "
            "— Faculty data in C5 must reconcile with C6 and C9 (first-year SFR). "
            "— Student enrollment in C4 must match admission records and institutional reports. "
            "— Financial figures in C9 must match audited balance sheet statements. "
            "— PO attainment in C3 must be consistent with CQI ATRs in C8. "
            "— Programme-level evidence (C1–C8) must reconcile with C9 institution data. "
            "[Source: NBA Manual May 2026 (Tier-I) — SAR Process, pp. 11–53, 127–190]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — SAR and DCS Process, pp. 11–53, 127–190",
        "criteria": "General – SAR",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "11–53, 127–190", "criterion": "General",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    # ── SECTION 7: CO-PO MAPPING ──────────────────────────────────────────────

    {
        "id": "copomap_01",
        "section": "Section 7 – GAPC V4.0 11 Programme Outcomes",
        "title": "GAPC V4.0: 11 Programme Outcomes (PO1–PO11) for Tier-I Engineering",
        "content": (
            "GAPC V4.0 (Graduate Attributes and Professional Competencies, Version 4.0) "
            "defines exactly 11 Programme Outcomes (POs) for Tier-I UG Engineering. "
            "The legacy 12-PO structure is NOT valid under GAPC V4.0. "
            "IMPORTANT: The exact official PO wording must be copied from the official "
            "May 2026 Manual or SAR when preparing formal CO-PO mapping documents. "
            "The descriptions below are reference summaries only — not verbatim reproductions. "
            "PO SUMMARIES (use official wording in formal documents): "
            "PO1 — Engineering Knowledge: Apply mathematics, science, engineering fundamentals "
            "and specialisation to solve complex engineering problems. "
            "PO2 — Problem Analysis: Identify, formulate, review literature and analyse complex "
            "engineering problems, reaching substantiated conclusions. "
            "PO3 — Design/Development of Solutions: Design solutions for complex problems "
            "incorporating sustainability, health, safety, societal and cultural considerations. "
            "PO4 — Conduct Investigations: Use research-based knowledge to design experiments, "
            "analyse data and interpret findings for complex problems. "
            "PO5 — Modern Tool Usage: Create, select and apply techniques, resources and "
            "modern engineering/IT tools, understanding their limitations. "
            "PO6 — The Engineer and Society: Assess societal, health, safety, legal and "
            "cultural issues in professional engineering practice. "
            "PO7 — Environment and Sustainability: Understand the environmental and societal "
            "impact of engineering solutions. "
            "PO8 — Ethics: Apply ethical principles and commit to professional responsibilities. "
            "PO9 — Individual and Team Work: Function effectively as an individual and in "
            "diverse, multidisciplinary teams. "
            "PO10 — Communication: Communicate effectively on complex engineering activities. "
            "PO11 — Project Management and Finance: Apply engineering management and financial "
            "principles to manage projects. "
            "PSO COUNT: 2–4 PSOs (or up to 3 per some SAR references). [VERIFY-SOURCE: "
            "confirm in May 2026 Manual Section 3.4.] "
            "[Source: NBA Manual May 2026 (Tier-I) — GAPC V4.0 PO Definitions]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — GAPC V4.0 Programme Outcomes",
        "criteria": "Criterion 3",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "criterion": "C3",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    {
        "id": "copomap_02",
        "section": "Section 7 – CO-PO Mapping Scale and Attainment",
        "title": "CO-PO Correlation Scale, Attainment Calculation and Institutional Method",
        "content": (
            "CO-PO CORRELATION SCALE (4-level, per GAPC V4.0): "
            "3 = High / Substantial correlation — CO strongly supports the PO. "
            "2 = Moderate / Medium correlation — CO moderately supports the PO. "
            "1 = Low / Slight correlation — CO minimally supports the PO. "
            "'-' = No correlation (use the hyphen '-', not '0' or blank, in prescribed forms). "
            "ATTAINMENT CALCULATION: "
            "CO attainment = weighted combination of direct and indirect attainment. "
            "Direct attainment: computed from course assessment evidence (exams, assignments, "
            "quizzes, lab work, projects, rubrics) aligned to COs. "
            "Indirect attainment: may include course exit surveys, employer surveys and other "
            "approved feedback instruments. "
            "IMPORTANT — NO UNIVERSAL 80/20 SPLIT: The 80% direct / 20% indirect weighting "
            "is NOT a fixed NBA mandate. It is an institution's documented methodology. "
            "Institutions must define and document their own attainment method, get it approved "
            "internally, and apply it consistently. [VERIFY-SOURCE: confirm in May 2026 Manual.] "
            "REPRODUCIBILITY REQUIREMENTS: Attainment calculations must be reproducible. "
            "Define and document: targets, assessment instruments, CO mapping, student "
            "performance data, thresholds, aggregation method, indirect survey method, "
            "approval records, actions taken, and re-measurement results. "
            "PO/PSO ATTAINMENT: Aggregated from CO attainment across all contributing courses, "
            "weighted by CO-PO mapping strength. "
            "TARGET SETTING: Targets must be course-specific and justified — not a blanket "
            "percentage applied uniformly to all courses. "
            "[Source: NBA Manual May 2026 (Tier-I) — C3 Attainment Methodology]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — CO-PO Mapping and Attainment (C3)",
        "criteria": "Criterion 3",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "criterion": "C3",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    # ── SECTION 6: GAP ANALYSIS ───────────────────────────────────────────────

    {
        "id": "gap_analysis",
        "section": "Section 6 – Evidence Gap Analysis Framework",
        "title": "Evidence Gap Analysis: Tracking Framework and Criterion-Wise Risk Areas",
        "content": (
            "EVIDENCE GAP TRACKING: For each evidence requirement, track: "
            "Expected evidence | Evidence owner | Year(s) | Current status | "
            "Source/reference | Discrepancy identified | Risk level | Corrective action | "
            "Due date | Closure proof. "
            "THREE-TIER VERIFICATION: "
            "TIER 1 — EXISTS: Is the document physically present? "
            "TIER 2 — COMPLETE: Are all required fields populated? "
            "TIER 3 — ACCURATE: Do figures cross-check across SAR sections and source records? "
            "CRITERION-WISE HIGH-RISK GAPS: "
            "C1: Missing stakeholder consultation logs; PEO-PO mapping absent; "
            "Vision/Mission mismatch across sources. "
            "C2: Board of Studies minutes absent; delivery plans not updated; "
            "SDG integration evidence (C2.7) missing. "
            "C3: Legacy 12-PO matrix used; '-' replaced by 0 or blank; "
            "blanket attainment targets; ATRs missing when targets not met; "
            "SDG integration evidence (C3.6) missing. "
            "C4: Enrollment not reconciled with admission records; "
            "placement without offer letters; C4.2 formula typo unresolved. "
            "C5: PoP percentage exceeding cap; retention formula version mismatch; "
            "wrong SFR scoring table used. "
            "C6: Research records misplaced under C5; unsupported SCI/SCIE-only rule applied; "
            "DOI/indexing proof absent; author affiliation not verified. "
            "C7: Lab manuals without CO statements; safety service logs absent; "
            "adequacy not demonstrated beyond ownership. "
            "C8: Feedback collected but not analysed; ATRs missing; "
            "close-the-loop effectiveness evidence absent. "
            "C9: Financial figures inconsistent with audited statements; "
            "first-year SFR using wrong Manual version; FPADS records incomplete. "
            "[Source: NBA Manual May 2026 (Tier-I) — Annexure VI; V2 Gap Analysis artifact]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Annexure VI; EvidenceGuard AI V2 Gap Analysis",
        "criteria": "General – Audit",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "criterion": "All",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    # ── SECTION 8: INTERNAL AUDIT ─────────────────────────────────────────────

    {
        "id": "audit_01",
        "section": "Section 8 – Academic Audit and Compliance",
        "title": "Academic Audit, Compliance and Corrective Action (C8.2 and P.14, P.28)",
        "content": (
            "ACADEMIC AUDIT maps to C8.2 (CQI/Academic Audit criterion) and Evidence Groups "
            "P.14 (course files quality) and P.25–P.28 (facility and audit records). "
            "AUDIT PREPARATION: "
            "(1) IQAC schedules internal academic audit before the mock peer visit. "
            "(2) HoD ensures criterion sub-committees have compiled complete evidence folders. "
            "(3) NBA Coordinator compiles the master SAR for internal review. "
            "PHYSICAL VERIFICATION: "
            "(1) Internal auditors verify course files, lab records, and faculty dossiers. "
            "(2) Random sampling of course files: each sampled file must contain "
            "CO statements, CO-PO mapping, delivery plan, assessment records, and sample "
            "evaluated scripts. [NOTE: Sampling interval is an institutional practice — "
            "set minimum counts as internal policy, not NBA-mandated numbers.] "
            "(3) Student and faculty interaction interviews to check SAR data consistency. "
            "GAP CLASSIFICATION: "
            "D = DEFICIENCY: Critical gap — escalate immediately to HoD. "
            "W = WEAKNESS: Significant gap — corrective action within defined timeline. "
            "C = CONCERN: Minor observation — corrective action plan required. "
            "CORRECTIVE ACTION PLAN (CAP): "
            "HoD and PAC document and implement corrective actions; assign owners and due dates. "
            "CLOSE-THE-LOOP: Every corrective action must be followed by a re-check confirming "
            "effectiveness. This evidence is required for C8 (CQI). "
            "[Source: NBA Manual May 2026 (Tier-I) — C8, Annexure VI P.28, pp. 203–241]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — C8, Annexure VI P.28, pp. 203–241",
        "criteria": "General – Audit",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "pdf_page": "203–241", "criterion": "C8",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    # ── SECTION 9: COMMON ERRORS ──────────────────────────────────────────────

    {
        "id": "errors_01",
        "section": "Section 9 – Common NBA Accreditation Errors",
        "title": "Critical Errors to Avoid in Tier-I GAPC V4.0 Accreditation",
        "content": (
            "1. USING 10-CRITERION STRUCTURE FOR TIER-I: "
            "Impact: Entire SAR structure is invalid. Tier-I has 9 criteria. "
            "Prevention: Use the corrected 9-criterion structure: C1–C8 (programme) + C9 (institution). "
            "2. MIXING TIER-I AND TIER-II CRITERIA: "
            "Impact: Wrong marks distribution, wrong evidence requirements. "
            "Prevention: Strictly apply Tier-I criterion mapping (C1=120, C2=120, C3=120, "
            "C4=120, C5=100, C6=120, C7=100, C8=80, C9=120). "
            "3. WRONG CRITERION MAPPING (C5/C6, C7/C8): "
            "Impact: Evidence filed under wrong criterion; marks lost. "
            "Prevention: C5 = faculty information; C6 = faculty contributions. "
            "C7 = facilities; C8 = CQI/ATRs. Use P.21 for C5; P.22–P.24 for C6; P.25–P.27 for C7. "
            "4. USING LEGACY 12-PO STRUCTURE: "
            "Impact: CO-PO matrices invalid under GAPC V4.0. "
            "Prevention: Update all CO-PO mapping matrices to 11 POs from GAPC V4.0. "
            "5. PRESENTING 80/20 AS A FIXED NBA RULE: "
            "Impact: Misrepresentation; peer team may identify it as an unsupported claim. "
            "Prevention: Document the institution's own attainment method; get it internally approved. "
            "6. USING '0' INSTEAD OF '-' IN CO-PO MATRIX: "
            "Impact: Incorrect use of the prescribed correlation scale. "
            "Prevention: Use '-' for no correlation in prescribed SAR forms. "
            "7. FEEDBACK COLLECTED BUT NOT ANALYSED: "
            "Impact: C8 CQI credit denied for feedback loop. "
            "Prevention: Tabulate, compute means, document analysis in PAC minutes. "
            "8. CLAIMING PLACEMENTS WITHOUT OFFER LETTERS: "
            "Impact: Placement data discounted in C4. Prevention: 100% coverage of offer letters. "
            "9. FINANCIAL FIGURES INCONSISTENT ACROSS SAR: "
            "Impact: C9 credibility questioned. Prevention: Use audited statements as sole source. "
            "10. UNSUPPORTED CLAIMS: November 30 faculty cut-off, SCI/SCIE-only publication rule, "
            "10% adjunct cap, 60-day SAR deadline — these are legacy or unsupported claims. "
            "Remove or flag for source verification before including in the SAR. "
            "[Source: NBA Manual May 2026 (Tier-I); EvidenceGuard AI V2 Discrepancy Register]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Errors; EvidenceGuard AI V2 Discrepancy Register",
        "criteria": "General",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "criterion": "All",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    # ── SECTION 10: GLOSSARY ──────────────────────────────────────────────────

    {
        "id": "glossary_01",
        "section": "Section 10 – Glossary of NBA and OBE Terminology",
        "title": "Complete NBA / OBE Glossary (Tier-I GAPC V4.0)",
        "content": (
            "NBA — National Board of Accreditation: Autonomous body conducting programme-level "
            "accreditation for technical education in India. "
            "TIER-I: Institutions with academic autonomy (IITs, NITs, IIITs, Autonomous Colleges, "
            "University Departments). Evaluated under 9-criterion GAPC V4.0 framework. "
            "GAPC V4.0 — Graduate Attributes and Professional Competencies Version 4.0: "
            "Current Washington Accord framework; 11 POs; effective from May 2026 edition. "
            "OBE — Outcome-Based Education: Framework where learning is defined, taught, "
            "assessed and improved in terms of measurable student outcomes. "
            "PEO — Programme Educational Objectives: Broad statements describing expected "
            "graduate achievements after a period of professional experience (3–5 years). "
            "PO — Programme Outcome: One of 11 GAPC V4.0 statements describing graduate "
            "competencies at the time of graduation. "
            "PSO — Programme Specific Outcome: Discipline-specific competency defined by "
            "the institution (2–4, subject to source verification). "
            "CO — Course Outcome: Measurable statement of what students demonstrate at "
            "the conclusion of a specific course. "
            "SFR — Student-Faculty Ratio: Computed per C5 formula. See tier_02 for bands. "
            "PoP — Professor of Practice: Industry-experienced practitioner appointed under "
            "specific conditions; maximum 20% of cadre strength. "
            "SAR — Self-Assessment Report: 9-criterion document submitted via e-NBA portal. "
            "DCS — Declaration cum Submission report: Downloaded from e-NBA after SAR "
            "completion; uploaded to institutional website and linked in e-NBA profile. "
            "PQ — Pre-Qualifier: First stage of application; submitted with 10% fee. "
            "CAY — Current Academic Year. CAYm1 = CAY−1. CAYm2 = CAY−2. "
            "CIE — Continuous Internal Evaluation. SEE — Semester End Examination. "
            "CQI — Continuous Quality Improvement (mapped to C8 in GAPC V4.0). "
            "ATR — Action Taken Report: Documents corrective actions for unmet targets. "
            "FPADS — Faculty Performance Appraisal and Development System (C9/I.9). "
            "DAB — Departmental Advisory Board: Advisory body for curriculum and CQI. "
            "PAC — Programme Assessment Committee: Manages OBE cycle, attainment, ATRs. "
            "EAC — Engineering Accreditation Committee: NBA committee that decides final status. "
            "e-NBA — Electronic NBA portal at https://www.nbaind.org for applications, SAR, fees. "
            "[Source: NBA Manual May 2026 (Tier-I) — Glossary and Process Chapters]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — Glossary",
        "criteria": "General",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "criterion": "General",
            "verification_status": "SOURCE-BACKED", "applicability": "Tier-I"
        }
    },

    # ── SECTION 11: FAQs ──────────────────────────────────────────────────────

    {
        "id": "faq_01",
        "section": "Section 11 – Faculty, SFR and Contribution FAQs",
        "title": "FAQ: Faculty Information (C5), Faculty Contributions (C6) and SFR",
        "content": (
            "Q1: Which criterion covers faculty SFR and qualifications? "
            "A: C5 (Faculty Information, 100 marks) covers faculty strength, SFR, "
            "qualifications, designations, cadre, PoP appointments and retention. "
            "C6 (Faculty Contributions, 120 marks) covers FDP/STTP, publications, patents, "
            "PhD supervision, R&D, consultancy and seed money. These are SEPARATE criteria. "
            "Q2: What are the C5.1 SFR scoring bands from the 2026 Manual? "
            "A: Reported bands: ≤15:1 → 30 marks | ≤17 → 27 | ≤19 → 24 | ≤21 → 21 | "
            "≤23 → 18 | ≤25 → 15 | >25 → 0. [VERIFY-SOURCE: confirm exact table in "
            "May 2026 Manual — 2024 SAR has different bands.] "
            "Q3: What is the PoP maximum percentage? "
            "A: Audit reports PoP maximum = 20% of cadre strength, with 5% reservation for "
            "Women PoPs under a 3:1 ratio. [VERIFY-SOURCE: exact clause in Manual.] "
            "Q4: What are the faculty retention year definitions? "
            "A: 2026 Manual reportedly uses CAY/CAYm1/CAYm2. 2024 SAR uses CAYm1/CAYm2/CAYm3. "
            "Also, RF base formula has DS/20 vs S/20 conflict. Flag before computing. "
            "Q5: Are publication records placed under C5 or C6? "
            "A: Under C6 (Faculty Contributions). C5 covers information only. Do NOT place "
            "research output records under C5; they belong in C6 (P.22–P.24). "
            "Q6: Is there a mandatory SCI/SCIE-only rule for publications? "
            "A: No. The unsupported SCI/SCIE-only rule should be removed. Index eligibility "
            "is defined in the official SAR scoring table. Verify accepted indexes in the "
            "May 2026 Manual. Capture DOI, publisher, indexing evidence and author affiliation. "
            "Q7: Is there a November 30 faculty cut-off rule? "
            "A: This is flagged as an unsupported legacy claim in the V2 audit. Do not apply "
            "it without confirming from the official May 2026 Manual. [VERIFY-SOURCE] "
            "[Source: NBA Manual May 2026 (Tier-I) — C5, C6; EvidenceGuard AI V2 Discrepancy Register]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — C5 and C6 FAQs; V2 Discrepancy Register",
        "criteria": "Criterion 5, Criterion 6",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "criterion": "C5, C6",
            "verification_status": "SOURCE-BACKED-WITH-FLAG", "applicability": "Tier-I"
        }
    },

    {
        "id": "faq_02",
        "section": "Section 11 – PO, Attainment, Award and Visit FAQs",
        "title": "FAQ: 11 POs, Attainment Method, Y/C/W/D Grades, Visit and Award Conditions",
        "content": (
            "Q1: How many POs must a Tier-I programme map under GAPC V4.0? "
            "A: Exactly 11 POs (PO1–PO11). The legacy 12-PO structure is invalid under GAPC V4.0. "
            "Copy the exact official PO wording from the May 2026 Manual for formal documents. "
            "Q2: Is the 80/20 direct/indirect attainment split mandatory? "
            "A: No. It is an institution's documented method, not a universal NBA mandate. "
            "Define, document and get internal approval for the institution's attainment method. "
            "[VERIFY-SOURCE: confirm in May 2026 Manual.] "
            "Q3: What does the CO-PO correlation scale use — 0 or '-'? "
            "A: Use '-' (hyphen) for no correlation in prescribed SAR forms. Do not use 0 or blank. "
            "Scale: 1 = low, 2 = moderate, 3 = high, '-' = no correlation. "
            "Q4: What are the Y/C/W/D grade bands? "
            "A: Reported audit bands — Y ≥ 75%, C ≥ 60% and < 75%, W ≥ 40% and < 60%, "
            "D < 40% of criterion marks. [VERIFY-SOURCE: confirm exact bands and decision tables.] "
            "Q5: How many visit date sets must an institution propose? "
            "A: Five sets (maximum two per month) during active teaching periods via e-NBA. "
            "The visit is three days on-site plus a Day 0 pre-visit meeting. "
            "Q6: What are the fee conditions for withdrawal or postponement? "
            "A: 10% deduction after NBA approval and fee payment; 25% deduction if "
            "postponement/withdrawal occurs after visiting-team constitution. These are "
            "separate triggers. [VERIFY-SOURCE: exact clause.] One-year re-application bar "
            "after Not Accredited decision or withdrawal during visit. [VERIFY-SOURCE] "
            "Q7: What PSO count is required? "
            "A: Conflict exists — 2024 SAR reports 'up to 3'; Manual Section 3.4 reportedly "
            "says '2–4, if required'. Preserve the conflict; verify in official source before "
            "setting a fixed number. "
            "Q8: How often must PEOs be reviewed? "
            "A: PEOs must be reviewed periodically with documented stakeholder inputs; evidence "
            "of each review and resulting actions must be maintained for C1. "
            "[Source: NBA Manual May 2026 (Tier-I) — C3, Process, Award; V2 Discrepancy Register]"
        ),
        "source": "NBA Manual May 2026 (Tier-I) — PO/Attainment/Award FAQs; V2 Discrepancy Register",
        "criteria": "General",
        "source_metadata": {
            "document_name": "Manual for Accreditation of UG Engineering Programs (Tier-I), May 2026",
            "edition": "May 2026", "criterion": "C3, General",
            "verification_status": "SOURCE-BACKED-WITH-FLAG", "applicability": "Tier-I"
        }
    },
]

# ── Convenience helpers ───────────────────────────────────────────────────────

REQUIRED_CHUNK_IDS = [
    "intro_01", "intro_02", "intro_03",
    "tier_01", "tier_02", "tier_03",
    "criteria_overview",
    "crit1_docs", "crit2_docs", "crit3_docs", "crit4_docs",
    "crit5_docs", "crit6_docs", "crit7_docs", "crit8_10",
    "checklist_01", "checklist_02",
    "sar_guide",
    "copomap_01", "copomap_02",
    "gap_analysis",
    "audit_01",
    "errors_01",
    "glossary_01",
    "faq_01", "faq_02",
]

REQUIRED_FIELDS = {"id", "section", "title", "content", "source", "criteria"}

# Corrected Tier-I 9-criteria metadata for UI display
TIER1_CRITERIA = [
    {"id": 1, "code": "C1", "name": "Vision, Mission and PEOs",           "marks": 120, "level": "Programme"},
    {"id": 2, "code": "C2", "name": "Curriculum and Teaching-Learning",    "marks": 120, "level": "Programme"},
    {"id": 3, "code": "C3", "name": "COs, POs, PSOs and Attainment",       "marks": 120, "level": "Programme"},
    {"id": 4, "code": "C4", "name": "Students' Performance",               "marks": 120, "level": "Programme"},
    {"id": 5, "code": "C5", "name": "Faculty Information",                 "marks": 100, "level": "Programme"},
    {"id": 6, "code": "C6", "name": "Faculty Contributions",               "marks": 120, "level": "Programme"},
    {"id": 7, "code": "C7", "name": "Facilities and Technical Support",    "marks": 100, "level": "Programme"},
    {"id": 8, "code": "C8", "name": "Continuous Quality Improvement",      "marks":  80, "level": "Programme"},
    {"id": 9, "code": "C9", "name": "Institutional Support and Governance","marks": 120, "level": "Institution"},
]


def validate_knowledge_base() -> dict:
    """Validate that all 26 required IDs are present and all required fields exist."""
    actual_ids = {c["id"] for c in NBA_CHUNKS}
    missing_ids    = [cid for cid in REQUIRED_CHUNK_IDS if cid not in actual_ids]
    duplicate_ids  = [
        cid for cid in actual_ids
        if sum(1 for c in NBA_CHUNKS if c["id"] == cid) > 1
    ]
    missing_fields = [
        c["id"] for c in NBA_CHUNKS
        if not REQUIRED_FIELDS.issubset(c.keys())
    ]
    empty_content  = [
        c["id"] for c in NBA_CHUNKS
        if not c.get("content", "").strip()
    ]
    return {
        "total_chunks":    len(NBA_CHUNKS),
        "required_ids":    len(REQUIRED_CHUNK_IDS),
        "missing_ids":     missing_ids,
        "duplicate_ids":   duplicate_ids,
        "missing_fields":  missing_fields,
        "empty_content":   empty_content,
        "valid": (
            len(missing_ids)    == 0 and
            len(duplicate_ids)  == 0 and
            len(missing_fields) == 0 and
            len(empty_content)  == 0
        ),
    }
