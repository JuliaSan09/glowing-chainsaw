# Cursor MCP → CRM Plus use-case deck (Zoho Show)

Story for how a use case moves from an assigned Salomi draft, through Cursor + MCP on the **Cooper and Co** CRM Plus test account, to screenshots and a published Zoho CRM use case.

Worked example in the test org: **Wireless Telemetry**.

## Easy path — Zia Generate

Open **[COPY-INTO-ZIA.md](COPY-INTO-ZIA.md)** or **[copy-into-zia.html](copy-into-zia.html)** in a browser.

1. Settings: Slide Limit **Largest**, Tone **Professional**, Visual Style **Content with Placeholders**, Theme Basic or Executive.
2. Paste [zia-generate-prompt.txt](zia-generate-prompt.txt) into **Describe your presentation idea** (under 2,500 characters).
3. After Generate, drop the JPEGs from [Cursor-MCP-Usecase-Screenshots.zip](Cursor-MCP-Usecase-Screenshots.zip) onto the `[IMG]` slides.

## Already-built PPTX

Import [Cursor-MCP-Usecase-Demo.pptx](Cursor-MCP-Usecase-Demo.pptx) into [show.zoho.com](https://show.zoho.com) or [show.zoho.in](https://show.zoho.in).

Rebuild:

```bash
cd docs/mcp-usecase-show
pip install -r requirements.txt
python3 build_presentation.py
```

Replace the placeholder JPEGs with live captures from Cooper and Co before the call (blur org name and login).

## Slide map

| Slide | Beat | Content |
| ---: | --- | --- |
| 1 | Title | From MCP to a published CRM use case |
| 2 | Agenda | Five beats |
| 3–4 | 1 MCP | Cooper and Co · org60040760589 · CRM Plus · tool namespaces |
| 5 | 2 Draft | Assigned Salomi draft — we do not run Salomi |
| 6–7 | 3 Screenshots | How we ask for URLs + placement · [IMG] prompt |
| 8–12 | 4 Test account | Wireless Telemetry records + [IMG] account / lead / workflows |
| 13–14 | 4 Final | Done criteria + [IMG] Permian SCADA hero still |
| 15 | 5 Published | Live zoho.com/crm/resources/usecases example |
| 16 | Appendix | URL cheat sheet |

## Live CRM captures (Wireless Telemetry)

Base: `https://crm.zoho.com/crm/org60040760589/`

| Shot | Path |
| --- | --- |
| Permian account | `tab/Accounts/902823000002404001` |
| Claire RFQ lead | `tab/Leads/902823000002399091` |
| Permian deal (hero) | `tab/Potentials/902823000002397002` |
| Bay Area Water deal | `tab/Potentials/902823000002397003` |
| Midwest Sensor Grid | `tab/Potentials/902823000002397004` |
| Workflows | Setup → Automation → Workflow Rules (Assign *, RFQ Alert, Stamp Territory) |

## Presenting

Two windows: Zoho Show for cues, Cooper and Co CRM for proof. Advance Show, then click CRM.
