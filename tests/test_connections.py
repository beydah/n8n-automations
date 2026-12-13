"""Graph integrity & LangChain/MCP sub-node connection directionality tests."""

from __future__ import annotations

import json

from scripts.validate_workflows import AI_SUBNODE_CONN_TYPES, discover_workflow_files


def test_all_connections_resolve_and_ai_subnodes_point_to_parent() -> None:
    for fp in discover_workflow_files():
        data = json.loads(fp.read_text(encoding="utf-8"))
        nodes = {n["name"]: n for n in data["nodes"]}
        for src, ports in data.get("connections", {}).items():
            assert src in nodes, f"{fp.name}: unknown source `{src}`"
            src_type = nodes[src].get("type", "")
            for ctype, branches in ports.items():
                if ctype in AI_SUBNODE_CONN_TYPES:
                    assert not src_type.endswith(".agent"), f"{fp.name}: inverted `{ctype}` from agent `{src}`"
                for branch in branches:
                    for edge in branch:
                        assert edge["node"] in nodes, f"{fp.name}: unknown target `{edge['node']}` from `{src}`"
