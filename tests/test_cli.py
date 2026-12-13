"""CLI tests for scripts/n8n_tool.py."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
TOOL = REPO / "scripts" / "n8n_tool.py"


def test_cli_validate_list_search_and_dry_run_import() -> None:
    p_val = subprocess.run([sys.executable, str(TOOL), "validate", "--json"], capture_output=True, text=True, check=True)
    assert json.loads(p_val.stdout)["status"] == "pass"

    p_list = subprocess.run([sys.executable, str(TOOL), "list", "--json"], capture_output=True, text=True, check=True)
    assert json.loads(p_list.stdout)["count"] == 25

    p_search = subprocess.run([sys.executable, str(TOOL), "search", "mcp", "--json"], capture_output=True, text=True, check=True)
    assert json.loads(p_search.stdout)["count"] >= 2

    wf = REPO / "workflows" / "01-ai-agents-and-mcp" / "01-mcp-server-tool-bridge.json"
    p_imp = subprocess.run([sys.executable, str(TOOL), "import", "--file", str(wf), "--json"], capture_output=True, text=True, check=True)
    assert json.loads(p_imp.stdout)["status"] == "dry-run"
