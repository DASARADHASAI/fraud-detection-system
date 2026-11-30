import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

# Initialize from base template
prs = Presentation('REVIEW-II PPT Template (1).pptx')

# Color Palette Constants
NAVY_HEADER = RGBColor(26, 38, 57)          # #1A2639
ROYAL_BLUE = RGBColor(37, 99, 235)          # #2563EB
EMERALD_GREEN = RGBColor(16, 149, 103)      # #109567
CARD_BG = RGBColor(248, 250, 252)           # #F8FAFC
CARD_BORDER = RGBColor(226, 232, 240)       # #E2E8F0
CARD_HIGHLIGHT_BG = RGBColor(238, 242, 255) # #EEF2FF
CARD_HIGHLIGHT_BORDER = RGBColor(199, 210, 254) # #C7D2FE
SUCCESS_BG = RGBColor(240, 253, 244)        # #F0FDF4
SUCCESS_BORDER = RGBColor(187, 247, 208)    # #BBF7D8
TEXT_PRIMARY = RGBColor(30, 41, 59)         # #1E293B
TEXT_SECONDARY = RGBColor(71, 85, 105)      # #475569
TEXT_MUTED = RGBColor(100, 116, 139)        # #64748B
WHITE = RGBColor(255, 255, 255)

def clear_content_placeholders(slide):
    """Remove or clear existing default content placeholders so we have a clean canvas."""
    to_remove = []
    for s in slide.shapes:
        if s.name.startswith("Content Placeholder") or (s.has_text_frame and s.text_frame.text.startswith("Use Font size")):
            to_remove.append(s)
        elif s.has_text_frame and "TextBox" in s.name:
            to_remove.append(s)
    for s in to_remove:
        try:
            sp = s._element
            sp.getparent().remove(sp)
        except Exception:
            pass

def format_title(slide, title_text):
    """Format the slide title consistently."""
    for s in slide.shapes:
        if s.name.startswith("Title"):
            s.text_frame.clear()
            p = s.text_frame.paragraphs[0]
            p.text = title_text
            p.font.name = 'Calibri'
            p.font.size = Pt(28)
            p.font.bold = True
            p.font.color.rgb = NAVY_HEADER
            return s
    return None

def add_card(slide, left_in, top_in, width_in, height_in, 
             bg_color=CARD_BG, border_color=CARD_BORDER, border_width=1):
    """Add a rounded container card to the slide."""
    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, 
        Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in)
    )
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    card.line.color.rgb = border_color
    card.line.width = Pt(border_width)
    return card

def add_card_content(card, items, title=None, title_color=ROYAL_BLUE, 
                     body_size=Pt(13.5), sub_size=Pt(11.5), title_size=Pt(15)):
    """Add structured text with bullets to a card."""
    tf = card.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.2)
    tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.18)
    tf.margin_bottom = Inches(0.18)

    first = True
    if title:
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = 'Calibri'
        p.font.size = title_size
        p.font.bold = True
        p.font.color.rgb = title_color
        p.space_after = Pt(6)
        first = False

    for item in items:
        if isinstance(item, tuple):
            main_t, sub_list = item
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = "• " + main_t
            p.font.name = 'Calibri'
            p.font.size = body_size
            p.font.bold = True
            p.font.color.rgb = TEXT_PRIMARY
            p.space_after = Pt(3)

            for sub in sub_list:
                sp = tf.add_paragraph()
                sp.text = "    - " + sub
                sp.font.name = 'Calibri'
                sp.font.size = sub_size
                sp.font.bold = False
                sp.font.color.rgb = TEXT_SECONDARY
                sp.space_after = Pt(2)
        else:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = "• " + item
            p.font.name = 'Calibri'
            p.font.size = body_size
            p.font.color.rgb = TEXT_PRIMARY
            p.space_after = Pt(3)

# ==========================================
# SLIDE 2: TITLE SLIDE
# ==========================================
s2 = prs.slides[1]
clear_content_placeholders(s2)

# Clear default Title 1 on Slide 2 so nothing peeks out
for s in s2.shapes:
    if s.name == "Title 1":
        s.text_frame.clear()
    elif "Picture" in s.name:
        s.left = Inches(5.72)
        s.top = Inches(2.55)
        s.width = Inches(1.89)
        s.height = Inches(1.09)

