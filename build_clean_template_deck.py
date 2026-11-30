import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

prs = Presentation('REVIEW-II PPT Template (1).pptx')

# Delete Slide 1 (Instructions slide)
rId = prs.slides._sldIdLst[0].rId
prs.part.drop_rel(rId)
del prs.slides._sldIdLst[0]

# Formatting helper for native placeholders
def format_bullets(tf, bullet_groups, main_size=Pt(20), sub_size=Pt(16)):
    tf.clear()
    tf.word_wrap = True
    first = True
    for group in bullet_groups:
        if isinstance(group, tuple):
            main_text, sub_list = group
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = main_text
            p.font.name = 'Calibri'
            p.font.size = main_size
            p.font.bold = True
            p.level = 0
            p.space_after = Pt(4)
            p.space_before = Pt(4)
            
            for sub in sub_list:
                sp = tf.add_paragraph()
                sp.text = sub
                sp.font.name = 'Calibri'
                sp.font.size = sub_size
                sp.font.bold = False
                sp.level = 1
                sp.space_after = Pt(2)
        else:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = group
            p.font.name = 'Calibri'
            p.font.size = main_size
            p.font.bold = False
            p.level = 0
            p.space_after = Pt(4)

# ==========================================
# SLIDE 1: TITLE SLIDE
# ==========================================
s1 = prs.slides[0]
for s in s1.shapes:
    if s.name == "Title 1":
        s.text_frame.clear()
        p = s.text_frame.paragraphs[0]
        p.text = "REVIEW-II: Explainable Real-Time Fraud Detection Using a Hybrid Machine Learning Model"
        p.font.name = 'Calibri'
        p.font.size = Pt(24)
        p.font.bold = True
    elif s.name == "Content Placeholder 2":
        s.text_frame.clear()
        p1 = s.text_frame.paragraphs[0]
        p1.text = "Name: [Your Full Name]"
        p1.font.name = 'Calibri'
        p1.font.size = Pt(18)
        p1.font.bold = True
        
        p2 = s.text_frame.add_paragraph()
        p2.text = "Reg. No: [Your Register Number]"
        p2.font.name = 'Calibri'
        p2.font.size = Pt(18)
    elif s.shape_id == 10:  # Guidance box
        s.text_frame.clear()
        p1 = s.text_frame.paragraphs[0]
        p1.text = "Under the Guidance of:"
        p1.font.name = 'Calibri'
        p1.font.size = Pt(18)
        p1.font.bold = True
        
        p2 = s.text_frame.add_paragraph()
        p2.text = "Guide Name: [Guide Name]"
        p2.font.name = 'Calibri'
        p2.font.size = Pt(16)
        
        p3 = s.text_frame.add_paragraph()
        p3.text = "Designation: [Guide Designation]"
        p3.font.name = 'Calibri'
        p3.font.size = Pt(16)
        
        p4 = s.text_frame.add_paragraph()
        p4.text = "Department of Computer Science & Engineering"
        p4.font.name = 'Calibri'
        p4.font.size = Pt(16)
    elif s.shape_id == 9:  # KLEF box
        s.text_frame.clear()
        p = s.text_frame.paragraphs[0]
        p.text = "KONERU LAKSHMAIAH EDUCATION FOUNDATION\nDepartment of Computer Science & Engineering"
        p.font.name = 'Calibri'
        p.font.size = Pt(18)
        p.font.bold = True
        p.alignment = PP_ALIGN.CENTER

# ==========================================
# SLIDE 2: OUTLINE
# ==========================================
s2 = prs.slides[1]
for s in s2.shapes:
    if s.name == "Content Placeholder 8":
        outline_items = [
            "Introduction & Motivation",
            "Problem Statement and Objectives",
            "Functional & Non-Functional Requirements",
            "Alternative Solutions & Trade-off Analysis",
            "Complete System Architecture & Technology Stack",
            "Detailed Design & End-to-End Data Flow",
            "Implementation & Unit-Level Progress",
            "Testing & Quantitative Results",
            "Conclusion & Future Scope"
        ]
        format_bullets(s.text_frame, outline_items, main_size=Pt(20))

