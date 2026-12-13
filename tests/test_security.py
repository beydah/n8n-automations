"""Security hygiene tests: zero hardcoded secrets, API keys, or real credential IDs."""

from __future__ import annotations

from scripts.scan_secrets import scan_all


def test_zero_secret_or_credential_findings_across_25_workflows() -> None:
    res = scan_all()
    assert res["workflows_scanned"] == 25
    assert res["findings"] == [], f"security findings detected: {res['findings']}"
    assert res["status"] == "pass"
