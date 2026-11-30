import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation('REVIEW-II PPT Template (1).pptx')

# Helper to format text frame with clean bullet points
def set_bullet_points(tf, bullet_list, title_text=None, body_font_size=Pt(22), sub_font_size=Pt(18)):
    tf.clear()
    tf.word_wrap = True
    
    first = True
    for item in bullet_list:
        if isinstance(item, tuple):
            # (main_bullet, [sub_bullets])
            main_text, subs = item
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = main_text
            p.font.name = 'Calibri'
            p.font.size = body_font_size
            p.font.bold = True
            p.level = 0
            p.space_after = Pt(6)
            
            for sub in subs:
                sp = tf.add_paragraph()
                sp.text = sub
                sp.font.name = 'Calibri'
                sp.font.size = sub_font_size
                sp.font.bold = False
                sp.level = 1
                sp.space_after = Pt(4)
        else:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = item
            p.font.name = 'Calibri'
            p.font.size = body_font_size
            p.level = 0
            p.space_after = Pt(8)

# Slide 2: Title Slide
s2 = prs.slides[1]
for shape in s2.shapes:
    if shape.name == "Title 1":
        shape.text_frame.clear()
        p = shape.text_frame.paragraphs[0]
        p.text = "REVIEW-II: Explainable Real-Time Fraud Detection Using a Hybrid Machine Learning Model"
        p.font.name = 'Calibri'
        p.font.size = Pt(28)
        p.font.bold = True
    elif shape.name == "Content Placeholder 2":
        shape.text_frame.clear()
        p1 = shape.text_frame.paragraphs[0]
        p1.text = "Presented by:"
        p1.font.name = 'Calibri'
        p1.font.size = Pt(20)
        p1.font.bold = True
        
        p2 = shape.text_frame.add_paragraph()
        p2.text = "Student Name: [Your Name]"
        p2.font.name = 'Calibri'
        p2.font.size = Pt(18)
        
        p3 = shape.text_frame.add_paragraph()
        p3.text = "Register No: [Your Reg. No]"
        p3.font.name = 'Calibri'
        p3.font.size = Pt(18)
        
        p4 = shape.text_frame.add_paragraph()
        p4.text = "Dept: Computer Science & Engineering"
        p4.font.name = 'Calibri'
        p4.font.size = Pt(18)

# Slide 4: INTRODUCTION
s4 = prs.slides[3]
for shape in s4.shapes:
    if shape.name == "Content Placeholder 8":
        bullets = [
            ("Rising Threat in Digital Banking:", [
                "Exponential growth in real-time payments (UPI / Net Banking) has led to complex, high-velocity fraud typologies.",
                "Zero-day fraud and rapid account draining require instant, automated intervention."
            ]),
            ("Limitations of Existing Approaches:", [
                "Traditional rule engines are rigid, high-maintenance, and fail to detect novel attack patterns.",
                "Black-box ML models lack interpretability, creating regulatory compliance and trust barriers.",
                "Manual human review queues cause 10s+ latency, violating sub-second transaction SLAs."
            ]),
            ("Proposed Solution & Core Contributions:", [
                "Zero-human-in-the-loop hybrid ML architecture (Random Forest + Isolation Forest).",
                "Sub-30ms automated transaction policy routing (Approve / Step-up OTP / Block).",
                "Local Explainable AI (SHAP) coupled with on-premise GenAI (LLaMA 3.2) audit narratives."
            ])
        ]
        set_bullet_points(shape.text_frame, bullets, body_font_size=Pt(20), sub_font_size=Pt(16))

