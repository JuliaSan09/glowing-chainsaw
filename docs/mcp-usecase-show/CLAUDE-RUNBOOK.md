# Claude runbook — build this Show deck

You are building a Zoho Show presentation. Follow this exactly. Do not add slides. Do not write paragraphs on slides. Every content slide is one short title + one full-bleed image.

## Before you start

1. Download `Cursor-MCP-Usecase-Screenshots.zip` from this folder.
2. Unzip it. You will have six JPEGs and `README.txt`.
3. Ask the human for two missing stills if they are still placeholders:
   - final Wireless Telemetry screenshot from the test account → replace `05-hero-result.jpg`
   - published Wireless Telemetry CRM Plus page → replace `06-published-page.jpg`

## Design rules

- 16:9
- Dark navy title slide only
- All other slides: white or near-white, one title line, image fills the rest
- No bullet lists
- No long sentences on slides
- No person’s name on slides
- API keys stay masked if visible in an image

## Slide list (9 slides — build only these)

| # | Title on slide (exact) | Image |
| ---: | --- | --- |
| 1 | Cursor · Zoho MCP · Test account | none — title only. Subtitle under it: Zoho MCP is the catalyst |
| 2 | Step 1 — Connect Zoho MCP to Cursor | `01-add-to-cursor.jpg` full-bleed under the title |
| 3 | Step 1 — MCP on in Cursor | `02-mcp-servers-on.jpg` |
| 4 | Step 2 — Take the agent draft | none — one line body only: An agent wrote the first draft. We implement it and make it better. |
| 5 | Step 3 — Ask for screenshots | `03-chat-instruction.jpg` |
| 6 | Step 4 — Test account | `04-test-account-accounts.jpg` |
| 7 | Step 4 — Final screenshot | `05-hero-result.jpg` |
| 8 | Step 5 — Published use case | `06-published-page.jpg` |
| 9 | Questions | none |

## Speaker notes only (do not put on slides)

- Slide 1: Cursor and the test account are the reactants. Zoho MCP is the catalyst.
- Slide 2: Zoho MCP server page. Cursor selected. Add to Cursor.
- Slide 3: Same link inside the Wireless telemetry CRM Plus chat. CRM MCP servers are on.
- Slide 4: We do not generate the draft. An agent hands it over. We build from it.
- Slide 5: Prompt in the chat: rewrite → implement in the test account → redo the screenshots. Stills go on the solution and the result.
- Slide 6: Ed Nova CRM Plus. Point at Permian Oil Sensors, Bay Area Water Authority, Midwest AgriSense.
- Slide 7: Hero still of the finished build.
- Slide 8: Live published Wireless Telemetry CRM Plus page.
- Slide 9: Leave up for questions.

## Where to put the screenshots in the use case write-up

When the human asks “where do these go,” answer only:

1. `03-chat-instruction.jpg` — process / method (how we work)
2. `04-test-account-accounts.jpg` — Solution
3. `05-hero-result.jpg` — Result
4. `06-published-page.jpg` — close / published example

## Done when

- Exactly 9 slides
- Images 01–04 inserted
- 05 and 06 either live captures or clearly marked DROP IN
- No extra text slides
