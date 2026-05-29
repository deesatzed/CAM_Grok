# CAM_Grok — Quick Start

This repo provides the four-tool CAM librarian MCP server for Grok.

## Fresh Clone Setup

1. Clone this repo
2. `cd CAM_Grok`
3. `python -m pip install -e ".[dev]"`
4. Copy `.grok/config.toml.example` to `.grok/config.toml` (or use `.mcp.json.example`)
5. Edit the example(s) and replace the placeholder paths with your actual clone location and (optionally) a CAM_CAM `claw.db`.
6. Run `grok inspect --json` to verify discovery.
7. Use `python -m claw_codex_mcp --version` and the smoke tools.

Standalone mode works with zero external dependencies.

See README.md and AGENTS.md for doctrine and usage.