# Slide 5: PROBLEM STATEMENT & OBJECTIVES
s5 = prs.slides[4]
for shape in s5.shapes:
    if shape.name == "Content Placeholder 8":
        bullets = [
            ("Problem Statement:", [
                "Digital payment switches lack autonomous, explainable fraud detection systems capable of intercepting novel zero-day attacks in real time (<30ms) without causing high false-positive friction for legitimate users."
            ]),
            ("Project Objectives (Review-II Scope):", [
                "1. Build Hybrid ML Engine: Blend Supervised (RF) and Unsupervised (Isolation Forest) models to detect known and zero-day fraud.",
                "2. Implement Autonomous Policy Router: Route transactions into APPROVE, BLOCK, or dynamic Step-up OTP with 0% human reviewer dependency.",
                "3. Develop XAI & GenAI Explainer: Provide real-time TreeSHAP feature attributions with on-premise LLaMA 3.2 natural language audit summaries.",
                "4. Live Gateway Integration: Integrate UPI switch adapters and HMAC-SHA256 verified Razorpay webhooks with server-side ledger balance validation."
            ])
        ]
        set_bullet_points(shape.text_frame, bullets, body_font_size=Pt(19), sub_font_size=Pt(15))

# Slide 6: FUNCTIONAL & NON-FUNCTIONAL REQUIREMENTS
s6 = prs.slides[5]
for shape in s6.shapes:
    if shape.name == "Content Placeholder 8":
        bullets = [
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
        set_bullet_points(shape.text_frame, bullets, body_font_size=Pt(19), sub_font_size=Pt(15))

# Slide 7: ALTERNATIVE SOLUTIONS & TRADE-OFF ANALYSIS
s7 = prs.slides[6]
for shape in s7.shapes:
    if shape.name == "Content Placeholder 8":
        bullets = [
            ("Comparative Analysis of Fraud Detection Approaches:", [
                "Rule-Based Engines: Fast & interpretable, but rigid and catches 0% of novel zero-day fraud.",
                "Supervised ML Only (RF/XGBoost): High precision on known fraud (99.7%), but blind to new attack typologies.",
                "Unsupervised ML Only (Isolation Forest): Catches novel anomalies, but suffers high false-positive rate (Precision: 39.6%).",
                "Proposed Hybrid Model: Achieves 99.97% accuracy, 99.76% precision, and catches 99.9% of unseen fraud types."
            ]),
            ("Architectural Trade-Off: Bank-Side vs Merchant-Side Deployment:", [
                "Bank-Side (Beneficiary-Blind): 96.0% decision retention; 0 frauds silently approved.",
                "Merchant-Side (Payer-Blind): Lacks sender ledger balance (where 68.3% feature importance lives); collapses fraud block rate from 95.3% to 0.7% (38% fraud silently approved).",
                "Quantified Finding: Mathematically proves system must sit at the remitter bank switch."
            ])
        ]
        set_bullet_points(shape.text_frame, bullets, body_font_size=Pt(18), sub_font_size=Pt(14))

# Slide 8: COMPLETE SYSTEM ARCHITECTURE
s8 = prs.slides[7]
for shape in s8.shapes:
    if shape.name == "Content Placeholder 8":
        bullets = [
            ("Multi-Tier Microservice Architecture:", [
                "Client Layer: UniPay (Customer UPI app simulator) & FraudDesk (Bank Real-time Ops Console).",
                "Application Layer (Java 21 / Spring Boot 3 - Port 8080): REST intake, H2 Ledger DB, Policy Routing Engine, Degraded Mode Handler.",
                "Machine Learning Layer (Python / Flask - Port 5001): Real-time feature pipeline, Hybrid Scoring Engine, TreeSHAP explainer.",
                "GenAI Layer: Local Ollama runtime serving LLaMA 3.2 for zero-cost, private audit narration.",
                "Gateway Integration: UPI switch mapping adapter (`/predict/upi`) & Razorpay live webhook tunnel."
            ]),
            ("Technology Stack & Rationale:", [
                "Languages & Frameworks: Java 21 (Spring Boot 3) for enterprise robustness; Python 3.12 (Flask, Scikit-Learn) for ML/XAI.",
                "Database & Tooling: H2 In-Memory DB, Maven, Ollama (LLaMA 3.2), Cloudflared Tunnel, SMOTE, TreeSHAP."
            ])
        ]
        set_bullet_points(shape.text_frame, bullets, body_font_size=Pt(19), sub_font_size=Pt(15))

# Slide 9: DETAILED DESIGN & DATA FLOW
s9 = prs.slides[8]
for shape in s9.shapes:
    if shape.name == "Content Placeholder 8":
        bullets = [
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
        set_bullet_points(shape.text_frame, bullets, body_font_size=Pt(19), sub_font_size=Pt(15))

# Slides 10, 11, 12 need content textboxes added
def add_content_box(slide, bullets, top_in=1.8, height_in=4.4, body_font_size=Pt(19), sub_font_size=Pt(15)):
    txBox = slide.shapes.add_textbox(Inches(0.9), Inches(top_in), Inches(11.5), Inches(height_in))
    tf = txBox.text_frame
    set_bullet_points(tf, bullets, body_font_size=body_font_size, sub_font_size=sub_font_size)

# Slide 10: IMPLEMENTATION & UNIT-LEVEL PROGRESS
s10 = prs.slides[9]
s10_bullets = [
    ("Phase-Wise Implementation Milestones (100% Completed):", [
        "Phase 1–2 (Data & ML Pipeline): PaySim 6.3M dataset feature engineering, SMOTE balancing, Hybrid Model training.",
        "Phase 3–5 (XAI & API Service): TreeSHAP engine, Ollama LLaMA 3.2 GenAI agent integration, Flask REST API.",
        "Phase 6–7 (Backend & Console): Spring Boot 3 microservice, automated routing engine, FraudDesk real-time dashboard.",
        "Phase 8–13 (Integration & Gateways): UniPay simulator, UPI switch adapter, HMAC-verified Razorpay live webhook."
    ]),
    ("Unit-Level & Acceptance Testing Progress:", [
        "Comprehensive Test Suite Passing: 300+ automated test checks across Python and Java services.",
        "Test Breakdown: 44 API checks, 13 SHAP checks, 36 GenAI checks, 66 UPI tests, 34 Ledger tests, 74 Webhook tests, 33 Backend tests.",
        "End-to-End Scenarios: 7 automated acceptance test suites (R0–R7) validating full-flow policy decisions and edge cases."
    ])
]
add_content_box(s10, s10_bullets, top_in=1.8, height_in=4.4, body_font_size=Pt(19), sub_font_size=Pt(15))

# Slide 11: TESTING & RESULTS
s11 = prs.slides[10]
s11_bullets = [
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
add_content_box(s11, s11_bullets, top_in=1.8, height_in=4.4, body_font_size=Pt(18), sub_font_size=Pt(14))

# Slide 12: CONCLUSION & FUTURE SCOPE
s12 = prs.slides[11]
s12_bullets = [
    ("Conclusion & Key Achievements:", [
        "Successfully developed and demonstrated a production-ready, zero-human-in-the-loop fraud detection system.",
        "Proved that combining Supervised (RF) and Unsupervised (Isolation Forest) models delivers 99.97% accuracy while capturing 99.9% of novel zero-day attacks.",
        "Achieved <28ms decision latency with local TreeSHAP and LLaMA 3.2 explainability, with live UPI and Razorpay integration."
    ]),
    ("Future Scope:", [
        "Graph Neural Networks (GNNs): Implement graph topology learning to uncover multi-hop money mule syndicates.",
        "Continuous Online Learning: Implement automated retraining pipeline using verified customer chargeback streams.",
        "Edge Acceleration: Export models to ONNX Runtime / TensorRT for sub-10ms edge execution in core payment switches."
    ])
]
add_content_box(s12, s12_bullets, top_in=1.8, height_in=4.4, body_font_size=Pt(19), sub_font_size=Pt(15))

# Slide 13: Thank You
s13 = prs.slides[12]
for shape in s13.shapes:
    if shape.has_text_frame:
        shape.text_frame.clear()
        p = shape.text_frame.paragraphs[0]
        p.text = "THANK YOU\n\nQuestions & Answers"
        p.font.name = 'Calibri'
        p.font.size = Pt(36)
        p.font.bold = True
        p.alignment = PP_ALIGN.CENTER

prs.save('Review_II_Fraud_Detection_System.pptx')
print("Successfully generated Review_II_Fraud_Detection_System.pptx")