# Title Banner Card
tb = add_card(s2, 0.9, 0.45, 11.53, 1.95, bg_color=CARD_HIGHLIGHT_BG, border_color=CARD_HIGHLIGHT_BORDER)
tf = tb.text_frame
tf.clear()
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p1 = tf.paragraphs[0]
p1.text = "Explainable Real-Time Fraud Detection Using a\nHybrid Machine Learning Model"
p1.font.name = 'Calibri'
p1.font.size = Pt(25)
p1.font.bold = True
p1.font.color.rgb = NAVY_HEADER
p1.alignment = PP_ALIGN.CENTER

p2 = tf.add_paragraph()
p2.text = "Review-II Presentation | Capstone Final Year Project"
p2.font.name = 'Calibri'
p2.font.size = Pt(15)
p2.font.color.rgb = ROYAL_BLUE
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(4)

# Left Presenter Card
c_pres = add_card(s2, 0.9, 3.8, 5.5, 2.65, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c_pres, [
    "Student Name: [Your Full Name]",
    "Register Number: [Your Register Number]",
    "Degree: B.Tech in Computer Science & Engineering",
    "Specialization: Artificial Intelligence & Cyber Security"
], title="PRESENTED BY", title_size=Pt(16), body_size=Pt(14))

# Right Supervisor Card
c_guide = add_card(s2, 6.93, 3.8, 5.5, 2.65, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c_guide, [
    "Under the Guidance of: [Guide Name]",
    "Designation: [Guide Designation]",
    "Department of Computer Science & Engineering",
    "Koneru Lakshmaiah Education Foundation (KLEF)"
], title="PROJECT SUPERVISION", title_size=Pt(16), body_size=Pt(14))

# ==========================================
# SLIDE 3: OUTLINE
# ==========================================
s3 = prs.slides[2]
clear_content_placeholders(s3)
format_title(s3, "OUTLINE")

agenda_items = [
    ("01", "Introduction & Motivation", "Context of digital fraud & latency"),
    ("02", "Problem Statement & Objectives", "Autonomous, zero-human goals"),
    ("03", "Requirements Analysis", "Functional & Non-Functional specifications"),
    ("04", "Alternative Solutions & Trade-offs", "Hybrid vs Standalone vs Rule-based"),
    ("05", "Complete System Architecture", "Multi-tier microservice architecture"),
    ("06", "Detailed Design & Data Flow", "5-step transaction lifecycle & OTP"),
    ("07", "Implementation & Progress", "13-phase completion & test suite"),
    ("08", "Testing & Quantitative Results", "99.97% accuracy, 28ms inference"),
    ("09", "Conclusion & Future Scope", "GNNs, continuous online learning")
]

for idx, (num, title, desc) in enumerate(agenda_items):
    row = idx // 3
    col = idx % 3
    left = 0.9 + col * 3.9
    top = 1.7 + row * 1.6
    card = add_card(s3, left, top, 3.73, 1.45, bg_color=CARD_BG, border_color=CARD_BORDER)
    tf = card.text_frame
    tf.clear()
    tf.margin_left = Inches(0.15)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = f"[{num}] {title}"
    p.font.name = 'Calibri'
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = NAVY_HEADER
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.name = 'Calibri'
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_SECONDARY
    p2.space_before = Pt(3)

# ==========================================
# SLIDE 4: INTRODUCTION
# ==========================================
s4 = prs.slides[3]
clear_content_placeholders(s4)
format_title(s4, "INTRODUCTION")

c1 = add_card(s4, 0.9, 1.7, 3.73, 4.8, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c1, [
    ("Surge in Digital Payments", [
        "Rapid adoption of UPI, Net Banking, and instant payment switches.",
        "High-velocity account drains and money mule transfers execute in seconds."
    ]),
    ("Threat Complexity", [
        "Fraudsters constantly adapt, creating novel zero-day attack typologies.",
        "Requires real-time intervention at the millisecond level."
    ])
], title="1. Industry Context & Threat", title_size=Pt(16), body_size=Pt(13), sub_size=Pt(11))

c2 = add_card(s4, 4.8, 1.7, 3.73, 4.8, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c2, [
    ("Rule Engines are Brittle", [
        "Rely on static thresholds; catch 0% of novel zero-day attacks; high upkeep."
    ]),
    ("Black-Box ML Lacks Trust", [
        "Pure complex models lack explainability for regulatory and audit compliance."
    ]),
    ("Human Review is Too Slow", [
        "10s+ manual verification queues violate sub-second payment SLAs."
    ])
], title="2. Existing Bottlenecks", title_color=RGBColor(220, 38, 38), title_size=Pt(16), body_size=Pt(13), sub_size=Pt(11))

