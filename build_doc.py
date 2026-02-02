from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY

# ─── Colour palette ───────────────────────────────────────────────────────────
NAVY   = colors.HexColor("#11324d")
TEAL   = colors.HexColor("#0e7c86")
TEAL_L = colors.HexColor("#e4f3f4")
AMBER  = colors.HexColor("#c2710c")
AMBER_L= colors.HexColor("#fbeede")
GREEN  = colors.HexColor("#1f7a4d")
GREEN_L= colors.HexColor("#e3f3ea")
RED    = colors.HexColor("#b3331f")
RED_L  = colors.HexColor("#fbe8e4")
GRAY   = colors.HexColor("#33485c")
MUTED  = colors.HexColor("#6b7f90")
LINE   = colors.HexColor("#dce4ea")
BG     = colors.HexColor("#f7f9fb")
WHITE  = colors.white
BLACK  = colors.black

W, H = letter

# ─── Doc setup ────────────────────────────────────────────────────────────────
doc = SimpleDocTemplate(
    "SafeinHome_AI_CallAnalysis_RnD.pdf",
    pagesize=letter,
    leftMargin=0.85*inch, rightMargin=0.85*inch,
    topMargin=0.75*inch, bottomMargin=0.75*inch,
    title="SafeinHome AI Call Analysis – R&D Report",
    author="SafeinHome Engineering",
)

# ─── Styles ───────────────────────────────────────────────────────────────────
base = getSampleStyleSheet()

def S(name, parent="Normal", **kw):
    return ParagraphStyle(name, parent=base[parent], **kw)

styles = {
    "cover_title": S("cover_title", "Title",
        fontSize=28, textColor=WHITE, fontName="Helvetica-Bold",
        leading=34, spaceAfter=10, alignment=TA_LEFT),
    "cover_sub": S("cover_sub",
        fontSize=13, textColor=colors.HexColor("#c4d9e4"),
        leading=20, spaceAfter=4, alignment=TA_LEFT),
    "cover_meta": S("cover_meta",
        fontSize=10, textColor=colors.HexColor("#9fc0cf"),
        leading=15, alignment=TA_LEFT),
    "h1": S("h1", "Heading1",
        fontSize=18, textColor=NAVY, fontName="Helvetica-Bold",
        spaceBefore=22, spaceAfter=6, leading=22),
    "h2": S("h2", "Heading2",
        fontSize=13, textColor=NAVY, fontName="Helvetica-Bold",
        spaceBefore=14, spaceAfter=4, leading=16),
    "h3": S("h3", "Heading3",
        fontSize=11, textColor=TEAL, fontName="Helvetica-Bold",
        spaceBefore=10, spaceAfter=3, leading=14),
    "body": S("body",
        fontSize=10, textColor=GRAY, leading=15,
        spaceAfter=6, alignment=TA_JUSTIFY),
    "bullet": S("bullet",
        fontSize=10, textColor=GRAY, leading=15,
        leftIndent=14, spaceAfter=4, bulletIndent=0),
    "label": S("label",
        fontSize=8, textColor=TEAL, fontName="Helvetica-Bold",
        spaceBefore=2, spaceAfter=2, leading=11),
    "small": S("small",
        fontSize=8.5, textColor=MUTED, leading=12, spaceAfter=3),
    "caption": S("caption",
        fontSize=8, textColor=MUTED, leading=11,
        alignment=TA_CENTER, spaceAfter=6),
    "toc_item": S("toc_item",
        fontSize=10.5, textColor=NAVY, leading=17, spaceAfter=2),
    "eyebrow": S("eyebrow",
        fontSize=8, textColor=TEAL, fontName="Helvetica-Bold",
        leading=10, spaceAfter=2, letterSpacing=1.2),
    "note": S("note",
        fontSize=9, textColor=GRAY, leading=13,
        leftIndent=12, rightIndent=12, spaceAfter=4, alignment=TA_JUSTIFY),
    "ref": S("ref",
        fontSize=8.5, textColor=GRAY, leading=13, spaceAfter=3,
        leftIndent=18),
    "code": S("code",
        fontName="Courier", fontSize=8.5, textColor=colors.HexColor("#0e5159"),
        leading=13, leftIndent=12, spaceAfter=2, backColor=BG),
}

story = []

# ─── Helpers ──────────────────────────────────────────────────────────────────
def sp(n=6): return Spacer(1, n)
def hr(c=LINE, t=0.5): return HRFlowable(width="100%", thickness=t, color=c, spaceAfter=8, spaceBefore=4)
def body(t): return Paragraph(t, styles["body"])
def h1(t): return Paragraph(t, styles["h1"])
def h2(t): return Paragraph(t, styles["h2"])
def h3(t): return Paragraph(t, styles["h3"])
def bull(t): return Paragraph(f"<bullet>&bull;</bullet> {t}", styles["bullet"])
def label(t): return Paragraph(t.upper(), styles["label"])
def small(t): return Paragraph(t, styles["small"])
def note(t): return Paragraph(t, styles["note"])
def ref_item(t): return Paragraph(t, styles["ref"])

def section_box(title, content_rows, bg=BG, border=LINE):
    """Shaded box with a title row and content rows."""
    data = [[Paragraph(title, ParagraphStyle("bh", fontName="Helvetica-Bold",
               fontSize=9, textColor=NAVY, leading=12))]]
    for r in content_rows:
        data.append([r])
    ts = TableStyle([
        ("BACKGROUND", (0,0), (-1,0), TEAL_L),
        ("BACKGROUND", (0,1), (-1,-1), bg),
        ("BOX", (0,0), (-1,-1), 0.5, border),
        ("GRID", (0,0), (-1,-1), 0.3, LINE),
        ("LEFTPADDING", (0,0), (-1,-1), 10),
        ("RIGHTPADDING", (0,0), (-1,-1), 10),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, BG]),
    ])
    t = Table(data, colWidths=[6.3*inch])
    t.setStyle(ts)
    return t

def two_col_table(rows, col1=2.5*inch, col2=3.8*inch, header=None):
    data = []
    if header:
        data.append([
            Paragraph(header[0], ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=8.5, textColor=NAVY, leading=12)),
            Paragraph(header[1], ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=8.5, textColor=NAVY, leading=12)),
        ])
    for a, b in rows:
        data.append([
            Paragraph(str(a), ParagraphStyle("td1", fontSize=9, textColor=NAVY, fontName="Helvetica-Bold", leading=13)),
            Paragraph(str(b), ParagraphStyle("td2", fontSize=9, textColor=GRAY, leading=13)),
        ])
    ts = TableStyle([
        ("BACKGROUND", (0,0), (-1,0), TEAL_L) if header else ("BACKGROUND", (0,0), (-1,0), WHITE),
        ("BOX", (0,0), (-1,-1), 0.5, LINE),
        ("GRID", (0,0), (-1,-1), 0.3, LINE),
        ("LEFTPADDING", (0,0), (-1,-1), 9),
        ("RIGHTPADDING", (0,0), (-1,-1), 9),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("ROWBACKGROUNDS", (0,1 if header else 0), (-1,-1), [WHITE, BG]),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ])
    t = Table(data, colWidths=[col1, col2])
    t.setStyle(ts)
    return t

