#!/usr/bin/env python3
"""Safely validate and import n8n workflow JSON files via the n8n REST API.

Supports single-file, --category, and --all bulk dry-run/import with optional
--upsert (idempotent update by workflow name) and strict URL/scheme validation.
"""

from __future__ import annotations

import argparse
import http.client
import json
import os
import re
import sys
import urllib.parse
import uuid
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from scan_secrets import scan_file  # noqa: E402
from validate_workflows import WORKFLOWS_DIR, discover_workflow_files, validate_workflow  # noqa: E402

HOST_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9.-]{0,251}[A-Za-z0-9])?$")
PATH_PREFIX_RE = re.compile(r"^(?:/[A-Za-z0-9._-]+)*$")
REMOTE_ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,128}$")


def parse_n8n_endpoint(raw_url: str) -> tuple[str, str, int, str]:
    """Validate an n8n base URL and return (scheme, host, port, base_path)."""
    parsed = urllib.parse.urlsplit(raw_url.strip())
    if parsed.scheme not in ("http", "https"):
        raise ValueError("n8n URL must use http or https scheme.")
    if parsed.username or parsed.password:
        raise ValueError("Do not embed credentials inside --n8n-url.")
    if parsed.query or parsed.fragment:
        raise ValueError("n8n base URL must not contain query parameters or fragments.")
    host = parsed.hostname or ""
    if not host or (host != "::1" and not HOST_RE.fullmatch(host)):
        raise ValueError("Invalid n8n hostname.")
    port = parsed.port if parsed.port is not None else (443 if parsed.scheme == "https" else 80)
    if not (1 <= port <= 65535):
        raise ValueError("Invalid n8n port.")
    prefix = parsed.path.rstrip("/")
    if prefix and not PATH_PREFIX_RE.fullmatch(prefix):
        raise ValueError("Invalid n8n base path prefix.")
    return parsed.scheme, host, port, prefix


def _http_json(
    scheme: str,
    host: str,
    port: int,
    path: str,
    method: str,
    api_key: str,
    body: dict[str, Any] | None = None,
    extra_headers: dict[str, str] | None = None,
) -> dict[str, Any]:
    conn_cls = http.client.HTTPSConnection if scheme == "https" else http.client.HTTPConnection
    conn = conn_cls(host, port, timeout=15)
    try:
        headers = {"Accept": "application/json", "X-N8N-API-KEY": api_key}
        if extra_headers:
            headers.update(extra_headers)
        encoded = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            encoded = json.dumps(body).encode("utf-8")
        conn.request(method, path, body=encoded, headers=headers)
        resp = conn.getresponse()
        raw = resp.read().decode("utf-8", errors="replace")
        if resp.status >= 400:
            raise RuntimeError(f"n8n API returned HTTP {resp.status}")
        return json.loads(raw) if raw.strip() else {}
    finally:
        conn.close()


def _existing_workflow_map(scheme: str, host: str, port: int, prefix: str, api_key: str) -> dict[str, str]:
    data = _http_json(scheme, host, port, f"{prefix}/api/v1/workflows", "GET", api_key)
    mapping: dict[str, str] = {}
    for entry in data.get("data", []):
        if isinstance(entry, dict) and entry.get("name") and entry.get("id"):
            rid = str(entry["id"])
            if REMOTE_ID_RE.fullmatch(rid):
                mapping[str(entry["name"])] = rid
    return mapping


def import_workflow(
    file_path: Path,
    n8n_url: str,
    apply: bool,
    upsert: bool = False,
    existing_by_name: dict[str, str] | None = None,
) -> dict[str, Any]:
    try:
        scheme, host, port, prefix = parse_n8n_endpoint(n8n_url)
    except ValueError as exc:
        return {"status": "fail", "errors": [str(exc)]}

    issues = validate_workflow(file_path) + scan_file(file_path)
    if issues:
        return {"status": "fail", "file": file_path.name, "errors": issues}

    data = json.loads(file_path.read_text(encoding="utf-8"))
    endpoint_display = f"{scheme}://{host}:{port}{prefix}/api/v1/workflows"
    if not apply:
        return {
            "status": "dry-run",
            "mode": "upsert" if upsert else "create",
            "endpoint": endpoint_display,
            "workflow_id": data.get("id"),
            "workflow": data["name"],
            "nodes": len(data["nodes"]),
        }

    api_key = os.environ.get("N8N_API_KEY", "").strip()
    if not api_key:
        return {"status": "fail", "errors": ["Set N8N_API_KEY environment variable before using --apply."]}

    payload = {
        "name": data["name"],
        "nodes": data["nodes"],
        "connections": data["connections"],
        "settings": data.get("settings", {}),
    }

    if upsert:
        remote_map = existing_by_name if existing_by_name is not None else _existing_workflow_map(scheme, host, port, prefix, api_key)
        existing_id = remote_map.get(data["name"])
        if existing_id and REMOTE_ID_RE.fullmatch(existing_id):
            res = _http_json(
                scheme, host, port,
                f"{prefix}/api/v1/workflows/{urllib.parse.quote(existing_id, safe='')}",
                "PUT", api_key, body=payload,
            )
            return {"status": "updated", "id": res.get("id", existing_id), "name": res.get("name", data["name"])}

    res = _http_json(
        scheme, host, port,
        f"{prefix}/api/v1/workflows",
        "POST", api_key, body=payload,
        extra_headers={"Idempotency-Key": str(uuid.uuid4())},
    )
    return {"status": "imported", "id": res.get("id"), "name": res.get("name", data["name"])}


def resolve_targets(file_arg: str | None, category: str | None, import_all: bool) -> list[Path]:
    if file_arg:
        return [Path(file_arg).resolve()]
    files = discover_workflow_files(WORKFLOWS_DIR)
    if category:
        sub = category.lower()
        return [p for p in files if sub in p.parent.name.lower()]
    if import_all:
        return files
    raise ValueError("Specify --file <path>, --category <name>, or --all.")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Dry-run or import validated n8n workflow JSONs via the n8n REST API."
    )
    ap.add_argument("--file", default=None, help="Path to a single workflow JSON file")
    ap.add_argument("--category", default=None, help="Import/dry-run all workflows matching a category substring")
    ap.add_argument("--all", dest="import_all", action="store_true", help="Import/dry-run all 25 workflows")
    ap.add_argument("--n8n-url", default="http://localhost:5678", help="Target n8n base URL (http/https)")
    ap.add_argument("--apply", action="store_true", help="Send HTTP requests (requires N8N_API_KEY env var)")
    ap.add_argument("--upsert", action="store_true", help="Update existing workflow by name instead of creating duplicates")
    ap.add_argument("--json", action="store_true", help="Output structured JSON")
    args = ap.parse_args(argv)

    try:
        targets = resolve_targets(args.file, args.category, args.import_all)
    except ValueError as exc:
        sys.stdout.write(json.dumps({"status": "fail", "errors": [str(exc)]}, indent=2) + "\n")
        return 1

    if len(targets) == 1 and args.file:
        res = import_workflow(targets[0], args.n8n_url, args.apply, upsert=args.upsert)
        sys.stdout.write(json.dumps(res, indent=2) + "\n")
        return 0 if res["status"] != "fail" else 1

    results = [import_workflow(fp, args.n8n_url, args.apply, upsert=args.upsert) for fp in targets]
    failed = [r for r in results if r["status"] == "fail"]
    summary = {
        "status": "fail" if failed else ("dry-run" if not args.apply else "ok"),
        "count": len(results),
        "failed": len(failed),
        "results": results,
    }
    sys.stdout.write(json.dumps(summary, indent=2) + "\n")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
