import copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

# Color Palette Constants from Review 1
DARK_BG = RGBColor(20, 31, 66)          # #141F42 (Midnight Navy)
RED_ACCENT = RGBColor(224, 56, 75)       # #E0384B (Coral Red / Crimson)
TEXT_WHITE = RGBColor(255, 255, 255)     # #FFFFFF
TEXT_LIGHT_BLUE = RGBColor(174, 184, 216)# #AEB8D8
TEXT_TITLE_SUB = RGBColor(199, 207, 232) # #C7CFE8
TEXT_MUTED_GRAY = RGBColor(124, 136, 174)# #7C88AE
TEXT_DARK = RGBColor(20, 31, 66)         # #141F42
TEXT_SECONDARY = RGBColor(71, 85, 105)   # #475569
NUM_GRAY = RGBColor(231, 230, 222)       # #E7E6DE
CARD_BG = RGBColor(248, 250, 252)        # #F8FAFC
CARD_BORDER = RGBColor(226, 232, 240)    # #E2E8F0
SUCCESS_BG = RGBColor(240, 253, 244)     # #F0FDF4
SUCCESS_BORDER = RGBColor(187, 247, 208) # #BBF7D8
SUCCESS_GREEN = RGBColor(16, 149, 103)   # #109567

# Open base Review 1 PPT
prs = Presentation('Review1_Presentation (1).pptx')

# We need 12 slides: Slide 1 (Dark Title), Slides 2-11 (Light Content), Slide 12 (Dark Thank You)
# Let's keep slide 0 as Title, duplicate slide 1 for content layouts, and keep slide 15 for Thank You
# Delete extra slides from Review 1
while len(prs.slides) > 12:
    rId = prs.slides._sldIdLst[len(prs.slides)-2].rId
    prs.part.drop_rel(rId)
    del prs.slides._sldIdLst[len(prs.slides)-2]

print(f"Prepared deck with {len(prs.slides)} slides.")

# Helper to clear shapes on a slide except top bar / master elements
def clear_slide_body(slide, keep_top_bar=True):
    to_remove = []
    for s in slide.shapes:
        if keep_top_bar and s.top < Inches(0.2) and s.width > Inches(10):
            continue
        to_remove.append(s)
    for s in to_remove:
        try:
            sp = s._element
            sp.getparent().remove(sp)
        except Exception:
            pass

def add_top_bar(slide):
    # Top accent line in Coral Red
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.3), Inches(0.16))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RED_ACCENT
    bar.line.fill.background()
    return bar

def setup_header(slide, num_str, eyebrow_str, title_str):
    clear_slide_body(slide, keep_top_bar=True)
    add_top_bar(slide)
    
    # Big number on left
    tx_num = slide.shapes.add_textbox(Inches(0.7), Inches(0.35), Inches(2.2), Inches(1.15))
    tf_num = tx_num.text_frame
    tf_num.clear()
    p_num = tf_num.paragraphs[0]
    p_num.text = num_str
    p_num.font.name = 'Georgia'
    p_num.font.size = Pt(56)
    p_num.font.bold = True
    p_num.font.color.rgb = NUM_GRAY
    
    # Eyebrow in Red
    tx_eye = slide.shapes.add_textbox(Inches(1.85), Inches(0.55), Inches(10.5), Inches(0.35))
    tf_eye = tx_eye.text_frame
    tf_eye.clear()
    p_eye = tf_eye.paragraphs[0]
    p_eye.text = eyebrow_str.upper()
    p_eye.font.name = 'Calibri'
    p_eye.font.size = Pt(13)
    p_eye.font.bold = True
    p_eye.font.color.rgb = RED_ACCENT
    
    # Section Title in Georgia Navy
    tx_title = slide.shapes.add_textbox(Inches(1.82), Inches(0.85), Inches(10.8), Inches(0.75))
    tf_title = tx_title.text_frame
    tf_title.clear()
    p_title = tf_title.paragraphs[0]
    p_title.text = title_str
    p_title.font.name = 'Georgia'
    p_title.font.size = Pt(28)
    p_title.font.bold = True
    p_title.font.color.rgb = TEXT_DARK