c3 = add_card(s4, 8.7, 1.7, 3.73, 4.8, bg_color=CARD_HIGHLIGHT_BG, border_color=CARD_HIGHLIGHT_BORDER)
add_card_content(c3, [
    ("Dual-Model Hybrid Engine", [
        "Combines Supervised (RF) + Unsupervised (Isolation Forest) models."
    ]),
    ("Autonomous 3-Tier Policy", [
        "Sub-30ms decisioning: instant APPROVE, instant BLOCK, or step-up OTP."
    ]),
    ("Local XAI + GenAI Narration", [
        "TreeSHAP feature attributions + on-premise LLaMA 3.2 audit summaries."
    ])
], title="3. Proposed Solution", title_color=EMERALD_GREEN, title_size=Pt(16), body_size=Pt(13), sub_size=Pt(11))

# ==========================================
# SLIDE 5: PROBLEM STATEMENT & OBJECTIVES
# ==========================================
s5 = prs.slides[4]
clear_content_placeholders(s5)
format_title(s5, "PROBLEM STATEMENT & OBJECTIVES")

# Top Problem Statement Box
ps_card = add_card(s5, 0.9, 1.65, 11.53, 1.45, bg_color=CARD_HIGHLIGHT_BG, border_color=CARD_HIGHLIGHT_BORDER)
tf = ps_card.text_frame
tf.clear()
tf.margin_left = Inches(0.2)
tf.margin_top = Inches(0.15)
p = tf.paragraphs[0]
p.text = "PROBLEM STATEMENT"
p.font.name = 'Calibri'
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = ROYAL_BLUE

p2 = tf.add_paragraph()
p2.text = "Modern payment switches lack autonomous, explainable fraud detection systems capable of intercepting novel zero-day attacks in real-time (<30ms) without creating high false-positive friction or breaking payment SLAs."
p2.font.name = 'Calibri'
p2.font.size = Pt(13)
p2.font.color.rgb = TEXT_PRIMARY
p2.space_before = Pt(4)

# 4 Objective Cards (2x2 Grid)
objs = [
    ("Objective 1: Hybrid ML Detection Engine", 
     "Develop a dual-model framework (Random Forest + Isolation Forest) to simultaneously capture known fraud signatures and zero-day anomalies."),
    ("Objective 2: Sub-30ms Autonomous Policy Routing", 
     "Implement a zero-human decision pipeline routing transactions into APPROVE, BLOCK, or dynamic Step-up OTP within 30 ms."),
    ("Objective 3: Explainable AI & GenAI Narration", 
     "Provide real-time TreeSHAP feature attributions paired with local on-premise GenAI (LLaMA 3.2) natural language audit summaries."),
    ("Objective 4: Production Payment Switch Integration", 
     "Build and validate standard UPI switch payload adapters and live HMAC-SHA256 authenticated Razorpay webhook processing.")
]

for idx, (title, desc) in enumerate(objs):
    row = idx // 2
    col = idx % 2
    left = 0.9 + col * 5.9
    top = 3.3 + row * 1.6
    card = add_card(s5, left, top, 5.63, 1.45, bg_color=CARD_BG, border_color=CARD_BORDER)
    tf = card.text_frame
    tf.clear()
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = NAVY_HEADER
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.name = 'Calibri'
    p2.font.size = Pt(12)
    p2.font.color.rgb = TEXT_SECONDARY
    p2.space_before = Pt(3)

# ==========================================
# SLIDE 6: FUNCTIONAL & NON-FUNCTIONAL REQUIREMENTS
# ==========================================
s6 = prs.slides[5]
clear_content_placeholders(s6)
format_title(s6, "FUNCTIONAL & NON-FUNCTIONAL REQUIREMENTS")

