#!/usr/bin/env python3
"""List and search all n8n workflows by keyword, category, trigger, or credential."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from build_catalog import inspect_workflow  # noqa: E402
from validate_workflows import discover_workflow_files  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="List or search n8n workflows by keyword, category, trigger, or credential.")
    ap.add_argument("query", nargs="?", default="", help="Optional keyword to filter workflows")
    ap.add_argument("--category", default=None, help="Filter by category folder substring")
    ap.add_argument("--trigger", default=None, help="Filter by trigger type substring")
    ap.add_argument("--credential", default=None, help="Filter by credential type substring")
    ap.add_argument("--json", action="store_true", help="Output structured JSON")
    args = ap.parse_args(argv)

    items = [inspect_workflow(p) for p in discover_workflow_files()]
    if args.category:
        cat = args.category.lower()
        items = [i for i in items if cat in i["category"].lower()]
    if args.trigger:
        tr = args.trigger.lower()
        items = [i for i in items if any(tr in t.lower() for t in i["triggers"])]
    if args.credential:
        cr = args.credential.lower()
        items = [i for i in items if any(cr in c.lower() for c in i["credentials"])]
    if args.query:
        q = args.query.lower()
        items = [i for i in items if q in json.dumps(i).lower()]

    if args.json:
        print(json.dumps({"status": "ok", "query": args.query, "count": len(items), "workflows": items}, indent=2))
    else:
        for it in items:
            print(f"{it['category']:<26} {it['name']:<44} ({it['node_count']} nodes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
