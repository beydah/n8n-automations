#!/usr/bin/env python3
"""Scan n8n workflow JSON files for leaked API keys, tokens, and live credential IDs."""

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

SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("OpenAI key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("Anthropic key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("AWS key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("Private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
)


def scan_file(path: Path) -> list[str]:
    findings: list[str] = []
    rel = path.relative_to(REPO).as_posix() if path.is_relative_to(REPO) else path.name
    raw = path.read_text(encoding="utf-8")
    for label, pattern in SECRET_PATTERNS:
        if pattern.search(raw):
            findings.append(f"{rel}: potential hardcoded secret detected ({label})")
    try:
        data = json.loads(raw)
    except Exception:
        return findings
    for node in data.get("nodes", []):
        name = node.get("name", "<unnamed>")
        for ctype, cval in (node.get("credentials") or {}).items():
            if isinstance(cval, dict):
                cid = str(cval.get("id", ""))
                if cid and not cid.startswith("REPLACE_WITH_"):
                    findings.append(f"{rel}: node `{name}` has non-placeholder credential id `{cid}` ({ctype})")
    return findings


def scan_all(root: Path = WORKFLOWS_DIR) -> dict[str, Any]:
    files = discover_workflow_files(root)
    findings: list[str] = []
    for path in files:
        findings.extend(scan_file(path))
    return {
        "status": "fail" if findings else "pass",
        "workflows_scanned": len(files),
        "findings": findings,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Scan n8n workflows for secrets and real credential IDs.")
    ap.add_argument("--json", action="store_true", help="Output structured JSON")
    args = ap.parse_args(argv)
    res = scan_all()
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"scan-secrets: {res['status']} ({res['workflows_scanned']} scanned, {len(res['findings'])} findings)")
        for item in res["findings"]:
            print(f"  - {item}")
    return 0 if res["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