c_fr = add_card(s6, 0.9, 1.7, 5.65, 4.8, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c_fr, [
    ("FR1: Multi-Channel Ingestion", [
        "Ingest REST API, standard UPI switch schemas, and live Razorpay webhooks."
    ]),
    ("FR2: Hybrid Scoring & Disagreement Logic", [
        "Blended score (0.7 RF + 0.3 IF); triggers OTP step-up when models diverge."
    ]),
    ("FR3: Local Explainability (XAI)", [
        "Calculate exact SHAP feature contributions and lazy LLM audit summaries."
    ]),
    ("FR4: Authoritative Ledger Validation", [
        "Server-side ledger balance validation prevents client payload manipulation."
    ])
], title="Functional Requirements (FR)", title_size=Pt(17), body_size=Pt(13), sub_size=Pt(11))

c_nfr = add_card(s6, 6.78, 1.7, 5.65, 4.8, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c_nfr, [
    ("NFR1: Low Latency & High Throughput", [
        "P95 scoring latency < 30 ms; decoupled async explanation generation (~3.7s)."
    ]),
    ("NFR2: High Availability & Degraded Mode", [
        "Backend safely falls back to conservative rules if ML service disconnects."
    ]),
    ("NFR3: Cryptographic Security", [
        "HMAC-SHA256 signature verification on webhooks; zero API token leakage."
    ]),
    ("NFR4: Scalability & Modularity", [
        "Decoupled microservices architecture (Java 21 backend + Python 3.12 ML service)."
    ])
], title="Non-Functional Requirements (NFR)", title_size=Pt(17), body_size=Pt(13), sub_size=Pt(11))

# ==========================================
# SLIDE 7: ALTERNATIVE SOLUTIONS & TRADE-OFF ANALYSIS
# ==========================================
s7 = prs.slides[6]
clear_content_placeholders(s7)
format_title(s7, "ALTERNATIVE SOLUTIONS & TRADE-OFF ANALYSIS")

# Table for Solution Comparison
table_shape = s7.shapes.add_table(5, 5, Inches(0.9), Inches(1.7), Inches(11.53), Inches(2.3))
table = table_shape.table

# Set Column Widths
table.columns[0].width = Inches(2.5)
table.columns[1].width = Inches(1.8)
table.columns[2].width = Inches(2.2)
table.columns[3].width = Inches(2.3)
table.columns[4].width = Inches(2.73)

headers = ["Approach", "Paradigm", "Precision / Accuracy", "Zero-Day Detection", "Critical Limitation"]
row_data = [
    ["Pure Rule Engine", "Static Rules", "Baseline (~70%)", "0% (Completely Blind)", "High upkeep, brittle"],
    ["Supervised ML (RF/XGB)", "Supervised", "99.76% / 99.98%", "0% (Novel Typologies)", "Blind to unseen attacks"],
    ["Unsupervised (IsoForest)", "Anomaly", "39.67% / 95.16%", "47.7% Catch Rate", "High false-positive rate"],
    ["Proposed Hybrid Engine", "Supervised + Anomaly", "99.76% / 99.97%", "99.9% Novel Catch Rate", "Balanced via OTP Routing"]
]

for col_idx, h in enumerate(headers):
    cell = table.cell(0, col_idx)
    cell.fill.solid()
    cell.fill.fore_color.rgb = NAVY_HEADER
    p = cell.text_frame.paragraphs[0]
    p.text = h
    p.font.name = 'Calibri'
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

for row_idx, data in enumerate(row_data):
    for col_idx, text in enumerate(data):
        cell = table.cell(row_idx + 1, col_idx)
        cell.fill.solid()
        if row_idx == 3: # Hybrid row
            cell.fill.fore_color.rgb = SUCCESS_BG
        else:
            cell.fill.fore_color.rgb = WHITE if row_idx % 2 == 0 else CARD_BG
        p = cell.text_frame.paragraphs[0]
        p.text = text
        p.font.name = 'Calibri'
        p.font.size = Pt(11)
        p.font.bold = (row_idx == 3 or col_idx == 0)
        p.font.color.rgb = EMERALD_GREEN if row_idx == 3 and col_idx > 1 else TEXT_PRIMARY

# Bottom Trade-off Analysis Card
c_trade = add_card(s7, 0.9, 4.25, 11.53, 2.25, bg_color=CARD_HIGHLIGHT_BG, border_color=CARD_HIGHLIGHT_BORDER)
add_card_content(c_trade, [
    ("Bank-Side vs. Merchant-Side Placement (Quantified Discovery):", [
        "Bank-Side (Beneficiary-Blind): 96.0% decision retention; 0 frauds silently approved.",
        "Merchant-Side (Payer-Blind): Lacks sender balance (68.3% feature importance); fraud block rate collapses from 95.3% to 0.7% (38% fraud silently approved).",
        "Key Finding: Mathematically proves the detection engine must sit at the remitter bank switch."
    ])
], title="Deployment Placement Trade-Off & Discovery", title_size=Pt(15), body_size=Pt(12), sub_size=Pt(11))

