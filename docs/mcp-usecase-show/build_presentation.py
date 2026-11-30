#!/usr/bin/env python3
"""
Build the Cursor MCP → CRM Plus use-case Zoho Show PPTX.

  pip install -r requirements.txt
  python3 build_presentation.py

Import Cursor-MCP-Usecase-Demo.pptx into Zoho Show (File → Import).
"""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt
from lxml import etree

NAVY = RGBColor(0x0B, 0x1F, 0x3A)
RED = RGBColor(0xC4, 0x29, 0x2E)
GOLD = RGBColor(0xC4, 0x8A, 0x2B)
SLATE = RGBColor(0x4A, 0x55, 0x68)
MUTED = RGBColor(0x6B, 0x76, 0x88)
LIGHT = RGBColor(0xF3, 0xF5, 0xF8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0x1B, 0x24, 0x33)
TEAL = RGBColor(0x1F, 0x7A, 0x6E)

W = Inches(13.333)
H = Inches(7.5)
HERE = Path(__file__).resolve().parent
OUT = HERE / "Cursor-MCP-Usecase-Demo.pptx"
IMG = HERE / "images"

ORG = "org60040760589"
BASE = f"https://crm.zoho.com/crm/{ORG}"


def _set_run(run, size, color, bold=False, italic=False, font_name="Calibri"):
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic
    run.font.name = font_name
    rPr = run._r.get_or_add_rPr()
    ea = rPr.find(qn("a:ea"))
    if ea is None:
        ea = etree.SubElement(rPr, qn("a:ea"))
    ea.set("typeface", font_name)


def _font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
        if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def add_text(tf, text, size, color, bold=False, italic=False, align=PP_ALIGN.LEFT, space_after=6):
    p = tf.paragraphs[0] if not tf.paragraphs[0].text else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after)
    run = p.add_run()
    run.text = text
    _set_run(run, size, color, bold, italic)
    return p


def box(slide, l, t, w, h, fill=None, line=None):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
    sh.shadow.inherit = False
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill or WHITE
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
    return sh


def tb(slide, l, t, w, h):
    return slide.shapes.add_textbox(l, t, w, h)


def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def set_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def rail(slide):
    box(slide, Inches(0), Inches(0), Inches(0.14), H, NAVY)
    box(slide, Inches(0.14), Inches(0), W - Inches(0.14), Inches(0.08), RED)


def kicker(slide, text, y=Inches(0.28)):
    t = tb(slide, Inches(0.55), y, Inches(12.2), Inches(0.32))
    tf = t.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text.upper()
    _set_run(run, 12, RED, bold=True)


def title_block(slide, text, y=Inches(0.55), size=36):
    t = tb(slide, Inches(0.55), y, Inches(12.2), Inches(1.0))
    tf = t.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    _set_run(run, size, NAVY, bold=True)


def footer(slide, scene, cue=None):
    t = tb(slide, Inches(0.55), Inches(7.12), Inches(8.5), Inches(0.28))
    tf = t.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = f"Cursor · MCP · CRM Plus  ·  {scene}"
    _set_run(run, 11, MUTED)
    if cue:
        t2 = tb(slide, Inches(7.2), Inches(7.12), Inches(5.6), Inches(0.28))
        tf2 = t2.text_frame
        p2 = tf2.paragraphs[0]
        p2.alignment = PP_ALIGN.RIGHT
        run2 = p2.add_run()
        run2.text = cue
        _set_run(run2, 11, RED, bold=True)


def bullets(slide, items, left=Inches(0.7), top=Inches(1.7), width=Inches(11.8), size=20):
    t = tb(slide, left, top, width, Inches(5.0))
    tf = t.text_frame
    tf.word_wrap = True
    first = True
    for item in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(14)
        run = p.add_run()
        run.text = f"•  {item}"
        _set_run(run, size, INK)


def fit_picture(slide, path, left, top, width, height):
    path = Path(path)
    left, top, width, height = int(left), int(top), int(width), int(height)
    with Image.open(path) as im:
        iw, ih = im.size
    box_a = width / height
    img_a = iw / ih
    if img_a > box_a:
        nw = width
        nh = int(width / img_a)
        top = top + (height - nh) // 2
    else:
        nh = height
        nw = int(height * img_a)
        left = left + (width - nw) // 2
    slide.shapes.add_picture(str(path), left, top, nw, nh)


def add_screenshot_slide(prs, kicker_txt, title, path, caption, notes, cue=None):
    s = blank(prs)
    rail(s)
    kicker(s, kicker_txt)
    title_block(s, title, y=Inches(0.48), size=28)
    box(s, Inches(0.5), Inches(1.32), Inches(12.3), Inches(5.6), LIGHT)
    fit_picture(s, path, Inches(0.62), Inches(1.42), Inches(12.06), Inches(5.4))
    footer(s, caption, cue)
    set_notes(s, notes)
    return s