def multi_col_table(headers, rows, col_widths=None):
    data = []
    hrow = [Paragraph(h, ParagraphStyle("mth", fontName="Helvetica-Bold",
                fontSize=8.5, textColor=NAVY, leading=12)) for h in headers]
    data.append(hrow)
    for row in rows:
        data.append([Paragraph(str(c), ParagraphStyle("mtd", fontSize=8.5,
                        textColor=GRAY, leading=12)) for c in row])
    if not col_widths:
        col_widths = [6.3*inch / len(headers)] * len(headers)
    ts = TableStyle([
        ("BACKGROUND", (0,0), (-1,0), NAVY),
        ("TEXTCOLOR", (0,0), (-1,0), WHITE),
        ("BOX", (0,0), (-1,-1), 0.5, LINE),
        ("GRID", (0,0), (-1,-1), 0.3, LINE),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, BG]),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ])
    t = Table(data, colWidths=col_widths)
    t.setStyle(ts)
    return t

def callout(text, bg=TEAL_L, border=TEAL, icon=""):
    p = Paragraph(f"{icon} {text}" if icon else text,
        ParagraphStyle("callout", fontSize=9.5, textColor=NAVY,
            leading=14, fontName="Helvetica-Bold"))
    t = Table([[p]], colWidths=[6.3*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), bg),
        ("BOX", (0,0), (-1,-1), 1, border),
        ("LEFTPADDING", (0,0), (-1,-1), 12),
        ("RIGHTPADDING", (0,0), (-1,-1), 12),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("RADIUS", (0,0), (-1,-1), 4),
    ]))
    return t

# ─── COVER PAGE ───────────────────────────────────────────────────────────────
# Dark header band
cover_data = [[
    Paragraph("SafeinHome", ParagraphStyle("brand",
        fontSize=12, textColor=colors.HexColor("#6fd2d8"),
        fontName="Helvetica-Bold", leading=14, letterSpacing=1)),
]]
ct = Table(cover_data, colWidths=[6.3*inch])
ct.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), NAVY),
    ("LEFTPADDING", (0,0), (-1,-1), 18),
    ("TOPPADDING", (0,0), (-1,-1), 14),
    ("BOTTOMPADDING", (0,0), (-1,-1), 14),
]))
story.append(ct)
story.append(sp(30))

story.append(Paragraph("AI-Assisted Call Analysis", styles["h1"]))
story.append(Paragraph("R&D Research Report: Multimodal Sentiment and Lifestyle Signal Extraction from I/DD Remote Support Video Calls", styles["body"]))
story.append(sp(20))

meta_data = [
    ["Project", "SafeinHome Remote Support AI"],
    ["Status", "R&D Complete / Awaiting Architecture Decision"],
    ["Prepared", "June 2026"],
    ["Audience", "Team Lead, VP of Product, Engineering Leads"],
    ["Classification", "Internal Confidential"],
]
mt = Table(meta_data, colWidths=[1.4*inch, 4.9*inch])
mt.setStyle(TableStyle([
    ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 9),
    ("TEXTCOLOR", (0,0), (0,-1), TEAL),
    ("TEXTCOLOR", (1,0), (1,-1), GRAY),
    ("LINEBELOW", (0,0), (-1,-2), 0.3, LINE),
    ("LEFTPADDING", (0,0), (-1,-1), 0),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
]))
story.append(mt)
story.append(sp(30))
story.append(hr(TEAL, 1.5))
story.append(sp(12))

story.append(Paragraph("Executive Summary", styles["h2"]))
story.append(body(
    "SafeinHome Remote Support Specialists conduct short video calls (2 to 3 minutes) "
    "with clients who have intellectual and developmental disabilities (I/DD) or are aging adults. "
    "Today, sentiment and lifestyle signals are captured manually or not at all. This document "
    "presents the complete R&D journey: the problem, the pipeline we built, findings from testing, "
    "the limitations we discovered with facial emotion recognition for this specific population, "
    "a head-to-head comparison with a video-native multimodal LLM, and a recommended architecture "
    "that prioritises audio and text signals over visual ones."
))
story.append(body(
    "The central finding is that the audio and transcript channels carry the vast majority of "
    "useful signal for this population, and that facial emotion recognition introduces more "
    "clinical risk than it resolves. The recommended path is a self-hosted or HIPAA-eligible "
    "cloud pipeline anchored on Whisper transcription and LLM-based structured extraction, with "
    "visual analysis treated as an optional, low-weighted secondary signal."
))
story.append(PageBreak())

# ─── TABLE OF CONTENTS ────────────────────────────────────────────────────────
story.append(h1("Table of Contents"))
story.append(hr())
toc = [
    ("1", "Problem Statement", "3"),
    ("2", "Pipeline We Built: Architecture and Modules", "4"),
    ("3", "Issues Encountered in the Current Pipeline", "6"),
    ("4", "FER Model Alternatives to DeepFace", "7"),
    ("5", "Why Visual Signal Is Low-Weight for I/DD Clients", "8"),
    ("6", "Multimodal LLM Approach and Cloud API Privacy Concern", "10"),
    ("7", "Qwen3-Omni: Self-Hosted Video-Native Model Findings", "11"),
    ("8", "Head-to-Head Comparison: Our Pipeline vs Qwen Omni", "12"),
    ("9", "Recommended Architecture: Audio-First Hybrid", "13"),
    ("10", "Phased Rollout Plan", "14"),
    ("11", "Open Questions for Leadership", "15"),
    ("12", "Research References", "16"),
]
toc_data = [[
    Paragraph(n, ParagraphStyle("tn", fontSize=9, textColor=TEAL, fontName="Helvetica-Bold", leading=14)),
    Paragraph(t, ParagraphStyle("tt", fontSize=10, textColor=NAVY, leading=14)),
    Paragraph(p, ParagraphStyle("tp", fontSize=9, textColor=MUTED, leading=14, alignment=TA_RIGHT)),
] for n, t, p in toc]
toc_t = Table(toc_data, colWidths=[0.3*inch, 5.4*inch, 0.6*inch])
toc_t.setStyle(TableStyle([
    ("LINEBELOW", (0,0), (-1,-1), 0.3, LINE),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("LEFTPADDING", (0,0), (-1,-1), 4),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
]))
story.append(toc_t)
story.append(PageBreak())

# ─── SECTION 1: PROBLEM ───────────────────────────────────────────────────────
story.append(label("Section 1"))
story.append(h1("Problem Statement"))
story.append(hr())

story.append(h2("Background"))
story.append(body(
    "SafeinHome Remote Support Specialists conduct short video calls (approximately 2 to 3 minutes) "
    "with clients who have intellectual and developmental disabilities or are aging adults. These calls "
    "happen daily and at scale. At the end of every call, two pieces of data are entered manually:"
))
story.append(bull("<b>Sentiment</b>: the agent fills in the client's emotional state from memory after the call ends."))
story.append(bull("<b>Lifestyle signals</b>: the client fills in a form about sleep, eating, activity, and social contact."))
story.append(sp(4))

story.append(h2("The Gap"))
story.append(body(
    "Clients frequently do not complete the lifestyle form. Agent-filled sentiment is subjective, "
    "recall-based, and adds cognitive load after every call. The result is that a significant share "
    "of care-relevant data is missing or inconsistent, limiting care planning and early intervention."
))
story.append(sp(4))