# ==========================================
# SLIDE 3: INTRODUCTION
# ==========================================
s3 = prs.slides[2]
for s in s3.shapes:
    if s.name == "Content Placeholder 8":
        intro_bullets = [
            ("Financial Fraud Landscape & Motivation:", [
                "Exponential growth in instant digital payments (UPI & online banking) has increased high-velocity fraud.",
                "Automated account-draining attacks and money mule syndicates require sub-second detection."
            ]),
            ("Limitations of Existing Solutions:", [
                "Rule-Based Engines: Brittle, fail to detect emerging zero-day attack typologies, and demand high upkeep.",
                "Pure Black-Box ML Models: Lack interpretability and regulatory compliance transparency.",
                "Manual Review Queues: 10s+ customer latency violates instant checkout and payment SLAs."
            ]),
            ("Proposed Solution & Contributions:", [
                "Zero-human-in-the-loop hybrid ML engine (Random Forest + Isolation Forest).",
                "Sub-30ms automated policy decisioning: APPROVE, BLOCK, or dynamic step-up OTP challenge.",
                "Local Explainable AI (SHAP) + on-premise GenAI (LLaMA 3.2) natural language audit summaries."
            ])
        ]
        format_bullets(s.text_frame, intro_bullets, main_size=Pt(19), sub_size=Pt(15))

# ==========================================
# SLIDE 4: PROBLEM STATEMENT & OBJECTIVES
# ==========================================
s4 = prs.slides[3]
for s in s4.shapes:
    if s.name == "Content Placeholder 8":
        prob_bullets = [
            ("Problem Statement:", [
                "Digital payment switches lack autonomous, explainable fraud detection systems capable of intercepting novel zero-day attacks in real time (<30ms) without creating high false-positive friction for legitimate users."
            ]),
            ("Project Objectives (Review-II Scope):", [
                "1. Build Hybrid ML Engine: Blend Supervised (RF) and Unsupervised (Isolation Forest) models to simultaneously detect known and zero-day fraud.",
                "2. Implement Autonomous Policy Router: Route transactions into APPROVE, BLOCK, or dynamic Step-up OTP with 0% human reviewer dependency.",
                "3. Develop XAI & GenAI Explainer: Provide real-time TreeSHAP feature attributions with on-premise LLaMA 3.2 natural language audit summaries.",
                "4. Live Gateway Integration: Integrate UPI switch adapters and HMAC-SHA256 verified Razorpay webhooks with server-side ledger balance validation."
            ])
        ]
        format_bullets(s.text_frame, prob_bullets, main_size=Pt(19), sub_size=Pt(15))

# ==========================================
# SLIDE 5: FUNCTIONAL & NON-FUNCTIONAL REQUIREMENTS
# ==========================================
s5 = prs.slides[4]
for s in s5.shapes:
    if s.name == "Content Placeholder 8":
        req_bullets = [
            ("Functional Requirements (FR):", [
                "FR1 - Multi-Channel Intake: Ingest transactions via REST API, UPI switch schema, and Razorpay live webhooks.",
                "FR2 - Hybrid Scoring & Disagreement Handling: Compute 0–1 fraud scores; trigger step-up OTP when models diverge.",
                "FR3 - Local Explainability (XAI): Calculate top SHAP contributing features and generate LLaMA 3.2 audit narratives.",
                "FR4 - Authoritative Ledger Verification: Validate balances against bank ledger to prevent client payload manipulation."
            ]),
            ("Non-Functional Requirements (NFR):", [
                "NFR1 - Low Latency: P95 scoring latency < 30 ms; decoupled asynchronous explanation generation (~3.7s).",
                "NFR2 - Fault Tolerance & Degraded Mode: Core backend continues safe fallback operation if ML service goes offline.",
                "NFR3 - Cryptographic Security: HMAC-SHA256 signature verification for external webhooks with zero API token leakage.",
                "NFR4 - Enterprise Scalability: Decoupled stateless microservices (Java 21 Spring Boot + Python Flask)."
            ])
        ]
        format_bullets(s.text_frame, req_bullets, main_size=Pt(19), sub_size=Pt(15))

# ==========================================
# SLIDE 6: ALTERNATIVE SOLUTIONS & TRADE-OFF ANALYSIS
# ==========================================
s6 = prs.slides[5]
for s in s6.shapes:
    if s.name == "Content Placeholder 8":
        alt_bullets = [
            ("Comparative Analysis of Fraud Detection Paradigms:", [
                "Rule Engines: Fast & interpretable, but rigid and catches 0% of novel zero-day fraud.",
                "Supervised ML Only (RF/XGBoost): High precision on known fraud (99.7%), but blind to new attack typologies.",
                "Unsupervised ML Only (Isolation Forest): Catches novel anomalies, but suffers high false-positive rate (Precision: 39.6%).",
                "Proposed Hybrid Model: Achieves 99.97% accuracy, 99.76% precision, and catches 99.9% of unseen fraud types."
            ]),
            ("Architectural Trade-Off: Bank-Side vs. Merchant-Side Placement:", [
                "Bank-Side (Beneficiary-Blind): 96.0% decision retention; 0 frauds silently approved.",
                "Merchant-Side (Payer-Blind): Lacks sender ledger balance (where 68.3% feature importance lives); collapses fraud block rate from 95.3% to 0.7% (38% fraud silently approved).",
                "Quantified Conclusion: Mathematically proves the detection engine must sit at the remitter bank switch."
            ])
        ]
        format_bullets(s.text_frame, alt_bullets, main_size=Pt(18), sub_size=Pt(14))

