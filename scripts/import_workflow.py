#!/usr/bin/env python3
"""Safely validate and import an n8n workflow JSON into an n8n instance (dry-run by default)."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from scan_secrets import scan_file  # noqa: E402
from validate_workflows import validate_workflow  # noqa: E402


def import_workflow(file_path: Path, n8n_url: str, apply: bool) -> dict[str, Any]:
    issues = validate_workflow(file_path) + scan_file(file_path)
    if issues:
        return {"status": "fail", "errors": issues}
    data = json.loads(file_path.read_text(encoding="utf-8"))
    endpoint = n8n_url.rstrip("/") + "/api/v1/workflows"
    if not apply:
        return {
            "status": "dry-run",
            "endpoint": endpoint,
            "workflow": data["name"],
            "nodes": len(data["nodes"]),
        }
    api_key = os.getenv("N8N_API_KEY", "").strip()
    if not api_key:
        return {"status": "fail", "errors": ["Set N8N_API_KEY environment variable before using --apply."]}
    payload = json.dumps(
        {
            "name": data["name"],
            "nodes": data["nodes"],
            "connections": data["connections"],
            "settings": data.get("settings", {}),
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=payload,
        method="POST",
        headers={"Content-Type": "application/json", "X-N8N-API-KEY": api_key},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        res = json.loads(resp.read().decode("utf-8"))
    return {"status": "imported", "id": res.get("id"), "name": res.get("name")}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Dry-run or import a validated n8n workflow JSON via the n8n REST API.")
    ap.add_argument("--file", required=True, help="Path to workflow JSON file")
    ap.add_argument("--n8n-url", default="http://localhost:5678", help="Target n8n base URL")
    ap.add_argument("--apply", action="store_true", help="Send POST request (requires N8N_API_KEY env var)")
    ap.add_argument("--json", action="store_true", help="Output structured JSON")
    args = ap.parse_args(argv)

    res = import_workflow(Path(args.file).resolve(), args.n8n_url, args.apply)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(json.dumps(res, indent=2))
    return 0 if res["status"] != "fail" else 1


if __name__ == "__main__":
    raise SystemExit(main())
