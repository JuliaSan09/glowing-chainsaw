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
    frames = [
        (
            "07-prompt-screenshots.jpg",
            "Step 3 · instruct the agent",
            "Chat prompt in Cursor",
            [
                '"Share the best CRM URLs for screenshots"',
                '"Tell me where in the use case to place each shot"',
                "Agent returns deep links under /crm/org60040760589/...",
            ],
        ),
        (
            "10-crm-permian-account.jpg",
            "Step 4 · test account",
            f"{BASE}/tab/Accounts/902823000002404001",
            [
                "Permian Oil Sensors LLC",
                "Industry Segment = Oil & Gas  ·  Territory = Southwest",
                "Description: Wireless telemetry customer",
            ],
        ),
        (
            "11-crm-rfq-lead.jpg",
            "Step 4 · RFQ lead",
            f"{BASE}/tab/Leads/902823000002399091",
            [
                "Claire Henderson · Permian Oil Sensors LLC",
                "RFQ Requested = true  ·  Product Interest = Full Telemetry Suite",
                "RFQ-2026-0142: 48 wireless pressure sensors + 4 gateways",
            ],
        ),
        (
            "12-crm-territory-workflows.jpg",
            "Step 4 · automation",
            "Setup → Automation → Workflow Rules",
            [
                "Assign Southwest / West Coast / Midwest / Southeast Leads",
                "RFQ Alert and Follow-up",
                "Stamp Territory by State and ZIP  ·  Convert Sales Ready Leads",
            ],
        ),
        (
            "14-final-screenshot.jpg",
            "Step 4 · final shot",
            f"{BASE}/tab/Potentials/902823000002397002",
            [
                "Permian Basin SCADA Rollout  ·  ₹185,000  ·  Full Suite",
                "Pair with Bay Area Water Telemetry + Midwest Sensor Grid",
                "This is the hero still for the use-case Results section",
            ],
        ),
    ]
    for args in frames:
        make_frame(*args)
    zip_path = HERE / "Cursor-MCP-Usecase-Screenshots.zip"
    with ZipFile(zip_path, "w", ZIP_DEFLATED) as zf:
        for p in sorted(IMG.glob("*.jpg")):
            zf.write(p, arcname=p.name)
    print("zip", zip_path, zip_path.stat().st_size)