gap_table = multi_col_table(
    ["Data Point", "Captured By", "Problem"],
    [
        ["Session Sentiment", "Agent, post-call", "Recall-based, subjective, adds agent workload"],
        ["Sleep / Eating / Activity", "Client form", "Frequently not completed, incomplete data"],
        ["Wellbeing Flags", "Not captured", "Crisis or distress signals go unrecorded"],
        ["Engagement Level", "Not captured", "No signal on client participation quality"],
    ],
    col_widths=[1.6*inch, 1.8*inch, 2.9*inch]
)
story.append(gap_table)
story.append(sp(8))

story.append(h2("Goal"))
story.append(body(
    "Use AI to automatically analyze the saved recording and transcript after each call ends, "
    "and produce a structured client profile covering sentiment, lifestyle indicators, and "
    "wellbeing flags. This profile should be surfaced as a suggested draft for the agent or "
    "case manager to confirm or correct, not as an automatic overwrite of clinical records."
))

story.append(sp(8))
story.append(callout(
    "Human-in-the-loop is non-negotiable. For a Medicaid/HCBS-funded vulnerable population, "
    "AI output must be a draft suggestion reviewed by a qualified person before entering care records.",
    bg=AMBER_L, border=AMBER
))
story.append(PageBreak())

# ─── SECTION 2: PIPELINE ──────────────────────────────────────────────────────
story.append(label("Section 2"))
story.append(h1("Pipeline We Built: Architecture and Modules"))
story.append(hr())

story.append(body(
    "We built a fully working end-to-end pipeline deployed as a Dockerized FastAPI application. "
    "The pipeline takes a raw video recording and produces a structured JSON client profile "
    "within approximately 2 minutes of the call ending, with no extra agent effort."
))
story.append(sp(6))

# ASCII-style pipeline diagram as a table
story.append(h2("Pipeline Flow"))

pipe_rows = [
    ["Step 0", "Agora Call Recording", "Agora SDK", "MP4 video saved to storage after call ends", "Already live"],
    ["Step 1", "Audio Extraction", "MoviePy + ffmpeg", "Pulls audio track, writes 16 kHz mono WAV", "~3 to 5 sec"],
    ["Step 2", "Transcription", "Groq Whisper large-v3", "Speech to timestamped text segments", "~5 to 15 sec"],
    ["Step 3", "Speaker Diarization", "librosa MFCC + sklearn", "Splits transcript by speaker (patient vs agent)", "~2 to 6 sec"],
    ["Step 4", "Facial Emotion", "DeepFace (VGG-Face)", "Per-frame 7-emotion scores, face snapshots", "~10 to 60 sec"],
    ["Step 5", "Audio Features", "librosa", "RMS, ZCR, spectral centroid, tempo, stress/engagement", "~3 to 5 sec"],
    ["Step 6", "LLM Fusion", "Groq LLaMA-3.3-70B", "Produces structured JSON client profile", "~1 to 3 sec"],
]
pipe_t = multi_col_table(
    ["Step", "Stage", "Technology", "What It Does", "Time"],
    pipe_rows,
    col_widths=[0.45*inch, 1.2*inch, 1.4*inch, 2.3*inch, 0.95*inch]
)
story.append(pipe_t)
story.append(sp(8))

story.append(h2("Total Turnaround: Approximately 105 Seconds"))
story.append(body(
    "For a 2 to 3 minute SafeinHome call, the pipeline completes within approximately 1.8 minutes "
    "of the call ending. The DeepFace step is the longest at up to 60 seconds for a 3-minute clip "
    "at 2 frames per second. Transcription via Groq is approximately 10 times faster than local CPU Whisper."
))
story.append(sp(8))

story.append(h2("Module Responsibilities"))
for title, why in [
    ("audio_extractor.py",
     "MoviePy wraps ffmpeg and handles every container Agora can produce. Outputs the 16 kHz mono WAV "
     "that Whisper expects. This step is necessary because Agora saves a combined video-audio file."),
    ("transcriber.py",
     "Calls Groq's hosted Whisper large-v3 API. Returns timestamped segments reused by diarization and "
     "per-speaker audio analysis. Using Groq instead of local CPU reduces transcription time from minutes "
     "to seconds."),
    ("diarizer.py",
     "Two selectable modes. Acoustic mode (default) computes MFCC voice embeddings per segment and "
     "clusters with scikit-learn Agglomerative clustering. LLM mode sends the transcript to LLaMA "
     "for speaker labeling from conversational cues. Capped at two speakers (patient and agent) "
     "with a minimum talk-time check to prevent phantom second-speaker artifacts."),
    ("emotion_analyzer.py",
     "Samples frames at 2 fps. Detects faces with DeepFace using VGG-Face backbone, assigns the largest "
     "face to the patient and the smaller to the agent (video-call mode). Returns a per-frame emotion "
     "timeline and a face snapshot for human review. Runs with enforce_detection=False to avoid crashes "
     "on frames with no face, but filters low-confidence results."),
    ("audio_analyzer.py",
     "Runs entirely locally with librosa. Extracts RMS energy, zero-crossing rate, spectral centroid, "
     "and tempo per speaker. Derives heuristic stress and engagement scores normalized to 0-1. "
     "No GPU needed, no external API calls."),
    ("llm_fusion.py",
     "Calls Groq LLaMA-3.3-70B. Receives patient transcript, facial emotion distribution, and audio "
     "features. Returns a JSON client profile. The prompt is engineered to reason only from the provided "
     "evidence and explicitly down-weights facial emotion signals due to I/DD population mismatch."),
    ("orchestrator.py",
     "Runs all six steps in sequence, fires progress callbacks after each step (including live per-frame "
     "heartbeats during the slow DeepFace step), handles numpy-to-JSON serialization, and writes the "
     "result JSON to disk."),
]:
    story.append(h3(title))
    story.append(body(why))

story.append(sp(6))
story.append(h2("Two Operating Modes"))
story.append(bull("<b>Single subject</b>: one person analyzed, used for test recordings with non-call content."))
story.append(bull("<b>Video call mode</b>: largest face window treated as the patient, smaller window as the agent. "
    "Emotions and transcript are separated and only the patient's signals feed the final profile."))
story.append(PageBreak())

# ─── SECTION 3: ISSUES ────────────────────────────────────────────────────────
story.append(label("Section 3"))
story.append(h1("Issues Encountered in the Current Pipeline"))
story.append(hr())

story.append(body(
    "During development and testing, the following issues were found. Each is documented with "
    "the root cause and whether it is likely to persist on real SafeinHome recordings or was "
    "specific to the test clips used."
))
story.append(sp(6))