# ==========================================
# SLIDE 8: COMPLETE SYSTEM ARCHITECTURE
# ==========================================
s8 = prs.slides[7]
clear_content_placeholders(s8)
format_title(s8, "COMPLETE SYSTEM ARCHITECTURE")

arch_tiers = [
    ("1. Client & Presentation Layer", [
        "UniPay: Customer UPI payment simulator.",
        "FraudDesk: Bank ops real-time monitoring console."
    ]),
    ("2. Application Core (Spring Boot)", [
        "Port 8080: Ingestion, H2 Ledger DB.",
        "Policy Router & Safe Degraded Mode Handler."
    ]),
    ("3. ML & Inference Engine", [
        "Port 5001: Python Flask, Scikit-Learn.",
        "Feature Engineering (<28ms), RF + IsoForest."
    ]),
    ("4. Local XAI & GenAI Layer", [
        "TreeSHAP: Exact local feature contributions.",
        "Ollama LLaMA 3.2: Lazy plain-text audit narrative."
    ]),
    ("5. Gateway & Switch Adapters", [
        "UPI Adapter: Standard UPI switch payload mapping.",
        "Razorpay Live: HMAC-SHA256 webhook + tunnel."
    ])
]

for idx, (title, items) in enumerate(arch_tiers):
    col = idx % 3 if idx < 3 else (idx - 3)
    row = 0 if idx < 3 else 1
    left = 0.9 + col * 3.9 if idx < 3 else (1.8 + (idx - 3) * 4.9)
    width = 3.73 if idx < 3 else 4.7
    top = 1.7 + row * 1.85
    card = add_card(s8, left, top, width, 1.7, bg_color=CARD_BG, border_color=CARD_BORDER)
    tf = card.text_frame
    tf.clear()
    tf.margin_left = Inches(0.15)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY_HEADER
    
    for it in items:
        sp = tf.add_paragraph()
        sp.text = "• " + it
        sp.font.name = 'Calibri'
        sp.font.size = Pt(10.5)
        sp.font.color.rgb = TEXT_SECONDARY
        sp.space_before = Pt(2)

# Bottom Tech Stack Banner
c_tech = add_card(s8, 0.9, 5.55, 11.53, 0.95, bg_color=CARD_HIGHLIGHT_BG, border_color=CARD_HIGHLIGHT_BORDER)
tf = c_tech.text_frame
tf.clear()
tf.margin_left = Inches(0.2)
tf.margin_top = Inches(0.1)
p = tf.paragraphs[0]
p.text = "Technology Stack: Java 21, Spring Boot 3, Python 3.12, Flask, Scikit-Learn, SHAP, Ollama (LLaMA 3.2), H2 DB, Maven, Cloudflared"
p.font.name = 'Calibri'
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = ROYAL_BLUE
p.alignment = PP_ALIGN.CENTER

# ==========================================
# SLIDE 9: DETAILED DESIGN & DATA FLOW
# ==========================================
s9 = prs.slides[8]
clear_content_placeholders(s9)
format_title(s9, "DETAILED DESIGN & DATA FLOW")

flow_steps = [
    ("Step 1: Payment Intake", "Payment received via UniPay / Razorpay webhook to Spring Boot `/api/transactions`."),
    ("Step 2: Ledger Validation", "Authoritative sender balance retrieved from H2 ledger; prevents client payload tampering."),
    ("Step 3: Real-Time ML Inference", "Flask `/predict` extracts 10 features; RF and IsoForest calculate blended score in <28ms."),
    ("Step 4: Policy Routing Engine", "Score <0.35: APPROVE (93.8%) | >0.75: BLOCK (4.1%) | 0.35-0.75 or Disagree: Step-up OTP (2.1%)."),
    ("Step 5: Lazy XAI Narration", "SHAP tags attached instantly; LLaMA 3.2 natural narrative fetched lazily (~3.7s) on console inspect.")
]

