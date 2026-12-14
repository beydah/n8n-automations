# Contributing & Changelog

Pull requests for new workflows, hardening improvements, and clearer Sticky Note documentation are welcome.

## Quality Checklist

Before submitting a PR:

1. Place your workflow under the matching category folder in `workflows/` with lowercase hyphenated naming (`NN-workflow-name.json`).
2. Ensure deterministic workflow & node UUIDs, `"active": false`, `"settings": { "executionOrder": "v1" }`, and a clear Setup Guide `stickyNote`.
3. Enable `retryOnFail: true` (`maxTries: 3`, `waitBetweenTries: 2000`) on external API/AI nodes, `parameters.options.timeout` on HTTP Request nodes, and `authentication: "headerAuth"` on all Webhook triggers.
4. Confirm zero orphan nodes (every executable node reachable from a trigger) and valid `$('Node')` expressions.
5. Scrub all real credential IDs (`REPLACE_WITH_*_CREDENTIAL_ID`), personal domains, and API keys.
6. Regenerate the catalog and run the full verification suite:

```bash
python scripts/validate_workflows.py --json
python scripts/scan_secrets.py --json
python scripts/build_catalog.py --write
python -m pytest -v
```

---

## Changelog

### v1.1.0
- **Security (CodeQL 0 Alerts):** Refactored `scripts/scan_secrets.py` to eliminate CWE-312 clear-text logging alerts (`#3` & `#4`) by evaluating credential bindings via pure boolean checks and emitting only rule IDs, filenames, and node names; added CWE-312 zero-leak and bad-URL regression tests in `tests/test_security.py`.
- **Workflow Hardening (25/25):** Added deterministic UUIDv5 workflow `id`s, enabled `retryOnFail` across 73 external/API/AI nodes, set 15s timeouts on all 18 HTTP Request nodes, enforced `headerAuth` on all 7 Webhook triggers, and removed an orphaned legacy node in `04-wordpress-ai-chatbot.json`.
- **CLI & Catalog Upgrades:** Added BFS DAG reachability + `$('Node')` expression validation to `validate_workflows.py`; added strict `parse_n8n_endpoint` URL validation, bulk `--category`/`--all` dry-run, and idempotent `--upsert` (`Idempotency-Key`, `GET` → `PUT`/`POST`) to `import_workflow.py`; added `--trigger`/`--credential` filters to `search_workflows.py`; added `Retry Nodes` column and collapsible per-category Mermaid previews to `docs/CATALOG.md`.

### v1.0.0
- Initial 5×5 library release: 25 CI-validated n8n workflows across 5 categories, 5 zero-dependency Python CLIs, 5 pytest suites, and matte carbon documentation assets.