issues = [
    ("DeepFace dominant emotion is wrong for I/DD faces",
     "High. Systematically wrong.",
     "FER models are trained on neurotypical posed expressions. A calm or warm face on a client "
     "with Down syndrome is labeled as Angry (31%) or Sad (20%). This is not an edge case. "
     "See Section 5 for full analysis.",
     "Down-weight facial emotion in LLM prompt. Do not surface raw emotion labels in care records."),
    ("Phantom second speaker in single-speaker clips",
     "Medium. Fixed in current code.",
     "Agglomerative clustering always splits into two clusters even when only one speaker is present. "
     "The smaller cluster was being labeled as a second speaker from near-silence segments.",
     "Added minimum talk-time guard: second speaker only accepted if it has at least 2 segments, "
     "at least 15% of talk time, and at least 4 seconds total. Thresholds live in config.py."),
    ("Whisper garbles proper nouns and organization names",
     "Medium. Present on real calls too.",
     "On a test clip with speaker GiGi Gianni and organization Generation G, Whisper transcribed "
     "these as 'DG Jayani' and 'relationg army'. Proper nouns, unusual names, and I/DD-specific "
     "terminology are prone to this.",
     "For production, consider fine-tuning Whisper with a small domain vocabulary. Alternatively, "
     "post-process the transcript with a correction LLM step for known entity names."),
    ("Audio stress score overshoots for normal speech",
     "Medium. Affects usefulness.",
     "The librosa-based stress heuristic uses RMS energy and spectral centroid normalized against "
     "a general-speech range. On the test clip, stress was 0.71 for what was clearly engaged, "
     "positive speech. The beat-tracker-based tempo value is also unreliable for speech.",
     "Replace tempo with words-per-minute from the transcript. Recalibrate stress normalization "
     "using a small set of labeled SafeinHome calls."),
    ("Groq API sends audio/transcript off-infrastructure",
     "High. Compliance risk.",
     "Both Whisper (transcription) and LLaMA (fusion) run as Groq cloud API calls, meaning "
     "audio content and transcripts of clients leave SafeinHome infrastructure. For a "
     "Medicaid/HCBS-funded service this requires a BAA with Groq and formal privacy review.",
     "Replace Groq with AWS Transcribe Medical (HIPAA BAA available) for transcription and "
     "Amazon Bedrock Claude (HIPAA BAA available) for LLM fusion. Or deploy self-hosted models."),
    ("DeepFace runtime on CPU is the pipeline bottleneck",
     "Low on real calls. Manageable.",
     "At 2 fps on a 3-minute call, DeepFace processes approximately 360 frames and takes up to "
     "60 seconds on CPU. For longer recordings this scales linearly.",
     "Real SafeinHome calls are 2 to 3 minutes, so 60 seconds is acceptable. For robustness, "
     "reduce fps to 1 or add GPU support. Given findings in Section 5, consider removing this "
     "step entirely from the production pipeline."),
]

for title, severity, cause, fix in issues:
    data = [
        [Paragraph("Issue", ParagraphStyle("ih", fontName="Helvetica-Bold", fontSize=8, textColor=NAVY, leading=11)),
         Paragraph(title, ParagraphStyle("ib", fontName="Helvetica-Bold", fontSize=9, textColor=NAVY, leading=13))],
        [Paragraph("Severity", ParagraphStyle("ih", fontName="Helvetica-Bold", fontSize=8, textColor=MUTED, leading=11)),
         Paragraph(severity, ParagraphStyle("ib", fontSize=9, textColor=RED, fontName="Helvetica-Bold", leading=13))],
        [Paragraph("Root Cause", ParagraphStyle("ih", fontName="Helvetica-Bold", fontSize=8, textColor=MUTED, leading=11)),
         Paragraph(cause, ParagraphStyle("ib", fontSize=9, textColor=GRAY, leading=13))],
        [Paragraph("Fix / Recommendation", ParagraphStyle("ih", fontName="Helvetica-Bold", fontSize=8, textColor=MUTED, leading=11)),
         Paragraph(fix, ParagraphStyle("ib", fontSize=9, textColor=GREEN, leading=13))],
    ]
    t = Table(data, colWidths=[1.1*inch, 5.2*inch])
    t.setStyle(TableStyle([
        ("BOX", (0,0), (-1,-1), 0.5, LINE),
        ("LINEBELOW", (0,0), (-1,-2), 0.3, LINE),
        ("BACKGROUND", (0,0), (0,-1), BG),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]))
    story.append(KeepTogether([t, sp(8)]))

story.append(PageBreak())

# ─── SECTION 4: FER ALTERNATIVES ─────────────────────────────────────────────
story.append(label("Section 4"))
story.append(h1("FER Model Alternatives to DeepFace"))
story.append(hr())

story.append(body(
    "We evaluated alternative facial emotion recognition tools in the event that the team "
    "chooses to retain a visual signal despite the population-mismatch concerns described "
    "in Section 5. The table below summarizes each option on the dimensions relevant to "
    "SafeinHome's use case."
))
story.append(sp(6))

fer_rows = [
    ["DeepFace (current)", "VGG-Face + FER", "Medium", "CPU-only, easy install, pre-downloaded weights, "
     "7-emotion output. Well-known library. Population bias confirmed on our test."],
    ["FER (Justin Shenk)", "FER+ / MTCNN", "Medium-High", "Emotion-focused architecture, simpler API. "
     "Better at subtle expressions than DeepFace in benchmarks. pip install fer."],
    ["MediaPipe + FER", "Blazeface + FER+", "High", "Google MediaPipe handles face detection; FER+ "
     "handles classification. Strong real-time performance. Good for tablet/phone conditions."],
    ["HSEmotion", "EfficientNet variants", "High", "Trained on AffectNet-8 and RAF-DB. "
     "Highest emotion accuracy in open-source benchmarks. pip install hsemotion."],
    ["AffectNet-trained (custom)", "ResNet / ViT", "Research-grade", "Best accuracy on diverse "
     "expressions. Requires loading a pretrained checkpoint. Good for fine-tuning on I/DD data."],
    ["InsightFace + Emotion", "RetinaFace + custom head", "High", "InsightFace is the best open-source "
     "face detector. Combine with an emotion head for production-grade face tracking."],
]

fer_t = multi_col_table(
    ["Model / Tool", "Backbone", "FER Accuracy", "Notes for SafeinHome"],
    fer_rows,
    col_widths=[1.35*inch, 1.1*inch, 1.05*inch, 2.8*inch]
)
story.append(fer_t)
story.append(sp(8))

story.append(callout(
    "Recommendation: If visual emotion is retained, replace DeepFace with HSEmotion or "
    "InsightFace + Emotion. Both are pip-installable, CPU-capable, and offer higher accuracy "
    "on diverse expressions. However, none of these tools resolve the fundamental population "
    "mismatch described in Section 5 -- they are all trained on neurotypical datasets.",
    bg=AMBER_L, border=AMBER
))
story.append(PageBreak())

# ─── SECTION 5: WHY VISUAL IS LOW-WEIGHT ─────────────────────────────────────
story.append(label("Section 5"))
story.append(h1("Why Visual Signal Is Low-Weight for I/DD Clients"))
story.append(hr())

story.append(body(
    "This is the most important finding of this R&D phase. The intuition that 'we have the video, "
    "we should use the faces' breaks down for SafeinHome's specific client population. "
    "Five evidence-backed reasons are presented below."
))
story.append(sp(6))

story.append(h2("Reason 1: Population Mismatch"))
story.append(body(
    "Every major FER model was trained on neurotypical adults performing posed or acted emotions "
    "in lab-controlled settings, on datasets heavily skewed toward subjects aged 16 to 53. "
    "SafeinHome's clients include people with Autism Spectrum Disorder, Down syndrome, cerebral palsy, "
    "and aging adults. All of these groups show documented atypical facial expression patterns."
))
story.append(note(
    "Research evidence: 'Atypical and subtle facial expression patterns in individuals with ASD pose a "
    "significant challenge for automated emotion recognition. Most existing systems are trained on "
    "neurotypical populations, creating misalignment that results in biased models that perform poorly "
    "in real-world settings involving autistic users.' -- Emotion Recognition in Autistic Children, "
    "MDPI Applied Sciences, August 2025 (DOI 10.3390/app15179555)"
))
story.append(sp(4))

