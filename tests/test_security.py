"""Security hygiene tests: zero hardcoded secrets, API keys, or real credential IDs."""

from __future__ import annotations

from scripts.n8n_tool import validate_all


def test_zero_validation_or_secret_issues_across_25_workflows() -> None:
    res = validate_all()
    assert res["workflows_checked"] == 25
    assert res["issues"] == [], f"validation issues found: {res['issues']}"
    assert res["status"] == "pass"
