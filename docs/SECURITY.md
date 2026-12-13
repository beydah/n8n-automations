# Security Policy

Every workflow template in `workflows/` is audited automatically by `scripts/validate_workflows.py`, `scripts/scan_secrets.py`, and `tests/test_security.py`:

1. **Zero Hardcoded Secrets:** API tokens (`sk-`, `sk-ant-`, `ghp_`, `AIza`, `AKIA`, `xox`, PEM blocks), personal emails, and live instance credential IDs are blocked in CI/tests. Use n8n Credential Stores and `={{ $env.MY_VAR }}` expressions.
2. **Inactive Exports by Default:** Every JSON sets `"active": false` so importing never fires unintended triggers before credentials and review gates are configured.
3. **Human-in-the-Loop & Error Redaction:** Public publishing workflows (`09-linkedin-human-in-the-loop-publisher`) include explicit approval gates, and `05-self-healing-ai-error-triage` scrubs Bearer/API tokens from stack traces before calling an LLM.
4. **Dry-Run Imports by Default:** `scripts/import_workflow.py` validates schema and scans for secrets before doing anything, and refuses live HTTP POST writes unless `--apply` and `N8N_API_KEY` are explicitly provided.

## Reporting a Vulnerability

Please open a private GitHub Security Advisory on `beydah/n8n-automations` before public disclosure.