def make_frame(name, kicker_txt, cue, body_lines):
    IMG.mkdir(parents=True, exist_ok=True)
    im = Image.new("RGB", (1600, 900), (243, 245, 248))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 18, 900], fill=(11, 31, 58))
    d.rectangle([18, 0, 1600, 10], fill=(196, 41, 46))
    d.rectangle([80, 140, 1520, 800], outline=(196, 41, 46), width=3, fill=(255, 255, 255))
    d.text((80, 48), kicker_txt.upper(), fill=(196, 41, 46), font=_font(28, bold=True))
    d.text((100, 190), "Drop live CRM / Cursor screenshot here", fill=(11, 31, 58), font=_font(34, bold=True))
    d.text((100, 270), cue, fill=(31, 122, 110), font=_font(28, bold=True))
    y = 360
    for line in body_lines:
        d.text((100, y), line, fill=(74, 85, 104), font=_font(26))
        y += 44
    d.text(
        (80, 830),
        "Capture in Cooper and Co CRM Plus before presenting. Blur org name and login.",
        fill=(107, 118, 136),
        font=_font(20),
    )
    dest = IMG / name
    im.save(dest, "JPEG", quality=85, optimize=True)
    print("frame", name, dest.stat().st_size)
    return dest


def prepare_images():
    """Keep the live stills. Only draw frames we do not have yet."""
    IMG.mkdir(parents=True, exist_ok=True)
    have = [
        "01-zoho-mcp-add-to-cursor.jpg",
        "02-cursor-mcp-panel.jpg",
        "03-instruct-screenshots.jpg",
        "04-crmplus-accounts.jpg",
    ]
    for name in have:
        path = IMG / name
        if not path.exists():
            raise SystemExit(f"Missing screenshot {path}")
        print("keep", name, path.stat().st_size)
    make_frame(
        "05-final-screenshot.jpg",
        "4 · Final screenshot",
        "Wireless Telemetry result in Ed Nova",
        [
            "Drop the hero still of the finished test-account build.",
            "This is the shot that sits on the result of the use case.",
        ],
    )
    make_frame(
        "06-published-usecase.jpg",
        "5 · Published",
        "Wireless Telemetry CRM Plus on zoho.com",
        [
            "Drop the live published use-case page.",
            "This is the close of the deck.",
        ],
    )
    # Retire earlier placeholder names so the zip matches this prompt.
    for stale in [
        "07-prompt-screenshots.jpg",
        "10-crm-permian-account.jpg",
        "11-crm-rfq-lead.jpg",
        "12-crm-territory-workflows.jpg",
        "14-final-screenshot.jpg",
    ]:
        path = IMG / stale
        if path.exists():
            path.unlink()
            print("removed", stale)
    zip_path = HERE / "Cursor-MCP-Usecase-Screenshots.zip"
    with ZipFile(zip_path, "w", ZIP_DEFLATED) as zf:
        for img in sorted(IMG.glob("*.jpg")):
            zf.write(img, arcname=img.name)
    print("zip", zip_path, zip_path.stat().st_size)


