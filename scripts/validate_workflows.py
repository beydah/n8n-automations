#!/usr/bin/env python3
"""Validate all n8n workflow JSON files for schema, DAG reachability, expressions, and resilience."""

from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict, deque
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

EXPR_NODE_REF_RE = re.compile(r"\$\(['\"]([^'\"]+)['\"]\)|\$node\[['\"]([^'\"]+)['\"]\]")


def discover_workflow_files(root: Path = WORKFLOWS_DIR) -> list[Path]:
    return sorted(root.rglob("*.json"))


def validate_workflow(path: Path) -> list[str]:
    issues: list[str] = []
    rel = path.relative_to(REPO).as_posix() if path.is_relative_to(REPO) else path.name
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"{rel}: invalid JSON ({exc})"]

    for field in ("id", "name", "nodes", "connections"):
        if not data.get(field):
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

        if ntype == "n8n-nodes-base.httpRequest":
            if node.get("retryOnFail") is not True:
                issues.append(f"{rel}: HTTP node `{name}` must enable `retryOnFail: true`")
            opts = (node.get("parameters") or {}).get("options") or {}
            if not isinstance(opts, dict) or not opts.get("timeout"):
                issues.append(f"{rel}: HTTP node `{name}` must configure `parameters.options.timeout`")

        if ntype == "n8n-nodes-base.webhook":
            auth = (node.get("parameters") or {}).get("authentication")
            if not auth or auth == "none":
                issues.append(f"{rel}: webhook node `{name}` must require authentication")

    if not has_sticky:
        issues.append(f"{rel}: missing documentation Sticky Note")

    # Connection resolution + LangChain/MCP directionality + DAG adjacency
    adj: dict[str, set[str]] = defaultdict(set)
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
                    else:
                        adj[src_name].add(dst)
                        if conn_type.startswith("ai_"):
                            # AI sub-nodes attach into reachable parent agents/stores
                            adj[dst].add(src_name)

    # BFS reachability from trigger entrypoints (zero orphan/unreachable nodes)
    non_sticky = {k: v for k, v in node_names.items() if v.get("type") != "n8n-nodes-base.stickyNote"}
    triggers = [
        name
        for name, node in non_sticky.items()
        if "trigger" in node.get("type", "").lower() or node.get("type") == "n8n-nodes-base.webhook"
    ]
    if not triggers:
        issues.append(f"{rel}: workflow has no trigger entrypoint node")
    else:
        reachable: set[str] = set()
        queue: deque[str] = deque(triggers)
        while queue:
            curr = queue.popleft()
            if curr in reachable:
                continue
            reachable.add(curr)
            for nxt in adj[curr]:
                if nxt not in reachable:
                    queue.append(nxt)
        for name in non_sticky:
            if name not in reachable:
                issues.append(f"{rel}: orphan/unreachable node `{name}`")

    # Verify $('Node Name') and $node['Node Name'] expression references exist
    raw_nodes = json.dumps(nodes, ensure_ascii=False)
    for match in EXPR_NODE_REF_RE.finditer(raw_nodes):
        ref = match.group(1) or match.group(2)
        if ref and ref not in node_names:
            issues.append(f"{rel}: expression references unknown node `{ref}`")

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
    ap = argparse.ArgumentParser(
        description="Validate n8n workflow JSON schemas, DAG reachability, expressions, and LangChain/MCP connections."
    )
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