def add_accent_card(slide, left_in, top_in, width_in, height_in, bg_color=CARD_BG, border_color=CARD_BORDER):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    card.line.color.rgb = border_color
    card.line.width = Pt(1)
    
    # Red accent bar on left edge of card
    tab = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left_in), Inches(top_in), Inches(0.1), Inches(height_in))
    tab.fill.solid()
    tab.fill.fore_color.rgb = RED_ACCENT
    tab.line.fill.background()
    return card

def fill_card(card, title, bullet_groups, title_color=RED_ACCENT, body_size=Pt(13.5), sub_size=Pt(11.5)):
    tf = card.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.25)
    tf.margin_right = Inches(0.2)
    tf.margin_top = Inches(0.18)
    tf.margin_bottom = Inches(0.18)
    
    first = True
    if title:
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = 'Calibri'
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = title_color
        p.space_after = Pt(6)
        first = False
        
    for item in bullet_groups:
        if isinstance(item, tuple):
            main_t, subs = item
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = "• " + main_t
            p.font.name = 'Calibri'
            p.font.size = body_size
            p.font.bold = True
            p.font.color.rgb = TEXT_DARK
            p.space_after = Pt(3)
            
            for sub in subs:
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
            p.font.color.rgb = TEXT_DARK
            p.space_after = Pt(3)

# ==========================================
# SLIDE 1: TITLE SLIDE (DARK THEME)
# ==========================================
s1 = prs.slides[0]
# Update Text 1 (Eyebrow)
for s in s1.shapes:
    if s.name == "Text 1":
        s.text_frame.clear()
        p = s.text_frame.paragraphs[0]
        p.text = "CAPSTONE PROJECT  ·  REVIEW 2"
        p.font.name = 'Calibri'
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = TEXT_LIGHT_BLUE
    elif s.name == "Text 2":
        s.text_frame.clear()
        p = s.text_frame.paragraphs[0]
        p.text = "Explainable Real-Time Fraud Detection"
        p.font.name = 'Georgia'
        p.font.size = Pt(40)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
    elif s.name == "Text 3":
        s.text_frame.clear()
        p = s.text_frame.paragraphs[0]
        p.text = "Using a Hybrid Machine Learning Model"
        p.font.name = 'Georgia'
        p.font.size = Pt(30)
        p.font.color.rgb = TEXT_TITLE_SUB
    elif s.name == "Text 5":
        s.text_frame.clear()
        p = s.text_frame.paragraphs[0]
        p.text = "TEAM · CSE-1"
        p.font.name = 'Calibri'
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = TEXT_LIGHT_BLUE
    elif s.name == "Text 6":
        s.text_frame.clear()
        p1 = s.text_frame.paragraphs[0]
        p1.text = "Guide: Dr. Mohammed Moulana"
        p1.font.name = 'Calibri'
        p1.font.size = Pt(14)
        p1.font.bold = True
        p1.font.color.rgb = TEXT_WHITE
        
        p2 = s.text_frame.add_paragraph()
        p2.text = "Department: CSE (CSE-1), Section S11"
        p2.font.name = 'Calibri'
        p2.font.size = Pt(13)
        p2.font.color.rgb = TEXT_WHITE
        
        p3 = s.text_frame.add_paragraph()
        p3.text = "Course: Data Engineering for AI (23IE4053A)"
        p3.font.name = 'Calibri'
        p3.font.size = Pt(13)
        p3.font.color.rgb = TEXT_WHITE
    elif s.name == "Table 0":
        # Format the table cells
        t = s.table
        for row in t.rows:
            for cell in row.cells:
                for p in cell.text_frame.paragraphs:
                    p.font.name = 'Calibri'
                    p.font.size = Pt(12)
                    p.font.color.rgb = TEXT_WHITE

