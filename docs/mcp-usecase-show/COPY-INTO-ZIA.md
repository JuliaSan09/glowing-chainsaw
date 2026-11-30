# Copy this into Zoho Show Zia

Zia’s box is **text only** (2,500 characters). It cannot hold JPEG files.

1. Copy the prompt.
2. Generate the deck.
3. Drop the images below onto the `[IMG]` slides.

---

## 1. Open Generate

Zoho Show → **Generate a presentation using Zia** → **Describe your presentation idea**.

## 2. Set these first

| Setting | Choose |
| --- | --- |
| Slide Limit | **Largest** (not Small) |
| Content Tone | Professional |
| Visual Style | **Content with Placeholders** |
| Theme | Basic or Executive |

## 3. Copy the prompt

Open [zia-generate-prompt.txt](zia-generate-prompt.txt) → Select all → Copy → paste into the box.

```
Professional 16:9 Zoho internal demo. Sparse slides, large titles. Do not reorder. After each [IMG] make a full-slide image placeholder.

Title: From MCP to a published CRM use case
Subtitle: Cursor · CRM Plus test account · Wireless Telemetry · Zoho Show

1 Title
2 Agenda: MCP connect; assigned draft; screenshot URLs; test-account proof; published example
3 MCP: Cursor cloud agent ↔ Zoho CRM Plus. Org Cooper and Co, domain org60040760589, paid CRM Plus, julia.edwards+crm4e@zohotest.com
4 MCP tools live: ZohoCRM_* via Zoho-CRM-Data-Metadata, CRM-Automation-Workflows, Custom-views. Auth already linked on the test account
5 Draft: Use case assigned with Salomi agent first draft already attached. We do not run Salomi. We work from that draft in Cursor
6 Instruct Cursor: implement the draft in the test CRM, then return screenshot URLs and where each shot sits in the write-up
7 [IMG] 07-prompt-screenshots.jpg
8 Wireless Telemetry in Cooper and Co: industry segments Oil & Gas, Water, Agriculture; territory routing; RFQ alert workflow
9 Sample records: Permian Oil Sensors; Bay Area Water Authority; Midwest AgriSense; Claire Henderson RFQ lead
10 [IMG] 10-crm-permian-account.jpg
11 [IMG] 11-crm-rfq-lead.jpg
12 [IMG] 12-crm-territory-workflows.jpg
13 Final test proof: deals Permian Basin SCADA, Bay Area Water Telemetry, Midwest Sensor Grid + Assign * and RFQ Alert rules
14 [IMG] 14-final-screenshot.jpg
15 Published close: real Zoho CRM use-case page as the end state after rewrite, screenshots, and anonymization
16 Questions / URLs cheat sheet
```

Then **Generate Presentation**.

Do not copy this markdown file into Zia — only the prompt above (or the `.txt`).

## 4. Insert these images onto the `[IMG]` slides

Download [Cursor-MCP-Usecase-Screenshots.zip](Cursor-MCP-Usecase-Screenshots.zip) and unzip. Replace placeholders with live captures before presenting.

### Slide 7 — `07-prompt-screenshots.jpg`

Cursor chat asking for screenshot URLs and placement.

### Slide 10 — `10-crm-permian-account.jpg`

`https://crm.zoho.com/crm/org60040760589/tab/Accounts/902823000002404001`

### Slide 11 — `11-crm-rfq-lead.jpg`

`https://crm.zoho.com/crm/org60040760589/tab/Leads/902823000002399091`

### Slide 12 — `12-crm-territory-workflows.jpg`

Setup → Automation → Workflow Rules (Assign * / RFQ Alert).

### Slide 14 — `14-final-screenshot.jpg`

`https://crm.zoho.com/crm/org60040760589/tab/Potentials/902823000002397002`