for idx, (step_title, step_desc) in enumerate(flow_steps):
    top = 1.7 + idx * 0.95
    card = add_card(s9, 0.9, top, 11.53, 0.85, bg_color=CARD_BG, border_color=CARD_BORDER)
    tf = card.text_frame
    tf.clear()
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.1)
    p = tf.paragraphs[0]
    p.text = f"{step_title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ROYAL_BLUE
    
    run = p.add_run()
    run.text = step_desc
    run.font.bold = False
    run.font.color.rgb = TEXT_PRIMARY

# ==========================================
# SLIDE 10: IMPLEMENTATION & UNIT-LEVEL PROGRESS
# ==========================================
s10 = prs.slides[9]
clear_content_placeholders(s10)
format_title(s10, "IMPLEMENTATION & UNIT-LEVEL PROGRESS")

c_impl = add_card(s10, 0.9, 1.7, 5.65, 4.8, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c_impl, [
    ("Phase 1–2 (Data & ML Pipeline)", [
        "6.3M PaySim dataset feature extraction, SMOTE balancing, Hybrid Model training."
    ]),
    ("Phase 3–5 (XAI & REST Service)", [
        "TreeSHAP local explainer, Ollama LLaMA 3.2 GenAI agent, Flask REST API."
    ]),
    ("Phase 6–7 (Backend & Console)", [
        "Spring Boot 3 microservice, automated routing engine, FraudDesk real-time dashboard."
    ]),
    ("Phase 8–13 (Gateways & Live Wiring)", [
        "UniPay simulator, UPI adapter (`/predict/upi`), Razorpay live webhook & tunnel."
    ])
], title="Phase-Wise Implementation (100% Complete)", title_size=Pt(16), body_size=Pt(13), sub_size=Pt(11))

c_test = add_card(s10, 6.78, 1.7, 5.65, 4.8, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c_test, [
    ("300+ Automated Unit & Integration Tests", [
        "44 API & validation checks (`test_api.py`)",
        "13 TreeSHAP XAI correctness checks (`test_explain.py`)",
        "36 GenAI guardrails & fallback checks (`test_genai.py`)",
        "66 UPI switch schema adapter checks (`test_upi.py`)",
        "34 Ledger & device trust checks (`test_ledger.py`)",
        "74 Razorpay webhook & HMAC checks (`test_webhook.py`)",
        "33 Java backend HTTP & degraded tests (`test_backend.py`)"
    ]),
    ("End-to-End Acceptance Tests", [
        "7 automated acceptance suites (R0–R7) verifying live policy routes."
    ])
], title="Unit & Acceptance Testing Metrics", title_size=Pt(16), body_size=Pt(13), sub_size=Pt(11))

# ==========================================
# SLIDE 11: TESTING & RESULTS
# ==========================================
s11 = prs.slides[10]
clear_content_placeholders(s11)
format_title(s11, "TESTING & RESULTS")

# 4 KPI Cards
kpis = [
    ("99.97%", "Overall Accuracy"),
    ("99.76%", "Precision (Low False Alarms)"),
    ("99.57%", "Recall (High Fraud Catch)"),
    ("28 ms", "Median Scoring Latency")
]

for idx, (val, label) in enumerate(kpis):
    left = 0.9 + idx * 2.95
    card = add_card(s11, left, 1.7, 2.73, 1.35, bg_color=SUCCESS_BG, border_color=SUCCESS_BORDER)
    tf = card.text_frame
    tf.clear()
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = val
    p.font.name = 'Calibri'
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = EMERALD_GREEN
    p.alignment = PP_ALIGN.CENTER
    
    p2 = tf.add_paragraph()
    p2.text = label
    p2.font.name = 'Calibri'
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_SECONDARY
    p2.alignment = PP_ALIGN.CENTER

# Bottom Left: Confusion Matrix & Metrics
c_cm = add_card(s11, 0.9, 3.25, 5.65, 3.25, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c_cm, [
    ("Untouched Test Set (40,000 txns, 1,643 frauds)", [
        "True Negatives: 38,353 | True Positives: 1,636",
        "False Positives: 4 (softened by OTP challenge)",
        "False Negatives: 7 (costly misses minimized)"
    ]),
    ("Advanced Discrimination Metrics", [
        "PR-AUC: 0.9977 (Precision-Recall Area under Curve)",
        "ROC-AUC: 0.9989 | F1-Score: 0.9966"
    ])
], title="Model Evaluation (Test Set)", title_size=Pt(15), body_size=Pt(12), sub_size=Pt(11))

