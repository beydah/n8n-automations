#!/usr/bin/env python3
"""Generate or verify docs/CATALOG.md (tables + Mermaid architecture previews) from workflows/."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from validate_workflows import REPO, WORKFLOWS_DIR, discover_workflow_files  # noqa: E402

CATEGORY_TITLES = {
    "01-ai-agents-and-mcp": "01 · AI Agents & MCP",
    "02-content-and-social": "02 · Content & Social",
    "03-sales-crm-and-leads": "03 · Sales, CRM & Leads",
    "04-devops-and-github": "04 · DevOps & GitHub",
    "05-data-and-personal-ops": "05 · Data & Personal Ops",
}


def inspect_workflow(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    nodes = data.get("nodes", [])
    non_sticky = [n for n in nodes if n.get("type") != "n8n-nodes-base.stickyNote"]
    triggers = [
        n.get("type", "").split(".")[-1]
        for n in non_sticky
        if "trigger" in n.get("type", "").lower() or n.get("type") == "n8n-nodes-base.webhook"
    ]
    sticky_text = "\n".join(
        str(n.get("parameters", {}).get("content", ""))
        for n in nodes
        if n.get("type") == "n8n-nodes-base.stickyNote"
    )
    summary = ""
    for line in sticky_text.splitlines():
        s = line.strip()
        if s and not s.startswith("#") and not s.startswith("-"):
            summary = s
            break
    creds = sorted({ctype for n in non_sticky for ctype in (n.get("credentials") or {}).keys()})
    tags = [t["name"] for t in data.get("tags", []) if isinstance(t, dict) and t.get("name")]
    retry_count = sum(1 for n in non_sticky if n.get("retryOnFail") is True)
    return {
        "id": data.get("id", ""),
        "file": path.relative_to(REPO).as_posix(),
        "category": path.parent.name,
        "name": data.get("name", path.stem),
        "node_count": len(non_sticky),
        "retry_nodes": retry_count,
        "has_sticky": bool(sticky_text.strip()),
        "triggers": triggers or ["manual"],
        "credentials": creds,
        "tags": tags,
        "summary": summary,
    }


def render_workflow_mermaid(path: Path) -> str:
    """Render a compact Mermaid flowchart LR from an n8n workflow JSON."""
    data = json.loads(path.read_text(encoding="utf-8"))
    non_sticky = [n for n in data.get("nodes", []) if n.get("type") != "n8n-nodes-base.stickyNote"]
    id_map: dict[str, str] = {}
    lines = ["```mermaid", "flowchart LR"]
    for idx, node in enumerate(non_sticky, start=1):
        name = str(node["name"])
        nid = f"N{idx}"
        id_map[name] = nid
        safe_label = re.sub(r'["`<>]', "", name)
        ntype = node.get("type", "").lower()
        if "trigger" in ntype or ntype.endswith(".webhook"):
            lines.append(f'    {nid}(["{safe_label}"])')
        elif ntype.endswith(".if"):
            lines.append(f'    {nid}{{"{safe_label}"}}')
        else:
            lines.append(f'    {nid}["{safe_label}"]')

    seen_edges: set[tuple[str, str, str]] = set()
    for src, ports in data.get("connections", {}).items():
        if src not in id_map:
            continue
        for ctype, branches in ports.items():
            arrow = "-.->" if ctype.startswith("ai_") else "-->"
            for branch in branches:
                for edge in branch:
                    dst = edge.get("node")
                    if dst in id_map:
                        key = (id_map[src], arrow, id_map[dst])
                        if key not in seen_edges:
                            seen_edges.add(key)
                            lines.append(f"    {id_map[src]} {arrow} {id_map[dst]}")
    lines.append("```")
    return "\n".join(lines)


def render_catalog_md(root: Path = WORKFLOWS_DIR) -> str:
    files = discover_workflow_files(root)
    by_cat: dict[str, list[tuple[Path, dict[str, Any]]]] = {}
    for fp in files:
        info = inspect_workflow(fp)
        by_cat.setdefault(info["category"], []).append((fp, info))

    lines = [
        "# Workflow Catalog (25 Production Templates)",
        "",
        f"Auto-generated from `workflows/` via `python scripts/build_catalog.py --write`. "
        f"Total: **{len(files)} verified workflows** across **{len(by_cat)} categories** "
        "(every template hardened with `active: false`, `retryOnFail`, `headerAuth` webhooks, and zero orphan nodes).",
        "",
    ]
    for cat in sorted(by_cat):
        entries = by_cat[cat]
        lines.append(f"## {CATEGORY_TITLES.get(cat, cat)}")
        lines.append("")
        lines.append("| Workflow | Trigger | Nodes | Retry Nodes | Credentials | File |")
        lines.append("| :--- | :--- | :---: | :---: | :--- | :--- |")
        for _, it in entries:
            tr = ", ".join(it["triggers"][:2])
            cr = ", ".join(f"`{c}`" for c in it["credentials"]) if it["credentials"] else "None"
            lines.append(
                f"| **{it['name']}** | `{tr}` | {it['node_count']} | {it['retry_nodes']} | {cr} | "
                f"[`{Path(it['file']).name}`](../{it['file']}) |"
            )
        lines.append("")
        featured_path, featured_info = entries[0]
        lines.append(f"<details><summary>Mermaid preview — {featured_info['name']}</summary>")
        lines.append("")
        lines.append(render_workflow_mermaid(featured_path))
        lines.append("")
        lines.append("</details>")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Build or check docs/CATALOG.md from workflows/.")
    ap.add_argument("--write", action="store_true", help="Write docs/CATALOG.md")
    ap.add_argument("--check", action="store_true", help="Exit non-zero if docs/CATALOG.md is out of date")
    ap.add_argument("--json", action="store_true", help="Output structured JSON status")
    args = ap.parse_args(argv)

    target = REPO / "docs" / "CATALOG.md"
    rendered = render_catalog_md()

    if args.write:
        target.write_text(rendered, encoding="utf-8", newline="\n")
        if args.json:
            print(json.dumps({"status": "written", "path": target.relative_to(REPO).as_posix()}))
        else:
            print(f"Wrote {target}")
        return 0

    if args.check:
        current = target.read_text(encoding="utf-8") if target.exists() else ""
        in_sync = current.replace("\r\n", "\n") == rendered
        if args.json:
            print(json.dumps({"status": "pass" if in_sync else "fail", "in_sync": in_sync}))
        else:
            print("CATALOG.md is up to date." if in_sync else "CATALOG.md is out of sync; run --write.")
        return 0 if in_sync else 1

    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
