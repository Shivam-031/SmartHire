import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle

DIAGRAMS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), 'diagrams'))
os.makedirs(DIAGRAMS_DIR, exist_ok=True)

# Common aesthetic palette
BG_COLOR = "#0A0F1D"
BOX_BG = "#1E293B"
BOX_BORDER = "#475569"
TEXT_COLOR = "#F8FAFC"
ACCENT_BLUE = "#38BDF8"
ACCENT_PURPLE = "#A855F7"
ACCENT_GREEN = "#34D399"
ACCENT_AMBER = "#FBBF24"
ARROW_COLOR = "#94A3B8"

def draw_rounded_box(ax, xy, width, height, text, title="", subtitle="", color=BOX_BG, border_color=BOX_BORDER, text_color=TEXT_COLOR, title_color=ACCENT_BLUE, fontsize=9):
    box = FancyBboxPatch(
        xy, width, height,
        boxstyle="round,pad=0.04,rounding_size=0.15",
        facecolor=color,
        edgecolor=border_color,
        linewidth=1.5,
        zorder=2
    )
    ax.add_patch(box)
    
    cx = xy[0] + width / 2.0
    cy = xy[1] + height / 2.0
    
    if title and subtitle:
        ax.text(cx, cy + height * 0.22, title, color=title_color, fontsize=fontsize + 1.5, fontweight='bold', ha='center', va='center', zorder=3)
        ax.text(cx, cy, subtitle, color=text_color, fontsize=fontsize, ha='center', va='center', zorder=3)
        if text:
            ax.text(cx, cy - height * 0.25, text, color=ARROW_COLOR, fontsize=fontsize - 1, ha='center', va='center', zorder=3)
    elif title:
        ax.text(cx, cy + height * 0.18, title, color=title_color, fontsize=fontsize + 1, fontweight='bold', ha='center', va='center', zorder=3)
        ax.text(cx, cy - height * 0.15, text, color=text_color, fontsize=fontsize, ha='center', va='center', zorder=3)
    else:
        ax.text(cx, cy, text, color=text_color, fontsize=fontsize, ha='center', va='center', zorder=3)

def draw_arrow(ax, start, end, label="", label_pos=0.5, label_offset=(0, 0.03), color=ARROW_COLOR, rad=0.0, fontsize=8):
    connectionstyle = f"arc3,rad={rad}" if rad != 0.0 else "arc3,rad=0"
    ax.annotate(
        "",
        xy=end, xycoords='data',
        xytext=start, textcoords='data',
        arrowprops=dict(
            arrowstyle="-|>",
            color=color,
            lw=1.6,
            mutation_scale=14,
            connectionstyle=connectionstyle
        ),
        zorder=4
    )
    if label:
        lx = start[0] + (end[0] - start[0]) * label_pos + label_offset[0]
        ly = start[1] + (end[1] - start[1]) * label_pos + label_offset[1]
        ax.text(
            lx, ly, label,
            color=TEXT_COLOR,
            fontsize=fontsize,
            fontweight='medium',
            ha='center', va='center',
            bbox=dict(boxstyle="square,pad=0.2", facecolor=BG_COLOR, edgecolor='none', alpha=0.85),
            zorder=5
        )

