# Security Policy

Every workflow template in `workflows/` and every CLI tool in `scripts/` is audited automatically by `scripts/validate_workflows.py`, `scripts/scan_secrets.py`, `tests/test_security.py`, and GitHub CodeQL (`0 open alerts`):

1. **Zero Hardcoded Secrets & CWE-312 Redacted Auditing:** API tokens (`sk-`, `sk-ant-`, `ghp_`, `github_pat_`, `AIza`, `AKIA`, `xox`, PEM blocks) and live instance credential IDs are blocked in CI/tests. `scripts/scan_secrets.py` evaluates secret bindings through pure boolean predicates and emits **only** static rule IDs, relative filenames, and node names — matched secret strings or credential IDs never flow to stdout, JSON, or logs (CWE-312 / CWE-532 compliant, verified by `test_scan_file_detects_leaks_without_echoing_sensitive_values`).
2. **Authenticated Webhooks by Default:** All 7 webhook-triggered templates ship with `parameters.authentication: "headerAuth"` and `REPLACE_WITH_HTTP_HEADER_AUTH_CREDENTIAL_ID`. Unauthenticated webhooks (`authentication: "none"` or omitted) fail both `validate_workflows.py` and `scan_secrets.py`.
3. **Inactive Exports by Default:** Every JSON sets `"active": false` so importing never fires unintended triggers before credentials and review gates are configured.
4. **Hardened REST Importer & SSRF Protection:** `scripts/import_workflow.py` defaults to read-only dry-run, refuses live writes unless `--apply` and `N8N_API_KEY` are explicitly supplied, validates `--n8n-url` via `parse_n8n_endpoint` (`http`/`https` only, strict host/port/path-prefix regex, rejecting embedded credentials, queries, and fragments), communicates over `http.client` with fixed `/api/v1/workflows` paths, and attaches `Idempotency-Key` headers on create calls.
5. **Human-in-the-Loop & Error Redaction:** Public publishing workflows (`09-linkedin-human-in-the-loop-publisher`) include explicit approval gates, and `05-self-healing-ai-error-triage` scrubs Bearer/API tokens from stack traces before calling an LLM.

## Reporting a Vulnerability

Please open a private GitHub Security Advisory on `beydah/n8n-automations` before public disclosure.
