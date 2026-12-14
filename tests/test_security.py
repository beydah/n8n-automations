"""Security hygiene & CWE-312 zero-leak tests for scan_secrets.py and import_workflow.py."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.import_workflow import parse_n8n_endpoint
from scripts.scan_secrets import scan_all, scan_file


def test_zero_security_findings_across_25_workflows() -> None:
    res = scan_all()
    assert res["workflows_scanned"] == 25
    assert res["findings"] == [], f"security findings detected: {res['findings']}"
    assert res["status"] == "pass"


def test_scan_file_detects_leaks_without_echoing_sensitive_values(tmp_path: Path) -> None:
    synthetic_cred = "live-prod-cred-987654"
    synthetic_token = "ghp_" + ("A" * 36)
    bad_wf = tmp_path / "leaky.json"
    bad_wf.write_text(
        json.dumps(
            {
                "name": "Leaky Test",
                "nodes": [
                    {
                        "name": "Open Webhook",
                        "type": "n8n-nodes-base.webhook",
                        "parameters": {"path": "open"},
                    },
                    {
                        "name": "API Call",
                        "type": "n8n-nodes-base.httpRequest",
                        "parameters": {"url": "https://example.com", "note": synthetic_token},
                        "credentials": {"httpHeaderAuth": {"id": synthetic_cred, "name": "Prod"}},
                    },
                ],
                "connections": {},
            }
        ),
        encoding="utf-8",
    )
    findings = scan_file(bad_wf)
    joined = "\n".join(findings)
    assert len(findings) == 3
    assert "github-pat-pattern" in joined
    assert "non-placeholder credential binding" in joined
    assert "missing authentication" in joined
    # CWE-312 regression guard: raw values must NEVER appear in scanner output
    assert synthetic_cred not in joined
    assert synthetic_token not in joined


@pytest.mark.parametrize(
    "bad_url",
    [
        "file:///etc/passwd",
        "ftp://n8n.local",
        "https://user:pass@n8n.example.com",
        "https://n8n.example.com?foo=bar",
        "http://bad host/path",
    ],
)
def test_importer_rejects_unsafe_n8n_urls(bad_url: str) -> None:
    with pytest.raises(ValueError):
        parse_n8n_endpoint(bad_url)
