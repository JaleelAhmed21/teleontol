# MCP Gala — the marketplace, as an MCP

**One MCP that hosts a marketplace of MCPs.** Install this, describe your business in
plain English, and it hands you the Brains that fit — and, for any Brain whose stock is
emanated, real calibrated judgment at the depth you ask for (Is / Can / Ought).

Built on the [Teleontol Kernel](../THE-TELEONTOL-KERNEL-RUBRIC.md), read at call time.
**Boundary:** the business *process* — never legal / medical / financial / tax advice.

## The tools it exposes

| Tool | What it does |
|---|---|
| `find_brains(business_case)` | the front door — the vector-space match; describe your business, get ranked Brains |
| `get_brain(brain_id)` | one Brain's vector, what it decides, and whether its 90-skill stock is ready |
| `consult(brain_id, question, depth)` | **ask a Brain** — calibrated judgment at `is` / `can` / `ought` |
| `markets()` | the shape of the marketplace, grouped by vector |
| resource `teleontol://kernel` | the plate itself, served live |

## Run it (local, today)

```bash
pip install -r requirements.txt
python server.py          # stdio MCP server
```

Add to any MCP client (Claude Desktop / Claude Code / any agent). Example config:

```json
{
  "mcpServers": {
    "mcp-gala": { "command": "python", "args": ["/absolute/path/to/teleontol/mcp/server.py"] }
  }
}
```

Then, in the agent:
> *find_brains("I run a fractional CFO practice and my pipeline is all referrals")*
> *consult("fractional-cfo-practice", "how should I get leads?", depth="ought")*

## Launch (remote, one-click) — the path

1. **Host it remotely** (HTTP/SSE transport) so install is a URL, not a local path — the real "one-click."
2. **Gate the depths:** `is` free · `can` pro · `ought` enterprise — the $99/yr library unlocks the catalogue.
3. **Grow the catalogue:** every editor's PR adds a Brain with an emanated stock; the marketplace widens automatically.
4. **Talk about it everywhere:** each Brain's thesis → PolyPrint (video/audio) → Polypub (all socials, daily). The marketplace and the megaphone are the same machine.

*Install one Brain; it hands you all the others.*