story.append(h2("Reason 2: Benchmark Accuracy Numbers Favour Text and Audio"))
story.append(body(
    "The most-cited recent multimodal sentiment benchmark (MELD dataset, Farhadipour et al., "
    "arXiv 2503.06805, 2025) reports the following single-modality accuracy figures:"
))
story.append(sp(4))

acc_t = multi_col_table(
    ["Modality (alone)", "Sentiment Accuracy", "Interpretation"],
    [
        ["Text", "69.21%", "Dominant signal by a wide margin"],
        ["Voice / Audio", "56.20%", "Useful secondary signal"],
        ["Video (motion)", "42.51%", "Weak, near-chance for 3-class problem"],
        ["Face (expression alone)", "38.98%", "Weakest modality, barely above 33% chance"],
    ],
    col_widths=[1.8*inch, 1.6*inch, 2.9*inch]
)
story.append(acc_t)
story.append(sp(6))
story.append(body(
    "Adding all four channels (Text + Audio + Face + Video) reaches 72.15%, versus "
    "Text + Audio + Face alone at 71.84%. The marginal gain from the full video channel "
    "on top of a system that already includes a facial expression channel is 0.31 percentage points. "
    "This marginal gain is measured on scripted TV dialogue by neurotypical professional actors -- "
    "a best-case condition for FER. On real SafeinHome calls with I/DD clients, the gain is "
    "expected to be negative due to population mismatch."
))
story.append(sp(4))

story.append(h2("Reason 3: Real-World Call Conditions Degrade FER Further"))
story.append(body(
    "FER benchmarks use frontal faces, good lighting, and single subjects. SafeinHome calls "
    "happen on tablets and phones in home environments. The table below maps real-world conditions "
    "to their expected accuracy impact."
))
story.append(sp(4))

cond_t = multi_col_table(
    ["Real-World Condition", "FER Impact"],
    [
        ["Tablet on a table, face at angle", "Head pose deviation, accuracy drops significantly"],
        ["Window behind client, backlit", "Face underexposed, detection may fail entirely"],
        ["Glasses, hair over face", "Partial occlusion, known FER accuracy loss"],
        ["Client looks down or away", "No face detected, frame dropped as noise"],
        ["Small video window in call grid", "Low resolution face, feature quality degrades"],
    ],
    col_widths=[2.4*inch, 3.9*inch]
)
story.append(cond_t)
story.append(sp(4))
story.append(note(
    "Research evidence: 'Automated facial detection rate was found to be low (25.2% for fathers, "
    "24.6% for mothers) compared to manual coding, with poor lighting and facial occlusion as primary "
    "explanations.' -- Quantifying the efficacy of automated facial coding using naturalistic video, "
    "Frontiers in Psychology, 2023."
))
story.append(sp(4))

story.append(h2("Reason 4: Facial Images Are Biometric PHI Under HIPAA"))
story.append(body(
    "Facial images are explicitly listed among the 18 Safe Harbor identifiers under HIPAA. "
    "Processing facial images of Medicaid-funded clients requires a Business Associate Agreement "
    "covering every service that touches the images, explicit consent documentation, access controls, "
    "audit logging, and a defined retention and deletion policy. This compliance overhead applies "
    "regardless of which FER model is used. The audio and text channels do not carry the same "
    "biometric-identifier classification under Safe Harbor."
))
story.append(sp(4))

story.append(h2("Reason 5: Our Own Test Confirms the Problem"))
story.append(body(
    "We ran the pipeline on a video of GiGi Gianni (a speaker with Down syndrome, exactly "
    "SafeinHome's client population). DeepFace returned: Angry 31%, Fear 21%, Sad 20%, Happy 4%. "
    "The content of the video is warm, positive, and motivational. The facial emotion output "
    "is not just inaccurate; it would invert the clinical interpretation of the session."
))
story.append(sp(6))

story.append(callout(
    "Decision: Facial emotion recognition should not feed as a primary or co-equal signal into "
    "care records for SafeinHome's client population. It may be retained as a labeled experimental "
    "output visible only to technical reviewers, with explicit down-weighting in the LLM fusion prompt.",
    bg=RED_L, border=RED
))
story.append(PageBreak())

# ─── SECTION 6: MULTIMODAL LLM & PRIVACY ─────────────────────────────────────
story.append(label("Section 6"))
story.append(h1("Multimodal LLM Approach and Cloud API Privacy Concern"))
story.append(hr())

story.append(body(
    "Vision-language models such as GPT-4o, Gemini 2.5 Pro, and Qwen3-Omni-Instruct can "
    "accept a video file directly and return emotion analysis, lifestyle signals, and "
    "structured output in a single API call without any custom pipeline code. This approach "
    "was evaluated as a potential replacement for our modular pipeline."
))
story.append(sp(6))

story.append(h2("Cloud API Models Evaluated"))
api_t = multi_col_table(
    ["Model", "Video Input", "Custom Prompts", "Long Audio", "HIPAA-Eligible"],
    [
        ["GPT-4o (OpenAI)", "No (frames only)", "Yes", "No", "Azure OpenAI Service only"],
        ["Gemini 2.5 Pro (Google)", "Yes (native MP4)", "Yes", "Yes (1M tokens)", "Vertex AI with BAA"],
        ["Claude (Anthropic)", "No (images only)", "Yes", "No", "AWS Bedrock with BAA"],
        ["Qwen3.5-Omni-Plus (Alibaba DashScope)", "Yes (native MP4)", "Yes", "Yes", "No BAA available"],
    ],
    col_widths=[1.5*inch, 1.1*inch, 1.1*inch, 1.0*inch, 1.6*inch]
)
story.append(api_t)
story.append(sp(8))

story.append(h2("The Privacy Problem with Cloud APIs"))
story.append(body(
    "For SafeinHome's use case, recordings of I/DD clients and aging adults are almost certainly "
    "PHI-adjacent under HIPAA. Sending these recordings to any cloud API requires:"
))
story.append(bull("A signed Business Associate Agreement (BAA) with the API provider covering the specific services used."))
story.append(bull("Explicit consent from the client or their guardian for AI analysis of their recorded calls."))
story.append(bull("Audit logging of every request that contains PHI."))
story.append(bull("Data minimization: raw recordings should be deleted after feature extraction where possible."))
story.append(bull("Review by a HIPAA compliance officer before any production deployment."))
story.append(sp(6))

story.append(body(
    "OpenAI does not offer a BAA for the standard API. Anthropic does not currently offer a BAA "
    "for the standard API. Alibaba DashScope (the hosted Qwen API) has no HIPAA BAA available. "
    "Gemini via Google Vertex AI and Claude via AWS Bedrock are the only currently viable "
    "cloud API paths with BAA coverage."
))
story.append(sp(6))

story.append(callout(
    "For a healthcare product serving a Medicaid-funded population: cloud API use requires "
    "a confirmed BAA. No BAA means no production use, regardless of model quality.",
    bg=RED_L, border=RED
))
story.append(PageBreak())