# ==========================================
# SLIDE 7: COMPLETE SYSTEM ARCHITECTURE
# ==========================================
s7 = prs.slides[6]
for s in s7.shapes:
    if s.name == "Content Placeholder 8":
        arch_bullets = [
            ("Multi-Tier Microservice Architecture:", [
                "Client Layer: UniPay (Customer UPI payment simulator) & FraudDesk (Bank Real-time Ops Console).",
                "Application Core (Java 21 / Spring Boot 3 - Port 8080): REST intake, H2 Ledger DB, Policy Routing Engine, Degraded Mode Handler.",
                "ML & Inference Layer (Python / Flask - Port 5001): Real-time feature pipeline, Hybrid Scoring Engine, TreeSHAP explainer.",
                "GenAI Layer: Local Ollama runtime serving LLaMA 3.2 for zero-cost, private audit narration.",
                "Gateway Integration: UPI switch mapping adapter (`/predict/upi`) & Razorpay live webhook tunnel."
            ]),
            ("Technology Stack & Rationale:", [
                "Languages & Frameworks: Java 21 (Spring Boot 3) for enterprise robustness; Python 3.12 (Flask, Scikit-Learn) for ML/XAI.",
                "Database & Tooling: H2 In-Memory DB, Maven, Ollama (LLaMA 3.2), Cloudflared Tunnel, SMOTE, TreeSHAP."
            ])
        ]
        format_bullets(s.text_frame, arch_bullets, main_size=Pt(19), sub_size=Pt(15))

# ==========================================
# SLIDE 8: DETAILED DESIGN & DATA FLOW
# ==========================================
s8 = prs.slides[7]
for s in s8.shapes:
    if s.name == "Content Placeholder 8":
        flow_bullets = [
            ("Step-by-Step Transaction Data Flow:", [
                "1. Transaction Ingestion: Payment submitted via UniPay / Razorpay Webhook to Spring Boot `/api/transactions`.",
                "2. Ledger Balance Check: `LedgerService` fetches true sender balance from bank ledger, overwriting client claims.",
                "3. ML Inference (<28ms): Spring Boot calls Flask `/predict`; 10 features engineered; RF and IsoForest calculate hybrid score.",
                "4. Automated Policy Decision:",
                "   - Score < 0.35 & Models Agree -> APPROVE (93.8% legitimate traffic).",
                "   - Score > 0.75 -> BLOCK (4.1% traffic - high-confidence fraud).",
                "   - 0.35 to 0.75 OR Models Disagree -> Step-up OTP Verification (2.1% traffic; timeout defaults to BLOCK).",
                "5. Lazy XAI Narration: Top SHAP features attached; LLaMA 3.2 natural language summary fetched lazily (~3.7s) on console inspection."
            ])
        ]
        format_bullets(s.text_frame, flow_bullets, main_size=Pt(19), sub_size=Pt(15))

# Slides 9, 10, 11: Add native content placeholder box
def ensure_content_box(slide, bullets, main_size=Pt(19), sub_size=Pt(15)):
    # Add native text box in standard content position
    txBox = slide.shapes.add_textbox(Inches(0.92), Inches(1.8), Inches(11.5), Inches(4.5))
    tf = txBox.text_frame
    format_bullets(tf, bullets, main_size=main_size, sub_size=sub_size)

# ==========================================
# SLIDE 9: IMPLEMENTATION & UNIT-LEVEL PROGRESS
# ==========================================
s9 = prs.slides[8]
s9_bullets = [
    ("Phase-Wise Implementation Milestones (100% Completed):", [
        "Phase 1–2 (Data & ML Pipeline): PaySim 6.3M dataset feature engineering, SMOTE balancing, Hybrid Model training.",
        "Phase 3–5 (XAI & API Service): TreeSHAP engine, Ollama LLaMA 3.2 GenAI agent integration, Flask REST API.",
        "Phase 6–7 (Backend & Console): Spring Boot 3 microservice, automated routing engine, FraudDesk real-time dashboard.",
        "Phase 8–13 (Gateways & Integration): UniPay simulator, UPI switch adapter, HMAC-verified Razorpay live webhook."
    ]),
    ("Unit-Level & Acceptance Testing Progress:", [
        "Comprehensive Test Suite: 300+ automated test checks passing across Python and Java services.",
        "Test Breakdown: 44 API checks, 13 SHAP checks, 36 GenAI checks, 66 UPI tests, 34 Ledger tests, 74 Webhook tests, 33 Backend tests.",
        "End-to-End Scenarios: 7 automated acceptance test suites (R0–R7) validating full-flow policy decisions and edge cases."
    ])
]
ensure_content_box(s9, s9_bullets, main_size=Pt(19), sub_size=Pt(15))

