#!/usr/bin/env python3
"""Audit n8n workflow JSON files for exposed keys, live bindings, and unauthenticated webhooks.

Security note (CWE-312 / CWE-532): this scanner emits only rule identifiers,
relative filenames, and node names — never matched values or raw identifiers.
"""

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

RULE_CHECKS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("openai-api-key-pattern", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("anthropic-api-key-pattern", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("github-pat-pattern", re.compile(r"\b(?:ghp|gho|ghu|ghs)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("google-api-key-pattern", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("aws-access-key-pattern", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("slack-bot-pattern", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("pem-private-block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
)


def _has_non_placeholder_binding(node: dict[str, Any]) -> bool:
    """Return True if any configured binding omits the REPLACE_WITH_ prefix."""
    bindings = node.get("credentials")
    if not isinstance(bindings, dict):
        return False
    for entry in bindings.values():
        if isinstance(entry, dict):
            raw_ref = str(entry.get("id", "")).strip()
            if raw_ref and not raw_ref.startswith("REPLACE_WITH_"):
                return True
    return False


def _has_unauthenticated_webhook(node: dict[str, Any]) -> bool:
    if node.get("type") != "n8n-nodes-base.webhook":
        return False
    params = node.get("parameters")
    if not isinstance(params, dict):
        return True
    auth = params.get("authentication")
    return not auth or auth == "none"


def scan_file(path: Path) -> list[str]:
    """Scan a single workflow file and return redacted, value-free findings."""
    findings: list[str] = []
    rel = path.relative_to(REPO).as_posix() if path.is_relative_to(REPO) else path.name
    raw_text = path.read_text(encoding="utf-8")

    for rule_id, regex in RULE_CHECKS:
        if regex.search(raw_text) is not None:
            findings.append(f"{rel}: matched prohibited pattern [{rule_id}]")

    try:
        payload = json.loads(raw_text)
    except Exception:
        return findings

    for node in payload.get("nodes", []):
        if not isinstance(node, dict):
            continue
        node_label = str(node.get("name", "<unnamed>"))
        if _has_non_placeholder_binding(node):
            findings.append(f"{rel}: node `{node_label}` uses a non-placeholder credential binding")
        if _has_unauthenticated_webhook(node):
            findings.append(f"{rel}: webhook node `{node_label}` is missing authentication")

    return findings


def scan_all(root: Path = WORKFLOWS_DIR) -> dict[str, Any]:
    files = discover_workflow_files(root)
    findings: list[str] = []
    for path in files:
        findings.extend(scan_file(path))
    return {
        "status": "fail" if findings else "pass",
        "workflows_scanned": len(files),
        "findings_count": len(findings),
        "findings": findings,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Audit n8n workflows for exposed patterns, live bindings, and open webhooks.")
    ap.add_argument("--json", action="store_true", help="Output structured JSON")
    args = ap.parse_args(argv)
    report = scan_all()
    if args.json:
        sys.stdout.write(json.dumps(report, indent=2) + "\n")
    else:
        sys.stdout.write(
            f"security-audit: {report['status']} "
            f"({report['workflows_scanned']} scanned, {report['findings_count']} findings)\n"
        )
        for line in report["findings"]:
            sys.stdout.write(f"  - {line}\n")
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
