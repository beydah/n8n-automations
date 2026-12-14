"""Graph integrity, DAG reachability, expression refs, and LangChain/MCP wiring tests."""

from __future__ import annotations

import json
from collections import defaultdict, deque

from scripts.validate_workflows import AI_SUBNODE_CONN_TYPES, EXPR_NODE_REF_RE, discover_workflow_files


def test_all_connections_resolve_ai_subnodes_and_zero_orphans() -> None:
    for fp in discover_workflow_files():
        data = json.loads(fp.read_text(encoding="utf-8"))
        nodes = {n["name"]: n for n in data["nodes"]}
        adj: dict[str, set[str]] = defaultdict(set)

        for src, ports in data.get("connections", {}).items():
            assert src in nodes, f"{fp.name}: unknown source `{src}`"
            src_type = nodes[src].get("type", "")
            for ctype, branches in ports.items():
                if ctype in AI_SUBNODE_CONN_TYPES:
                    assert not src_type.endswith(".agent"), f"{fp.name}: inverted `{ctype}` from agent `{src}`"
                for branch in branches:
                    for edge in branch:
                        dst = edge["node"]
                        assert dst in nodes, f"{fp.name}: unknown target `{dst}` from `{src}`"
                        adj[src].add(dst)
                        if ctype.startswith("ai_"):
                            adj[dst].add(src)

        non_sticky = {k: v for k, v in nodes.items() if v.get("type") != "n8n-nodes-base.stickyNote"}
        triggers = [
            name for name, n in non_sticky.items()
            if "trigger" in n.get("type", "").lower() or n.get("type") == "n8n-nodes-base.webhook"
        ]
        assert triggers, f"{fp.name}: missing trigger entrypoint"

        seen: set[str] = set()
        queue = deque(triggers)
        while queue:
            curr = queue.popleft()
            if curr in seen:
                continue
            seen.add(curr)
            for nxt in adj[curr]:
                if nxt not in seen:
                    queue.append(nxt)
        orphans = [name for name in non_sticky if name not in seen]
        assert orphans == [], f"{fp.name}: orphan nodes detected: {orphans}"


def test_all_node_expression_references_exist() -> None:
    for fp in discover_workflow_files():
        data = json.loads(fp.read_text(encoding="utf-8"))
        names = {n["name"] for n in data["nodes"]}
        raw = json.dumps(data["nodes"], ensure_ascii=False)
        for match in EXPR_NODE_REF_RE.finditer(raw):
            ref = match.group(1) or match.group(2)
            assert ref in names, f"{fp.name}: expression references missing node `{ref}`"
