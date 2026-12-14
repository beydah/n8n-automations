"""End-to-end CLI tests for all 5 standalone scripts under scripts/."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = REPO / "scripts"


def test_all_five_cli_scripts() -> None:
    p_val = subprocess.run(
        [sys.executable, str(SCRIPTS / "validate_workflows.py"), "--json"],
        capture_output=True, text=True, check=True,
    )
    assert json.loads(p_val.stdout)["status"] == "pass"

    p_sec = subprocess.run(
        [sys.executable, str(SCRIPTS / "scan_secrets.py"), "--json"],
        capture_output=True, text=True, check=True,
    )
    assert json.loads(p_sec.stdout)["status"] == "pass"

    p_cat = subprocess.run(
        [sys.executable, str(SCRIPTS / "build_catalog.py"), "--check", "--json"],
        capture_output=True, text=True, check=True,
    )
    assert json.loads(p_cat.stdout)["in_sync"] is True

    p_search = subprocess.run(
        [sys.executable, str(SCRIPTS / "search_workflows.py"), "mcp", "--json"],
        capture_output=True, text=True, check=True,
    )
    assert json.loads(p_search.stdout)["count"] >= 2

    p_search_tr = subprocess.run(
        [sys.executable, str(SCRIPTS / "search_workflows.py"), "--trigger", "webhook", "--json"],
        capture_output=True, text=True, check=True,
    )
    assert json.loads(p_search_tr.stdout)["count"] == 7

    wf = REPO / "workflows" / "01-ai-agents-and-mcp" / "01-mcp-server-tool-bridge.json"
    p_imp = subprocess.run(
        [sys.executable, str(SCRIPTS / "import_workflow.py"), "--file", str(wf), "--upsert", "--json"],
        capture_output=True, text=True, check=True,
    )
    imp_res = json.loads(p_imp.stdout)
    assert imp_res["status"] == "dry-run"
    assert imp_res["mode"] == "upsert"

    p_bulk = subprocess.run(
        [sys.executable, str(SCRIPTS / "import_workflow.py"), "--category", "01-ai", "--json"],
        capture_output=True, text=True, check=True,
    )
    bulk_res = json.loads(p_bulk.stdout)
    assert bulk_res["status"] == "dry-run"
    assert bulk_res["count"] == 5
