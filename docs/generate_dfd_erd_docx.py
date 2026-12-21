import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DIAGRAMS_DIR = os.path.join(BASE_DIR, 'docs', 'diagrams')
OUTPUT_DOCX = os.path.join(BASE_DIR, 'SmartHire_DFD_and_Database_Architecture.docx')
OUTPUT_DOCX_ROOT = os.path.abspath(os.path.join(BASE_DIR, '..', 'SmartHire_DFD_and_Database_Architecture.docx'))

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=70, bottom=70, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_table_borders(table, color="D1D5DB", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def add_table_row(table, row_idx, values, widths, bg="FFFFFF", is_header=False, bold_col_0=True):
    row = table.rows[row_idx]
    for j, val in enumerate(values):
        cell = row.cells[j]
        cell.width = widths[j]
        set_cell_background(cell, "4F46E5" if is_header else bg)
        set_cell_margins(cell, top=60 if not is_header else 80, bottom=60 if not is_header else 80, left=80, right=80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(val)
        if is_header:
            r.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(9.0)
        else:
            r.font.size = Pt(8.5)
            r.font.color.rgb = RGBColor(30, 41, 59)
            if j == 0 and bold_col_0:
                r.bold = True

def add_diagram_image(doc, filename, caption):
    img_path = os.path.join(DIAGRAMS_DIR, filename)
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(10)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.add_run().add_picture(img_path, width=Inches(6.6))

        p_caption = doc.add_paragraph()
        p_caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_caption.paragraph_format.space_before = Pt(2)
        p_caption.paragraph_format.space_after = Pt(10)
        r_cap = p_caption.add_run(caption)
        r_cap.font.italic = True
        r_cap.font.size = Pt(8.5)
        r_cap.font.color.rgb = RGBColor(100, 116, 139)
    else:
        p_err = doc.add_paragraph(f"[Diagram image not found: {filename}]")
        p_err.paragraph_format.space_after = Pt(6)

def build_dfd_erd_document():
    print("[Docx] Generating DFD & Database Architecture document...")
    doc = docx.Document()

    # 0.75 in margins
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = 'Calibri'
    font.size = Pt(10)
    font.color.rgb = RGBColor(30, 41, 59)

    # ----------------------------------------------------
    # COVER / TITLE
    # ----------------------------------------------------
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(12)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("SmartHire AI Career Preparation Platform")
    r_title.font.size = Pt(24)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(79, 70, 229)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("System Data Flow Diagrams (DFD Levels 0, 1, 2) & Dual-Store Database Architecture (ERD)")
    r_sub.font.size = Pt(13)
    r_sub.font.color.rgb = RGBColor(100, 116, 139)

    # Metadata Table
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    set_table_borders(meta_table, color="E2E8F0")

    meta_info = [
        ("Document Title", "DFD Model Specification, Database Schema & Entity-Relationship Representation"),
        ("DFD Granularity", "Medium Level (Level 0 Context, Level 1 Process Decomposition, Level 2 Pipeline Details)"),
        ("Database Architecture", "Dual-Store Hybrid: Relational SQL (SQLAlchemy/SQLite/Postgres) + Document NoSQL (MongoDB)"),
        ("Key Subsystems", "OAuth Authentication, Semantic Skill Extraction, ATS Compatibility Engine, Oral Examination"),
        ("Release Target", "SmartHire v2.4.1 Production Architecture"),
        ("Documentation Date", "October 2026 - Minor Project Architecture Milestone")
    ]

    for i, (k, v) in enumerate(meta_info):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.8)
        set_cell_background(c0, "F8FAFC")
        set_cell_margins(c0, top=50, bottom=50, left=80, right=80)
        set_cell_margins(c1, top=50, bottom=50, left=80, right=80)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(k)
        r0.bold = True
        r0.font.size = Pt(9.0)
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(v)
        r1.font.size = Pt(9.0)

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # Executive Overview
    h_exec = doc.add_heading("Executive Architecture Summary", level=2)
    h_exec.paragraph_format.space_before = Pt(10)
    h_exec.paragraph_format.space_after = Pt(4)
    for r in h_exec.runs:
        r.font.color.rgb = RGBColor(79, 70, 229)

    doc.add_paragraph(
        "SmartHire employs a resilient dual-database architecture designed to balance strict transactional integrity with "
        "flexible semi-structured document storage. Relational entities (Candidate Profiles, Resumes, Interview Sessions, and Questions) "
        "are orchestrated through SQLAlchemy (SQLite for local rapid execution and PostgreSQL in cloud deployment). Simultaneously, "
        "document-based records (full structured resumes, multi-track question banks, 322+ skill taxonomy items, and verbatim speech transcripts) "
        "are managed via MongoDB with a transparent in-memory mongomock failover mechanism. "
        "The sections below provide complete Data Flow Diagrams (Levels 0, 1, and 2), detailed data dictionaries, the full relational "
        "and document database schemas, and a comprehensive Entity-Relationship Diagram (ERD)."
    )

    doc.add_page_break()

    # ====================================================
    # CHAPTER 1: DATA FLOW DIAGRAMS (MEDIUM LEVEL)
    # ====================================================
    h1 = doc.add_heading("1. Data Flow Diagrams (DFD) - Medium Level Specification", level=1)
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(8)
    for r in h1.runs:
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.font.bold = True

    # 1.1 DFD Level 0 (Context Diagram)
    h1_1 = doc.add_heading("1.1 DFD Level 0: Context Diagram", level=2)
    h1_1.paragraph_format.space_before = Pt(8)
    h1_1.paragraph_format.space_after = Pt(4)
    for r in h1_1.runs:
        r.font.color.rgb = RGBColor(79, 70, 229)

    doc.add_paragraph(
        "The DFD Level 0 Context Diagram establishes the operational boundary of the SmartHire Preparation Platform (Process 0.0). "
        "It visualizes the primary external entities interacting with the platform, the inputs received from external actors, "
        "and the output payloads delivered back to candidates, evaluators, and integrated external AI and identity providers."
    )

    add_diagram_image(doc, "dfd_level_0.png", "Figure 1.1: DFD Level 0 (Context Diagram) - System Boundary & External Entities")

    # Data Flow Table for Level 0
    dfd0_table = doc.add_table(rows=6, cols=4)
    dfd0_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    dfd0_table.autofit = False
    set_table_borders(dfd0_table, color="CBD5E1")

    widths_dfd0 = [Inches(1.8), Inches(1.4), Inches(1.4), Inches(2.4)]
    headers_dfd0 = ["Entity", "Direction", "Data Flow Label", "Description & Payload Content"]
    add_table_row(dfd0_table, 0, headers_dfd0, widths_dfd0, is_header=True)

    rows_dfd0 = [
        ("Candidate / Student", "Input to 0.0", "Credentials, Track, Resume, Answers", "Registration details, OAuth tokens, discipline choices, PDF files, and speech/text answers."),
        ("Candidate / Student", "Output from 0.0", "ATS Audit, Questions, Scored Dossier", "Compatibility metrics, tailored interview questions, realtime feedback, and final rubric summary."),
        ("Google Identity (GIS)", "Bidirectional", "OAuth Token & Verified Profile", "Cryptographic token verification (/api/auth/google) returning verified candidate name, email, and Google UID."),
        ("Groq / Gemini AI", "Bidirectional", "Evaluation Prompt & AI Scoring", "Candidate speech transcripts evaluated against SAR/IRAC rubrics, returning qualitative critique and scores."),
        ("Administrator / Recruiter", "Bidirectional", "Rubric Specs & Telemetry Analytics", "Management of benchmark scoring thresholds and retrieval of candidate cohort interview telemetry.")
    ]

    for idx, r_data in enumerate(rows_dfd0):
        bg = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
        add_table_row(dfd0_table, idx + 1, r_data, widths_dfd0, bg=bg)

    doc.add_page_break()

    # 1.2 DFD Level 1 (Process Decomposition)
    h1_2 = doc.add_heading("1.2 DFD Level 1: System Process Decomposition", level=2)
    h1_2.paragraph_format.space_before = Pt(8)
    h1_2.paragraph_format.space_after = Pt(4)
    for r in h1_2.runs:
        r.font.color.rgb = RGBColor(79, 70, 229)

    doc.add_paragraph(
        "The DFD Level 1 diagram decomposes Process 0.0 into six core operational processes, exposing how data flows across "
        "the application pipeline and interacts with both the relational SQL database stores (D1, D2, D3) and the document "
        "MongoDB collections (D4, D5)."
    )

    add_diagram_image(doc, "dfd_level_1.png", "Figure 1.2: DFD Level 1 - System Operational Process Decomposition & Data Stores")

    # Table of Core Processes
    p_proc_table = doc.add_table(rows=7, cols=4)
    p_proc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    p_proc_table.autofit = False
    set_table_borders(p_proc_table, color="CBD5E1")

    widths_proc = [Inches(1.0), Inches(1.8), Inches(1.8), Inches(2.4)]
    headers_proc = ["Process", "Process Name", "Data Stores Connected", "Primary Responsibilities"]
    add_table_row(p_proc_table, 0, headers_proc, widths_proc, is_header=True)

    rows_proc = [
        ("1.0", "Auth & Profile Management", "D1: SQL user", "Credential hashing (bcrypt), GIS token verification, JWT issuance, profile updates."),
        ("2.0", "Track & Role Calibration", "D1: SQL user, D4: Mongo skills", "Selection of IT, Management, or Law track; target position specification and skill weighting."),
        ("3.0", "Resume Dossier Ingestion", "D2: SQL resume, D6: Mongo resumes", "PDF upload validation, pdfplumber text extraction, semantic skill tagging, Markdown editor sync."),
        ("4.0", "ATS Compatibility Engine", "D2: SQL resume, D5: Mongo skills", "Heuristic keyword match calculation (45%), concept analysis (35%), format and missing keywords audit."),
        ("5.0", "Oral Examination Engine", "D4: Mongo questions, D3: SQL answer", "Dispatch of MCQs/prompts, speech-to-text recording, SAR/IRAC LLM evaluation, adaptive branching."),
        ("6.0", "Telemetry & Dossier Analytics", "D3: SQL session, D5: Mongo transcripts", "Aggregation of multi-factor scores, timing duration telemetry, and final assessment dossier generation.")
    ]

    for idx, r_data in enumerate(rows_proc):
        bg = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
        add_table_row(p_proc_table, idx + 1, r_data, widths_proc, bg=bg)

    doc.add_page_break()

    # 1.3 DFD Level 2.1 (Resume & ATS Pipeline)
    h1_3 = doc.add_heading("1.3 DFD Level 2.1: Resume Parsing & ATS Diagnostic Sub-Processes", level=2)
    h1_3.paragraph_format.space_before = Pt(8)
    h1_3.paragraph_format.space_after = Pt(4)
    for r in h1_3.runs:
        r.font.color.rgb = RGBColor(79, 70, 229)

    doc.add_paragraph(
        "DFD Level 2.1 details the functional sub-processes comprising Resume Ingestion (3.0) and ATS Diagnostic Auditing (4.0). "
        "Raw PDF files undergo format sanitization, regex hygiene cleaning, and semantic matching against a 322-item skill taxonomy "
        "before being evaluated against the target role's corporate screening rubric."
    )

    add_diagram_image(doc, "dfd_level_2_resume.png", "Figure 1.3: DFD Level 2.1 - Resume Parsing & ATS Diagnostic Sub-Processes")

    # Bullet steps
    p_step_r = doc.add_paragraph()
    p_step_r.add_run("• Process 3.1 (Ingest & Validate): ").bold = True
    p_step_r.add_run("Validates file MIME type, enforces 5MB size ceilings, and sanitizes filenames into secure upload buffers.\n")
    p_step_r.add_run("• Process 3.2 (Text Parsing): ").bold = True
    p_step_r.add_run("Extracts raw UTF-8 text using pdfplumber, standardizing bullet points, whitespace, and section delimiters.\n")
    p_step_r.add_run("• Process 3.3 (Semantic Extraction): ").bold = True
    p_step_r.add_run("Executes tokenization and regex matching against the MongoDB skills taxonomy (322 predefined technical competencies).\n")
    p_step_r.add_run("• Process 4.1 (Keyword Matcher): ").bold = True
    p_step_r.add_run("Performs a set-difference audit between candidate extracted skills and target role mandatory competencies.\n")
    p_step_r.add_run("• Process 4.2 (ATS Scorer): ").bold = True
    p_step_r.add_run("Applies heuristic weights (45% Keyword Match, 35% Concept Completeness, 20% Formatting) to produce a 0–100 compatibility score.\n")
    p_step_r.add_run("• Process 4.3 (Report Generator): ").bold = True
    p_step_r.add_run("Constructs the interactive JSON diagnostic payload containing matched skill badges, high-priority missing keywords, and formatting recommendations.")

    doc.add_page_break()

    # 1.4 DFD Level 2.2 (Oral Exam & Telemetry Pipeline)
    h1_4 = doc.add_heading("1.4 DFD Level 2.2: Oral Examination & Telemetry Scoring Sub-Processes", level=2)
    h1_4.paragraph_format.space_before = Pt(8)
    h1_4.paragraph_format.space_after = Pt(4)
    for r in h1_4.runs:
        r.font.color.rgb = RGBColor(79, 70, 229)

    doc.add_paragraph(
        "DFD Level 2.2 decomposes the Oral Examination Engine (5.0) and Telemetry Analytics (6.0). "
        "It visualizes how questions are retrieved from MongoDB based on discipline track calibration, how answers are transcribed "
        "via the browser's Web Speech API, and how Groq/Gemini evaluates structural reasoning (SAR for Management, IRAC for Law, and Code Correctness for IT)."
    )

    add_diagram_image(doc, "dfd_level_2_interview.png", "Figure 1.4: DFD Level 2.2 - Oral Examination & Telemetry Scoring Sub-Processes")

    p_step_i = doc.add_paragraph()
    p_step_i.add_run("• Process 5.1 (Session Init & Calibration): ").bold = True
    p_step_i.add_run("Queries MongoDB questions collection by field and role, selects interviewer persona, and provisions SQL interview_session record.\n")
    p_step_i.add_run("• Process 5.2 (Answer Ingestion & Speech-to-Text): ").bold = True
    p_step_i.add_run("Captures candidate verbal dictation via Web Speech API or raw text input, recording timestamp telemetry and audio hesitation flags.\n")
    p_step_i.add_run("• Process 5.3 (Rubric Evaluation & AI Grading): ").bold = True
    p_step_i.add_run("Dispatches candidate answers to Groq (Llama-3.3-70b) or Google Gemini, applying IRAC/SAR heuristic prompts and scoring relevance and clarity.\n")
    p_step_i.add_run("• Process 5.4 (Adaptive Branching): ").bold = True
    p_step_i.add_run("Dynamically selects follow-up probing questions when candidate responses exhibit partial depth, adjusting difficulty in real-time.\n")
    p_step_i.add_run("• Process 6.1 (Telemetry Summary & Dossier Finalization): ").bold = True
    p_step_i.add_run("Computes overall composite score, saves question-by-question telemetry to SQL answer, and archives transcripts in MongoDB.")

    doc.add_page_break()

    # ====================================================
    # CHAPTER 2: DATABASE SCHEMA SPECIFICATION
    # ====================================================
    h2 = doc.add_heading("2. Database Schema Specification (Dual-Store Architecture)", level=1)
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(8)
    for r in h2.runs:
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.font.bold = True

    doc.add_paragraph(
        "SmartHire employs a hybrid data architecture combining an ACID-compliant Relational SQL database with a Document-oriented NoSQL database. "
        "This dual-store design maximizes query performance, ensures strong referential integrity for accounts and sessions, "
        "and natively accommodates unstructured documents like Markdown resumes, variable question rubrics, and speech transcripts."
    )

    # 2.1 SQL Schema
    h2_1 = doc.add_heading("2.1 Relational Database Schema (SQLAlchemy Models)", level=2)
    h2_1.paragraph_format.space_before = Pt(8)
    h2_1.paragraph_format.space_after = Pt(4)
    for r in h2_1.runs:
        r.font.color.rgb = RGBColor(79, 70, 229)

    # Table 1: user
    doc.add_heading("Table 1: user (Candidate Accounts & Identity)", level=3).paragraph_format.space_after = Pt(2)
    t_user = doc.add_table(rows=10, cols=5)
    t_user.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_user)
    w_sql = [Inches(1.4), Inches(1.2), Inches(0.8), Inches(0.8), Inches(2.8)]
    add_table_row(t_user, 0, ["Column Name", "Data Type", "Key", "Nullable", "Description & Constraints"], w_sql, is_header=True)
    user_rows = [
        ("id", "INTEGER", "PK", "No", "Primary auto-incrementing candidate identifier."),
        ("name", "VARCHAR(100)", "-", "No", "Candidate full legal name."),
        ("email", "VARCHAR(120)", "Unique", "No", "Institutional or corporate email address index."),
        ("password_hash", "VARCHAR(255)", "-", "Yes", "Bcrypt salted hash; null for Google OAuth accounts."),
        ("target_field", "VARCHAR(50)", "-", "Yes", "Active career track ('it', 'management', 'law')."),
        ("target_role", "VARCHAR(100)", "-", "Yes", "Calibrated target position (e.g. 'Frontend Developer')."),
        ("google_id", "VARCHAR(255)", "-", "Yes", "Google Identity unique subject identifier (sub)."),
        ("avatar_url", "VARCHAR(500)", "-", "Yes", "Public CDN avatar image URL from Google OAuth."),
        ("created_at", "DATETIME", "-", "No", "UTC timestamp of account provisioning.")
    ]
    for idx, r in enumerate(user_rows):
        add_table_row(t_user, idx + 1, r, w_sql, bg="F8FAFC" if idx % 2 == 1 else "FFFFFF")

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Table 2: resume
    doc.add_heading("Table 2: resume (Ingested Candidate Dossiers)", level=3).paragraph_format.space_after = Pt(2)
    t_resume = doc.add_table(rows=8, cols=5)
    t_resume.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_resume)
    add_table_row(t_resume, 0, ["Column Name", "Data Type", "Key", "Nullable", "Description & Constraints"], w_sql, is_header=True)
    resume_rows = [
        ("id", "INTEGER", "PK", "No", "Primary resume record identifier."),
        ("user_id", "INTEGER", "FK", "No", "Foreign key referencing user.id with cascade index."),
        ("file_name", "VARCHAR(255)", "-", "No", "Sanitized original uploaded filename."),
        ("extracted_text", "TEXT", "-", "No", "Full normalized UTF-8 text parsed from PDF."),
        ("extracted_skills", "JSON", "-", "Yes", "JSON array of matched skill tokens (e.g. ['React', 'Python'])."),
        ("mongo_resume_id", "VARCHAR(50)", "-", "Yes", "Cross-system ObjectId referencing MongoDB resumes collection."),
        ("upload_date", "DATETIME", "-", "No", "UTC timestamp of dossier upload.")
    ]
    for idx, r in enumerate(resume_rows):
        add_table_row(t_resume, idx + 1, r, w_sql, bg="F8FAFC" if idx % 2 == 1 else "FFFFFF")

    doc.add_page_break()

    # Table 3: interview_session
    doc.add_heading("Table 3: interview_session (Oral Exam Sessions)", level=3).paragraph_format.space_after = Pt(2)
    t_session = doc.add_table(rows=11, cols=5)
    t_session.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_session)
    add_table_row(t_session, 0, ["Column Name", "Data Type", "Key", "Nullable", "Description & Constraints"], w_sql, is_header=True)
    session_rows = [
        ("id", "INTEGER", "PK", "No", "Primary examination session identifier."),
        ("user_id", "INTEGER", "FK", "No", "Foreign key referencing user.id."),
        ("resume_id", "INTEGER", "FK", "Yes", "Optional foreign key referencing resume.id."),
        ("mongo_resume_id", "VARCHAR(50)", "-", "Yes", "MongoDB ObjectId referencing structured dossier."),
        ("field", "VARCHAR(50)", "-", "No", "Track identifier ('it', 'management', 'law')."),
        ("role", "VARCHAR(100)", "-", "No", "Specific target job role evaluated."),
        ("mode", "VARCHAR(20)", "-", "No", "Examination format: 'standard' or 'mock'."),
        ("mongo_transcript_id", "VARCHAR(50)", "-", "Yes", "MongoDB ObjectId referencing full audio telemetry transcript."),
        ("overall_score", "FLOAT", "-", "Yes", "Composite final assessment score (0.0 to 100.0)."),
        ("created_at", "DATETIME", "-", "No", "UTC timestamp of session initialization.")
    ]
    for idx, r in enumerate(session_rows):
        add_table_row(t_session, idx + 1, r, w_sql, bg="F8FAFC" if idx % 2 == 1 else "FFFFFF")

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Table 4: answer
    doc.add_heading("Table 4: answer (Itemized Response Telemetry)", level=3).paragraph_format.space_after = Pt(2)
    t_ans = doc.add_table(rows=10, cols=5)
    t_ans.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_ans)
    add_table_row(t_ans, 0, ["Column Name", "Data Type", "Key", "Nullable", "Description & Constraints"], w_sql, is_header=True)
    ans_rows = [
        ("id", "INTEGER", "PK", "No", "Primary response record identifier."),
        ("session_id", "INTEGER", "FK", "No", "Foreign key referencing interview_session.id."),
        ("question_id", "INTEGER", "FK", "Yes", "Relational foreign key referencing question.id."),
        ("mongo_question_id", "VARCHAR(50)", "-", "Yes", "MongoDB ObjectId referencing questions collection."),
        ("question_type", "VARCHAR(20)", "-", "No", "'mcq' or 'long_answer' response classification."),
        ("answer_text", "TEXT", "-", "Yes", "Verbatim transcribed speech or typed response text."),
        ("selected_option", "VARCHAR(10)", "-", "Yes", "Candidate selected MCQ option ('A', 'B', 'C', 'D')."),
        ("is_correct", "BOOLEAN", "-", "Yes", "Deterministic correctness flag for MCQ items."),
        ("relevance_score", "FLOAT", "-", "Yes", "AI-graded relevance score (0.0 to 1.0).")
    ]
    for idx, r in enumerate(ans_rows):
        add_table_row(t_ans, idx + 1, r, w_sql, bg="F8FAFC" if idx % 2 == 1 else "FFFFFF")

    doc.add_page_break()

    # 2.2 MongoDB Document Schema
    h2_2 = doc.add_heading("2.2 Document Database Schema (MongoDB Collections)", level=2)
    h2_2.paragraph_format.space_before = Pt(8)
    h2_2.paragraph_format.space_after = Pt(4)
    for r in h2_2.runs:
        r.font.color.rgb = RGBColor(79, 70, 229)

    doc.add_paragraph(
        "MongoDB manages hierarchical, variable-length documents across four primary collections. "
        "Unlike fixed relational schemas, these collections allow candidates to create complex nested resume sections, "
        "enable administrators to add variable-rubric questions, and store granular speech audio telemetry."
    )

    t_mongo = doc.add_table(rows=5, cols=4)
    t_mongo.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_mongo)
    w_m = [Inches(1.6), Inches(1.8), Inches(1.6), Inches(2.0)]
    add_table_row(t_mongo, 0, ["Collection", "Primary Index", "Document Structure", "Access Pattern"], w_m, is_header=True)
    mongo_rows = [
        ("resumes", "_id (ObjectId), title", "Object {contact, summary, experience[], education[], skills[], projects[]}", "In-App Markdown Editor save/load & PDF generation."),
        ("questions", "_id, field, role", "Object {field, role, question_type, focus_dimension, options[], expected_keywords[]}", "Queried during session initialization by track & role."),
        ("skills", "_id, field, skill_name", "Object {field, role, skill_name, aliases[], category, importance_weight}", "Fast regex compilation for 322+ skill parsing and ATS diffing."),
        ("transcripts", "_id, session_id", "Object {session_id, timing{}, verbatim_transcript, audio_flags{}, evaluation{}}", "Deep audio hesitation analytics and recruiter audit review.")
    ]
    for idx, r in enumerate(mongo_rows):
        add_table_row(t_mongo, idx + 1, r, w_m, bg="F8FAFC" if idx % 2 == 1 else "FFFFFF")

    doc.add_page_break()

    # ====================================================
    # CHAPTER 3: ENTITY-RELATIONSHIP DIAGRAM (ERD)
    # ====================================================
    h3 = doc.add_heading("3. Entity-Relationship Diagram (ERD) & Hybrid Linkages", level=1)
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(8)
    for r in h3.runs:
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.font.bold = True

    doc.add_paragraph(
        "The Entity-Relationship Diagram below displays both the relational SQL database tables and the MongoDB NoSQL collections, "
        "illustrating their primary keys, foreign keys, cardinality relationships (1:1 and 1:N), and the hybrid cross-store linkages "
        "that unify candidate accounts with unstructured document collections."
    )

    add_diagram_image(doc, "database_erd.png", "Figure 3.1: Complete Entity-Relationship Diagram (ERD) - Hybrid SQL + MongoDB Architecture")

    # Cardinality Matrix Table
    h3_card = doc.add_heading("3.1 Entity Cardinality & Referential Integrity Matrix", level=2)
    h3_card.paragraph_format.space_before = Pt(8)
    h3_card.paragraph_format.space_after = Pt(4)
    for r in h3_card.runs:
        r.font.color.rgb = RGBColor(79, 70, 229)

    t_card = doc.add_table(rows=8, cols=5)
    t_card.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_card)
    w_card = [Inches(1.5), Inches(1.5), Inches(0.9), Inches(1.4), Inches(1.7)]
    add_table_row(t_card, 0, ["Parent Entity", "Child Entity", "Cardinality", "Foreign Key", "On Delete Rule"], w_card, is_header=True)

    card_rows = [
        ("user (SQL)", "resume (SQL)", "1 : N", "resume.user_id", "CASCADE (deletes resumes on user removal)"),
        ("user (SQL)", "interview_session (SQL)", "1 : N", "interview_session.user_id", "CASCADE (deletes sessions on user removal)"),
        ("resume (SQL)", "interview_session (SQL)", "1 : N", "interview_session.resume_id", "SET NULL (session persists if resume deleted)"),
        ("resume (SQL)", "ats_report (SQL)", "1 : N", "ats_report.resume_id", "CASCADE (deletes audit when resume deleted)"),
        ("interview_session (SQL)", "answer (SQL)", "1 : N", "answer.session_id", "CASCADE (deletes answers on session purge)"),
        ("question (SQL)", "answer (SQL)", "1 : N", "answer.question_id", "SET NULL (retains response history)"),
        ("resume (SQL)", "resumes (MongoDB)", "1 : 1 (Ref)", "resume.mongo_resume_id -> _id", "Document reference link for In-App Editor")
    ]

    for idx, r in enumerate(card_rows):
        add_table_row(t_card, idx + 1, r, w_card, bg="F8FAFC" if idx % 2 == 1 else "FFFFFF")

    doc.add_page_break()

    # ====================================================
    # CHAPTER 4: DATA SECURITY, INTEGRITY & PERFORMANCE
    # ====================================================
    h4 = doc.add_heading("4. Data Security, Integrity & Performance Optimization", level=1)
    h4.paragraph_format.space_before = Pt(14)
    h4.paragraph_format.space_after = Pt(8)
    for r in h4.runs:
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.font.bold = True

    doc.add_paragraph(
        "SmartHire implements enterprise-grade data security protocols and performance safeguards across both database engines:"
    )

    p_sec = doc.add_paragraph()
    p_sec.add_run("• Cryptographic Credential Protection: ").bold = True
    p_sec.add_run("Passwords undergo adaptive bcrypt salt-and-hash routines with work factor calibration. Plaintext passwords are never stored or logged in memory.\n")
    p_sec.add_run("• Stateless JWT Bearer Authentication: ").bold = True
    p_sec.add_run("Client sessions are secured via HS256-signed JSON Web Tokens with a 7-day expiration window. Protected routes strictly enforce the @require_auth decorator.\n")
    p_sec.add_run("• SQL Injection Immunity: ").bold = True
    p_sec.add_run("All database interactions use SQLAlchemy ORM parameterized queries, completely neutralizing SQL injection attack vectors.\n")
    p_sec.add_run("• Proactive Memory Optimization (gc.collect()): ").bold = True
    p_sec.add_run("An @app.after_request lifecycle hook invokes Python garbage collection following heavy PDF parsing and ATS audits, keeping system memory consumption well under 512MB RAM.\n")
    p_sec.add_run("• Zero-Downtime Database Resilience: ").bold = True
    p_sec.add_run("If the live MongoDB cluster is unreachable within a 2-second timeout window, the platform automatically switches to mongomock with auto-seeded question and skill collections.")

    # Save to both paths
    doc.save(OUTPUT_DOCX)
    print(f"[Docx] Successfully generated: {OUTPUT_DOCX}")
    print(f"[Docx] File size: {os.path.getsize(OUTPUT_DOCX):,} bytes")

    try:
        doc.save(OUTPUT_DOCX_ROOT)
        print(f"[Docx] Copied to root workspace: {OUTPUT_DOCX_ROOT}")
    except PermissionError:
        alt_path = os.path.abspath(os.path.join(BASE_DIR, '..', 'SmartHire_DFD_and_Database_Architecture_Updated.docx'))
        doc.save(alt_path)
        print(f"[Docx] Root locked by Word; saved to: {alt_path}")

if __name__ == '__main__':
    build_dfd_erd_document()
