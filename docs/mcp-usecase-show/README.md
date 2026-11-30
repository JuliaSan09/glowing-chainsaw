# Cursor, Zoho MCP, the test account

Zoho Show deck for the Wireless Telemetry CRM Plus workflow.

Zoho MCP is the catalyst. Cursor and the Ed Nova test account are the reactants. An agent hands over the first draft. We implement it, reshoot it, and close on the published page.

## Zia Generate

Open [COPY-INTO-ZIA.md](COPY-INTO-ZIA.md) or [copy-into-zia.html](copy-into-zia.html).

1. Slide Limit **Largest**, Tone **Professional**, Visual Style **Content with Placeholders**.
2. Paste [zia-generate-prompt.txt](zia-generate-prompt.txt) (1,835 / 2,500).
3. Drop the JPEGs from [Cursor-MCP-Usecase-Screenshots.zip](Cursor-MCP-Usecase-Screenshots.zip) onto the `[IMG]` slides.

## Import the PPTX

[Cursor-MCP-Usecase-Demo.pptx](Cursor-MCP-Usecase-Demo.pptx) already contains the four live stills. Slides for the hero screenshot and the published page are labeled frames until those captures are dropped in.

```bash
cd docs/mcp-usecase-show
pip install -r requirements.txt
python3 build_presentation.py
```

## Slide map

| Slide | Beat | Visual |
| ---: | --- | --- |
| 1 | Title | Cursor, Zoho MCP, the test account |
| 2 | Analogy | MCP is the catalyst |
| 3–6 | 1 Connect | Add to Cursor, then the MCP panel in the Wireless telemetry chat |
| 7 | 2 Draft | An agent writes the draft. We implement it and make it better |
| 8–9 | 3 Screenshots | The chat instruction, and where the stills go |
| 10–11 | 4 Output | Ed Nova Accounts: Permian, Bay Area Water, Midwest AgriSense |
| 12–13 | 4 Final still | Hero screenshot of the test-account build |
| 14–15 | 5 Published | Wireless Telemetry CRM Plus use case |