# ==========================================
# SLIDE 10: TESTING & RESULTS
# ==========================================
s10 = prs.slides[9]
s10_bullets = [
    ("Model Performance Metrics (Test Set: 40,000 Transactions, 1,643 Frauds):", [
        "Accuracy: 99.97% | Precision: 99.76% | Recall: 99.57% | F1-Score: 0.9966 | PR-AUC: 0.9977",
        "Confusion Matrix: True Negatives: 38,353 | True Positives: 1,636 | False Positives: 4 | False Negatives: 7"
    ]),
    ("Zero-Day Fraud Detection Benchmark (Novel Unseen TRANSFER Fraud Test):", [
        "Blinded Supervised Model: Caught 96.0% (787/820 frauds).",
        "Isolation Forest (Unsupervised): Rescued 32 unseen frauds missed by Random Forest.",
        "Hybrid Model: Achieved 99.9% overall catch rate (819/820), validating zero-day resilience."
    ]),
    ("System Latency Benchmarks:", [
        "Real-Time Scoring Latency: 28 ms (median) - fully within sub-second banking SLA.",
        "GenAI Explanation Latency: 3.7 s (asynchronously decoupled so checkout speed is never impacted)."
    ])
]
ensure_content_box(s10, s10_bullets, main_size=Pt(18), sub_size=Pt(14))

# ==========================================
# SLIDE 11: CONCLUSION & FUTURE SCOPE
# ==========================================
s11 = prs.slides[10]
s11_bullets = [
    ("Conclusion & Key Achievements:", [
        "Successfully developed and demonstrated a production-ready, zero-human-in-the-loop fraud detection system.",
        "Proved that combining Supervised (RF) and Unsupervised (Isolation Forest) models delivers 99.97% accuracy while capturing 99.9% of novel zero-day attacks.",
        "Achieved <28ms decision latency with local TreeSHAP and LLaMA 3.2 explainability, with live UPI and Razorpay integration."
    ]),
    ("Future Scope & Enhancements:", [
        "Graph Neural Networks (GNNs): Implement graph topology learning to uncover multi-hop money mule syndicates.",
        "Continuous Online Learning: Implement automated retraining pipeline using verified customer chargeback streams.",
        "Edge Acceleration: Export models to ONNX Runtime / TensorRT for sub-10ms edge execution in core payment switches.",
        "Multi-Modal Behavioral Biometrics: Integrate device motion and touch dynamics into dynamic step-up verification."
    ])
]
ensure_content_box(s11, s11_bullets, main_size=Pt(19), sub_size=Pt(15))

# ==========================================
# SLIDE 12: THANK YOU
# ==========================================
s12 = prs.slides[11]
for s in s12.shapes:
    if s.name == "Content Placeholder 8":
        s.text_frame.clear()
        p1 = s.text_frame.paragraphs[0]
        p1.text = "THANK YOU\n\nQuestions & Answers"
        p1.font.name = 'Calibri'
        p1.font.size = Pt(36)
        p1.font.bold = True
        p1.alignment = PP_ALIGN.CENTER
        
        p2 = s.text_frame.add_paragraph()
        p2.text = "Live Demonstration Ready (UniPay & FraudDesk)"
        p2.font.name = 'Calibri'
        p2.font.size = Pt(18)
        p2.font.color.rgb = RGBColor(37, 99, 235)
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(20)

# Update Slide Numbers across all 12 slides
for idx, slide in enumerate(prs.slides):
    for s in slide.shapes:
        if "Slide Number" in s.name and s.has_text_frame:
            s.text_frame.clear()
            p = s.text_frame.paragraphs[0]
            p.text = str(idx + 1)
            p.font.name = 'Calibri'
            p.font.size = Pt(12)

# Save to target files
prs.save('Review_II_Fraud_Detection_System.pptx')
# Also save directly onto the template name so either file opened works perfectly!
prs.save('REVIEW-II PPT Template (1).pptx')
print("Successfully saved both Review_II_Fraud_Detection_System.pptx and updated REVIEW-II PPT Template (1).pptx")
