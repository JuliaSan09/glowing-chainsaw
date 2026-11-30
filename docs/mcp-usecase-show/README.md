# Cursor · Zoho MCP · Test account

Sparse Zoho Show deck. Image-first. Nine slides.

## What to give Claude

1. **[CLAUDE-RUNBOOK.md](CLAUDE-RUNBOOK.md)** — step-by-step build instructions
2. **[Cursor-MCP-Usecase-Screenshots.zip](Cursor-MCP-Usecase-Screenshots.zip)** — downloadable images

Or open the zip under `download/`.

## Images in the zip

| File | Step |
| --- | --- |
| `01-add-to-cursor.jpg` | Connect Zoho MCP → Cursor |
| `02-mcp-servers-on.jpg` | MCP servers on in Cursor |
| `03-chat-instruction.jpg` | Ask for rewrite / implement / screenshots |
| `04-test-account-accounts.jpg` | Ed Nova Accounts output |
| `05-hero-result.jpg` | **Replace** with final test-account still |
| `06-published-page.jpg` | **Replace** with published Wireless Telemetry page |

## Optional: Zia Generate

Paste [zia-generate-prompt.txt](zia-generate-prompt.txt), then drop the JPEGs onto `[IMG]` slides. Prefer the Claude runbook if Zia over-writes text.

## Optional: import PPTX

[Cursor-MCP-Usecase-Demo.pptx](Cursor-MCP-Usecase-Demo.pptx)

```bash
cd docs/mcp-usecase-show
pip install -r requirements.txt
python3 build_presentation.py
```