# ========================================================
# 1. DFD LEVEL 0 (CONTEXT DIAGRAM)
# ========================================================
def generate_dfd_level_0():
    fig, ax = plt.subplots(figsize=(12, 7.5), facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # Central System
    center_circle = Circle((6, 4), 1.6, facecolor="#1E1B4B", edgecolor=ACCENT_PURPLE, linewidth=2.5, zorder=2)
    ax.add_patch(center_circle)
    ax.text(6, 4.4, "0.0", color=ACCENT_PURPLE, fontsize=14, fontweight='bold', ha='center', va='center', zorder=3)
    ax.text(6, 4.0, "SmartHire AI Career", color=TEXT_COLOR, fontsize=12, fontweight='bold', ha='center', va='center', zorder=3)
    ax.text(6, 3.65, "Prep Platform", color=TEXT_COLOR, fontsize=12, fontweight='bold', ha='center', va='center', zorder=3)
    ax.text(6, 3.25, "(Central System)", color=ARROW_COLOR, fontsize=9, ha='center', va='center', zorder=3)

    # Entities
    # 1. Candidate (Left)
    draw_rounded_box(ax, (0.5, 3.0), 2.2, 2.0, "Submits credentials, resume,\nand verbal/text answers", title="EXTERNAL ENTITY", subtitle="Candidate / Student", color="#0F172A", border_color=ACCENT_BLUE)
    # 2. Google OAuth (Top)
    draw_rounded_box(ax, (4.5, 6.2), 3.0, 1.4, "JWT Token & Verified Identity", title="EXTERNAL SERVICE", subtitle="Google Identity (GIS)", color="#0F172A", border_color=ACCENT_AMBER)
    # 3. AI LLM Engine (Right)
    draw_rounded_box(ax, (9.3, 3.0), 2.2, 2.0, "SAR/IRAC evaluation, feedback,\nadaptive follow-ups", title="EXTERNAL AI SERVICE", subtitle="Groq & Gemini LLM", color="#0F172A", border_color=ACCENT_GREEN)
    # 4. Admin / Evaluator (Bottom)
    draw_rounded_box(ax, (4.5, 0.4), 3.0, 1.4, "System rubrics, benchmarks,\ntelemetry audits", title="EXTERNAL ACTOR", subtitle="Recruiter / Administrator", color="#0F172A", border_color=ARROW_COLOR)

    # Data Flows (Candidate <-> System)
    draw_arrow(ax, (2.7, 4.4), (4.4, 4.4), label="Credentials, Track, Resume, Answers", label_pos=0.5, label_offset=(0, 0.22), color=ACCENT_BLUE)
    draw_arrow(ax, (4.4, 3.6), (2.7, 3.6), label="ATS Audit, Questions, Scored Dossier", label_pos=0.5, label_offset=(0, -0.22), color=ACCENT_BLUE)

    # Data Flows (Google <-> System)
    draw_arrow(ax, (5.5, 6.2), (5.5, 5.6), label="OAuth Token Exchange", label_pos=0.5, label_offset=(-0.85, 0), color=ACCENT_AMBER)
    draw_arrow(ax, (6.5, 5.6), (6.5, 6.2), label="Verified User Profile", label_pos=0.5, label_offset=(0.85, 0), color=ACCENT_AMBER)

    # Data Flows (AI LLM <-> System)
    draw_arrow(ax, (7.6, 4.4), (9.3, 4.4), label="Candidate Answers & Rubric", label_pos=0.5, label_offset=(0, 0.22), color=ACCENT_GREEN)
    draw_arrow(ax, (9.3, 3.6), (7.6, 3.6), label="AI Scores & Qualitative Critique", label_pos=0.5, label_offset=(0, -0.22), color=ACCENT_GREEN)

    # Data Flows (Admin <-> System)
    draw_arrow(ax, (5.5, 1.8), (5.5, 2.4), label="Rubrics & Skill Mappings", label_pos=0.5, label_offset=(-0.9, 0), color=ARROW_COLOR)
    draw_arrow(ax, (6.5, 2.4), (6.5, 1.8), label="Session Analytics & Telemetry", label_pos=0.5, label_offset=(0.95, 0), color=ARROW_COLOR)

    plt.title("SmartHire Platform — DFD Level 0 (Context Diagram)", color=TEXT_COLOR, fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    out_path = os.path.join(DIAGRAMS_DIR, "dfd_level_0.png")
    plt.savefig(out_path, dpi=300, facecolor=BG_COLOR)
    plt.close()
    print(f"Saved: {out_path}")

# ========================================================
# 2. DFD LEVEL 1 (SYSTEM DECOMPOSITION)
# ========================================================
def generate_dfd_level_1():
    fig, ax = plt.subplots(figsize=(14, 9), facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9)
    ax.axis('off')

    # External Entities
    draw_rounded_box(ax, (0.4, 6.5), 1.8, 1.6, "Credentials, Resume,\nField & Role Choice", title="ENTITY", subtitle="Candidate", color="#0F172A", border_color=ACCENT_BLUE)
    draw_rounded_box(ax, (0.4, 1.2), 1.8, 1.6, "Oral & Written Responses,\nMode Trigger", title="ENTITY", subtitle="Candidate Exam", color="#0F172A", border_color=ACCENT_BLUE)
    draw_rounded_box(ax, (11.8, 1.2), 1.8, 1.6, "Evaluation Prompts,\nCritique & Scoring", title="AI SERVICE", subtitle="Groq / Gemini", color="#0F172A", border_color=ACCENT_GREEN)

    # Processes
    draw_rounded_box(ax, (3.2, 7.0), 2.2, 1.4, "Verify credentials / Google OAuth\nIssue signed JWT tokens", title="1.0", subtitle="Auth & Profile", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (3.2, 4.8), 2.2, 1.4, "Calibrate IT, Management, Law\nSelect target position & skills", title="2.0", subtitle="Track Calibration", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (6.8, 7.0), 2.2, 1.4, "PDF upload, text extraction,\nMarkdown dossier authoring", title="3.0", subtitle="Resume Ingestion", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (10.4, 7.0), 2.2, 1.4, "Match skills vs. role rubric\nDetect missing keywords", title="4.0", subtitle="ATS Diagnostic", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (6.8, 3.2), 2.4, 1.5, "MCQs & technical questions\nSpeech transcription & evaluation", title="5.0", subtitle="Oral Examination", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (6.8, 0.8), 2.4, 1.5, "Aggregate scores, metrics,\nSAR/IRAC breakdown report", title="6.0", subtitle="Telemetry & Report", color="#1E1B4B", border_color=ACCENT_PURPLE)

    # Data Stores
    draw_rounded_box(ax, (3.2, 2.7), 2.2, 1.1, "Columns: id, email, role, google_id", title="D1: SQL Store", subtitle="user", color="#1E293B", border_color=ACCENT_AMBER, fontsize=8)
    draw_rounded_box(ax, (6.8, 5.2), 2.2, 1.1, "Columns: text, skills, mongo_id", title="D2: SQL Store", subtitle="resume", color="#1E293B", border_color=ACCENT_AMBER, fontsize=8)
    draw_rounded_box(ax, (3.2, 0.8), 2.2, 1.1, "Columns: score, answers, rubrics", title="D3: SQL Store", subtitle="session & answer", color="#1E293B", border_color=ACCENT_AMBER, fontsize=8)
    draw_rounded_box(ax, (10.4, 4.8), 2.2, 1.1, "Docs: role, tags, MCQ options", title="D4: Mongo Store", subtitle="questions & skills", color="#1E293B", border_color=ACCENT_GREEN, fontsize=8)
    draw_rounded_box(ax, (10.4, 3.0), 2.2, 1.1, "Docs: transcripts, detailed logs", title="D5: Mongo Store", subtitle="transcripts", color="#1E293B", border_color=ACCENT_GREEN, fontsize=8)

    # Connections
    draw_arrow(ax, (2.2, 7.5), (3.2, 7.5), label="Login / Signup", label_offset=(0, 0.15))
    draw_arrow(ax, (4.3, 7.0), (4.3, 3.8), label="Store / Fetch User", label_offset=(0.6, 0))
    draw_arrow(ax, (2.2, 6.7), (3.2, 5.5), label="Choose Track", label_offset=(-0.3, -0.2))
    draw_arrow(ax, (4.3, 4.8), (4.3, 3.8))
    
    draw_arrow(ax, (5.4, 7.7), (6.8, 7.7), label="Auth Token")
    draw_arrow(ax, (7.9, 7.0), (7.9, 6.3), label="Save Text & Skills", label_offset=(0.6, 0))
    draw_arrow(ax, (9.0, 7.7), (10.4, 7.7), label="Parsed Resume")
    draw_arrow(ax, (11.5, 5.9), (11.5, 7.0), label="Role Taxonomy", label_offset=(0.6, 0))
    
    draw_arrow(ax, (2.2, 2.0), (6.8, 3.7), label="Candidate Answers", label_offset=(0, 0.15))
    draw_arrow(ax, (10.4, 4.2), (9.2, 4.2), label="Calibrated Questions", label_offset=(0, 0.15))
    draw_arrow(ax, (9.2, 3.6), (11.8, 2.2), label="Prompt & Criteria", label_offset=(0, 0.15))
    draw_arrow(ax, (11.8, 1.8), (9.2, 3.3), label="AI Scores", label_offset=(0, -0.15))
    
    draw_arrow(ax, (8.0, 3.2), (8.0, 2.3), label="Raw Responses")
    draw_arrow(ax, (6.8, 1.4), (5.4, 1.4), label="Save Session Telemetry")
    draw_arrow(ax, (9.2, 1.4), (10.4, 3.0), label="Save Transcripts")

    plt.title("SmartHire Platform — DFD Level 1 (Operational Process Decomposition)", color=TEXT_COLOR, fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    out_path = os.path.join(DIAGRAMS_DIR, "dfd_level_1.png")
    plt.savefig(out_path, dpi=300, facecolor=BG_COLOR)
    plt.close()
    print(f"Saved: {out_path}")

# ========================================================
# 3. DFD LEVEL 2 (RESUME & ATS PIPELINE)
# ========================================================
def generate_dfd_level_2_resume():
    fig, ax = plt.subplots(figsize=(13, 8), facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # Sub-processes
    draw_rounded_box(ax, (0.5, 4.5), 1.8, 1.5, "Uploads PDF / TXT file\nor edits Markdown", title="ENTITY", subtitle="Candidate", color="#0F172A", border_color=ACCENT_BLUE)
    draw_rounded_box(ax, (3.0, 5.0), 2.2, 1.4, "Validate mime type & size\nSanitize file buffer", title="3.1", subtitle="Ingest & Validate", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (6.0, 5.0), 2.2, 1.4, "pdfplumber extraction\nRegex hygiene cleaning", title="3.2", subtitle="Text Parsing", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (9.0, 5.0), 2.2, 1.4, "Match against 322 skills\nCategorize technologies", title="3.3", subtitle="Semantic Extraction", color="#1E1B4B", border_color=ACCENT_PURPLE)

    draw_rounded_box(ax, (9.0, 1.8), 2.2, 1.4, "Role competency diffing\nIdentify keyword gaps", title="4.1", subtitle="Keyword Matcher", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (6.0, 1.8), 2.2, 1.4, "Weight keywords (45%)\nConcepts & format score", title="4.2", subtitle="ATS Scorer", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (3.0, 1.8), 2.2, 1.4, "Render visual audit gauge,\nmatched/missing chips", title="4.3", subtitle="Report Generator", color="#1E1B4B", border_color=ACCENT_PURPLE)

    # Data Stores
    draw_rounded_box(ax, (6.0, 6.8), 2.2, 1.0, "SQL table: resume", title="D2: SQL Resume", color="#1E293B", border_color=ACCENT_AMBER, fontsize=8)
    draw_rounded_box(ax, (9.0, 6.8), 2.2, 1.0, "Mongo collection: skills", title="D5: Skill Taxonomy", color="#1E293B", border_color=ACCENT_GREEN, fontsize=8)
    draw_rounded_box(ax, (6.0, 0.2), 2.2, 1.0, "SQL table: ats_report", title="D7: ATS Reports", color="#1E293B", border_color=ACCENT_AMBER, fontsize=8)

    # Arrows
    draw_arrow(ax, (2.3, 5.7), (3.0, 5.7), label="Raw PDF File", label_offset=(0, 0.15))
    draw_arrow(ax, (5.2, 5.7), (6.0, 5.7), label="Clean Buffer", label_offset=(0, 0.15))
    draw_arrow(ax, (7.1, 6.4), (7.1, 6.8), label="Persist Text", label_offset=(0.6, 0))
    draw_arrow(ax, (8.2, 5.7), (9.0, 5.7), label="Raw Text", label_offset=(0, 0.15))
    draw_arrow(ax, (10.1, 6.8), (10.1, 6.4), label="Query Skills", label_offset=(0.6, 0))

    draw_arrow(ax, (10.1, 5.0), (10.1, 3.2), label="Extracted Skills List", label_offset=(0.8, 0))
    draw_arrow(ax, (9.0, 2.5), (8.2, 2.5), label="Matched & Missing", label_offset=(0, 0.15))
    draw_arrow(ax, (7.1, 1.8), (7.1, 1.2), label="Save ATS Score", label_offset=(0.6, 0))
    draw_arrow(ax, (6.0, 2.5), (5.2, 2.5), label="Normalized Score", label_offset=(0, 0.15))
    draw_arrow(ax, (3.0, 2.5), (1.4, 4.5), label="Interactive Diagnostic Report", label_offset=(-0.5, -0.3))

    plt.title("SmartHire Platform — DFD Level 2.1 (Resume Parsing & ATS Diagnostic Pipeline)", color=TEXT_COLOR, fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    out_path = os.path.join(DIAGRAMS_DIR, "dfd_level_2_resume.png")
    plt.savefig(out_path, dpi=300, facecolor=BG_COLOR)
    plt.close()
    print(f"Saved: {out_path}")

# ========================================================
# 4. DFD LEVEL 2 (ORAL EXAM & EVALUATION PIPELINE)
# ========================================================
def generate_dfd_level_2_interview():
    fig, ax = plt.subplots(figsize=(13, 8), facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # Entities
    draw_rounded_box(ax, (0.5, 4.2), 1.8, 1.6, "Selects mode, speaks answers,\nreviews final score", title="ENTITY", subtitle="Candidate", color="#0F172A", border_color=ACCENT_BLUE)
    draw_rounded_box(ax, (10.7, 4.2), 1.8, 1.6, "Evaluates SAR/IRAC reasoning,\ncode correctness", title="AI SERVICE", subtitle="LLM Evaluator", color="#0F172A", border_color=ACCENT_GREEN)

    # Sub-processes
    draw_rounded_box(ax, (3.2, 5.0), 2.2, 1.4, "Fetch role questions from Mongo\nCalibrate persona & mode", title="5.1", subtitle="Session Init", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (6.2, 5.0), 2.2, 1.4, "Web Speech API transcription\nMCQ selection registration", title="5.2", subtitle="Answer Ingestion", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (6.2, 2.2), 2.2, 1.4, "Heuristic keyword check +\nLLM rubric grading", title="5.3", subtitle="Rubric Evaluation", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (3.2, 2.2), 2.2, 1.4, "Difficulty adjustment\nFollow-up question dispatch", title="5.4", subtitle="Adaptive Branching", color="#1E1B4B", border_color=ACCENT_PURPLE)
    draw_rounded_box(ax, (3.2, 0.2), 2.2, 1.2, "Compute overall score\nGenerate SAR/IRAC dossier", title="6.1", subtitle="Telemetry Summary", color="#1E1B4B", border_color=ACCENT_PURPLE)

    # Data Stores
    draw_rounded_box(ax, (3.2, 6.8), 2.2, 1.0, "Mongo collection: questions", title="D4: Questions", color="#1E293B", border_color=ACCENT_GREEN, fontsize=8)
    draw_rounded_box(ax, (8.8, 2.2), 1.6, 1.2, "SQL: answer\nMongo: transcript", title="D3/D5: Stores", color="#1E293B", border_color=ACCENT_AMBER, fontsize=8)

    # Connections
    draw_arrow(ax, (2.3, 5.6), (3.2, 5.6), label="Start Exam Trigger", label_offset=(0, 0.15))
    draw_arrow(ax, (4.3, 6.8), (4.3, 6.4), label="Query Role Questions", label_offset=(0.8, 0))
    draw_arrow(ax, (5.4, 5.7), (6.2, 5.7), label="Dispatched Question", label_offset=(0, 0.15))
    draw_arrow(ax, (2.3, 4.6), (6.2, 4.6), label="Speech / Text Answer", label_offset=(0, 0.15))
    
    draw_arrow(ax, (7.3, 5.0), (7.3, 3.6), label="Raw Answer Text", label_offset=(0.6, 0))
    draw_arrow(ax, (8.4, 2.9), (10.7, 4.5), label="Answer + Evaluation Prompt", label_offset=(0, 0.15))
    draw_arrow(ax, (10.7, 4.2), (8.4, 2.4), label="Score + Critique", label_offset=(0, -0.15))
    draw_arrow(ax, (7.3, 2.2), (8.8, 2.2), label="Persist Answer")
    
    draw_arrow(ax, (6.2, 2.9), (5.4, 2.9), label="Candidate Score", label_offset=(0, 0.15))
    draw_arrow(ax, (4.3, 3.6), (4.3, 5.0), label="Next Follow-up Prompt", label_offset=(-0.8, 0))
    draw_arrow(ax, (4.3, 2.2), (4.3, 1.4), label="Exam Complete", label_offset=(0.6, 0))
    draw_arrow(ax, (3.2, 0.8), (1.4, 4.2), label="Final Session Report", label_offset=(-0.4, -0.4))

    plt.title("SmartHire Platform — DFD Level 2.2 (Oral Examination & Telemetry Scoring)", color=TEXT_COLOR, fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    out_path = os.path.join(DIAGRAMS_DIR, "dfd_level_2_interview.png")
    plt.savefig(out_path, dpi=300, facecolor=BG_COLOR)
    plt.close()
    print(f"Saved: {out_path}")

# ========================================================
# 5. DATABASE SCHEMA & ER DIAGRAM (ERD)
# ========================================================
def generate_database_erd():
    fig, ax = plt.subplots(figsize=(15, 10), facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Group Header Labels
    ax.text(3.5, 9.6, "RELATIONAL SQL DATABASE (SQLAlchemy / SQLite & Postgres)", color=ACCENT_BLUE, fontsize=11, fontweight='bold', ha='center', va='center')
    ax.text(11.5, 9.6, "DOCUMENT NOSQL DATABASE (MongoDB)", color=ACCENT_GREEN, fontsize=11, fontweight='bold', ha='center', va='center')

    # Dividing Line
    ax.plot([7.8, 7.8], [0.3, 9.4], color='#334155', linestyle='--', linewidth=1.5)

    # SQL Entities
    # 1. USER
    user_fields = "• id: INTEGER (PK)\n• name: VARCHAR(100)\n• email: VARCHAR(120) [UNIQUE]\n• password_hash: VARCHAR(255)\n• target_field: VARCHAR(50)\n• target_role: VARCHAR(100)\n• google_id: VARCHAR(255)\n• avatar_url: VARCHAR(500)\n• created_at: DATETIME"
    draw_rounded_box(ax, (0.5, 6.5), 3.2, 2.7, user_fields, title="TABLE: user", subtitle="Candidate Account & OAuth", color="#0F172A", border_color=ACCENT_BLUE, title_color=ACCENT_BLUE, fontsize=8)

    # 2. RESUME
    resume_fields = "• id: INTEGER (PK)\n• user_id: INTEGER (FK -> user.id)\n• file_name: VARCHAR(255)\n• extracted_text: TEXT\n• extracted_skills: JSON (List)\n• mongo_resume_id: VARCHAR(50)\n• upload_date: DATETIME"
    draw_rounded_box(ax, (0.5, 3.2), 3.2, 2.5, resume_fields, title="TABLE: resume", subtitle="Uploaded PDF Document Dossier", color="#0F172A", border_color=ACCENT_BLUE, title_color=ACCENT_BLUE, fontsize=8)

    # 3. INTERVIEW_SESSION
    session_fields = "• id: INTEGER (PK)\n• user_id: INTEGER (FK -> user.id)\n• resume_id: INTEGER (FK -> resume.id)\n• mongo_resume_id: VARCHAR(50)\n• field: VARCHAR(50)\n• role: VARCHAR(100)\n• mode: VARCHAR(20) [std/mock]\n• overall_score: FLOAT\n• created_at: DATETIME"
    draw_rounded_box(ax, (4.2, 6.2), 3.2, 3.0, session_fields, title="TABLE: interview_session", subtitle="Oral Exam Session Tracking", color="#0F172A", border_color=ACCENT_BLUE, title_color=ACCENT_BLUE, fontsize=8)

    # 4. ANSWER
    answer_fields = "• id: INTEGER (PK)\n• session_id: INT (FK -> session.id)\n• question_id: INT (FK -> question.id)\n• mongo_question_id: VARCHAR(50)\n• question_type: VARCHAR(20)\n• answer_text: TEXT\n• is_correct: BOOLEAN\n• relevance_score: FLOAT\n• clarity_score: FLOAT"
    draw_rounded_box(ax, (4.2, 2.5), 3.2, 2.8, answer_fields, title="TABLE: answer", subtitle="Itemized Question Responses", color="#0F172A", border_color=ACCENT_BLUE, title_color=ACCENT_BLUE, fontsize=8)

    # 5. ATS_REPORT
    ats_fields = "• id: INTEGER (PK)\n• resume_id: INT (FK -> resume.id)\n• mongo_resume_id: VARCHAR(50)\n• ats_score: FLOAT\n• issues_list: JSON [Type, Msg]\n• generated_at: DATETIME"
    draw_rounded_box(ax, (0.5, 0.4), 3.2, 2.2, ats_fields, title="TABLE: ats_report", subtitle="Deterministic ATS Audit", color="#0F172A", border_color=ACCENT_BLUE, title_color=ACCENT_BLUE, fontsize=8)

    # 6. QUESTION (SQL Reference)
    q_fields = "• id: INTEGER (PK)\n• role: VARCHAR(100)\n• skill_tag: VARCHAR(100)\n• question_text: TEXT\n• expected_keywords: JSON"
    draw_rounded_box(ax, (4.2, 0.4), 3.2, 1.7, q_fields, title="TABLE: question", subtitle="Relational Question Index", color="#0F172A", border_color=ACCENT_BLUE, title_color=ACCENT_BLUE, fontsize=8)

    # MongoDB Collections
    # 7. resumes (Mongo)
    mongo_resumes = "• _id: ObjectId (PK)\n• title: String\n• template_id: Number\n• contact: Object {name, email, phone}\n• summary: String\n• experience: Array [Object]\n• education: Array [Object]\n• skills: Array [Object]\n• projects: Array [Object]"
    draw_rounded_box(ax, (8.4, 6.2), 3.0, 3.0, mongo_resumes, title="COLLECTION: resumes", subtitle="Structured Markdown Dossier", color="#064E3B", border_color=ACCENT_GREEN, title_color=ACCENT_GREEN, fontsize=8)

    # 8. questions (Mongo)
    mongo_questions = "• _id: ObjectId (PK)\n• field: String [it, mgt, law]\n• role: String\n• question_type: String [mcq, long]\n• focus_dimension: String\n• question_text: String\n• options: Array [{label, text}]\n• expected_keywords: Array [String]"
    draw_rounded_box(ax, (11.7, 6.2), 3.0, 3.0, mongo_questions, title="COLLECTION: questions", subtitle="Multi-Track Question Bank", color="#064E3B", border_color=ACCENT_GREEN, title_color=ACCENT_GREEN, fontsize=8)

    # 9. skills (Mongo)
    mongo_skills = "• _id: ObjectId (PK)\n• field: String\n• role: String\n• skill_name: String\n• aliases: Array [String]\n• category: String [frontend, backend]\n• importance_weight: Number"
    draw_rounded_box(ax, (8.4, 2.5), 3.0, 2.5, mongo_skills, title="COLLECTION: skills", subtitle="322+ Semantic Skill Taxonomy", color="#064E3B", border_color=ACCENT_GREEN, title_color=ACCENT_GREEN, fontsize=8)

    # 10. transcripts (Mongo)
    mongo_transcripts = "• _id: ObjectId (PK)\n• session_id: Number (Ref)\n• timing: Object [durations, pauses]\n• verbatim_transcript: String\n• audio_flags: Object\n• evaluation_breakdown: Object"
    draw_rounded_box(ax, (11.7, 2.5), 3.0, 2.5, mongo_transcripts, title="COLLECTION: transcripts", subtitle="Verbatim Telemetry Logs", color="#064E3B", border_color=ACCENT_GREEN, title_color=ACCENT_GREEN, fontsize=8)

    # ER Cardinality Relationships (SQL)
    # user -> resume (1:N)
    draw_arrow(ax, (2.1, 6.5), (2.1, 5.7), label="1 : N", color=ACCENT_AMBER)
    # user -> session (1:N)
    draw_arrow(ax, (3.7, 7.8), (4.2, 7.8), label="1 : N", color=ACCENT_AMBER)
    # resume -> session (1:N)
    draw_arrow(ax, (3.7, 4.4), (4.2, 6.2), label="1 : N", color=ACCENT_AMBER)
    # resume -> ats_report (1:N)
    draw_arrow(ax, (2.1, 3.2), (2.1, 2.6), label="1 : N", color=ACCENT_AMBER)
    # session -> answer (1:N)
    draw_arrow(ax, (5.8, 6.2), (5.8, 5.3), label="1 : N", color=ACCENT_AMBER)
    # question -> answer (1:N)
    draw_arrow(ax, (5.8, 2.1), (5.8, 2.5), label="1 : N", color=ACCENT_AMBER)

    # Cross-Store Hybrid Links (SQL -> MongoDB ObjectId)
    # resume.mongo_resume_id -> resumes._id
    draw_arrow(ax, (3.7, 3.8), (8.4, 7.0), label="mongo_resume_id -> _id", rad=-0.2, color=ACCENT_PURPLE)
    # answer.mongo_question_id -> questions._id
    draw_arrow(ax, (7.4, 3.8), (11.7, 6.8), label="mongo_question_id -> _id", rad=-0.2, color=ACCENT_PURPLE)
    # session -> transcripts
    draw_arrow(ax, (7.4, 7.2), (11.7, 3.8), label="session_id -> ref", rad=-0.15, color=ACCENT_PURPLE)

    plt.title("SmartHire Dual-Store Architecture — Entity-Relationship Diagram (ERD)", color=TEXT_COLOR, fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    out_path = os.path.join(DIAGRAMS_DIR, "database_erd.png")
    plt.savefig(out_path, dpi=300, facecolor=BG_COLOR)
    plt.close()
    print(f"Saved: {out_path}")

if __name__ == '__main__':
    print("[Diagrams] Generating all DFD and ERD visual diagrams...")
    generate_dfd_level_0()
    generate_dfd_level_1()
    generate_dfd_level_2_resume()
    generate_dfd_level_2_interview()
    generate_database_erd()
    print("[Diagrams] All 5 architecture diagrams generated successfully!")

