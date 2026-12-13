#!/usr/bin/env python3
"""Validate all n8n workflow JSON files for schema integrity and LangChain/MCP wiring."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[1]
WORKFLOWS_DIR = REPO / "workflows"

AI_SUBNODE_CONN_TYPES = frozenset(
    {
        "ai_languageModel",
        "ai_memory",
        "ai_tool",
        "ai_outputParser",
        "ai_embedding",
        "ai_document",
        "ai_textSplitter",
    }
)


def discover_workflow_files(root: Path = WORKFLOWS_DIR) -> list[Path]:
    return sorted(root.rglob("*.json"))


def validate_workflow(path: Path) -> list[str]:
    issues: list[str] = []
    rel = path.relative_to(REPO).as_posix() if path.is_relative_to(REPO) else path.name
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"{rel}: invalid JSON ({exc})"]

    for field in ("name", "nodes", "connections"):
        if field not in data:
            issues.append(f"{rel}: missing required top-level key `{field}`")
    if data.get("active") is True:
        issues.append(f"{rel}: exported template must have `active: false`")
    if data.get("settings", {}).get("executionOrder") != "v1":
        issues.append(f"{rel}: `settings.executionOrder` should be `v1`")

    nodes = data.get("nodes", [])
    if not isinstance(nodes, list) or not nodes:
        issues.append(f"{rel}: `nodes` must be a non-empty list")
        return issues

    node_names: dict[str, dict[str, Any]] = {}
    seen_ids: set[str] = set()
    has_sticky = False
    for node in nodes:
        name = node.get("name")
        nid = node.get("id")
        ntype = node.get("type", "")
        if ntype == "n8n-nodes-base.stickyNote":
            has_sticky = True
        if not name or not ntype:
            issues.append(f"{rel}: node missing name or type")
            continue
        if name in node_names:
            issues.append(f"{rel}: duplicate node name `{name}`")
        node_names[name] = node
        if nid:
            if nid in seen_ids:
                issues.append(f"{rel}: duplicate node id `{nid}`")
            seen_ids.add(nid)

    if not has_sticky:
        issues.append(f"{rel}: missing documentation Sticky Note")

    for src_name, port_map in data.get("connections", {}).items():
        if src_name not in node_names:
            issues.append(f"{rel}: connection source `{src_name}` not found in nodes")
            continue
        src_type = node_names[src_name].get("type", "")
        for conn_type, branches in port_map.items():
            if conn_type in AI_SUBNODE_CONN_TYPES and src_type.endswith(".agent"):
                issues.append(
                    f"{rel}: inverted `{conn_type}` connection from agent `{src_name}` "
                    "(sub-node must connect INTO agent)"
                )
            for branch in branches:
                for edge in branch:
                    dst = edge.get("node")
                    if dst not in node_names:
                        issues.append(f"{rel}: connection target `{dst}` (from `{src_name}`) not found in nodes")

    return issues


def validate_all(root: Path = WORKFLOWS_DIR) -> dict[str, Any]:
    files = discover_workflow_files(root)
    issues: list[str] = []
    for path in files:
        issues.extend(validate_workflow(path))
    return {
        "status": "fail" if issues else "pass",
        "workflows_checked": len(files),
        "issues": issues,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Validate n8n workflow JSON schemas and LangChain/MCP connections.")
    ap.add_argument("--json", action="store_true", help="Output structured JSON")
    args = ap.parse_args(argv)
    res = validate_all()
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"validate: {res['status']} ({res['workflows_checked']} checked, {len(res['issues'])} issues)")
        for issue in res["issues"]:
            print(f"  - {issue}")
    return 0 if res["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