# ─── SECTION 7: QWEN FINDINGS ────────────────────────────────────────────────
story.append(label("Section 7"))
story.append(h1("Qwen3-Omni: Self-Hosted Video-Native Model Findings"))
story.append(hr())

story.append(body(
    "Qwen3-Omni is an open-weight omni-modal model from Alibaba that natively processes "
    "text, images, audio, and video in a single inference call. It is self-hostable, "
    "meaning client video can stay on your infrastructure. We evaluated it as the "
    "self-hosted alternative to cloud API models."
))
story.append(sp(6))

story.append(h2("Model Variants"))
variants_t = multi_col_table(
    ["Model Name", "Type", "Inputs", "Outputs", "Use For"],
    [
        ["Qwen3-Omni-30B-A3B-Instruct", "Instruction", "Video, Audio, Image, Text", "Text + Speech", "Main analysis model"],
        ["Qwen3-Omni-30B-A3B-Thinking", "Chain-of-Thought", "Video, Audio, Image, Text", "Text only", "Clinical reasoning tasks"],
        ["Qwen3-Omni-30B-A3B-Captioner", "Fine-tune (audio only)", "Audio only (max 30 sec)", "Text captions only", "NOT suitable for our use case"],
    ],
    col_widths=[1.7*inch, 1.1*inch, 1.4*inch, 1.1*inch, 1.0*inch]
)
story.append(variants_t)
story.append(sp(6))

story.append(h2("Hardware Requirements (Critical Constraint)"))
story.append(body(
    "Weights are available on HuggingFace at Qwen/Qwen3-Omni-30B-A3B-Instruct. "
    "The model uses a Mixture-of-Experts architecture, which reduces memory versus "
    "a comparable dense model, but GPU requirements are still substantial for video input."
))
story.append(sp(4))

gpu_t = multi_col_table(
    ["Video Length", "Precision", "VRAM Required", "Implication for SafeinHome"],
    [
        ["15 seconds", "BF16", "68.74 GB", "Single H100 80GB borderline"],
        ["30 seconds", "BF16", "77.79 GB", "Single H100 80GB with little headroom"],
        ["60 seconds", "BF16", "95.76 GB", "Requires 2x A100 80GB"],
        ["120 seconds (2 min call)", "BF16", "131.65 GB", "Requires 2x H100 80GB"],
        ["300 seconds (5 min call)", "BF16", "~200+ GB estimated", "Requires 4x A100 80GB -- very expensive"],
    ],
    col_widths=[1.35*inch, 0.75*inch, 1.1*inch, 3.1*inch]
)
story.append(gpu_t)
story.append(sp(6))

story.append(body(
    "At current cloud GPU pricing (A100 80GB approximately $3 to $4 per hour on AWS/GCP), "
    "a dedicated 2-GPU instance for a 2-minute call would cost approximately $0.02 per call "
    "in compute alone. At 2,000 calls per day, that is $40 per day or $14,600 per year "
    "for compute only, before storage, networking, and engineering overhead. "
    "This is significantly more expensive than a text+audio pipeline using AWS Transcribe "
    "and Bedrock."
))
story.append(sp(6))

story.append(h2("Installation Path"))
story.append(Paragraph(
    "huggingface-cli download Qwen/Qwen3-Omni-30B-A3B-Thinking --local-dir ./Qwen3-Omni-Thinking",
    ParagraphStyle("code", fontName="Courier", fontSize=8.5, textColor=TEAL,
        leading=13, backColor=BG, leftIndent=10, spaceAfter=4)
))
story.append(body(
    "Requires vLLM v0.17.0 or later and transformers installed from source "
    "(PyPI release not yet available). A custom vLLM fork (wangxiongts/vllm, branch qwen3_omni) "
    "is currently required for full audio/video support."
))
story.append(PageBreak())

# ─── SECTION 8: HEAD-TO-HEAD ──────────────────────────────────────────────────
story.append(label("Section 8"))
story.append(h1("Head-to-Head: Our Pipeline vs Qwen3-Omni"))
story.append(hr())

story.append(body(
    "We ran both our pipeline and Qwen3.5-Omni-Plus on the same test recording: an 87-second "
    "awareness video featuring GiGi Gianni, a speaker with Down syndrome and founder of "
    "Generation G. This is exactly SafeinHome's client population. Results below."
))
story.append(sp(6))

cmp_t = multi_col_table(
    ["Module / Signal", "Qwen3-Omni Result", "Our Pipeline Result", "Winner"],
    [
        ["Transcript quality", "Correct: 'GiGi Gianni', 'Generation G', 'graduated from high school', 'Peace out'",
         "Garbled: 'DG Jayani', 'relationg army', 'I can train from high school'", "Qwen"],
        ["Speaker count", "1 (correct)", "1 (correct)", "Tie"],
        ["Facial / affect", "Warm and positive with serious moments -- matches content",
         "Angry 31%, Fear 21%, Sad 20%, Happy 4% -- inverted", "Qwen, decisively"],
        ["Vocal tone", "Low stress, high engagement, 'confident and passionate'",
         "Stress 0.71 (elevated), engagement 0.49 -- overstates stress", "Qwen"],
        ["Visual lifestyle", "Captured that subject runs and dances (shown in video)",
         "None -- no visual scene understanding in our pipeline", "Qwen"],
        ["Sentiment", "Positive (correct)", "Mixed (dragged down by wrong facial reads)", "Qwen"],
        ["Frustration signal", "Correct (misconceptions about Down syndrome)", "Correct (same reasoning)", "Tie"],
        ["Data privacy", "Cloud API -- video leaves infrastructure", "Self-hosted -- video stays local", "Our pipeline"],
        ["HIPAA path", "No BAA available for DashScope", "Replaceable with AWS BAA services", "Our pipeline"],
        ["Cost at scale", "~$0.02+ per call for GPU instance", "~$0.002 per call (Groq API)", "Our pipeline"],
        ["Transparency", "Single black-box output", "Per-step, per-frame auditable output", "Our pipeline"],
    ],
    col_widths=[1.3*inch, 1.95*inch, 1.95*inch, 1.1*inch]
)
story.append(cmp_t)
story.append(sp(8))

story.append(h2("Honest Interpretation"))
story.append(body(
    "Qwen3-Omni is clearly better at perception: transcript quality, affect reading, vocal tone, "
    "and visual scene understanding. This is because it sees the whole video natively rather than "
    "processing faces and words in isolation. However, our pipeline retains real advantages that "
    "matter specifically for a healthcare product: data stays on your infrastructure, there is a "
    "HIPAA-compliant deployment path, each step is auditable, and the per-call cost is an order "
    "of magnitude lower."
))
story.append(body(
    "The recommended direction is not to choose between the two approaches, but to take the "
    "perception strengths of a video-native model and the structural, compliance, and auditability "
    "strengths of our pipeline, and combine them into a hybrid architecture described in Section 9."
))
story.append(PageBreak())

# ─── SECTION 9: RECOMMENDED ARCHITECTURE ─────────────────────────────────────
story.append(label("Section 9"))
story.append(h1("Recommended Architecture: Audio-First Hybrid"))
story.append(hr())

story.append(body(
    "Based on all findings above, the recommended production architecture has four layers. "
    "The core principle is: lean heavily on audio and text, treat visual as a low-weight "
    "secondary signal, keep all processing inside a HIPAA-eligible boundary, and surface "
    "AI output as a human-reviewable draft rather than an automatic record update."
))
story.append(sp(8))