# ==========================================
# SLIDE 2: OUTLINE
# ==========================================
s2 = prs.slides[1]
setup_header(s2, "01", "OUTLINE", "Review-II Agenda & Project Structure")

outline_cards = [
    ("01", "Introduction & Motivation", "Context of digital fraud & sub-second latency"),
    ("02", "Problem Statement & Objectives", "4 Review-II milestones & zero-human goals"),
    ("03", "Requirements Analysis", "Functional (FR1-4) & Non-Functional (NFR1-4) specs"),
    ("04", "Alternative Solutions & Trade-offs", "Model comparison & bank-side placement proof"),
    ("05", "Complete System Architecture", "5-tier decoupled microservice architecture"),
    ("06", "Detailed Design & Data Flow", "5-step transaction lifecycle & automated OTP"),
    ("07", "Implementation Progress", "13-phase completion & 300+ passing test suite"),
    ("08", "Testing & Quantitative Results", "99.97% accuracy, 28ms inference, 99.9% novel catch"),
    ("09", "Conclusion & Future Scope", "Key takeaways, GNNs & online continuous learning")
]

for idx, (num, title, desc) in enumerate(outline_cards):
    row = idx // 3
    col = idx % 3
    left = 1.85 + col * 3.65
    top = 1.85 + row * 1.55
    c = add_accent_card(s2, left, top, 3.5, 1.4)
    tf = c.text_frame
    tf.clear()
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = f"[{num}] {title}"
    p.font.name = 'Calibri'
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_DARK
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.name = 'Calibri'
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_SECONDARY
    p2.space_before = Pt(3)

# ==========================================
# SLIDE 3: INTRODUCTION
# ==========================================
s3 = prs.slides[2]
setup_header(s3, "02", "INTRODUCTION", "Financial Fraud Landscape & Motivation")

c_in1 = add_accent_card(s3, 1.85, 1.85, 5.25, 4.8)
fill_card(c_in1, "1. INDUSTRY CONTEXT & THREAT", [
    ("Rapid Digital Payment Growth", [
        "Exponential surge in UPI, Net Banking, and instant credit switches.",
        "High-velocity account draining and money mule syndicates execute in seconds."
    ]),
    ("Threat Complexity", [
        "Fraudsters adapt rapidly, creating novel zero-day attack typologies.",
        "Requires real-time automated intervention at the millisecond level."
    ])
])

c_in2 = add_accent_card(s3, 7.35, 1.85, 5.25, 4.8)
fill_card(c_in2, "2. LIMITATIONS & PROPOSED SOLUTION", [
    ("Existing Bottlenecks", [
        "Rule Engines: Rigid, high upkeep, and catch 0% of novel zero-day fraud.",
        "Black-Box ML: High accuracy but zero interpretability for audit & trust.",
        "Human Review Queues: 10s+ latency violates sub-second payment SLAs."
    ]),
    ("Our Proposed Innovation", [
        "Zero-human hybrid ML engine (Random Forest + Isolation Forest).",
        "Sub-30ms automated policy routing: APPROVE, BLOCK, or Step-Up OTP.",
        "Local Explainable AI (SHAP) + on-premise GenAI (LLaMA 3.2) narratives."
    ])
], title_color=SUCCESS_GREEN)

# ==========================================
# SLIDE 4: PROBLEM STATEMENT & OBJECTIVES
# ==========================================
s4 = prs.slides[3]
setup_header(s4, "03", "PROBLEM STATEMENT & OBJECTIVES", "Core Problem & Review-II Scope")

c_ps = add_accent_card(s4, 1.85, 1.8, 10.75, 1.45, bg_color=CARD_BG)
tf = c_ps.text_frame
tf.clear()
tf.margin_left = Inches(0.25)
tf.margin_top = Inches(0.12)
p = tf.paragraphs[0]
p.text = "PROBLEM STATEMENT"
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = RED_ACCENT

p2 = tf.add_paragraph()
p2.text = "Digital payment switches lack autonomous, explainable fraud detection systems capable of intercepting novel zero-day attacks in real time (<30ms) without creating high false-positive friction for legitimate banking customers."
p2.font.name = 'Calibri'
p2.font.size = Pt(13)
p2.font.color.rgb = TEXT_DARK
p2.space_before = Pt(3)

