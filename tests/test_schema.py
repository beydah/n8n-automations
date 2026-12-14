"""Schema, 5x5 symmetry, deterministic ID, retry, timeout, and webhook auth tests."""

from __future__ import annotations

import json

from scripts.validate_workflows import WORKFLOWS_DIR, discover_workflow_files, validate_all


def test_exact_5x5_category_and_workflow_counts() -> None:
    cats = sorted(p for p in WORKFLOWS_DIR.iterdir() if p.is_dir())
    assert len(cats) == 5, f"expected 5 categories, found {len(cats)}"
    total = 0
    for cat in cats:
        files = sorted(p for p in cat.iterdir() if p.is_file())
        jsons = sorted(cat.glob("*.json"))
        assert len(files) == 5, f"{cat.name} must contain exactly 5 files, found {[f.name for f in files]}"
        assert len(jsons) == 5, f"{cat.name} must contain only 5 workflow JSONs, found {len(jsons)}"
        total += len(jsons)
    assert total == 25


def test_every_workflow_is_hardened_and_valid() -> None:
    res = validate_all()
    assert res["status"] == "pass", f"validation issues: {res['issues']}"
    files = discover_workflow_files()
    assert len(files) == 25
    wf_ids: set[str] = set()
    for fp in files:
        data = json.loads(fp.read_text(encoding="utf-8"))
        assert data.get("id"), f"{fp.name} missing deterministic workflow id"
        assert data["id"] not in wf_ids, f"duplicate workflow id across files: {data['id']}"
        wf_ids.add(data["id"])
        assert data.get("name")
        assert data.get("active") is False
        assert data.get("settings", {}).get("executionOrder") == "v1"
        nodes = data.get("nodes", [])
        assert len(nodes) >= 4
        assert any(n.get("type") == "n8n-nodes-base.stickyNote" for n in nodes), f"{fp.name} missing stickyNote"
        ids = [n["id"] for n in nodes if "id" in n]
        assert len(ids) == len(set(ids)), f"{fp.name} has duplicate node IDs"
        for node in nodes:
            if node.get("type") == "n8n-nodes-base.httpRequest":
                assert node.get("retryOnFail") is True
                assert (node.get("parameters") or {}).get("options", {}).get("timeout")
            if node.get("type") == "n8n-nodes-base.webhook":
                assert (node.get("parameters") or {}).get("authentication") == "headerAuth"
