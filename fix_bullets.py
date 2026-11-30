import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation('Review_II_Fraud_Detection_System.pptx')

# Fix Slide 2 (Outline): Ensure all 9 points are clean bullets
s2 = prs.slides[1]
for s in list(s2.shapes):
    if s.name == "Content Placeholder 8" or ("TextBox" in s.name and s.top > Inches(1.5)):
        left, top, width, height = Inches(0.92), Inches(1.8), Inches(11.5), Inches(4.8)
        sp = s._element
        sp.getparent().remove(sp)
        
        txBox = s2.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        tf.word_wrap = True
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
        first = True
        for it in outline_items:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = "•  " + it
            p.font.name = 'Calibri'
            p.font.size = Pt(20)
            p.space_after = Pt(6)

# Fix Slide 12 (Thank You): Clean centered text box with no bullets
s12 = prs.slides[11]
for s in list(s12.shapes):
    if s.name == "Content Placeholder 8" or ("TextBox" in s.name and s.top > Inches(1.5)):
        sp = s._element
        sp.getparent().remove(sp)
        
txBox = s12.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.3), Inches(4.0))
tf = txBox.text_frame
tf.word_wrap = True

p1 = tf.paragraphs[0]
p1.text = "THANK YOU"
p1.font.name = 'Calibri'
p1.font.size = Pt(40)
p1.font.bold = True
p1.alignment = PP_ALIGN.CENTER

p2 = tf.add_paragraph()
p2.text = "Questions & Discussion"
p2.font.name = 'Calibri'
p2.font.size = Pt(22)
p2.alignment = PP_ALIGN.CENTER
p2.space_before = Pt(18)

p3 = tf.add_paragraph()
p3.text = "Live Demonstration Ready (UniPay & FraudDesk)"
p3.font.name = 'Calibri'
p3.font.size = Pt(16)
p3.font.color.rgb = RGBColor(37, 99, 235)
p3.alignment = PP_ALIGN.CENTER
p3.space_before = Pt(16)

prs.save('Review_II_Fraud_Detection_System.pptx')
prs.save('REVIEW-II PPT Template (1).pptx')
print("Successfully fixed outline and thank you slides.")