objs = [
    ("Objective 1: Hybrid ML Detection Engine", "Blend Supervised (RF) and Unsupervised (Isolation Forest) models to simultaneously capture known fraud signatures and zero-day anomalies."),
    ("Objective 2: Sub-30ms Policy Routing", "Implement a zero-human decision pipeline routing transactions into APPROVE, BLOCK, or dynamic Step-up OTP within 30 ms."),
    ("Objective 3: Explainable AI & GenAI Narration", "Provide real-time TreeSHAP feature attributions paired with local on-premise GenAI (LLaMA 3.2) natural language audit summaries."),
    ("Objective 4: Production Switch Integration", "Build and validate standard UPI switch payload adapters and live HMAC-SHA256 authenticated Razorpay webhook processing.")
]

for idx, (title, desc) in enumerate(objs):
    row = idx // 2
    col = idx % 2
    left = 1.85 + col * 5.5
    top = 3.45 + row * 1.55
    c = add_accent_card(s4, left, top, 5.25, 1.4)
    tf = c.text_frame
    tf.clear()
    tf.margin_left = Inches(0.25)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(13.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_DARK
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.name = 'Calibri'
    p2.font.size = Pt(11.5)
    p2.font.color.rgb = TEXT_SECONDARY
    p2.space_before = Pt(2)

# ==========================================
# SLIDE 5: FUNCTIONAL & NON-FUNCTIONAL REQUIREMENTS
# ==========================================
s5 = prs.slides[4]
setup_header(s5, "04", "REQUIREMENTS ANALYSIS", "Functional & Non-Functional Specifications")

c_fr = add_accent_card(s5, 1.85, 1.85, 5.25, 4.8)
fill_card(c_fr, "FUNCTIONAL REQUIREMENTS (FR)", [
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
], body_size=Pt(13), sub_size=Pt(11))

c_nfr = add_accent_card(s5, 7.35, 1.85, 5.25, 4.8)
fill_card(c_nfr, "NON-FUNCTIONAL REQUIREMENTS (NFR)", [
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
], title_color=SUCCESS_GREEN, body_size=Pt(13), sub_size=Pt(11))

# ==========================================
# SLIDE 6: ALTERNATIVE SOLUTIONS & TRADE-OFF ANALYSIS
# ==========================================
s6 = prs.slides[5]
setup_header(s6, "05", "TRADE-OFF ANALYSIS", "Comparative Evaluation & Placement Discovery")

c_tab = add_accent_card(s6, 1.85, 1.85, 10.75, 2.5)
fill_card(c_tab, "PARADIGM COMPARISON", [
    ("Rule-Based Engines: Fast & interpretable, but rigid and catches 0% of novel zero-day fraud.", []),
    ("Supervised ML Only (RF/XGBoost): High precision on known fraud (99.7%), but blind to new attack typologies.", []),
    ("Unsupervised ML Only (Isolation Forest): Catches novel anomalies, but suffers high false-positive rate (Precision: 39.6%).", []),
    ("Proposed Hybrid Engine: Achieves 99.97% accuracy, 99.76% precision, and catches 99.9% of unseen fraud types.", [])
], body_size=Pt(12.5), sub_size=Pt(11))

c_trade = add_accent_card(s6, 1.85, 4.55, 10.75, 2.1, bg_color=CARD_BG)
fill_card(c_trade, "ARCHITECTURAL PLACEMENT DISCOVERY: BANK-SIDE VS. MERCHANT-SIDE", [
    ("Bank-Side (Beneficiary-Blind): 96.0% decision retention; 0 frauds silently approved.", []),
    ("Merchant-Side (Payer-Blind): Lacks sender ledger balance (where 68.3% feature importance lives); collapses fraud block rate from 95.3% to 0.7% (38% fraud silently approved).", []),
    ("Quantified Conclusion: Mathematically proves the detection engine must sit at the remitter bank switch.", [])
], title_color=SUCCESS_GREEN, body_size=Pt(12), sub_size=Pt(10.5))

# ==========================================
# SLIDE 7: COMPLETE SYSTEM ARCHITECTURE
# ==========================================
s7 = prs.slides[6]
setup_header(s7, "06", "SYSTEM ARCHITECTURE", "5-Tier Decoupled Microservices Architecture")

tiers = [
    ("1. Client Tier", ["UniPay: Customer UPI app simulator.", "FraudDesk: Bank ops real-time console."]),
    ("2. Core Backend (Spring Boot)", ["Port 8080: Ingestion, H2 Ledger DB.", "Policy Router & Safe Degraded Mode."]),
    ("3. ML Inference (Python Flask)", ["Port 5001: Scikit-Learn pipeline.", "Real-time Scoring (<28ms), RF + IF."]),
    ("4. Local GenAI & XAI Layer", ["TreeSHAP: Exact local contributions.", "Ollama LLaMA 3.2: Lazy plain audit write-up."]),
    ("5. Integration Gateways", ["UPI Adapter: Standard UPI switch mapping.", "Razorpay Live: HMAC webhook + tunnel."])
]

for idx, (title, items) in enumerate(tiers):
    col = idx % 3 if idx < 3 else (idx - 3)
    row = 0 if idx < 3 else 1
    left = 1.85 + col * 3.65 if idx < 3 else (3.65 + (idx - 3) * 3.65)
    top = 1.85 + row * 1.75
    c = add_accent_card(s7, left, top, 3.5, 1.6)
    fill_card(c, title, items, body_size=Pt(11.5), sub_size=Pt(10))

c_ts = add_accent_card(s7, 1.85, 5.5, 10.75, 0.95, bg_color=CARD_BG)
tf = c_ts.text_frame
tf.clear()
tf.margin_left = Inches(0.25)
tf.margin_top = Inches(0.12)
p = tf.paragraphs[0]
p.text = "Technology Stack: Java 21 · Spring Boot 3 · Python 3.12 · Flask · Scikit-Learn · TreeSHAP · Ollama (LLaMA 3.2) · H2 DB · Maven · Cloudflared"
p.font.name = 'Calibri'
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = RED_ACCENT
p.alignment = PP_ALIGN.CENTER

# ==========================================
# SLIDE 8: DETAILED DESIGN & DATA FLOW
# ==========================================
s8 = prs.slides[7]
setup_header(s8, "07", "DETAILED DESIGN & DATA FLOW", "5-Step Transaction Processing Lifecycle")

flow_steps = [
    ("Step 1: Ingestion", "Payment received via UniPay / Razorpay webhook to Spring Boot `/api/transactions`."),
    ("Step 2: Ledger Validation", "Authoritative sender balance retrieved from H2 ledger; prevents client payload tampering."),
    ("Step 3: Real-Time Inference", "Flask `/predict` extracts 10 features; RF and IsoForest calculate blended score in <28ms."),
    ("Step 4: Policy Routing", "Score <0.35: APPROVE (93.8%) | >0.75: BLOCK (4.1%) | 0.35-0.75 or Disagree: Step-up OTP (2.1%)."),
    ("Step 5: Lazy XAI Narration", "SHAP tags attached instantly; LLaMA 3.2 natural narrative fetched lazily (~3.7s) on console inspect.")
]

for idx, (step_title, step_desc) in enumerate(flow_steps):
    top = 1.85 + idx * 0.95
    c = add_accent_card(s8, 1.85, top, 10.75, 0.85)
    tf = c.text_frame
    tf.clear()
    tf.margin_left = Inches(0.25)
    tf.margin_top = Inches(0.1)
    p = tf.paragraphs[0]
    p.text = f"{step_title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = RED_ACCENT
    
    run = p.add_run()
    run.text = step_desc
    run.font.bold = False
    run.font.color.rgb = TEXT_DARK

# ==========================================
# SLIDE 9: IMPLEMENTATION & UNIT-LEVEL PROGRESS
# ==========================================
s9 = prs.slides[8]
setup_header(s9, "08", "IMPLEMENTATION PROGRESS", "Phase Milestones & Verification Suite")

c_ph = add_accent_card(s9, 1.85, 1.85, 5.25, 4.8)
fill_card(c_ph, "PHASE MILESTONES (100% COMPLETE)", [
    ("Phase 1–2 (Data & ML Pipeline)", [
        "6.3M PaySim dataset feature engineering, SMOTE balancing, Hybrid Model training."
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
], body_size=Pt(12.5), sub_size=Pt(11))

c_ver = add_accent_card(s9, 7.35, 1.85, 5.25, 4.8)
fill_card(c_ver, "300+ PASSING AUTOMATED TESTS", [
    ("API & Correctness Tests", [
        "44 API & validation checks (`test_api.py`)",
        "13 TreeSHAP XAI correctness checks (`test_explain.py`)",
        "36 GenAI guardrails & fallback checks (`test_genai.py`)"
    ]),
    ("Integration & Security Tests", [
        "66 UPI switch schema adapter checks (`test_upi.py`)",
        "34 Ledger & device trust checks (`test_ledger.py`)",
        "74 Razorpay webhook & HMAC checks (`test_webhook.py`)",
        "33 Java backend HTTP & degraded tests (`test_backend.py`)"
    ]),
    ("End-to-End Scenarios", [
        "7 automated acceptance suites (R0–R7) verifying live policy routes."
    ])
], title_color=SUCCESS_GREEN, body_size=Pt(12.5), sub_size=Pt(11))

# ==========================================
# SLIDE 10: TESTING & RESULTS
# ==========================================
s10 = prs.slides[9]
setup_header(s10, "09", "TESTING & RESULTS", "Quantitative Evaluation & Benchmarks")

# 4 Metric KPI Cards
kpis = [
    ("99.97%", "Overall Accuracy"),
    ("99.76%", "Precision (Low False Alarms)"),
    ("99.9%", "Novel Zero-Day Catch"),
    ("28 ms", "Median Scoring Latency")
]

for idx, (val, label) in enumerate(kpis):
    left = 1.85 + idx * 2.75
    c = add_accent_card(s10, left, 1.85, 2.55, 1.35, bg_color=SUCCESS_BG, border_color=SUCCESS_BORDER)
    tf = c.text_frame
    tf.clear()
    tf.margin_left = Inches(0.15)
    tf.margin_top = Inches(0.12)
    p = tf.paragraphs[0]
    p.text = val
    p.font.name = 'Georgia'
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = SUCCESS_GREEN
    p.alignment = PP_ALIGN.CENTER
    
    p2 = tf.add_paragraph()
    p2.text = label
    p2.font.name = 'Calibri'
    p2.font.size = Pt(11)
    p2.font.color.rgb = TEXT_SECONDARY
    p2.alignment = PP_ALIGN.CENTER

c_t1 = add_accent_card(s10, 1.85, 3.4, 5.25, 3.25)
fill_card(c_t1, "MODEL EVALUATION (40,000 TEST TXNS)", [
    ("Confusion Matrix Metrics", [
        "True Negatives: 38,353 | True Positives: 1,636",
        "False Positives: 4 (softened by OTP challenge)",
        "False Negatives: 7 (costly misses minimized)"
    ]),
    ("Advanced Discrimination", [
        "PR-AUC: 0.9977 (Precision-Recall Curve Area)",
        "ROC-AUC: 0.9989 | F1-Score: 0.9966"
    ])
], body_size=Pt(12), sub_size=Pt(10.5))

c_t2 = add_accent_card(s10, 7.35, 3.4, 5.25, 3.25)
fill_card(c_t2, "ZERO-DAY RESILIENCE & LATENCY", [
    ("Novel Fraud Blindness Test", [
        "Blinded Supervised Model: Caught 96.0% (787/820).",
        "Isolation Forest: Rescued 32 unseen frauds.",
        "Combined Hybrid Catch: 99.9% (819 of 820 caught)."
    ]),
    ("Latency Benchmarks", [
        "Real-Time Scoring: 28 ms (median SLA < 50ms).",
        "GenAI Narration: 3.7 s (asynchronously decoupled)."
    ])
], title_color=SUCCESS_GREEN, body_size=Pt(12), sub_size=Pt(10.5))

# ==========================================
# SLIDE 11: CONCLUSION & FUTURE SCOPE
# ==========================================
s11 = prs.slides[10]
setup_header(s11, "10", "CONCLUSION & FUTURE SCOPE", "Summary of Contributions & Future Work")

c_co = add_accent_card(s11, 1.85, 1.85, 5.25, 4.8)
fill_card(c_co, "CONCLUSION & CONTRIBUTIONS", [
    ("Production-Ready Platform", [
        "Delivered a zero-human-in-the-loop fraud detection architecture with 99.97% accuracy."
    ]),
    ("Zero-Day Anomaly Detection", [
        "Validated that combining Supervised (RF) and Unsupervised (Isolation Forest) captures 99.9% of novel attacks."
    ]),
    ("Sub-30ms Real-Time Inference", [
        "Achieved <28ms decisioning with local TreeSHAP and on-premise LLaMA 3.2 audit narration."
    ]),
    ("Production Switch Integration", [
        "Demonstrated live compatibility with UPI schemas and Razorpay webhooks with server-side ledger checks."
    ])
], body_size=Pt(12.5), sub_size=Pt(11))

c_fu = add_accent_card(s11, 7.35, 1.85, 5.25, 4.8)
fill_card(c_fu, "FUTURE SCOPE & ENHANCEMENTS", [
    ("Graph Neural Networks (GNNs)", [
        "Integrate PyTorch Geometric to detect multi-hop money mule syndicates and cyclic fund routing."
    ]),
    ("Continuous Online Learning", [
        "Implement automated retraining pipelines driven by customer-verified chargeback feedback streams."
    ]),
    ("Edge Acceleration", [
        "Deploy models via ONNX Runtime / TensorRT for sub-10ms edge inference in core payment switches."
    ]),
    ("Multi-Modal Behavioral Biometrics", [
        "Integrate device motion and touch dynamics into dynamic step-up verification."
    ])
], title_color=SUCCESS_GREEN, body_size=Pt(12.5), sub_size=Pt(11))

# ==========================================
# SLIDE 12: THANK YOU (DARK THEME)
# ==========================================
s12 = prs.slides[11]
for s in s12.shapes:
    if s.name == "Text 1":
        s.text_frame.clear()
        p = s.text_frame.paragraphs[0]
        p.text = "Thank You"
        p.font.name = 'Georgia'
        p.font.size = Pt(52)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
    elif s.name == "Text 3":
        s.text_frame.clear()
        p = s.text_frame.paragraphs[0]
        p.text = "Questions & Discussion"
        p.font.name = 'Calibri'
        p.font.size = Pt(20)
        p.font.color.rgb = TEXT_TITLE_SUB
        
        p2 = s.text_frame.add_paragraph()
        p2.text = "Live Demonstration Ready (UniPay & FraudDesk)"
        p2.font.name = 'Calibri'
        p2.font.size = Pt(16)
        p2.font.color.rgb = RED_ACCENT
        p2.space_before = Pt(10)
    elif s.name == "Text 4":
        s.text_frame.clear()
        p = s.text_frame.paragraphs[0]
        p.text = "Explainable Real-Time Fraud Detection  ·  Team CSE-1  ·  Review 2"
        p.font.name = 'Calibri'
        p.font.size = Pt(13)
        p.font.color.rgb = TEXT_LIGHT_BLUE

# Save the updated presentation
prs.save('Review_II_Fraud_Detection_System.pptx')
prs.save('REVIEW-II PPT Template (1).pptx')
print("Successfully generated styled Review-2 presentation matching Review 1 design system!")
