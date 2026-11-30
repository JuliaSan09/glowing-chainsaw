#!/usr/bin/env python3
"""Sparse 9-slide Show deck. Image-first. Rebuild: python3 build_presentation.py"""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from PIL import Image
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
MUTED = RGBColor(0x6B, 0x76, 0x88)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xF3, 0xF5, 0xF8)

W = Inches(13.333)
H = Inches(7.5)
HERE = Path(__file__).resolve().parent
OUT = HERE / "Cursor-MCP-Usecase-Demo.pptx"
IMG = HERE / "images"
DL = HERE / "download"


def _set_run(run, size, color, bold=False):
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = "Calibri"
    rPr = run._r.get_or_add_rPr()
    ea = rPr.find(qn("a:ea"))
    if ea is None:
        ea = etree.SubElement(rPr, qn("a:ea"))
    ea.set("typeface", "Calibri")


def box(slide, l, t, w, h, fill):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
    sh.shadow.inherit = False
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    sh.line.fill.background()
    return sh


def tb(slide, l, t, w, h):
    return slide.shapes.add_textbox(l, t, w, h)


def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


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


def title_slide(prs):
    s = blank(prs)
    box(s, Inches(0), Inches(0), W, H, NAVY)
    box(s, Inches(0), Inches(0), W, Inches(0.1), RED)
    t = tb(s, Inches(0.8), Inches(2.5), Inches(11.6), Inches(1.4))
    tf = t.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = "Cursor · Zoho MCP · Test account"
    _set_run(run, 40, WHITE, True)
    t2 = tb(s, Inches(0.8), Inches(4.1), Inches(11.6), Inches(0.8))
    p2 = t2.text_frame.paragraphs[0]
    run2 = p2.add_run()
    run2.text = "Zoho MCP is the catalyst"
    _set_run(run2, 22, GOLD)
    notes(s, "Cursor and the test account are the reactants. Zoho MCP is the catalyst.")
    return s


def text_slide(prs, title, body, note):
    s = blank(prs)
    box(s, Inches(0), Inches(0), Inches(0.12), H, NAVY)
    box(s, Inches(0.12), Inches(0), W - Inches(0.12), Inches(0.08), RED)
    t = tb(s, Inches(0.7), Inches(2.4), Inches(11.8), Inches(1.0))
    p = t.text_frame.paragraphs[0]
    run = p.add_run()
    run.text = title
    _set_run(run, 34, NAVY, True)
    t2 = tb(s, Inches(0.7), Inches(3.6), Inches(11.8), Inches(1.4))
    tf2 = t2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    run2 = p2.add_run()
    run2.text = body
    _set_run(run2, 22, MUTED)
    notes(s, note)
    return s


def image_slide(prs, title, path, note):
    s = blank(prs)
    box(s, Inches(0), Inches(0), Inches(0.12), H, NAVY)
    box(s, Inches(0.12), Inches(0), W - Inches(0.12), Inches(0.08), RED)
    t = tb(s, Inches(0.55), Inches(0.22), Inches(12.2), Inches(0.45))
    p = t.text_frame.paragraphs[0]
    run = p.add_run()
    run.text = title
    _set_run(run, 20, NAVY, True)
    box(s, Inches(0.45), Inches(0.8), Inches(12.4), Inches(6.35), LIGHT)
    fit_picture(s, path, Inches(0.55), Inches(0.9), Inches(12.2), Inches(6.15))
    notes(s, note)
    return s


def refresh_zip():
    zip_path = HERE / "Cursor-MCP-Usecase-Screenshots.zip"
    with ZipFile(zip_path, "w", ZIP_DEFLATED) as zf:
        for p in sorted(IMG.glob("*.jpg")):
            zf.write(p, arcname=p.name)
        readme = DL / "README.txt"
        if readme.exists():
            zf.write(readme, arcname="README.txt")
    print("zip", zip_path, zip_path.stat().st_size)


def build():
    needed = [
        "01-add-to-cursor.jpg",
        "02-mcp-servers-on.jpg",
        "03-chat-instruction.jpg",
        "04-test-account-accounts.jpg",
        "05-hero-result.jpg",
        "06-published-page.jpg",
    ]
    for name in needed:
        if not (IMG / name).exists():
            raise SystemExit(f"Missing {IMG / name}")

    refresh_zip()
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H

    title_slide(prs)
    image_slide(
        prs,
        "Step 1 — Connect Zoho MCP to Cursor",
        IMG / "01-add-to-cursor.jpg",
        "Zoho MCP server page. Cursor selected. Add to Cursor.",
    )
    image_slide(
        prs,
        "Step 1 — MCP on in Cursor",
        IMG / "02-mcp-servers-on.jpg",
        "Wireless telemetry CRM Plus chat. CRM MCP servers are on.",
    )
    text_slide(
        prs,
        "Step 2 — Take the agent draft",
        "An agent wrote the first draft. We implement it and make it better.",
        "We do not generate the draft. An agent hands it over.",
    )
    image_slide(
        prs,
        "Step 3 — Ask for screenshots",
        IMG / "03-chat-instruction.jpg",
        "rewrite → implement in the test account → redo the screenshots",
    )
    image_slide(
        prs,
        "Step 4 — Test account",
        IMG / "04-test-account-accounts.jpg",
        "Ed Nova. Point at Permian, Bay Area Water, Midwest AgriSense.",
    )
    image_slide(
        prs,
        "Step 4 — Final screenshot",
        IMG / "05-hero-result.jpg",
        "Replace DROP IN with the live hero capture before presenting.",
    )
    image_slide(
        prs,
        "Step 5 — Published use case",
        IMG / "06-published-page.jpg",
        "Replace DROP IN with the published Wireless Telemetry CRM Plus page.",
    )
    text_slide(prs, "Questions", "", "Leave up.")

    prs.save(OUT)
    print("wrote", OUT, OUT.stat().st_size, "slides", len(prs.slides))


if __name__ == "__main__":
    build()
