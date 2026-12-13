# Security Policy

Every workflow template in `workflows/` is audited automatically by `scripts/n8n_tool.py validate` and `tests/test_security.py`:

1. **Zero Hardcoded Secrets:** API tokens (`sk-`, `sk-ant-`, `ghp_`, `AIza`, `AKIA`, `xox`, PEM blocks), personal emails, and live instance credential IDs are blocked in CI/tests. Use n8n Credential Stores and `={{ $env.MY_VAR }}` expressions.
2. **Inactive Exports by Default:** Every JSON sets `"active": false` so importing never fires unintended triggers before credentials and review gates are configured.
3. **Human-in-the-Loop & Error Redaction:** Public publishing workflows (`09-linkedin-human-in-the-loop-publisher`) include explicit approval gates, and `05-self-healing-ai-error-triage` scrubs Bearer/API tokens from stack traces before calling an LLM.
4. **WordPress Chatbot XSS Hardening:** The companion widget (`workflows/01-ai-agents-and-mcp/04-wordpress-ai-chatbot-widget.html`) enforces strict HTML tag/attribute allowlists and URL protocol validation (`https:`, same-origin `http:`, `mailto:`), verified by `tests/test_wpcode_footer_xss.py`.

## Reporting a Vulnerability

Please open a private GitHub Security Advisory on `beydah/n8n-automations` before public disclosure.