def build():
    prepare_images()
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H

    # 1 Title
    s = blank(prs)
    box(s, Inches(0), Inches(0), W, H, NAVY)
    box(s, Inches(0), Inches(0), W, Inches(0.12), RED)
    t = tb(s, Inches(0.8), Inches(2.2), Inches(11.5), Inches(1.4))
    tf = t.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = "From MCP to a published CRM use case"
    _set_run(run, 40, WHITE, bold=True)
    t2 = tb(s, Inches(0.8), Inches(3.8), Inches(11.5), Inches(1.2))
    tf2 = t2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    run2 = p2.add_run()
    run2.text = "Cursor  ·  CRM Plus test account  ·  Wireless Telemetry  ·  Zoho Show"
    _set_run(run2, 20, GOLD)
    set_notes(
        s,
        "Open with the end-to-end story: MCP-connected Cursor on the Cooper and Co "
        "CRM Plus test org, working from Salomi’s assigned draft, through screenshots, "
        "to a published Zoho CRM use case. Worked example: Wireless Telemetry.",
    )

    # 2 Agenda
    s = blank(prs)
    rail(s)
    kicker(s, "Order")
    title_block(s, "Five beats")
    bullets(
        s,
        [
            "Connect MCP — Cursor to the CRM Plus test account",
            "Receive the assigned use-case draft (Salomi’s agent already wrote it)",
            "Instruct Cursor for screenshot URLs and placement",
            "Show the Wireless Telemetry build in Cooper and Co",
            "Close on a real published Zoho CRM use case",
        ],
    )
    footer(s, "Agenda")
    set_notes(s, "Keep this visible for 10 seconds. Do not detour into Catalyst PartnerStories.")

    # 3 MCP connect
    s = blank(prs)
    rail(s)
    kicker(s, "1 · MCP")
    title_block(s, "Cursor connected to the CRM Plus test account")
    bullets(
        s,
        [
            "Org: Cooper and Co  ·  domain org60040760589  ·  paid CRM Plus",
            "Login: julia.edwards+crm4e@zohotest.com (shown as ACP Pradhyuman)",
            "CRM: https://crm.zoho.com/crm/org60040760589/",
            "CRM Plus home: https://crmplus.zoho.com/org60040760589/index.do",
            "If the browser is on .in / .eu, swap only the host — keep the org path",
        ],
        size=18,
    )
    footer(s, "MCP connect", "LIVE: getOrganization")
    set_notes(
        s,
        "Say: MCP is already authenticated on this Cursor project to the test CRM Plus org. "
        "We prove it with ZohoCRM_getOrganization, not a fresh login dance on stage.",
    )

    # 4 MCP tools
    s = blank(prs)
    rail(s)
    kicker(s, "1 · MCP")
    title_block(s, "What the agent can call")
    bullets(
        s,
        [
            "Zoho-CRM-Data-Metadata — modules, fields, records, COQL",
            "CRM-Automation-Workflows — workflow rules and field updates",
            "Custom-views — custom views and buttons",
            "Each namespace exposes mcp_auth; on this project status is already ready",
            "The agent writes into the same Cooper and Co org you open in the browser",
        ],
        size=18,
    )
    footer(s, "MCP tools")
    set_notes(s, "Optional: flash Cursor MCP panel. Do not re-auth live unless asked.")

    # 5 Draft from Salomi
    s = blank(prs)
    rail(s)
    kicker(s, "2 · Draft")
    title_block(s, "The first draft is already there")
    bullets(
        s,
        [
            "When the use case is assigned, Salomi’s agent has already generated the draft",
            "We do not run Salomi’s agent in this workflow",
            "We open that draft in Cursor and ask the cloud agent to implement it in CRM",
            "Worked example for this deck: Wireless Telemetry on CRM Plus",
        ],
    )
    footer(s, "Assigned draft", "Salomi = draft source")
    set_notes(
        s,
        "Correct any misconception: Salomi is upstream. Our job starts at the assigned draft.",
    )

    # 6 Instruct screenshots
    s = blank(prs)
    rail(s)
    kicker(s, "3 · Screenshots")
    title_block(s, "How we ask for screens — and where they go")
    bullets(
        s,
        [
            "After the CRM build: ask for the best screenshot URLs",
            "Ask where each shot sits in the use-case write-up (Features / Solution / Results)",
            "Agent returns deep links under /crm/org60040760589/tab/...",
            "We capture the stills ourselves; blur Cooper and Co and the login",
            "Stills land in the use-case markdown / Show images folder — not in Zia’s text box",
        ],
        size=18,
    )
    footer(s, "Screenshot brief")
    set_notes(
        s,
        "Prompt pattern from prior builds: “share the urls” + “tell me where in the use case to place them”.",
    )

    # 7 IMG prompt
    add_screenshot_slide(
        prs,
        "3 · Screenshots",
        "Replace with the Cursor chat that asks for URLs",
        IMG / "07-prompt-screenshots.jpg",
        "Instruct",
        "Drop a still of the Cursor prompt asking for screenshot URLs and placement.",
        cue="[IMG] Cursor prompt",
    )

    # 8 Wireless overview
    s = blank(prs)
    rail(s)
    kicker(s, "4 · Test account")
    title_block(s, "Wireless Telemetry — what landed in Cooper and Co")
    bullets(
        s,
        [
            "Three industry segments: Oil & Gas, Water & Wastewater, Agriculture",
            "Territory routing by State and ZIP → Southwest, West Coast, Midwest, Southeast, Northeast",
            "RFQ Alert and Follow-up when RFQ Requested is true",
            "SalesIQ visitor lead alert; Convert Sales Ready Leads",
            "Sample accounts, leads, and deals ready for screenshots",
        ],
        size=18,
    )
    footer(s, "Wireless Telemetry build")
    set_notes(s, "This is the live proof of the assigned draft, not a mock.")

    # 9 Sample records table-ish
    s = blank(prs)
    rail(s)
    kicker(s, "4 · Test account")
    title_block(s, "Records to open live")
    bullets(
        s,
        [
            "Account — Permian Oil Sensors LLC (Oil & Gas / Southwest)",
            "Account — Bay Area Water Authority (Water / West Coast)",
            "Account — Midwest AgriSense Co (Agriculture / Midwest)",
            "Lead — Claire Henderson RFQ (48 sensors + 4 gateways)",
            "Deal — Permian Basin SCADA Rollout · Bay Area Water Telemetry · Midwest Sensor Grid",
        ],
        size=18,
    )
    footer(s, "Sample data", "OPEN CRM")
    set_notes(
        s,
        f"Permian account: {BASE}/tab/Accounts/902823000002404001\n"
        f"Claire lead: {BASE}/tab/Leads/902823000002399091\n"
        f"Permian deal: {BASE}/tab/Potentials/902823000002397002",
    )

    # 10-12 IMG slides
    add_screenshot_slide(
        prs,
        "4 · Test account",
        "Permian Oil Sensors — account still",
        IMG / "10-crm-permian-account.jpg",
        "Account screenshot",
        f"Capture {BASE}/tab/Accounts/902823000002404001",
        cue="[IMG] Account",
    )
    add_screenshot_slide(
        prs,
        "4 · Test account",
        "Claire Henderson — RFQ lead still",
        IMG / "11-crm-rfq-lead.jpg",
        "Lead screenshot",
        f"Capture {BASE}/tab/Leads/902823000002399091 — show RFQ fields and Product Interest",
        cue="[IMG] Lead",
    )
    add_screenshot_slide(
        prs,
        "4 · Test account",
        "Territory + RFQ workflows",
        IMG / "12-crm-territory-workflows.jpg",
        "Workflow screenshot",
        "Setup → Automation → Workflow Rules. Filter Assign * and RFQ Alert.",
        cue="[IMG] Workflows",
    )

    # 13 Final proof
    s = blank(prs)
    rail(s)
    kicker(s, "4 · Final output")
    title_block(s, "What we show as “done” in the test account")
    bullets(
        s,
        [
            "Deals: Permian Basin SCADA (Full Suite), Bay Area Water Telemetry (SCADA), Midwest Sensor Grid (Sensors)",
            "Workflows: Assign * Leads/Deals by territory, Stamp Territory State/ZIP, RFQ Alert, SalesIQ Visitor Alert",
            "Hero screenshot: Permian Basin SCADA Rollout deal page",
            "Write-up next: Features used · Solution · Result — with anonymized stills",
        ],
        size=18,
    )
    footer(s, "Final output")
    set_notes(s, "Pause on the hero deal still. That is the “final screenshot” beat.")

    # 14 Final IMG
    add_screenshot_slide(
        prs,
        "4 · Final output",
        "Hero still — Permian Basin SCADA Rollout",
        IMG / "14-final-screenshot.jpg",
        "Final screenshot",
        f"Capture {BASE}/tab/Potentials/902823000002397002 as the Results hero image.",
        cue="[IMG] Final",
    )

    # 15 Published
    s = blank(prs)
    rail(s)
    kicker(s, "5 · Published")
    title_block(s, "End on a real Zoho CRM use case")
    bullets(
        s,
        [
            "Published pages live under zoho.com/crm/resources/usecases/",
            "Example of the end state (wireless / IoT-adjacent, live on the site):",
            "Property tech company automates lead-to-appointment with Zia Agents",
            "Format reference also used in edits: Non-profit uses Zoho CRM",
            "Names and screenshots are anonymized before anything goes public",
        ],
        size=18,
    )
    footer(s, "Published example", "OPEN USECASE URL")
    set_notes(
        s,
        "Open https://www.zoho.com/crm/resources/usecases/property-tech-company-automates-lead-to-appointment-with-zia-agents.html\n"
        "Also keep nonprofit style link handy: "
        "https://www.zoho.com/crm/resources/usecases/non-profit-uses-zoho-crm.html",
    )

    # 16 Cheat sheet
    s = blank(prs)
    rail(s)
    kicker(s, "Presenter")
    title_block(s, "URL cheat sheet", size=32)
    bullets(
        s,
        [
            f"Org home — {BASE}/",
            "Permian account — .../tab/Accounts/902823000002404001",
            "Claire RFQ lead — .../tab/Leads/902823000002399091",
            "Permian deal — .../tab/Potentials/902823000002397002",
            "Bay Area deal — .../tab/Potentials/902823000002397003",
            "Midwest deal — .../tab/Potentials/902823000002397004",
            "Workflows — Setup → Automation → Workflow Rules",
        ],
        size=16,
    )
    footer(s, "Cheat sheet", "PRESENTER ONLY")
    set_notes(s, "Leave this up only if someone asks for paths. Prefer live CRM clicks.")

    prs.save(OUT)
    print("wrote", OUT, OUT.stat().st_size)


if __name__ == "__main__":
    build()
