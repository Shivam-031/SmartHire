import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SCREENSHOTS_DIR = os.path.join(BASE_DIR, 'docs', 'screenshots')
OUTPUT_DOCX = os.path.join(BASE_DIR, 'SmartHire_Frontend_UI_Documentation.docx')
OUTPUT_DOCX_ROOT = os.path.abspath(os.path.join(BASE_DIR, '..', 'SmartHire_Frontend_UI_Documentation.docx'))

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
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

def add_code_block(doc, title, code_text):
    # Header label
    p_hdr = doc.add_paragraph()
    p_hdr.paragraph_format.space_before = Pt(10)
    p_hdr.paragraph_format.space_after = Pt(3)
    r_hdr = p_hdr.add_run(f"Source Code: {title} (Clean & Simplified)")
    r_hdr.font.bold = True
    r_hdr.font.size = Pt(9.5)
    r_hdr.font.color.rgb = RGBColor(79, 70, 229) # Brand Indigo

    # Single-cell bordered container
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.rows[0].cells[0]
    cell.width = Inches(6.8)
    set_cell_background(cell, "0F172A") # Deep Slate Navy
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)

    # Box borders
    tblPr = tbl._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

    lines = code_text.strip().split('\n')
    for idx, line in enumerate(lines):
        if idx == 0:
            p = cell.paragraphs[0]
        else:
            p = cell.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15

        r = p.add_run(line if line else ' ')
        r.font.name = 'Consolas'
        r.font.size = Pt(8.0)

        # Syntax-inspired color coding
        trimmed = line.strip()
        if trimmed.startswith('//') or trimmed.startswith('/*') or trimmed.startswith('*'):
            r.font.color.rgb = RGBColor(148, 163, 184) # Slate-400 (Comments)
        elif any(trimmed.startswith(kw) for kw in ['import ', 'export ', 'interface ', 'type ', 'const ', 'return ']):
            r.font.color.rgb = RGBColor(147, 197, 253) # Blue-300 (Keywords)
        elif trimmed.startswith('<') or trimmed.endswith('>') or trimmed.startswith('</'):
            r.font.color.rgb = RGBColor(226, 232, 240) # Slate-200 (JSX)
        else:
            r.font.color.rgb = RGBColor(248, 250, 252) # White-Slate