def build():
    prepare_images()
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H

    s = blank(prs)
    box(s, Inches(0), Inches(0), W, H, NAVY)
    box(s, Inches(0), Inches(0), W, Inches(0.12), RED)
    t = tb(s, Inches(0.8), Inches(1.9), Inches(11.6), Inches(1.6))
    tf = t.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = "Cursor, Zoho MCP, the test account"
    _set_run(run, 40, WHITE, bold=True)
    t2 = tb(s, Inches(0.8), Inches(3.7), Inches(11.6), Inches(1.4))
    tf2 = t2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    run2 = p2.add_run()
    run2.text = "Wireless Telemetry on CRM Plus"
    _set_run(run2, 24, GOLD)
    p3 = tf2.add_paragraph()
    run3 = p3.add_run()
    run3.text = "Zoho MCP is the catalyst"
    _set_run(run3, 22, WHITE)
    set_notes(s, "Open on the reaction: Cursor and the test account are the reactants. Zoho MCP is the catalyst.")

    s = blank(prs)
    rail(s)
    kicker(s, "The reaction")
    title_block(s, "Cursor  ·  Zoho MCP  ·  Test account")
    bullets(s, [
        "Cursor and the Ed Nova test account are the two reactants",
        "Zoho MCP is the catalyst: it does not write the use case, and it is not the CRM",
        "It lets Cursor act inside the test account",
        "Portal: crmplus.zoho.in/cooperandco  ·  org org60040760589",
        "The product is the Wireless Telemetry build, then the published page",
    ], size=20)
    footer(s, "Analogy")
    set_notes(s, "Say the analogy once, then go to the stills.")

    s = blank(prs)
    rail(s)
    kicker(s, "1 · Show and tell")
    title_block(s, "Connect Zoho MCP to Cursor")
    bullets(s, [
        "Zoho MCP server page, client set to Cursor",
        "Add to Cursor writes the server into Cursor",
        "The API key stays masked",
        "This is the catalyst being seated between Cursor and the test account",
    ])
    footer(s, "MCP → Cursor")
    set_notes(s, "Talk over the next still. Do not read the masked key.")

    add_screenshot_slide(
        prs, "1 · Show and tell", "Add to Cursor",
        IMG / "01-zoho-mcp-add-to-cursor.jpg",
        "Zoho MCP server",
        "Connect to Your Zoho MCP Server. Cursor is selected. Add to Cursor.",
        cue="[IMG] Add to Cursor",
    )

    s = blank(prs)
    rail(s)
    kicker(s, "1 · Show and tell")
    title_block(s, "The same link, inside the chat")
    bullets(s, [
        "Chat: Wireless telemetry CRM Plus",
        "Zoho-CRM-Data-Metadata, CRM-Automation-Workflows, and Custom-views are on",
        "Cursor can now read and write the Ed Nova test account through those tools",
    ])
    footer(s, "MCP panel")
    set_notes(s, "Point at the toggles. One Catalyst server may still say Sign In; the CRM servers are the ones this build uses.")

    add_screenshot_slide(
        prs, "1 · Show and tell", "Zoho MCP servers on in Cursor",
        IMG / "02-cursor-mcp-panel.jpg",
        "Cursor MCP panel",
        "MCP menu in the Wireless telemetry CRM Plus chat.",
        cue="[IMG] MCP panel",
    )

    s = blank(prs)
    rail(s)
    kicker(s, "2 · The draft")
    title_block(s, "An agent writes the first use case")
    bullets(s, [
        "An agent produces the first draft and hands it over",
        "We do not generate that draft",
        "We take it into Cursor, implement it in the test account, and make it better",
        "Worked example: Wireless Telemetry on CRM Plus",
    ])
    footer(s, "Assigned draft")
    set_notes(s, "Do not name the person who built the draft agent. The point is the handoff.")

    s = blank(prs)
    rail(s)
    kicker(s, "3 · Screenshots")
    title_block(s, "How we ask, and where the shots go", size=32)
    bullets(s, [
        "Same chat: Let's implement this.",
        "Two steps: rewrite it into the use case, as part of the solutions",
        "Show the rewritten document, then implement it in the test account and redo the screenshots",
        "The stills go into the use-case write-up, on the solution and on the result",
    ], size=20)
    footer(s, "Instruct")
    set_notes(s, "Read the prompt on the next still. This is the only instruction captured from that chat so far.")

    add_screenshot_slide(
        prs, "3 · Screenshots", "The instruction in the chat",
        IMG / "03-instruct-screenshots.jpg",
        "Wireless telemetry CRM Plus",
        "Prompt visible at the top of the chat: rewrite, then implement, then redo the screenshots.",
        cue="[IMG] Instruction",
    )

    s = blank(prs)
    rail(s)
    kicker(s, "4 · Test account")
    title_block(s, "What the test account shows")
    bullets(s, [
        "Ed Nova CRM Plus, Accounts",
        "Permian Oil Sensors LLC",
        "Bay Area Water Authority",
        "Midwest AgriSense Co",
        "This list is the output of implementing the draft",
    ])
    footer(s, "Final output")
    set_notes(s, "Other accounts from other use cases are on the same list. Point at the three telemetry accounts.")

    add_screenshot_slide(
        prs, "4 · Test account", "Accounts in the test account",
        IMG / "04-crmplus-accounts.jpg",
        "Ed Nova · Accounts",
        "crmplus.zoho.in/cooperandco · org60040760589 · Accounts list.",
        cue="[IMG] Accounts",
    )

    s = blank(prs)
    rail(s)
    kicker(s, "4 · Final screenshot")
    title_block(s, "The hero still of the build")
    bullets(s, [
        "One screenshot of Wireless Telemetry as it stands in the test account",
        "This is the still that sits on the result of the use case",
        "Drop it on the next slide before the talk",
    ])
    footer(s, "Final screenshot")
    set_notes(s, "Placeholder until the hero capture is dropped in.")

    add_screenshot_slide(
        prs, "4 · Final screenshot", "Drop the hero still here",
        IMG / "05-final-screenshot.jpg",
        "Result still",
        "Replace with the finished Wireless Telemetry screenshot from the test account.",
        cue="[IMG] Final",
    )

    s = blank(prs)
    rail(s)
    kicker(s, "5 · Published")
    title_block(s, "Close on the published use case")
    bullets(s, [
        "The end state is the published Wireless Telemetry CRM Plus page",
        "Same story the test account proved, anonymized for the site",
        "Leave that page up for questions",
    ])
    footer(s, "Published example", "OPEN THE PAGE")
    set_notes(s, "Open the live Wireless Telemetry CRM Plus use case. Drop a still on the next slide.")

    add_screenshot_slide(
        prs, "5 · Published", "Published Wireless Telemetry CRM Plus",
        IMG / "06-published-usecase.jpg",
        "Published page",
        "Replace with the live published use-case page.",
        cue="[IMG] Published",
    )

    prs.save(OUT)
    print("wrote", OUT, OUT.stat().st_size)


if __name__ == "__main__":
    build()