# Bottom Right: Novel Zero-Day Catch
c_zero = add_card(s11, 6.78, 3.25, 5.65, 3.25, bg_color=CARD_HIGHLIGHT_BG, border_color=CARD_HIGHLIGHT_BORDER)
add_card_content(c_zero, [
    ("Novel Fraud Blindness Test (Unseen TRANSFER Fraud)", [
        "Blinded Supervised Model alone: Caught 96.0% (787/820).",
        "Isolation Forest (Unsupervised): Rescued 32 unseen frauds.",
        "Combined Hybrid Catch Rate: 99.9% (819 of 820 caught)."
    ]),
    ("Latency Decoupling", [
        "Scoring: 28 ms | Narration: 3.7 s (asynchronously decoupled)."
    ])
], title="Zero-Day Resilience & Latency", title_size=Pt(15), body_size=Pt(12), sub_size=Pt(11))

# ==========================================
# SLIDE 12: CONCLUSION & FUTURE SCOPE
# ==========================================
s12 = prs.slides[11]
clear_content_placeholders(s12)
format_title(s12, "CONCLUSION & FUTURE SCOPE")

c_conc = add_card(s12, 0.9, 1.7, 5.65, 4.8, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c_conc, [
    ("Production-Ready Hybrid Architecture", [
        "Successfully developed and demonstrated an autonomous, zero-human-in-the-loop fraud detection platform."
    ]),
    ("High Detection & Low Latency", [
        "Proved that combining RF and Isolation Forest delivers 99.97% accuracy while capturing 99.9% of novel zero-day attacks.",
        "Achieved <28ms decision latency with local TreeSHAP and LLaMA 3.2 explainability."
    ]),
    ("Enterprise Integration", [
        "Verified live compatibility with UPI switches and Razorpay webhooks with server-side ledger verification."
    ])
], title="Conclusion & Key Achievements", title_size=Pt(16), body_size=Pt(13), sub_size=Pt(11))

c_fut = add_card(s12, 6.78, 1.7, 5.65, 4.8, bg_color=CARD_BG, border_color=CARD_BORDER)
add_card_content(c_fut, [
    ("Graph Neural Networks (GNNs)", [
        "Integrate PyTorch Geometric to detect multi-hop money mule syndicates and cyclic fund routing."
    ]),
    ("Continuous Online Learning", [
        "Implement automated retraining pipelines driven by customer-verified chargeback feedback streams."
    ]),
    ("Edge Hardware Acceleration", [
        "Deploy models via ONNX Runtime / TensorRT for sub-10ms edge inference in core banking switches."
    ]),
    ("Multi-Modal Behavioral Biometrics", [
        "Integrate device motion & keystroke dynamics into dynamic step-up verification."
    ])
], title="Future Scope & Enhancements", title_size=Pt(16), body_size=Pt(13), sub_size=Pt(11))

# ==========================================
# SLIDE 13: THANK YOU
# ==========================================
s13 = prs.slides[12]
clear_content_placeholders(s13)

ty_card = add_card(s13, 1.5, 1.8, 10.33, 4.2, bg_color=CARD_HIGHLIGHT_BG, border_color=CARD_HIGHLIGHT_BORDER)
tf = ty_card.text_frame
tf.clear()
tf.vertical_anchor = MSO_ANCHOR.MIDDLE

p1 = tf.paragraphs[0]
p1.text = "THANK YOU"
p1.font.name = 'Calibri'
p1.font.size = Pt(38)
p1.font.bold = True
p1.font.color.rgb = NAVY_HEADER
p1.alignment = PP_ALIGN.CENTER

p2 = tf.add_paragraph()
p2.text = "Questions & Discussion"
p2.font.name = 'Calibri'
p2.font.size = Pt(20)
p2.font.color.rgb = ROYAL_BLUE
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(12)

p3 = tf.add_paragraph()
p3.text = "Live Demonstration Ready (UniPay & FraudDesk)"
p3.font.name = 'Calibri'
p3.font.size = Pt(14)
p3.font.color.rgb = TEXT_SECONDARY
p3.alignment = PP_ALIGN.CENTER
p3.space_before = Pt(8)

# Save both as the updated presentation and copy to template name if needed
prs.save('Review_II_Fraud_Detection_System.pptx')
print("Successfully generated and refined Review_II_Fraud_Detection_System.pptx")
