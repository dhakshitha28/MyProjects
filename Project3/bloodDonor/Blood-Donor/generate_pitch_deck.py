"""Generate Blood Donor pitch deck PPTX."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

RED = RGBColor(220, 38, 38)
DARK = RGBColor(31, 41, 55)
GRAY = RGBColor(75, 85, 99)
WHITE = RGBColor(255, 255, 255)

OUTPUT = r"c:\Users\DHAKSHITHA\Desktop\bloodDonor\Blood-Donor\Blood_Donor_Pitch_Deck.pptx"


def set_slide_bg(slide, r, g, b):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(r, g, b)


def add_title_box(slide, text, top, size=44, color=DARK, bold=True, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(Inches(0.6), Inches(top), Inches(8.8), Inches(1.2))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.alignment = align
    return tf


def add_bullets(slide, items, top=2.0, size=20, color=DARK, spacing=8):
    box = slide.shapes.add_textbox(Inches(0.8), Inches(top), Inches(8.4), Inches(4.5))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.level = 0
        p.space_after = Pt(spacing)
    return tf


def slide_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    set_slide_bg(slide, 220, 38, 38)

    t = slide.shapes.add_textbox(Inches(0.6), Inches(2.0), Inches(8.8), Inches(1.5))
    p = t.text_frame.paragraphs[0]
    p.text = "Blood Donor"
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    s = slide.shapes.add_textbox(Inches(0.6), Inches(3.4), Inches(8.8), Inches(0.8))
    p = s.text_frame.paragraphs[0]
    p.text = "Smart Blood Request & Donation Platform"
    p.font.size = Pt(24)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    tag = slide.shapes.add_textbox(Inches(0.6), Inches(4.3), Inches(8.8), Inches(0.6))
    p = tag.text_frame.paragraphs[0]
    p.text = "Right blood · Right donor · Right time"
    p.font.size = Pt(18)
    p.font.italic = True
    p.font.color.rgb = RGBColor(254, 226, 226)
    p.alignment = PP_ALIGN.CENTER

    foot = slide.shapes.add_textbox(Inches(0.6), Inches(5.8), Inches(8.8), Inches(1.0))
    tf = foot.text_frame
    for i, line in enumerate([
        "Presented by: Dhakshitha S",
        "KPR College of Arts Science and Research · 2026",
    ]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.size = Pt(16)
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER


def slide_problem(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_box(slide, "The Problem", 0.4, size=40, color=RED)
    add_title_box(slide, "Why do we need this platform?", 1.1, size=22, color=GRAY, bold=False)

    add_bullets(slide, [
        "Emergency-la blood venumna donors find panna hours eduthukum",
        "Phone calls & WhatsApp groups — slow, unorganised, no tracking",
        "Location, blood group match, donor availability — all manual check",
        "Hospitals & blood banks connect aaga separate systems use pannanum",
    ], top=2.0, size=22)

    box = slide.shapes.add_textbox(Inches(0.8), Inches(5.5), Inches(8.4), Inches(1.2))
    tf = box.text_frame
    p = tf.paragraphs[0]
    p.text = "Every 2 seconds, someone in the world needs blood. Delays can cost lives."
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = RED
    p.alignment = PP_ALIGN.CENTER


def slide_solution(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_box(slide, "Our Solution", 0.4, size=40, color=RED)
    add_title_box(slide, "One platform. Four roles. Zero confusion.", 1.05, size=22, color=GRAY, bold=False)

    intro = slide.shapes.add_textbox(Inches(0.8), Inches(1.7), Inches(8.4), Inches(0.8))
    p = intro.text_frame.paragraphs[0]
    p.text = (
        "Blood Donor is a web-based system that connects Users, Donors, "
        "Hospitals, and Blood Banks in a single smart platform."
    )
    p.font.size = Pt(18)
    p.font.color.rgb = DARK

    roles = [
        ("USER", "Request blood from donors or blood banks"),
        ("DONOR", "Accept / reject incoming requests nearby"),
        ("HOSPITAL", "Manage patients & send blood requests"),
        ("BLOOD BANK", "Manage inventory, approve & issue blood"),
    ]
    positions = [(0.8, 2.7), (5.0, 2.7), (0.8, 4.3), (5.0, 4.3)]
    for (title, desc), (left, top) in zip(roles, positions):
        box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(3.8), Inches(1.3))
        tf = box.text_frame
        p1 = tf.paragraphs[0]
        p1.text = title
        p1.font.size = Pt(20)
        p1.font.bold = True
        p1.font.color.rgb = RED
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(16)
        p2.font.color.rgb = DARK

    foot = slide.shapes.add_textbox(Inches(0.8), Inches(5.8), Inches(8.4), Inches(0.6))
    p = foot.text_frame.paragraphs[0]
    p.text = "GPS location + blood group matching = faster, smarter connections"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = RED
    p.alignment = PP_ALIGN.CENTER


def slide_features(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_box(slide, "Key Features", 0.4, size=40, color=RED)
    add_title_box(slide, "What makes Blood Donor different?", 1.05, size=22, color=GRAY, bold=False)

    features = [
        ("GPS Live Location", "Capture real-time location before every request"),
        ("Map-Based Search", "Find nearby donors on map (25 km radius)"),
        ("Smart Matching", "Blood group compatibility + 90-day cooldown"),
        ("Flexible Requests", "Send to selected donors OR broadcast nearby"),
        ("Blood Bank Module", "Inventory, approve/reject, issue history"),
        ("Live Dashboards", "Track pending, accepted & rejected requests"),
    ]
    cols = [(0.8, 2.0), (3.5, 2.0), (6.2, 2.0), (0.8, 4.0), (3.5, 4.0), (6.2, 4.0)]
    for (title, desc), (left, top) in zip(features, cols):
        box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(2.5), Inches(1.6))
        tf = box.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        p1.text = title
        p1.font.size = Pt(16)
        p1.font.bold = True
        p1.font.color.rgb = RED
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(13)
        p2.font.color.rgb = DARK


def slide_closing(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, 31, 41, 55)

    add_title_box(slide, "Built With Modern Technology", 0.4, size=36, color=WHITE)

    tech = slide.shapes.add_textbox(Inches(0.6), Inches(1.3), Inches(8.8), Inches(0.6))
    p = tech.text_frame.paragraphs[0]
    p.text = "React  ·  Spring Boot  ·  MySQL  ·  Docker  ·  JWT  ·  Leaflet Maps"
    p.font.size = Pt(18)
    p.font.color.rgb = RGBColor(254, 202, 202)
    p.alignment = PP_ALIGN.CENTER

    left = slide.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(4.2), Inches(2.8))
    tf = left.text_frame
    tf.word_wrap = True
    lines = [
        "HOW IT WORKS",
        "1. User / Hospital needs blood",
        "2. GPS + blood group + pincode entered",
        "3. System finds eligible nearby donors",
        "4. Donor accepts → request tracked live",
    ]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.size = Pt(16 if i == 0 else 14)
        p.font.bold = i == 0
        p.font.color.rgb = WHITE if i == 0 else RGBColor(209, 213, 219)

    right = slide.shapes.add_textbox(Inches(5.2), Inches(2.2), Inches(4.2), Inches(2.8))
    tf = right.text_frame
    tf.word_wrap = True
    lines = [
        "FUTURE SCOPE",
        "• Mobile app (Android / iOS)",
        "• SMS & WhatsApp alerts",
        "• AI emergency priority routing",
        "• State-wide blood bank network",
    ]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.size = Pt(16 if i == 0 else 14)
        p.font.bold = i == 0
        p.font.color.rgb = WHITE if i == 0 else RGBColor(209, 213, 219)

    close = slide.shapes.add_textbox(Inches(0.6), Inches(5.0), Inches(8.8), Inches(1.0))
    tf = close.text_frame
    p = tf.paragraphs[0]
    p.text = "Blood Donor saves lives by connecting\nthe right people at the right time."
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = RGBColor(254, 202, 202)
    p.alignment = PP_ALIGN.CENTER

    thanks = slide.shapes.add_textbox(Inches(0.6), Inches(6.2), Inches(8.8), Inches(0.8))
    p = thanks.text_frame.paragraphs[0]
    p.text = "Thank You  ·  Questions?"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER


def main():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    slide_cover(prs)
    slide_problem(prs)
    slide_solution(prs)
    slide_features(prs)
    slide_closing(prs)

    prs.save(OUTPUT)
    print(f"Created: {OUTPUT}")


if __name__ == "__main__":
    main()
