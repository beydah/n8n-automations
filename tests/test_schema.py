"""Schema & 5x5 symmetry tests across all 25 n8n workflow templates."""

from __future__ import annotations

import json
from pathlib import Path

from scripts.n8n_tool import WORKFLOWS_DIR, discover_workflow_files


def test_exact_5x5_category_and_workflow_counts() -> None:
    cats = sorted(p for p in WORKFLOWS_DIR.iterdir() if p.is_dir())
    assert len(cats) == 5, f"expected 5 categories, found {len(cats)}"
    total = 0
    for c in cats:
        jsons = sorted(c.glob("*.json"))
        assert len(jsons) == 5, f"{c.name} should have 5 workflows, found {len(jsons)}"
        total += len(jsons)
    assert total == 25


def test_every_workflow_has_valid_schema_and_sticky_note() -> None:
    files = discover_workflow_files()
    assert len(files) == 25
    for fp in files:
        data = json.loads(fp.read_text(encoding="utf-8"))
        assert data.get("name")
        assert data.get("active") is False
        assert data.get("settings", {}).get("executionOrder") == "v1"
        nodes = data.get("nodes", [])
        assert len(nodes) >= 4
        assert any(n.get("type") == "n8n-nodes-base.stickyNote" for n in nodes), f"{fp.name} missing stickyNote"
        ids = [n["id"] for n in nodes if "id" in n]
        assert len(ids) == len(set(ids)), f"{fp.name} has duplicate node IDs"