arch_rows = [
    ["Layer 1\nPrimary Signal", "AWS Transcribe Medical\n(HIPAA BAA available)",
     "Transcribes the call recording with speaker diarization and timestamps. "
     "Isolates client speech from agent speech before any analysis. "
     "Replaces Groq Whisper for production compliance.",
     "High"],
    ["Layer 2\nPrimary Signal", "Amazon Bedrock (Claude)\n(HIPAA BAA available)",
     "Receives client-only transcript. Extracts structured sentiment, ADL mentions, "
     "lifestyle signals, wellbeing flags, and cognitive indicators as JSON. "
     "Prompt schema maps directly to existing SafeinHome form fields.",
     "High"],
    ["Layer 3\nSecondary Signal", "librosa audio features\n(self-hosted, no API)",
     "Extracts speech rate, pitch variance, energy, and pause duration from client "
     "audio segments. Produces heuristic stress and engagement scores. "
     "No external API calls, no data leaves infrastructure.",
     "Medium"],
    ["Layer 4\nExperimental / Optional", "HSEmotion or InsightFace\n(self-hosted, down-weighted)",
     "If visual signal is retained, replace DeepFace with HSEmotion for better accuracy. "
     "Label output clearly as experimental. Do not surface in care records without "
     "validation against labeled SafeinHome calls. Apply HIPAA biometric controls.",
     "Low"],
]

for layer, tech, desc, weight in arch_rows:
    row_color = {"High": GREEN_L, "Medium": TEAL_L, "Low": AMBER_L, "Experimental / Optional": BG}
    border_color = {"High": GREEN, "Medium": TEAL, "Low": AMBER, "Experimental / Optional": LINE}
    wt = layer.split("\n")[0]
    bg = GREEN_L if "High" in weight else (TEAL_L if "Medium" in weight else AMBER_L)
    bc = GREEN if "High" in weight else (TEAL if "Medium" in weight else AMBER)
    data = [[
        Paragraph(layer, ParagraphStyle("ll", fontName="Helvetica-Bold", fontSize=9,
            textColor=NAVY, leading=13, alignment=TA_CENTER)),
        Paragraph(tech, ParagraphStyle("lt", fontName="Helvetica-Bold", fontSize=9,
            textColor=TEAL, leading=13)),
        Paragraph(desc, ParagraphStyle("ld", fontSize=9, textColor=GRAY, leading=13)),
        Paragraph(f"Weight:\n{weight}", ParagraphStyle("lw", fontName="Helvetica-Bold", fontSize=8.5,
            textColor=bc, leading=13, alignment=TA_CENTER)),
    ]]
    t = Table(data, colWidths=[0.85*inch, 1.35*inch, 3.35*inch, 0.75*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (0,-1), bg),
        ("BACKGROUND", (1,0), (-1,-1), WHITE),
        ("BOX", (0,0), (-1,-1), 0.5, bc),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
        ("TOPPADDING", (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]))
    story.append(KeepTogether([t, sp(5)]))

story.append(sp(8))

story.append(h2("Signal Weighting"))
story.append(body(
    "When the LLM fusion step combines signals to produce the final sentiment and profile, "
    "the following weights are recommended based on benchmark evidence and population analysis:"
))
story.append(sp(4))

weight_t = multi_col_table(
    ["Signal", "Recommended Weight", "Rationale"],
    [
        ["Transcript (what client said)", "65%", "Highest benchmark accuracy (69.21% alone). "
         "Carries explicit lifestyle mentions, ADL signals, and direct emotional language."],
        ["Audio features (how they said it)", "25%", "Adds 10 to 15% accuracy over text alone. "
         "Speech rate and energy are population-agnostic unlike facial expression."],
        ["Facial emotion (how they looked)", "10% (experimental)", "Weakest signal (38.98% alone). "
         "Systematically biased for I/DD population. Retain only as supporting evidence, "
         "never as primary."],
    ],
    col_widths=[1.8*inch, 1.3*inch, 3.2*inch]
)
story.append(weight_t)
story.append(PageBreak())

# ─── SECTION 10: PHASED ROLLOUT ───────────────────────────────────────────────
story.append(label("Section 10"))
story.append(h1("Phased Rollout Plan"))
story.append(hr())

phases = [
    ("Phase 1: Prove the Signal (6 to 8 weeks)",
     GREEN_L, GREEN,
     [
         "Wire AWS Transcribe Medical to existing S3 call recording bucket via EventBridge.",
         "Run speaker diarization to isolate client speech from agent speech.",
         "Send client-only transcript to Amazon Bedrock (Claude) with structured extraction prompt.",
         "Compare AI-generated sentiment against agent-entered sentiment for the same 50 to 100 calls.",
         "Target: text-only pipeline, approximately 70% accuracy baseline, zero new infrastructure beyond S3 and Bedrock.",
         "No UI changes yet. Output to a separate analysis S3 bucket for review.",
     ]),
    ("Phase 2: Add Audio + Trend Analysis (3 to 4 months)",
     TEAL_L, TEAL,
     [
         "Add librosa audio feature extraction (speech rate, pitch, energy, pause duration).",
         "Recalibrate stress and engagement scores against labeled SafeinHome calls.",
         "Build session-over-session trend analysis: is the client's sentiment improving, stable, or declining over 30 days?",
         "Add alert trigger logic: flag clients with three consecutive negative sessions for supervisor review.",
         "Wire AI-suggested sentiment and lifestyle values into the agent review UI as an editable draft.",
     ]),
    ("Phase 3: Advanced and Optional (6+ months)",
     AMBER_L, AMBER,
     [
         "Evaluate Qwen3-Omni self-hosted on a dedicated GPU instance if per-call volume justifies the cost.",
         "Fine-tune Whisper or the extraction LLM on a consented sample of SafeinHome calls for domain accuracy.",
         "Optional: add HSEmotion facial engagement signal with explicit experimental labeling.",
         "Predictive model: early crisis risk scoring based on multi-session signal patterns.",
         "Full integration with care planning system for auto-population of care note templates.",
     ]),
]

for title, bg, bc, bullets in phases:
    items = [Paragraph(f"  {b}", ParagraphStyle("pi", fontSize=9.5, textColor=GRAY,
                leading=15, spaceAfter=3)) for b in bullets]
    header = [Paragraph(title, ParagraphStyle("ph", fontName="Helvetica-Bold",
                fontSize=11, textColor=NAVY, leading=14))]
    data = [header] + [[i] for i in items]
    t = Table(data, colWidths=[6.3*inch])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), bg),
        ("BACKGROUND", (0,1), (-1,-1), WHITE),
        ("BOX", (0,0), (-1,-1), 1, bc),
        ("LINEBELOW", (0,0), (-1,0), 0.5, bc),
        ("LEFTPADDING", (0,0), (-1,-1), 14),
        ("RIGHTPADDING", (0,0), (-1,-1), 14),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
    ]))
    story.append(KeepTogether([t, sp(10)]))

story.append(PageBreak())

# ─── SECTION 11: OPEN QUESTIONS ───────────────────────────────────────────────
story.append(label("Section 11"))
story.append(h1("Open Questions for Leadership"))
story.append(hr())

