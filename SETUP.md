# CAM_Grok — Setup & Getting Grok to Use It

This repository provides the four-tool CAM librarian MCP server (`cam_recall`, `cam_provenance`, `cam_decisions_search`, `cam_record_outcome`) for Grok.

## 1. Basic Installation

```bash
git clone https://github.com/deesatzed/CAM_Grok.git
cd CAM_Grok
python -m pip install -e ".[dev]"
python -m claw_codex_mcp --version   # should print 0.1.0
```

## 2. Make Grok Discover the MCP Server (The Hard Part)

Grok does **not** automatically load project MCP servers reliably in all environments. Follow these steps in order.

### Step 2.1 — Create your local config

```bash
cp .grok/config.toml.example .grok/config.toml
# OR
cp .mcp.json.example .mcp.json
```

Edit the file you chose and **replace** `<REPLACE_WITH_FULL_PATH_TO_YOUR_CLONE>` with the actual full path to your clone (example: `/Users/you/projects/CAM_Grok`).

### Step 2.2 — Force Grok to re-scan the project

```bash
grok inspect --json
```

Look for:
- `"projectRoot"` should match your clone directory
- `"projectTrusted": true` (this is often the blocker)

### Step 2.3 — Diagnose MCP loading

```bash
grok mcp doctor cam_cam --json
```

Common outputs and fixes:

- **"MCP server 'cam_cam' not found"**  
  → Grok is not reading your `.grok/config.toml` or `.mcp.json`.  
  Fix: Make sure the file is in the project root (not inside `.grok/` for `.mcp.json`). Restart any Grok sessions.

- **Server appears under user config but `server_count: 0` for the project**  
  → Grok is ignoring the project-level config.  
  Fix: Try putting the config in `.mcp.json` at the root (some versions of Grok prefer this). Also ensure `projectTrusted` is true.

### Step 2.4 — Trust the project + login (if needed)

```bash
grok login
```

Then open the Grok UI / settings and explicitly **trust** this project folder.

After trusting, run:
```bash
grok inspect --json
grok mcp doctor cam_cam --json
```

### Step 2.5 — Test that the tools actually work

```bash
python tools/grok_controller_smoke.py --skip-headless
```

Or, inside an interactive Grok session in this directory, try:
> Use the cam_decisions_search tool to find prior decisions about error handling.

## 3. Standalone vs Connected Mode

- **Standalone** (works out of the box): `cam_decisions_search` and `cam_record_outcome` are fully functional. Recall tools return honest `corpus_status: "absent"`.
- **Connected**: Set `CAM_CODEX_MCP_DB_PATH` to a real `claw.db` from CAM_CAM to get actual methodology recall with provenance.

## 4. Verification Commands

```bash
python -m ruff check .
pytest tests/codex_mcp/ -q
python tools/product_smoke.py
```

See `README.md` and `AGENTS.md` for the four-tool contract and doctrine.

## Troubleshooting Checklist

- [ ] `grok inspect --json` shows your projectRoot correctly
- [ ] `projectTrusted` is true
- [ ] `grok mcp doctor cam_cam` reports the server as healthy
- [ ] You can call at least `cam_decisions_search` from within Grok in this directory

If you are still stuck after the above steps, open an issue with the full output of `grok inspect --json` and `grok mcp doctor cam_cam --json`.
