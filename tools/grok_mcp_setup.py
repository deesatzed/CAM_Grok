#!/usr/bin/env python3
"""Helper to print the exact Grok MCP configuration a user needs for their clone."""

import os
from pathlib import Path

def main():
    root = Path(__file__).resolve().parents[1]
    src_path = root / "src"

    print("=== CAM_Grok Grok MCP Setup Helper ===\n")
    print(f"Clone root detected as: {root}")
    print(f"PYTHONPATH should be:     {src_path}\n")

    print("Recommended .grok/config.toml content for this clone:\n")
    print("[mcp_servers]")
    print('cam_cam = {')
    print('  command = "python",')
    print('  args = ["-m", "claw_codex_mcp", "--transport", "stdio"],')
    print('  env = {')
    print(f'    PYTHONPATH = "{src_path}",')
    print('    # CAM_CODEX_MCP_DB_PATH = "/path/to/your/claw.db"   # optional')
    print('  },')
    print('  enabled = true,')
    print('  startup_timeout_sec = 15,')
    print('  tool_timeout_sec = 120')
    print('}\n')

    print("After creating the file, run:")
    print("  grok inspect --json")
    print("  grok mcp doctor cam_cam --json")
    print("\nIf it still doesn't appear, run 'grok login' and trust this project in the UI.")

if __name__ == "__main__":
    main()
