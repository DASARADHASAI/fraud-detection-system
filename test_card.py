from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

prs = Presentation('REVIEW-II PPT Template (1).pptx')
s = prs.slides[3]
print("Testing shape addition...")
shape = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1), Inches(2), Inches(5), Inches(4))
shape.fill.solid()
shape.fill.fore_color.rgb = RGBColor(245, 248, 252)
shape.line.color.rgb = RGBColor(219, 228, 240)
print("Success adding shape")