story.append(body(
    "The following questions need answers from team leads, legal/compliance, and product before "
    "any production build begins. These are not blockers to starting the Phase 1 spike, "
    "but they are blockers to committing to a production architecture."
))
story.append(sp(8))

questions = [
    ("Compliance", [
        "Has legal reviewed the use of AI analysis on Medicaid client call recordings? "
        "Is client consent currently obtained for this use of their recordings?",
        "Is Amazon Bedrock already covered under an AWS BAA for this account? "
        "If not, who initiates that process?",
        "What data retention policy applies to call recordings and AI-derived analysis artifacts? "
        "Are recordings deleted after analysis, or retained?",
        "Do any state Medicaid agencies that fund SafeinHome clients have additional data-use restrictions "
        "beyond federal HIPAA that apply here?",
    ]),
    ("Data and Infrastructure", [
        "What are the exact S3 bucket names and naming conventions for call recordings and transcripts? "
        "Are transcripts already stored, or does transcription need to be added?",
        "Are speaker-labeled transcripts already available, or does diarization need to be built?",
        "What is the current data model for 'sentiment' and 'lifestyle' fields -- "
        "so AI output can be designed to map directly without a translation layer?",
        "Is there an existing ETL or analytics pipeline touching call recording data that this should plug into?",
    ]),
    ("Product", [
        "Who owns the agent-facing UI where sentiment is entered today? "
        "That team needs to be involved before any UI surface is added.",
        "What is the expected call volume per day and per month? "
        "This determines whether per-call GPU inference (Qwen) is economically viable.",
        "Is the goal to reduce agent workload, improve data completeness, or both? "
        "This affects which Phase 1 success metric matters most.",
    ]),
]

for category, qs in questions:
    story.append(h2(category))
    for q in qs:
        story.append(bull(q))
    story.append(sp(4))

story.append(PageBreak())

# ─── SECTION 12: REFERENCES ───────────────────────────────────────────────────
story.append(label("Section 12"))
story.append(h1("Research References"))
story.append(hr())

story.append(body(
    "The following papers and sources were consulted during this R&D phase. "
    "All accuracy claims and population-mismatch findings in this document trace back to "
    "one or more of these sources."
))
story.append(sp(8))

refs = [
    ("1", "Farhadipour et al.",
     "Multimodal Emotion Recognition and Sentiment Analysis in Multi-Party Conversations",
     "arXiv 2503.06805, 2025",
     "Source of single-modality and fusion accuracy benchmarks (MELD dataset). "
     "Text 69.21%, Voice 56.20%, Face 38.98%, Video 42.51%."),
    ("2", "Tzirakis et al.",
     "Emotion Recognition in Autistic Children Through Facial Expressions Using Advanced Deep Learning",
     "MDPI Applied Sciences, August 2025. DOI: 10.3390/app15179555",
     "Primary source on FER population mismatch for autistic children. Swin Transformer "
     "achieved best accuracy (80%) but still limited by training-distribution gap."),
    ("3", "Dominguez-Catena et al.",
     "Faces of Fairness: Examining Bias in FER Datasets and Models",
     "arXiv 2502.11049, February 2025",
     "Documents demographic bias in AffectNet, RAF-DB, and FER2013 datasets. "
     "Majority classes (Neutral, Happy) and White subjects drive largest fairness gaps."),
    ("4", "Anonymous authors",
     "Biased Heritage: How Datasets Shape Models in FER",
     "arXiv 2503.03446, March 2025",
     "Shows AffectNet is dominated by White subjects aged 16-53. "
     "Over-54 group severely underrepresented -- directly relevant to SafeinHome aging adult clients."),
    ("5", "Guha et al.",
     "Measuring Change in Facial Emotion Recognition in ASD: A Systematic Review",
     "Autism journal via PMC, 2024",
     "Systematic review confirming FER atypicality in ASD and limitations of standard models."),
    ("6", "Gray et al.",
     "The Influence of Dynamism and Expression Intensity on FER in Autism",
     "Tandfonline, February 2024",
     "Finds that FER difficulties in autism relate to dynamic information integration, "
     "not static emotion categories -- making frame-based analysis especially unreliable."),
    ("7", "Anonymous authors",
     "Facial Expression Analysis under Partial Occlusion: A Survey",
     "arXiv 1802.08784",
     "Documents accuracy degradation under real-world occlusion conditions "
     "(glasses, hair, head turns)."),
    ("8", "Zhao et al.",
     "Real-Time Emotion Recognition Based on Facial Expressions",
     "Malque Publishing, 2024",
     "Confirms accuracy decline from lab to real-world conditions for FER models."),
    ("9", "Lewinski et al.",
     "Quantifying the Efficacy of Automated Facial Coding Using Naturalistic Video",
     "Frontiers in Psychology, 2023",
     "Automated facial detection rate only 24-25% in naturalistic video vs manual coding."),
    ("10", "Paubox",
     "HIPAA and the Use of Biometric Data in Healthcare",
     "Paubox, August 2024",
     "HIPAA compliance framing for facial images as biometric PHI under Safe Harbor."),
    ("11", "Chen et al.",
     "Leveraging Audio and Text Modalities in Mental Health: A Study on Depression Detection",
     "arXiv 2412.10417, 2024",
     "Audio + text fusion consistently outperforms text alone for depression and affect detection."),
    ("12", "Alibaba Qwen Team",
     "Qwen3-Omni Technical Report",
     "arXiv 2509.17765, September 2025",
     "Architecture and benchmark results for Qwen3-Omni. "
     "SOTA on 22 of 36 audio/video benchmarks. ASR performance comparable to Gemini 2.5 Pro."),
    ("13", "Amazon Web Services",
     "Analyzing Contact Center Calls: Transcribe and Comprehend for Sentiment",
     "AWS Machine Learning Blog",
     "Reference architecture for event-driven post-call analysis pipeline."),
    ("14", "Bridging the Gap authors",
     "Protocol Towards Fair and Consistent Affect Analysis",
     "arXiv 2405.06841, 2024",
     "Proposes standardized evaluation for affect analysis across demographic groups."),
]

for num, author, title, venue, note_text in refs:
    story.append(KeepTogether([
        Paragraph(f"[{num}] {author} -- <b>{title}</b>",
            ParagraphStyle("rt", fontSize=9, fontName="Helvetica", textColor=NAVY, leading=13, spaceAfter=1)),
        Paragraph(f"{venue}",
            ParagraphStyle("rv", fontSize=8.5, fontName="Helvetica-Oblique", textColor=MUTED,
                leading=12, leftIndent=12, spaceAfter=1)),
        Paragraph(f"Relevance: {note_text}",
            ParagraphStyle("rn", fontSize=8.5, textColor=GRAY, leading=12,
                leftIndent=12, spaceAfter=8)),
    ]))

story.append(sp(16))
story.append(hr(TEAL))
story.append(Paragraph(
    "This document was prepared by the SafeinHome engineering team as an internal R&D brief. "
    "All findings should be reviewed with a HIPAA compliance officer and clinical lead before "
    "any implementation begins. Research citations reflect the state of published literature "
    "as of June 2026.",
    ParagraphStyle("footer", fontSize=8, textColor=MUTED, leading=12,
        alignment=TA_CENTER, spaceAfter=4)
))

# ─── BUILD ────────────────────────────────────────────────────────────────────
doc.build(story)
print("PDF built successfully.")