def build_docx():
    print('[Docx] Initializing Word document with clean component code & UI screenshots...')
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
    # DOCUMENT COVER / TITLE
    # ----------------------------------------------------
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(10)
    p_title.paragraph_format.space_after = Pt(4)
    run_title = p_title.add_run("SmartHire AI Career Preparation Platform")
    run_title.font.size = Pt(24)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(79, 70, 229)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(12)
    run_sub = p_sub.add_run("Frontend Component Architecture, Clean Source Code & Live UI Outputs")
    run_sub.font.size = Pt(13)
    run_sub.font.color.rgb = RGBColor(100, 116, 139)

    # Metadata Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    set_table_borders(meta_table, color="E2E8F0")

    meta_data = [
        ("Platform Name", "SmartHire (Candidate AI Oral Examination & ATS Diagnostic Suite)"),
        ("Frontend Stack", "React 19, TypeScript, Tailwind CSS v4, Vite, Google Identity Services (GIS)"),
        ("Backend Services", "Flask 3.x REST API, Dual Database (SQLite / PostgreSQL + MongoDB)"),
        ("Documentation Scope", "Main Application Pages: UI Screenshots paired with Simplified Component Code"),
        ("Release Version", "Minor Project v2.4.1 — Production Build Verified")
    ]

    for i, (k, v) in enumerate(meta_data):
        row = meta_table.rows[i]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.8)
        set_cell_background(c0, "F8FAFC")
        set_cell_margins(c0, top=60, bottom=60, left=100, right=100)
        set_cell_margins(c1, top=60, bottom=60, left=100, right=100)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(k)
        r0.font.bold = True
        r0.font.size = Pt(9.5)
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(v)
        r1.font.size = Pt(9.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # ----------------------------------------------------
    # SECTION 1: SYSTEM & FRONTEND OVERVIEW
    # ----------------------------------------------------
    h1 = doc.add_heading("1. Frontend Architecture & Design Philosophy", level=1)
    h1.paragraph_format.space_before = Pt(12)
    h1.paragraph_format.space_after = Pt(6)
    for r in h1.runs:
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.font.bold = True

    p_intro = doc.add_paragraph(
        "SmartHire is built as an enterprise-grade Single Page Application (SPA) pairing React 19 and TypeScript with Vite. "
        "The interface adheres to an 'editorial worksheet' dark aesthetic—employing obsidian background surfaces (#030303), "
        "subtle frosted glass overlays, and crisp JetBrains Mono typography. "
        "Each section below provides the functional purpose, key interactive features, high-resolution desktop screenshot (1440×900), "
        "and clean, simplified React component code with complex non-essential boilerplate removed for maximum readability."
    )
    p_intro.paragraph_format.space_after = Pt(8)

    # ----------------------------------------------------
    # SECTION 2: MAIN PAGES (SCREENSHOTS + SIMPLIFIED CODE)
    # ----------------------------------------------------
    h2 = doc.add_heading("2. Main Pages: UI Outputs & Component Source Code", level=1)
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(8)
    for r in h2.runs:
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.font.bold = True

    pages = [
        {
            "num": "2.1",
            "name": "Home Page — Hero Section & AI Cockpit Overview",
            "hash": "#/ or #/home",
            "component": "LandingPage.tsx (Hero View)",
            "access": "Public Access",
            "image": "01_home_hero.png",
            "desc": (
                "The Landing Page Hero delivers a high-impact entry point featuring an interactive 3D WebGL cursor effect, "
                "live platform metrics, value proposition badges, and prominent CTA buttons ('Start Free Assessment', 'Explore Tracks'). "
                "It introduces candidates to SmartHire's multi-track oral examination and resume diagnostic workflows."
            ),
            "features": [
                "Interactive WebGL 3D Tubes cursor background canvas.",
                "Real-time authentication detection showing active candidate workspace pill.",
                "Direct CTA routing into candidate registration or the Stage 01 Field selection pipeline.",
                "Glassmorphic sticky navigation bar with quick links to Career Tracks, AI Cockpit, and ATS Scanner."
            ],
            "code_title": "LandingPage.tsx (Hero & Header Section)",
            "code": """import React from 'react';
import { useAuth } from '../context/AuthContext';
import { type DocketStep } from './AppLayout';

interface LandingPageProps {
  onNavigate: (step: DocketStep) => void;
}

export const LandingPageHero: React.FC<LandingPageProps> = ({ onNavigate }) => {
  const { user, isAuthenticated, logout } = useAuth();

  return (
    <div className="min-h-screen bg-[#030303] text-white">
      {/* Top Glassmorphic Navigation Bar */}
      <header className="flex items-center justify-between px-6 py-4 border-b border-white/10 backdrop-blur-md">
        <div className="flex items-center gap-2 font-bold text-lg">
          <span className="w-2.5 h-2.5 rounded-full bg-cyan-400 animate-pulse" />
          <span>SmartHire // Prep</span>
        </div>

        <div className="flex items-center gap-3">
          {isAuthenticated ? (
            <div className="flex items-center gap-2">
              <button onClick={() => onNavigate('field_select')} className="px-3.5 py-1.5 text-xs font-semibold bg-white/10 rounded-full">
                Workspace ({user?.name?.split(' ')[0] || 'Candidate'})
              </button>
              <button onClick={() => logout()} className="text-xs text-gray-400 hover:text-white">
                Logout
              </button>
            </div>
          ) : (
            <div className="flex items-center gap-2">
              <button onClick={() => onNavigate('login')} className="text-xs text-gray-400 hover:text-white">
                Sign In
              </button>
              <button onClick={() => onNavigate('signup')} className="btn-gradient-primary px-4 py-1.5 text-xs font-semibold rounded-full">
                Get Started →
              </button>
            </div>
          )}
        </div>
      </header>

      {/* Hero Headline & Interactive CTA */}
      <section className="max-w-4xl mx-auto text-center pt-24 pb-16 px-4">
        <div className="inline-flex items-center gap-2 px-3.5 py-1 rounded-full text-xs text-gray-400 bg-white/5 border border-white/10 mb-6">
          <span>AI Examination & Heuristic ATS Diagnostics</span>
        </div>
        <h1 className="text-5xl font-extrabold tracking-tight leading-tight mb-4">
          Master Your Next <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 via-indigo-400 to-cyan-400">Technical Interview</span>
        </h1>
        <p className="text-sm text-gray-400 max-w-xl mx-auto mb-8">
          Calibrate candidate rubrics, audit resumes against Tier-1 ATS filters, and practice structured oral examination questions.
        </p>
        <div className="flex justify-center gap-4">
          <button onClick={() => onNavigate(isAuthenticated ? 'field_select' : 'signup')} className="btn-primary px-6 py-3 rounded-xl font-semibold">
            Start Free Assessment →
          </button>
          <a href="#tracks" className="px-6 py-3 bg-white/5 border border-white/10 rounded-xl hover:bg-white/10 text-sm">
            Explore Career Tracks
          </a>
        </div>
      </section>
    </div>
  );
};"""
        },
        {
            "num": "2.2",
            "name": "Home Page — Career Tracks & System Showcase",
            "hash": "#/ (#tracks section)",
            "component": "LandingPage.tsx (Tracks Section)",
            "access": "Public Access",
            "image": "02_home_tracks.png",
            "desc": (
                "The Career Tracks section breaks down the three primary assessment tracks: Information Technology, "
                "Management & Leadership, and Legal & Regulatory. Each discipline displays its custom evaluation dimensions "
                "and rubric weights (SAR Framework, IRAC Legal Reasoning, and Code Correctness)."
            ),
            "features": [
                "Bento track cards with ambient domain color flares (Blue for IT, Violet for Management, Teal for Law).",
                "Evaluation weight transparency (e.g. 45% Keywords, 35% Concepts, 20% Communication).",
                "Fast-track button pre-selecting discipline and routing candidate into the examination docket.",
                "Live ATS sample preview tabs showing realistic parsing benchmarks."
            ],
            "code_title": "LandingPage.tsx (Career Tracks Showcase)",
            "code": """import React from 'react';

interface TrackItem {
  id: string;
  code: string;
  title: string;
  description: string;
  rubric: string;
}

export const CareerTracksShowcase: React.FC<{ onSelectTrack: (field: string) => void }> = ({ onSelectTrack }) => {
  const tracks: TrackItem[] = [
    {
      id: 'it',
      code: 'TRACK-IT-01',
      title: 'Information Technology',
      description: 'Software engineering, algorithmic complexity, distributed systems, and cloud infrastructure.',
      rubric: 'Keywords (45%) · Concepts (35%) · Clarity (20%)'
    },
    {
      id: 'management',
      code: 'TRACK-MGT-02',
      title: 'Management & Strategy',
      description: 'Strategic roadmapping, cross-functional diplomacy, OKR delivery, and executive communications.',
      rubric: 'SAR Structure (40%) · Clarity (35%) · Relevance (25%)'
    },
    {
      id: 'law',
      code: 'TRACK-LAW-03',
      title: 'Legal & Regulatory',
      description: 'Commercial contract governance, statutory analysis, compliance audits, and legal risk controls.',
      rubric: 'IRAC Structure (45%) · Legal Terms (35%) · Precision (20%)'
    }
  ];

  return (
    <section id="tracks" className="max-w-6xl mx-auto py-16 px-4">
      <div className="text-center mb-12">
        <span className="text-xs uppercase font-mono text-indigo-400">Curated Discipline Rubrics</span>
        <h2 className="text-3xl font-bold text-white mt-1">Select Your Career Specialization</h2>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {tracks.map((track) => (
          <div key={track.id} className="p-6 rounded-2xl bg-white/[0.02] border border-white/10 hover:border-indigo-500/50 transition-all flex flex-col justify-between">
            <div>
              <span className="text-[10px] font-mono text-cyan-400">{track.code}</span>
              <h3 className="text-lg font-bold text-white mt-1 mb-2">{track.title}</h3>
              <p className="text-xs text-gray-400 leading-relaxed mb-4">{track.description}</p>
            </div>
            <div>
              <div className="p-2.5 bg-black/40 rounded-xl text-[11px] font-mono text-gray-300 border border-white/5 mb-4">
                <strong>Rubric:</strong> {track.rubric}
              </div>
              <button onClick={() => onSelectTrack(track.id)} className="w-full py-2 text-xs font-semibold btn-gradient-primary rounded-xl">
                Calibrate {track.title} →
              </button>
            </div>
          </div>
        ))}
      </div>
    </section>
  );
};"""
        },
        {
            "num": "2.3",
            "name": "Candidate Authentication & Google Sign-In",
            "hash": "#/login and #/signup",
            "component": "AuthScreen.tsx",
            "access": "Public Access",
            "image": "03_auth_login.png",
            "desc": (
                "The Candidate Authentication Screen manages secure candidate sessions. It provides one-click Google Sign-In "
                "via Google Identity Services (GIS) OAuth 2.0 alongside traditional email/password credentials. Upon authentication, "
                "the candidate is automatically redirected directly to the Stage 01 Field Track Selection screen."
            ),
            "features": [
                "Official Google Sign-In button with Google Identity Services cryptographic token validation.",
                "Seamless tab switching between Candidate Sign In and Candidate Registration modes.",
                "Target Discipline and Role selection fields during registration for instant profile calibration.",
                "Synchronous JWT token storage with reactive redirect to Stage 01 (#/fields)."
            ],
            "code_title": "AuthScreen.tsx (OAuth & Credentials Handler)",
            "code": """import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';

interface AuthScreenProps {
  initialMode?: 'login' | 'signup';
  onSuccess?: () => void;
}

export const AuthScreen: React.FC<AuthScreenProps> = ({ initialMode = 'login', onSuccess }) => {
  const { isAuthenticated, login, signup, loginWithGoogle } = useAuth();
  const [mode, setMode] = useState<'login' | 'signup'>(initialMode);
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Auto-redirect to Field Selection when authentication is confirmed
  useEffect(() => {
    if (isAuthenticated) onSuccess?.();
  }, [isAuthenticated, onSuccess]);

  // Google OAuth Credential Handler
  const handleGoogleCredential = async (credential: string) => {
    setLoading(true);
    setError(null);
    const res = await loginWithGoogle(credential);
    setLoading(false);
    if (res.success) {
      onSuccess?.(); // Directs to Stage 01 (#/fields)
    } else {
      setError(res.error || 'Google authentication failed.');
    }
  };

  // Form Submit Handler
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    const res = mode === 'signup'
      ? await signup(name, email, password)
      : await login(email, password);
    setLoading(false);
    if (res.success) {
      onSuccess?.();
    } else {
      setError(res.error || 'Authentication failure.');
    }
  };

  return (
    <div className="max-w-md mx-auto my-8 p-8 rounded-3xl bg-[#141313] border border-white/10 shadow-2xl">
      <h1 className="text-2xl font-bold text-white text-center mb-2">
        {mode === 'login' ? 'Candidate Sign In' : 'Candidate Registration'}
      </h1>
      <p className="text-xs text-gray-400 text-center mb-6">
        Sign in to access your interview telemetry, rubrics, and ATS diagnostic suite.
      </p>

      {/* Mode Switcher */}
      <div className="flex bg-white/5 p-1 rounded-xl mb-6">
        <button onClick={() => setMode('login')} className={`flex-1 py-1.5 text-xs rounded-lg ${mode === 'login' ? 'bg-indigo-600 text-white' : 'text-gray-400'}`}>
          Sign In
        </button>
        <button onClick={() => setMode('signup')} className={`flex-1 py-1.5 text-xs rounded-lg ${mode === 'signup' ? 'bg-indigo-600 text-white' : 'text-gray-400'}`}>
          Create Account
        </button>
      </div>

      {error && <div className="p-3 mb-4 text-xs text-red-400 bg-red-500/10 rounded-xl border border-red-500/30">{error}</div>}

      {/* Google Sign-In Button Container */}
      <div id="google-signin-btn" className="flex justify-center mb-6" />

      {/* Email / Password Form */}
      <form onSubmit={handleSubmit} className="space-y-3.5 text-xs">
        {mode === 'signup' && (
          <input type="text" placeholder="Full Name" required value={name} onChange={e => setName(e.target.value)} className="w-full bg-black/40 border border-white/10 rounded-xl p-2.5 text-white" />
        )}
        <input type="email" placeholder="candidate@example.com" required value={email} onChange={e => setEmail(e.target.value)} className="w-full bg-black/40 border border-white/10 rounded-xl p-2.5 text-white" />
        <input type="password" placeholder="Password (min 6 characters)" required value={password} onChange={e => setPassword(e.target.value)} className="w-full bg-black/40 border border-white/10 rounded-xl p-2.5 text-white" />
        <button type="submit" disabled={loading} className="w-full py-2.5 btn-gradient-primary rounded-xl font-semibold text-white">
          {loading ? 'Authenticating...' : mode === 'login' ? 'Sign In' : 'Create Candidate Account'}
        </button>
      </form>
    </div>
  );
};"""
        },
        {
            "num": "2.4",
            "name": "Stage 01: Field & Discipline Track Selection",
            "hash": "#/fields",
            "component": "FieldSelect.tsx",
            "access": "Protected (Candidate Authenticated)",
            "image": "04_field_select.png",
            "desc": (
                "The Field Selection Screen is the primary entry point into the candidate assessment pipeline. Candidates select "
                "between Information Technology, Management & Leadership, or Law & Governance. The chosen track dynamically "
                "configures the candidate's interview question bank, ATS keyword matcher, and rubric weights."
            ),
            "features": [
                "Interactive radio selection cards with active domain glowing borders.",
                "Real-time display of discipline badge codes (TRACK-IT-01, TRACK-MGT-02, TRACK-LAW-03).",
                "Specialization tag pills (Backend, Frontend, DevOps, Cloud for IT).",
                "Action bar with forward progression to Step 02: Role Specification."
            ],
            "code_title": "FieldSelect.tsx (Discipline Calibration Component)",
            "code": """import React from 'react';

interface FieldItem {
  id: string;
  badge: string;
  title: string;
  description: string;
  specializations: string;
}

interface FieldSelectProps {
  selectedField: string;
  onSelectField: (field: string) => void;
  onProceedToRole: () => void;
}

export const FieldSelect: React.FC<FieldSelectProps> = ({ selectedField, onSelectField, onProceedToRole }) => {
  const fields: FieldItem[] = [
    {
      id: 'it',
      badge: 'TRACK 01 // SYSTEMS',
      title: 'Information Technology',
      description: 'System design, distributed architectures, algorithms, and cloud infrastructure.',
      specializations: 'Backend · Frontend · DevOps · Data · Cloud'
    },
    {
      id: 'management',
      badge: 'TRACK 02 // STRATEGY',
      title: 'Management & Leadership',
      description: 'Product strategy frameworks, cross-functional roadmapping, P&L governance, and OKRs.',
      specializations: 'Product · Operations · Growth · Strategy'
    },
    {
      id: 'law',
      badge: 'TRACK 03 // GOVERNANCE',
      title: 'Law & Corporate Counsel',
      description: 'Commercial contract drafting, M&A due diligence, regulatory compliance, and risk controls.',
      specializations: 'Contracts · Compliance · M&A · Corporate'
    }
  ];

  return (
    <div className="max-w-5xl mx-auto py-6">
      {/* Step Indicator */}
      <div className="flex flex-col items-center text-center mb-8">
        <span className="text-[11px] font-mono uppercase text-cyan-400 font-semibold mb-2">Step 1 of 6 // Discipline Track</span>
        <h1 className="text-3xl sm:text-4xl font-bold text-white tracking-tight">Which field are you preparing for?</h1>
        <p className="text-xs text-gray-400 max-w-lg mt-2">
          Your oral exam simulation and resume evaluation will be dynamically calibrated around this selection.
        </p>
      </div>

      {/* Field Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
        {fields.map((f) => {
          const isSelected = selectedField === f.id;
          return (
            <div
              key={f.id}
              onClick={() => onSelectField(f.id)}
              className={`p-6 rounded-3xl cursor-pointer border transition-all ${
                isSelected
                  ? 'bg-white/10 border-indigo-500 shadow-[0_0_25px_rgba(99,102,241,0.35)] scale-[1.02]'
                  : 'bg-white/[0.02] border-white/10 hover:border-white/20'
              }`}
            >
              <span className="text-[10px] font-mono text-cyan-400 uppercase">{f.badge}</span>
              <h3 className="text-lg font-bold text-white mt-1 mb-2">{f.title}</h3>
              <p className="text-xs text-gray-400 mb-4">{f.description}</p>
              <div className="pt-3 border-t border-white/10 text-[11px] text-gray-300 font-mono">
                {f.specializations}
              </div>
            </div>
          );
        })}
      </div>

      {/* Action Footer */}
      <div className="flex justify-end mt-8">
        <button onClick={onProceedToRole} className="btn-gradient-primary px-8 py-3 text-xs font-semibold rounded-xl">
          Confirm Track & Select Role →
        </button>
      </div>
    </div>
  );
};"""
        },
        {
            "num": "2.5",
            "name": "Stage 02: Role Specification & Skill Calibration",
            "hash": "#/roles",
            "component": "RoleSelect.tsx",
            "access": "Protected (Candidate Authenticated)",
            "image": "05_role_select.png",
            "desc": (
                "The Role Specification Screen refines the assessment to a specific target position within the candidate's chosen discipline. "
                "For IT, roles include Frontend Developer, Backend Developer, Full Stack Engineer, Data Scientist, and DevOps Engineer. "
                "Each role tile presents seniority level indicators, scenario counts, and prerequisite skill tags."
            ),
            "features": [
                "Discipline-calibrated role cards dynamically mapped from the backend API (/api/fields).",
                "Seniority level indicators (Mid-Senior, Senior, Staff/Director).",
                "Competency skill tags (e.g. React, TypeScript, Next.js, Tailwind, Performance for Frontend).",
                "Forward navigation to Stage 03 Resume Dossier and back navigation to Stage 01."
            ],
            "code_title": "RoleSelect.tsx (Role Specification Component)",
            "code": """import React from 'react';

interface RoleItem {
  id: string;
  title: string;
  badge: string;
  scenarios: string;
  tags: string[];
}

interface RoleSelectProps {
  selectedField?: string;
  selectedRole?: string;
  onConfirmRole: (role: string) => void;
  onBackToField?: () => void;
}

export const RoleSelect: React.FC<RoleSelectProps> = ({ selectedField = 'it', selectedRole, onConfirmRole, onBackToField }) => {
  const roles: RoleItem[] = [
    { id: 'frontend', title: 'Frontend Developer', badge: 'UI Engineering & Web Apps', scenarios: '135+ Scenarios', tags: ['React', 'TypeScript', 'Tailwind', 'Performance'] },
    { id: 'backend', title: 'Backend Developer', badge: 'Distributed Systems & APIs', scenarios: '140+ Scenarios', tags: ['Python', 'SQL', 'Docker', 'System Design'] },
    { id: 'fullstack', title: 'Full Stack Engineer', badge: 'Cloud Native & Architecture', scenarios: '150+ Scenarios', tags: ['React', 'Node.js', 'PostgreSQL', 'CI/CD'] },
    { id: 'devops', title: 'DevOps Engineer', badge: 'CI/CD Pipelines & Cloud Infra', scenarios: '110+ Scenarios', tags: ['Kubernetes', 'Docker', 'Terraform', 'AWS/GCP'] },
    { id: 'data', title: 'Data Scientist', badge: 'ML Pipelines & Statistics', scenarios: '95+ Scenarios', tags: ['Python', 'Pandas', 'Scikit', 'ML Models'] },
  ];

  return (
    <div className="max-w-5xl mx-auto py-6">
      <div className="flex items-center justify-between mb-6">
        <button onClick={onBackToField} className="text-xs text-gray-400 hover:text-white flex items-center gap-1">
          ← Change Field Track
        </button>
        <span className="text-xs font-mono text-cyan-400 uppercase">Track: {selectedField.toUpperCase()} // Step 2 of 6</span>
      </div>

      <h1 className="text-3xl font-bold text-white mb-2">Select Your Target Role</h1>
      <p className="text-xs text-gray-400 mb-6">Choose the specific technical role for calibrated rubrics and questions.</p>

      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-5">
        {roles.map((r) => {
          const isSelected = selectedRole === r.title;
          return (
            <div
              key={r.id}
              onClick={() => onConfirmRole(r.title)}
              className={`p-5 rounded-2xl border cursor-pointer transition-all ${
                isSelected
                  ? 'bg-indigo-600/20 border-indigo-500 shadow-lg scale-[1.02]'
                  : 'bg-white/[0.02] border-white/10 hover:border-white/20'
              }`}
            >
              <div className="flex justify-between items-center mb-1">
                <span className="text-[10px] font-mono text-cyan-400 uppercase">{r.scenarios}</span>
                {isSelected && <span className="text-[10px] text-emerald-400 font-bold">ACTIVE</span>}
              </div>
              <h3 className="text-base font-bold text-white mb-1">{r.title}</h3>
              <p className="text-[11px] text-gray-400 mb-3">{r.badge}</p>
              <div className="flex flex-wrap gap-1.5 pt-2 border-t border-white/5">
                {r.tags.map(t => <span key={t} className="px-2 py-0.5 text-[10px] bg-white/5 text-gray-300 rounded-md">{t}</span>)}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};"""
        },
        {
            "num": "2.6",
            "name": "Stage 03A: Candidate Resume Dossier (Upload & Extraction)",
            "hash": "#/resume",
            "component": "ResumeUpload.tsx",
            "access": "Protected (Candidate Authenticated)",
            "image": "06_resume_upload.png",
            "desc": (
                "The Resume Dossier Hub enables candidates to upload existing resumes in PDF or plain text formats. "
                "SmartHire's backend parser performs semantic skill extraction, detects structural sections (Experience, "
                "Education, Projects), and prepares candidate credentials for the ATS Compatibility diagnostic."
            ),
            "features": [
                "Drag-and-drop resume upload zone with file type validation (.pdf, .txt, up to 5MB).",
                "Instant parsing feedback displaying extracted candidate competencies and detected word count.",
                "Sub-tabs for quick navigation between File Upload, In-App Resume Editor, and Template Picker.",
                "Direct CTA buttons to 'Run ATS Audit' or 'Begin Oral Examination'."
            ],
            "code_title": "ResumeUpload.tsx (Resume Upload & Parsing Component)",
            "code": """import React, { useState } from 'react';
import { buildApiUrl } from '../config/api';

interface ResumeUploadProps {
  onUploadSuccess?: (resumeId: number) => void;
  onATSCheckRequested?: () => void;
}

export const ResumeUpload: React.FC<ResumeUploadProps> = ({ onUploadSuccess, onATSCheckRequested }) => {
  const [file, setFile] = useState<File | null>(null);
  const [uploading, setUploading] = useState(false);
  const [extractedSkills, setExtractedSkills] = useState<string[]>([]);
  const [uploadedResumeId, setUploadedResumeId] = useState<number | null>(null);

  const handleFileUpload = async () => {
    if (!file) return;
    setUploading(true);

    const formData = new FormData();
    formData.append('file', file);

    const token = localStorage.getItem('token') || localStorage.getItem('smarthire_token');
    const res = await fetch(buildApiUrl('/api/resume/upload'), {
      method: 'POST',
      headers: { ...(token ? { Authorization: `Bearer ${token}` } : {}) },
      body: formData,
    });

    const data = await res.json();
    setUploading(false);

    if (res.ok) {
      setUploadedResumeId(data.resume_id);
      setExtractedSkills(data.extracted_skills || []);
      onUploadSuccess?.(data.resume_id);
    }
  };

  return (
    <div className="max-w-3xl mx-auto p-7 rounded-3xl bg-[#141313] border border-white/10 shadow-2xl">
      <h2 className="text-xl font-bold text-white mb-1">Candidate Resume Dossier</h2>
      <p className="text-xs text-gray-400 mb-6">Upload your resume to extract skills and run ATS diagnostic checks.</p>

      {/* Drag & Drop Zone */}
      <div className="border-2 border-dashed border-white/20 rounded-2xl p-8 text-center cursor-pointer hover:border-indigo-400 transition-colors">
        <input type="file" accept=".pdf,.txt" onChange={e => setFile(e.target.files?.[0] || null)} />
        <p className="text-xs text-gray-400 mt-2">Accepted formats: PDF, TXT (Maximum file size: 5MB)</p>
      </div>

      <button onClick={handleFileUpload} disabled={uploading || !file} className="w-full mt-4 py-2.5 btn-gradient-primary rounded-xl text-xs font-semibold">
        {uploading ? 'Parsing Resume & Extracting Skills...' : 'Process Resume Dossier'}
      </button>

      {/* Extracted Skills Chips */}
      {extractedSkills.length > 0 && (
        <div className="mt-6 pt-5 border-t border-white/10">
          <span className="text-[10px] font-mono uppercase text-cyan-400 block mb-2">Detected Competencies ({extractedSkills.length})</span>
          <div className="flex flex-wrap gap-2 mb-4">
            {extractedSkills.map(s => <span key={s} className="px-2.5 py-1 text-xs bg-indigo-500/20 text-indigo-300 rounded-lg">{s}</span>)}
          </div>
          <button onClick={onATSCheckRequested} className="px-5 py-2 btn-gradient-primary text-xs font-semibold rounded-xl">
            Run ATS Compatibility Audit →
          </button>
        </div>
      )}
    </div>
  );
};"""
        },
        {
            "num": "2.7",
            "name": "Stage 03B: In-App Resume Editor & Live Preview",
            "hash": "#/editor",
            "component": "ResumeEditor.tsx",
            "access": "Protected (Candidate Authenticated)",
            "image": "07_resume_editor.png",
            "desc": (
                "The In-App Resume Editor provides candidates with a split-pane authoring workspace. "
                "Candidates draft their credentials in structured Markdown on the left pane and view a live, "
                "PDF-formatted resume dossier preview on the right. Changes sync directly to the MongoDB document store."
            ),
            "features": [
                "Split-pane layout: Interactive Markdown editor on left, formatted PDF preview on right.",
                "Real-time word count calculation and automated section template insertion.",
                "Instant persistence to MongoDB document database (/api/resume/editor/save).",
                "Direct launch triggers for ATS compatibility audits and mock interview sessions."
            ],
            "code_title": "ResumeEditor.tsx (Split-Pane Resume Editor Component)",
            "code": """import React, { useState } from 'react';
import { buildApiUrl } from '../config/api';

export const ResumeEditor: React.FC<{ onSaved?: (id: string) => void }> = ({ onSaved }) => {
  const [markdown, setMarkdown] = useState<string>(
    `# Alex Chen\\n**Frontend Engineer** · San Francisco, CA · alex@example.com\\n\\n### Experience\\n- **Senior Frontend Engineer** (2023 - Present)\\n  - Built high-concurrency React 19 interfaces serving 2.4M monthly users.\\n  - Reduced initial load LCP by 42% through code-splitting and asset optimization.\\n\\n### Skills\\n- React, TypeScript, Next.js, Tailwind CSS, Vite, Jest, WebSockets`
  );
  const [saving, setSaving] = useState(false);
  const [statusMsg, setStatusMsg] = useState<string | null>(null);

  const handleSaveDossier = async () => {
    setSaving(true);
    setStatusMsg(null);
    const token = localStorage.getItem('token') || localStorage.getItem('smarthire_token');

    const res = await fetch(buildApiUrl('/api/resume/editor/save'), {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...(token ? { Authorization: `Bearer ${token}` } : {})
      },
      body: JSON.stringify({ content: markdown, title: 'Calibrated Resume' })
    });

    const data = await res.json();
    setSaving(false);

    if (res.ok) {
      setStatusMsg('Dossier saved to database.');
      onSaved?.(data.id);
    }
  };

  return (
    <div className="max-w-6xl mx-auto py-4">
      <div className="flex justify-between items-center mb-4">
        <div>
          <h2 className="text-xl font-bold text-white">In-App Resume Editor</h2>
          <p className="text-xs text-gray-400">Edit Markdown source on left, preview rendered output on right.</p>
        </div>
        <button onClick={handleSaveDossier} disabled={saving} className="px-4 py-2 btn-gradient-primary text-xs font-semibold rounded-xl">
          {saving ? 'Persisting...' : 'Save Dossier'}
        </button>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 h-[560px]">
        {/* Editor Code Pane */}
        <div className="flex flex-col bg-[#141313] border border-white/10 rounded-2xl p-4">
          <span className="text-[10px] font-mono text-cyan-400 uppercase mb-2">Markdown Dossier Source</span>
          <textarea
            value={markdown}
            onChange={e => setMarkdown(e.target.value)}
            className="flex-1 bg-black/40 text-white font-mono text-xs p-3 rounded-xl border border-white/10 focus:outline-none"
          />
        </div>

        {/* Live Document Preview Pane */}
        <div className="bg-white text-gray-900 p-8 rounded-2xl overflow-y-auto shadow-2xl font-sans text-xs">
          <div className="whitespace-pre-line leading-relaxed font-mono">
            {markdown}
          </div>
        </div>
      </div>
    </div>
  );
};"""
        },
        {
            "num": "2.8",
            "name": "Stage 05: ATS Compatibility Diagnostic Audit",
            "hash": "#/ats",
            "component": "ATSReport.tsx",
            "access": "Protected (Candidate Authenticated)",
            "image": "08_ats_report.png",
            "desc": (
                "The ATS Compatibility Diagnostic Report provides candidates with a heuristic evaluation of their resume "
                "against target role requirements. It calculates a compatibility percentage score, identifies keyword matches, "
                "and highlights critical missing skills needed to pass corporate screening algorithms."
            ),
            "features": [
                "Radial compatibility score gauge with color-coded qualification status.",
                "Matched Skills cloud with green validation checkmarks.",
                "Actionable Missing Keywords list highlighting high-priority domain skills to include.",
                "Formatting diagnostics verifying document hierarchy, contact details, and bullet structure."
            ],
            "code_title": "ATSReport.tsx (ATS Diagnostic & Scoring Component)",
            "code": """import React, { useState, useEffect } from 'react';
import { buildApiUrl } from '../config/api';

interface ATSReportProps {
  resumeId?: number | null;
  targetRole?: string;
  onClose: () => void;
}

export const ATSReport: React.FC<ATSReportProps> = ({ resumeId, targetRole = 'Frontend Developer', onClose }) => {
  const [score, setScore] = useState<number>(88);
  const [matchedKeywords, setMatchedKeywords] = useState<string[]>(['React', 'TypeScript', 'Tailwind', 'CSS', 'APIs']);
  const [missingKeywords, setMissingKeywords] = useState<string[]>(['GraphQL', 'CI/CD Pipelines', 'Jest Testing', 'Docker']);

  useEffect(() => {
    const fetchATSCheck = async () => {
      const token = localStorage.getItem('token') || localStorage.getItem('smarthire_token');
      const res = await fetch(buildApiUrl('/api/ats/check'), {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          ...(token ? { Authorization: `Bearer ${token}` } : {})
        },
        body: JSON.stringify({ resume_id: resumeId, target_role: targetRole })
      });
      const data = await res.json();
      if (res.ok && data.ats_score !== undefined) {
        setScore(data.ats_score);
        if (data.matched_keywords) setMatchedKeywords(data.matched_keywords);
        if (data.missing_keywords) setMissingKeywords(data.missing_keywords);
      }
    };
    fetchATSCheck();
  }, [resumeId, targetRole]);

  return (
    <div className="max-w-4xl mx-auto p-7 rounded-3xl bg-[#141313] border border-white/10 shadow-2xl">
      <div className="flex items-center justify-between pb-4 border-b border-white/10 mb-6">
        <div>
          <span className="text-[10px] font-mono text-cyan-400 uppercase">Stage 05 // ATS Diagnostic</span>
          <h2 className="text-2xl font-bold text-white">ATS Compatibility Audit</h2>
          <p className="text-xs text-gray-400">Calibrated for role: <strong className="text-white">{targetRole}</strong></p>
        </div>
        <div className="flex items-center gap-3">
          <div className="text-3xl font-extrabold text-emerald-400 font-mono">{score}%</div>
          <button onClick={onClose} className="text-xs text-gray-400 hover:text-white">✕ Close</button>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Matched Keywords */}
        <div className="p-4 bg-white/[0.02] border border-white/5 rounded-2xl">
          <h4 className="text-xs font-mono text-emerald-400 uppercase mb-3">✓ Matched Keywords ({matchedKeywords.length})</h4>
          <div className="flex flex-wrap gap-2">
            {matchedKeywords.map(k => <span key={k} className="px-2.5 py-1 text-xs bg-emerald-500/10 text-emerald-300 rounded-lg">✓ {k}</span>)}
          </div>
        </div>

        {/* Missing Keywords */}
        <div className="p-4 bg-white/[0.02] border border-white/5 rounded-2xl">
          <h4 className="text-xs font-mono text-rose-400 uppercase mb-3">! High-Priority Missing Keywords ({missingKeywords.length})</h4>
          <div className="flex flex-wrap gap-2">
            {missingKeywords.map(k => <span key={k} className="px-2.5 py-1 text-xs bg-rose-500/10 text-rose-300 rounded-lg">+ {k}</span>)}
          </div>
        </div>
      </div>
    </div>
  );
};"""
        },
        {
            "num": "2.9",
            "name": "Stage 04: Oral Examination & Mock Interview Preparation",
            "hash": "#/interview",
            "component": "InterviewQA.tsx",
            "access": "Protected (Candidate Authenticated)",
            "image": "09_interview_stage.png",
            "desc": (
                "The Oral Examination Stage prepares and conducts the candidate's simulation. Candidates select between Standard "
                "Mode (MCQs and technical prompts) or Mock Interview Mode (conversational AI interviewer persona). "
                "The pre-launch docket outlines calibration parameters and evaluation frameworks before beginning."
            ),
            "features": [
                "Calibration docket confirming target discipline and role specification.",
                "Mode selection modal (Standard Examination vs. Conversational Mock Persona).",
                "Evaluation framework reminder (Code Correctness for IT, SAR for Management, IRAC for Law).",
                "Start trigger communicating with backend session provisioning endpoint (/api/interview/start)."
            ],
            "code_title": "InterviewQA.tsx (Oral Examination Stage Component)",
            "code": """import React, { useState } from 'react';
import { buildApiUrl } from '../config/api';

interface InterviewStageProps {
  field?: string;
  role?: string;
  onStartSession: (mode: 'standard' | 'mock') => void;
}

export const InterviewStageReady: React.FC<InterviewStageProps> = ({ field = 'it', role = 'Frontend Developer', onStartSession }) => {
  const [selectedMode, setSelectedMode] = useState<'standard' | 'mock'>('mock');

  return (
    <div className="max-w-2xl mx-auto my-6 p-8 rounded-3xl bg-[#141313] border border-white/10 shadow-2xl">
      <div className="border-b border-white/10 pb-5 mb-6">
        <span className="text-[10px] font-mono uppercase text-cyan-400 font-semibold">Stage 04 // Examination Initialization</span>
        <h2 className="text-2xl font-bold text-white mt-1">Oral Examination & Mock Interview Ready</h2>
        <p className="text-xs text-gray-400 mt-1">
          Calibrated for track <strong className="text-white uppercase font-mono">{field}</strong> targeting position <strong className="text-indigo-400">{role}</strong>.
        </p>
      </div>

      {/* Mode Toggle */}
      <div className="grid grid-cols-2 gap-3 mb-6">
        <button
          onClick={() => setSelectedMode('mock')}
          className={`p-4 rounded-2xl border text-left cursor-pointer ${selectedMode === 'mock' ? 'bg-indigo-600/20 border-indigo-500' : 'bg-white/[0.02] border-white/10'}`}
        >
          <div className="font-bold text-white text-xs mb-1">Mock Interview Mode</div>
          <div className="text-[11px] text-gray-400">Conversational AI interviewer persona with dynamic follow-ups.</div>
        </button>

        <button
          onClick={() => setSelectedMode('standard')}
          className={`p-4 rounded-2xl border text-left cursor-pointer ${selectedMode === 'standard' ? 'bg-indigo-600/20 border-indigo-500' : 'bg-white/[0.02] border-white/10'}`}
        >
          <div className="font-bold text-white text-xs mb-1">Standard Exam Mode</div>
          <div className="text-[11px] text-gray-400">Timed MCQs and scripted technical questions.</div>
        </button>
      </div>

      <div className="p-4 bg-white/[0.02] border border-white/5 rounded-2xl text-xs space-y-2 mb-6">
        <div className="flex justify-between text-[11px] font-mono text-gray-400">
          <span>EXAMINATION FORMAT:</span>
          <span className="text-white">MCQ Concepts + Scripted Technical Prompts</span>
        </div>
        <div className="flex justify-between text-[11px] font-mono text-gray-400">
          <span>EVALUATION CRITERIA:</span>
          <span className="text-cyan-400">{field === 'it' ? 'Code Correctness & Keyword Precision' : 'SAR Framework & Clarity'}</span>
        </div>
      </div>

      <button onClick={() => onStartSession(selectedMode)} className="w-full py-3 btn-gradient-primary rounded-xl text-xs font-semibold text-white">
        Begin Oral Examination ({selectedMode.toUpperCase()}) →
      </button>
    </div>
  );
};"""
        }
    ]

    for p in pages:
        doc.add_page_break()

        # Section Heading
        h_page = doc.add_heading(f"{p['num']} {p['name']}", level=2)
        h_page.paragraph_format.space_before = Pt(8)
        h_page.paragraph_format.space_after = Pt(4)
        for r in h_page.runs:
            r.font.color.rgb = RGBColor(79, 70, 229)
            r.font.bold = True

        # Quick Specs Mini-Table
        spec_table = doc.add_table(rows=2, cols=2)
        spec_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        spec_table.autofit = False
        set_table_borders(spec_table, color="E2E8F0")

        specs = [
            ("URL Route / Hash:", p['hash']),
            ("Access Level:", p['access']),
            ("Component File:", p['component']),
            ("Primary Purpose:", "Pipeline Stage Calibration & Assessment")
        ]
        
        # Row 0
        c0, c1 = spec_table.rows[0].cells[0], spec_table.rows[0].cells[1]
        c0.width, c1.width = Inches(3.5), Inches(3.5)
        set_cell_background(c0, "F8FAFC")
        set_cell_background(c1, "F8FAFC")
        set_cell_margins(c0, top=50, bottom=50, left=80, right=80)
        set_cell_margins(c1, top=50, bottom=50, left=80, right=80)
        p0 = c0.paragraphs[0]
        p0.add_run(specs[0][0] + " ").bold = True
        p0.add_run(specs[0][1])
        p1 = c1.paragraphs[0]
        p1.add_run(specs[1][0] + " ").bold = True
        p1.add_run(specs[1][1])

        # Row 1
        c2, c3 = spec_table.rows[1].cells[0], spec_table.rows[1].cells[1]
        c2.width, c3.width = Inches(3.5), Inches(3.5)
        set_cell_background(c2, "F8FAFC")
        set_cell_background(c3, "F8FAFC")
        set_cell_margins(c2, top=50, bottom=50, left=80, right=80)
        set_cell_margins(c3, top=50, bottom=50, left=80, right=80)
        p2 = c2.paragraphs[0]
        p2.add_run(specs[2][0] + " ").bold = True
        p2.add_run(specs[2][1])
        p3 = c3.paragraphs[0]
        p3.add_run(specs[3][0] + " ").bold = True
        p3.add_run(specs[3][1])

        doc.add_paragraph().paragraph_format.space_after = Pt(4)

        # Description
        p_desc = doc.add_paragraph(p['desc'])
        p_desc.paragraph_format.space_after = Pt(4)

        # Key Features
        p_feat_h = doc.add_paragraph()
        p_feat_h.paragraph_format.space_after = Pt(2)
        r_feat_h = p_feat_h.add_run("Key Features & User Interface Highlights:")
        r_feat_h.bold = True
        r_feat_h.font.size = Pt(9.5)
        r_feat_h.font.color.rgb = RGBColor(51, 65, 85)

        for feat in p['features']:
            p_bullet = doc.add_paragraph(style='List Bullet')
            p_bullet.paragraph_format.space_after = Pt(1.5)
            p_bullet.paragraph_format.left_indent = Inches(0.2)
            r_bullet = p_bullet.add_run(feat)
            r_bullet.font.size = Pt(9.0)

        # UI Screenshot Image
        img_path = os.path.join(SCREENSHOTS_DIR, p['image'])
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(6)
            p_img.paragraph_format.space_after = Pt(2)
            p_img.add_run().add_picture(img_path, width=Inches(6.5))

            # Caption
            p_caption = doc.add_paragraph()
            p_caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_caption.paragraph_format.space_before = Pt(1)
            p_caption.paragraph_format.space_after = Pt(8)
            r_cap = p_caption.add_run(f"Figure {p['num']}: UI Output Screenshot — {p['name']}")
            r_cap.font.italic = True
            r_cap.font.size = Pt(8.5)
            r_cap.font.color.rgb = RGBColor(100, 116, 139)

        # Component Source Code Snippet
        add_code_block(doc, p['code_title'], p['code'])

    # ----------------------------------------------------
    # SECTION 3: TECHNICAL SUMMARY TABLE
    # ----------------------------------------------------
    doc.add_page_break()
    h3 = doc.add_heading("3. Summary of Frontend Pages & Routing Architecture", level=1)
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(8)
    for r in h3.runs:
        r.font.color.rgb = RGBColor(30, 41, 59)
        r.font.bold = True

    sum_table = doc.add_table(rows=len(pages) + 1, cols=4)
    sum_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sum_table.autofit = False
    set_table_borders(sum_table, color="CBD5E1")

    headers = ["Stage / View", "Hash Route", "Component File", "Access"]
    for j, h in enumerate(headers):
        cell = sum_table.rows[0].cells[j]
        set_cell_background(cell, "4F46E5") # Brand Indigo
        set_cell_margins(cell, top=80, bottom=80, left=90, right=90)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(h)
        r.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
        r.font.size = Pt(9.5)

    widths = [Inches(2.5), Inches(1.3), Inches(1.9), Inches(1.3)]

    for idx, p_info in enumerate(pages):
        row = sum_table.rows[idx + 1]
        bg = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
        row_vals = [p_info['name'].split('—')[0].strip(), p_info['hash'], p_info['component'], p_info['access'].split(' ')[0]]
        for j, val in enumerate(row_vals):
            cell = row.cells[j]
            cell.width = widths[j]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=90, right=90)
            p = cell.paragraphs[0]
            r = p.add_run(val)
            r.font.size = Pt(9)
            if j == 0:
                r.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(14)

    p_conclusion = doc.add_paragraph(
        "SmartHire pairs modular TypeScript React components with clean state transitions, "
        "allowing candidates to seamlessly progress from landing overview to disciplinary calibration, "
        "resume document authoring, ATS scoring, and interactive mock examination sessions."
    )
    p_conclusion.paragraph_format.space_before = Pt(8)
    p_conclusion.paragraph_format.space_after = Pt(12)

    # Save to both locations
    doc.save(OUTPUT_DOCX)
    print(f'[Docx] Generated successfully at: {OUTPUT_DOCX}')
    print(f'[Docx] File size: {os.path.getsize(OUTPUT_DOCX):,} bytes')

    try:
        doc.save(OUTPUT_DOCX_ROOT)
        print(f'[Docx] Copied to root workspace at: {OUTPUT_DOCX_ROOT}')
    except PermissionError:
        alt_root = os.path.abspath(os.path.join(BASE_DIR, '..', 'SmartHire_Frontend_UI_Documentation_Updated.docx'))
        doc.save(alt_root)
        print(f'[Docx] Root file was locked by Word. Saved updated version to: {alt_root}')

if __name__ == '__main__':
    build_docx()
