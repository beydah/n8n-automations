#!/usr/bin/env python3
"""Zero-dependency CLI to validate, search, catalog, and import n8n workflows."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[1]
WORKFLOWS_DIR = REPO / "workflows"

SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("OpenAI key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("Anthropic key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("AWS key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("Private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
)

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


def inspect_workflow(path: Path) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8")
    data = json.loads(raw)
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
    creds = sorted(
        {
            ctype
            for n in non_sticky
            for ctype in (n.get("credentials") or {}).keys()
        }
    )
    tags = [t["name"] for t in data.get("tags", []) if isinstance(t, dict) and t.get("name")]
    return {
        "file": path.relative_to(REPO).as_posix(),
        "category": path.parent.name,
        "name": data.get("name", path.stem),
        "node_count": len(non_sticky),
        "has_sticky": bool(sticky_text.strip()),
        "triggers": triggers or ["manual"],
        "credentials": creds,
        "tags": tags,
        "summary": summary,
    }


def validate_workflow(path: Path) -> list[str]:
    issues: list[str] = []
    rel = path.relative_to(REPO).as_posix()
    try:
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
    except Exception as exc:
        return [f"{rel}: invalid JSON ({exc})"]

    for field in ("name", "nodes", "connections"):
        if field not in data:
            issues.append(f"{rel}: missing required top-level key `{field}`")
    if data.get("active") is True:
        issues.append(f"{rel}: exported template should have `active: false`")

    nodes = data.get("nodes", [])
    if not isinstance(nodes, list) or not nodes:
        issues.append(f"{rel}: `nodes` must be a non-empty list")
        return issues

    node_names: dict[str, dict[str, Any]] = {}
    seen_ids: set[str] = set()
    has_sticky = False
    for n in nodes:
        name = n.get("name")
        nid = n.get("id")
        ntype = n.get("type", "")
        if ntype == "n8n-nodes-base.stickyNote":
            has_sticky = True
        if not name or not ntype:
            issues.append(f"{rel}: node missing name or type")
            continue
        if name in node_names:
            issues.append(f"{rel}: duplicate node name `{name}`")
        node_names[name] = n
        if nid:
            if nid in seen_ids:
                issues.append(f"{rel}: duplicate node id `{nid}`")
            seen_ids.add(nid)
        for ctype, cval in (n.get("credentials") or {}).items():
            if isinstance(cval, dict):
                cid = str(cval.get("id", ""))
                if cid and not cid.startswith("REPLACE_WITH_"):
                    issues.append(f"{rel}: node `{name}` has non-placeholder credential id `{cid}` ({ctype})")

    if not has_sticky:
        issues.append(f"{rel}: missing documentation Sticky Note")

    # Verify all connection targets exist and LangChain ai_* edges are directed sub-node -> parent
    connections = data.get("connections", {})
    for src_name, port_map in connections.items():
        if src_name not in node_names:
            issues.append(f"{rel}: connection source `{src_name}` not found in nodes")
            continue
        src_type = node_names[src_name].get("type", "")
        for conn_type, branches in port_map.items():
            if conn_type in AI_SUBNODE_CONN_TYPES and src_type.endswith(".agent"):
                issues.append(f"{rel}: inverted `{conn_type}` connection from agent `{src_name}` (sub-node must connect INTO agent)")
            for branch in branches:
                for edge in branch:
                    dst = edge.get("node")
                    if dst not in node_names:
                        issues.append(f"{rel}: connection target `{dst}` (from `{src_name}`) not found in nodes")

    for label, pat in SECRET_PATTERNS:
        if pat.search(raw):
            issues.append(f"{rel}: potential hardcoded secret detected ({label})")

    return issues


def validate_all(root: Path = WORKFLOWS_DIR) -> dict[str, Any]:
    files = discover_workflow_files(root)
    all_issues: list[str] = []
    for f in files:
        all_issues.extend(validate_workflow(f))
    return {
        "status": "fail" if all_issues else "pass",
        "workflows_checked": len(files),
        "issues": all_issues,
    }


def render_catalog_md(root: Path = WORKFLOWS_DIR) -> str:
    items = [inspect_workflow(p) for p in discover_workflow_files(root)]
    by_cat: dict[str, list[dict[str, Any]]] = {}
    for it in items:
        by_cat.setdefault(it["category"], []).append(it)

    titles = {
        "01-ai-agents-and-mcp": "01 · AI Agents & MCP",
        "02-content-and-social": "02 · Content & Social",
        "03-sales-crm-and-leads": "03 · Sales, CRM & Leads",
        "04-devops-and-github": "04 · DevOps & GitHub",
        "05-data-and-personal-ops": "05 · Data & Personal Ops",
    }

    lines = [
        "# Workflow Catalog (25 Production Templates)",
        "",
        f"Auto-generated from `workflows/` via `python scripts/n8n_tool.py build-catalog --write`. Total: **{len(items)} verified workflows** across **{len(by_cat)} categories**.",
        "",
    ]
    for cat in sorted(by_cat):
        lines.append(f"## {titles.get(cat, cat)}")
        lines.append("")
        lines.append("| Workflow | Trigger | Nodes | Credentials | File |")
        lines.append("| :--- | :--- | :---: | :--- | :--- |")
        for it in by_cat[cat]:
            tr = ", ".join(it["triggers"][:2])
            cr = ", ".join(f"`{c}`" for c in it["credentials"]) if it["credentials"] else "None"
            rel_from_docs = f"../{it['file']}"
            lines.append(f"| **{it['name']}** | `{tr}` | {it['node_count']} | {cr} | [`{Path(it['file']).name}`]({rel_from_docs}) |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def import_workflow(file_path: Path, n8n_url: str, apply: bool) -> dict[str, Any]:
    issues = validate_workflow(file_path)
    if issues:
        return {"status": "fail", "errors": issues}
    data = json.loads(file_path.read_text(encoding="utf-8"))
    endpoint = n8n_url.rstrip("/") + "/api/v1/workflows"
    if not apply:
        return {"status": "dry-run", "endpoint": endpoint, "workflow": data["name"], "nodes": len(data["nodes"])}
    api_key = os.getenv("N8N_API_KEY", "").strip()
    if not api_key:
        return {"status": "fail", "errors": ["Set N8N_API_KEY environment variable before using --apply."]}
    body = json.dumps({"name": data["name"], "nodes": data["nodes"], "connections": data["connections"], "settings": data.get("settings", {})}).encode("utf-8")
    req = urllib.request.Request(endpoint, data=body, method="POST", headers={"Content-Type": "application/json", "X-N8N-API-KEY": api_key})
    with urllib.request.urlopen(req, timeout=15) as resp:
        res = json.loads(resp.read().decode("utf-8"))
    return {"status": "imported", "id": res.get("id"), "name": res.get("name")}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="n8n_tool", description="Validate, search, catalog, and import n8n workflows.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_val = sub.add_parser("validate", help="Validate all workflow JSONs for schema, wiring, and zero secrets")
    p_val.add_argument("--json", action="store_true")

    p_list = sub.add_parser("list", help="List workflows with metadata")
    p_list.add_argument("--category", default=None)
    p_list.add_argument("--json", action="store_true")

    p_search = sub.add_parser("search", help="Search workflows by keyword")
    p_search.add_argument("query")
    p_search.add_argument("--json", action="store_true")

    p_cat = sub.add_parser("build-catalog", help="Generate docs/CATALOG.md from workflows/")
    p_cat.add_argument("--write", action="store_true")

    p_imp = sub.add_parser("import", help="Dry-run or import one workflow JSON into an n8n instance")
    p_imp.add_argument("--file", required=True)
    p_imp.add_argument("--n8n-url", default="http://localhost:5678")
    p_imp.add_argument("--apply", action="store_true")
    p_imp.add_argument("--json", action="store_true")

    args = ap.parse_args(argv)

    if args.cmd == "validate":
        res = validate_all()
        print(json.dumps(res, indent=2) if args.json else f"validate: {res['status']} ({res['workflows_checked']} checked, {len(res['issues'])} issues)")
        return 0 if res["status"] == "pass" else 1

    if args.cmd == "list":
        items = [inspect_workflow(p) for p in discover_workflow_files()]
        if args.category:
            items = [i for i in items if args.category.lower() in i["category"].lower()]
        if args.json:
            print(json.dumps({"status": "ok", "count": len(items), "workflows": items}, indent=2))
        else:
            for it in items:
                print(f"{it['category']:<26} {it['name']:<44} ({it['node_count']} nodes)")
        return 0

    if args.cmd == "search":
        q = args.query.lower()
        items = [
            it
            for it in (inspect_workflow(p) for p in discover_workflow_files())
            if q in json.dumps(it).lower()
        ]
        if args.json:
            print(json.dumps({"status": "ok", "query": args.query, "count": len(items), "workflows": items}, indent=2))
        else:
            for it in items:
                print(f"{it['name']} -> {it['file']}")
        return 0

    if args.cmd == "build-catalog":
        md = render_catalog_md()
        if args.write:
            out = REPO / "docs" / "CATALOG.md"
            out.write_text(md, encoding="utf-8", newline="\n")
            print(f"Wrote {out}")
        else:
            print(md)
        return 0

    if args.cmd == "import":
        res = import_workflow(Path(args.file).resolve(), args.n8n_url, args.apply)
        print(json.dumps(res, indent=2))
        return 0 if res["status"] != "fail" else 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
