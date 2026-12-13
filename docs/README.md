<div align="center">

<img src="./assets/banner.svg" alt="n8n-automations — 25 Production-Ready n8n Workflows" width="100%" />

<br />

[![Workflows: 25 Verified](https://img.shields.io/badge/workflows-25%20verified-ea4b71?style=flat-square)](./CATALOG.md)
[![Categories: 5×5](https://img.shields.io/badge/structure-5%20categories%20%C3%97%205-27272a?style=flat-square)](#workflow-library-55)
[![MCP + AI Agents](https://img.shields.io/badge/MCP%20%2B%20AI%20Agents-ready-22c55e?style=flat-square)](#01--ai-agents--mcp)
[![License: MIT](https://img.shields.io/badge/license-MIT-eab308?style=flat-square)](../LICENSE)
[![Release](https://img.shields.io/github/v/release/beydah/n8n-automations?style=flat-square)](https://github.com/beydah/n8n-automations/releases)

<p>
  <strong>25 battle-tested, CI-validated n8n workflows across 5 categories.</strong><br />
  Includes <strong>MCP Server &amp; Client Agents</strong>, <strong>RAG</strong>, <strong>Content &amp; Social</strong>, <strong>Sales &amp; CRM</strong>, <strong>DevOps &amp; GitHub</strong>, and <strong>Personal Ops</strong> — with color-coded Sticky Notes, zero hardcoded secrets, and a built-in validator/importer CLI.
</p>

<p>
  <a href="#set-up-with-an-ai-agent">AI Agent Prompt</a> &nbsp;·&nbsp;
  <a href="#workflow-library-55">25 Workflows</a> &nbsp;·&nbsp;
  <a href="#quickstart--cli">CLI &amp; Import</a> &nbsp;·&nbsp;
  <a href="./CATALOG.md">Full Catalog</a> &nbsp;·&nbsp;
  <a href="#documentation">Docs</a>
</p>

</div>

---

## Set up with an AI Agent

Paste this prompt into **Claude Code**, **Codex**, **Cursor**, **Antigravity**, or **OpenBot** to pick, validate, and prepare any workflow for your n8n instance:

```text
Inspect https://github.com/beydah/n8n-automations:
1. Run `python scripts/search_workflows.py --json` (or search by keyword with `python scripts/search_workflows.py <topic>`) to find the best matching workflow(s) for my use case.
2. Run `python scripts/validate_workflows.py --json`, `python scripts/scan_secrets.py --json`, and `python -m pytest -q` to verify schema integrity and zero leaked credentials.
3. Show me the exact environment variables and n8n credentials required by the selected workflow's Sticky Note before importing via `python scripts/import_workflow.py --file <path> --n8n-url <url>` (dry-run first, `--apply` only after my confirmation).
```

---

## Workflow Library (5×5)

Every template is **inactive by default**, includes in-canvas **Sticky Note** setup instructions, uses `{{$env.*}}` placeholders instead of secrets, and passes automated LangChain/MCP connection directionality checks.

### 01 · AI Agents & MCP
| # | Workflow | Highlights | Import JSON |
| :-: | :--- | :--- | :--- |
| 01 | **MCP Server Tool Bridge** | Expose n8n SQL & HTTP automations as live MCP tools (`MCP Server Trigger`) | [`01-mcp-server-tool-bridge.json`](../workflows/01-ai-agents-and-mcp/01-mcp-server-tool-bridge.json) |
| 02 | **MCP Multi-Tool Research Agent** | Autonomous agent + external `MCP Client Tool` + memory + JSON citations | [`02-mcp-multi-tool-research-agent.json`](../workflows/01-ai-agents-and-mcp/02-mcp-multi-tool-research-agent.json) |
| 03 | **RAG Knowledge Base Assistant** | Document webhook ingest → splitter → embeddings → grounded RAG agent | [`03-rag-knowledge-base-assistant.json`](../workflows/01-ai-agents-and-mcp/03-rag-knowledge-base-assistant.json) |
| 04 | **WordPress AI Chatbot** | Gemini conversational agent with session memory & WordPress REST search | [`04-wordpress-ai-chatbot.json`](../workflows/01-ai-agents-and-mcp/04-wordpress-ai-chatbot.json) |
| 05 | **Self-Healing AI Error Triage** | Error Trigger + stack-trace secret redaction + AI root-cause Telegram alert | [`05-self-healing-ai-error-triage.json`](../workflows/01-ai-agents-and-mcp/05-self-healing-ai-error-triage.json) |

### 02 · Content & Social
| # | Workflow | Highlights | Import JSON |
| :-: | :--- | :--- | :--- |
| 06 | **AI Content Creator Studio** | Multi-format content writer agent with structured output & media pipeline | [`06-ai-content-creator-studio.json`](../workflows/02-content-and-social/06-ai-content-creator-studio.json) |
| 07 | **WordPress SEO Auto-Blogger** | Automated research, structured SEO drafting & WordPress REST publishing | [`07-wordpress-seo-auto-blogger.json`](../workflows/02-content-and-social/07-wordpress-seo-auto-blogger.json) |
| 08 | **YouTube to Social Repurposer** | YouTube RSS → transcript → LinkedIn post, X thread & newsletter pack | [`08-youtube-to-social-repurposer.json`](../workflows/02-content-and-social/08-youtube-to-social-repurposer.json) |
| 09 | **LinkedIn Human-in-the-Loop** | Scheduled AI draft → Telegram Approve/Reject button → LinkedIn publish | [`09-linkedin-human-in-the-loop-publisher.json`](../workflows/02-content-and-social/09-linkedin-human-in-the-loop-publisher.json) |
| 10 | **Daily AI News & GitHub Digest** | HN Frontpage + GitHub Rising Repos → deduplicated 5-item morning brief | [`10-daily-ai-news-digest-newsletter.json`](../workflows/02-content-and-social/10-daily-ai-news-digest-newsletter.json) |

### 03 · Sales, CRM & Leads
| # | Workflow | Highlights | Import JSON |
| :-: | :--- | :--- | :--- |
| 11 | **B2B Lead Scraper & Enricher** | Form-triggered lead extraction, deduplication, filtering & Sheets export | [`11-b2b-lead-scraper-and-enricher.json`](../workflows/03-sales-crm-and-leads/11-b2b-lead-scraper-and-enricher.json) |
| 12 | **AI Support Ticket Triage** | Classifies urgency/category, drafts reply & escalates urgent tickets to Slack | [`12-ai-support-ticket-triage-router.json`](../workflows/03-sales-crm-and-leads/12-ai-support-ticket-triage-router.json) |
| 13 | **WhatsApp & Telegram Omni-Agent** | Unified customer AI bot with per-user session memory & `[HANDOFF]` gate | [`13-whatsapp-telegram-omni-assistant.json`](../workflows/03-sales-crm-and-leads/13-whatsapp-telegram-omni-assistant.json) |
| 14 | **CRM Stalled Deal Reviver** | Detects HubSpot deals silent >7 days & sends AI follow-up drafts to reps | [`14-crm-stalled-deal-reviver.json`](../workflows/03-sales-crm-and-leads/14-crm-stalled-deal-reviver.json) |
| 15 | **Invoice PDF OCR to Sheets** | Gmail PDF invoice trigger → strict JSON extraction → Finance Google Sheet | [`15-invoice-pdf-ocr-to-sheets.json`](../workflows/03-sales-crm-and-leads/15-invoice-pdf-ocr-to-sheets.json) |

### 04 · DevOps & GitHub
| # | Workflow | Highlights | Import JSON |
| :-: | :--- | :--- | :--- |
| 16 | **GitHub PR AI Code Reviewer** | PR diff fetch → security/bug/test review → posts structured PR comment | [`16-github-pr-ai-code-reviewer.json`](../workflows/04-devops-and-github/16-github-pr-ai-code-reviewer.json) |
| 17 | **CI Failure Root-Cause Analyzer** | GitHub Actions failure → job log inspection → AI RCA & fix to Discord | [`17-ci-failure-root-cause-analyzer.json`](../workflows/04-devops-and-github/17-ci-failure-root-cause-analyzer.json) |
| 18 | **GitHub Issue Auto-Triage** | Auto-classifies issues (`bug`, `enhancement`, `docs`, `question`) & applies labels | [`18-github-stars-and-issue-triage.json`](../workflows/04-devops-and-github/18-github-stars-and-issue-triage.json) |
| 19 | **Uptime, SSL & Endpoint Watchdog** | Zero-AI 5-min multi-URL HTTP health probe with instant Telegram alerts | [`19-uptime-ssl-and-endpoint-watchdog.json`](../workflows/04-devops-and-github/19-uptime-ssl-and-endpoint-watchdog.json) |
| 20 | **Docker & Server Disk Monitor** | VPS/NAS telemetry webhook alerting on >85% disk or unhealthy containers | [`20-docker-and-server-disk-monitor.json`](../workflows/04-devops-and-github/20-docker-and-server-disk-monitor.json) |

### 05 · Data & Personal Ops
| # | Workflow | Highlights | Import JSON |
| :-: | :--- | :--- | :--- |
| 21 | **Meeting Transcript to Tasks** | Extracts summary, decisions & owner/due action items straight to Notion | [`21-meeting-transcript-to-action-items.json`](../workflows/05-data-and-personal-ops/21-meeting-transcript-to-action-items.json) |
| 22 | **E-Commerce Order Sync** | Deterministic Shopify/WooCommerce webhook → Sheets ledger + Slack notify | [`22-ecommerce-order-sync-and-notify.json`](../workflows/05-data-and-personal-ops/22-ecommerce-order-sync-and-notify.json) |
| 23 | **Voice Note to Structured Tasks** | Telegram voice memo → Whisper transcription → prioritized task checklist | [`23-voice-note-to-structured-tasks.json`](../workflows/05-data-and-personal-ops/23-voice-note-to-structured-tasks.json) |
| 24 | **Competitor Price Monitor** | Scheduled pricing page extractor → AI tier diff table posted to Slack | [`24-competitor-price-and-change-monitor.json`](../workflows/05-data-and-personal-ops/24-competitor-price-and-change-monitor.json) |
| 25 | **Weekly Executive KPI Report** | Monday cron reads KPI sheet → 3 wins / 2 risks executive Slack brief | [`25-weekly-executive-kpi-report.json`](../workflows/05-data-and-personal-ops/25-weekly-executive-kpi-report.json) |

---

## Quickstart & CLI

### Option A — Import in n8n UI (10 seconds)
1. Open your n8n canvas → **Menu (⋮) → Import from File** (or copy raw JSON and press `Ctrl/Cmd + V`).
2. Read the blue **Setup Guide** Sticky Note inside the canvas.
3. Attach your credentials and set any required `$env.*` variables before toggling **Active**.

### Option B — Validate, Search & Import via Zero-Dependency CLI
```bash
git clone https://github.com/beydah/n8n-automations.git
cd n8n-automations

python scripts/validate_workflows.py --json           # Schema & LangChain/MCP wiring check
python scripts/scan_secrets.py --json                 # Zero hardcoded secrets & placeholder IDs check
python scripts/search_workflows.py mcp                # Find workflows by keyword or --category
python scripts/build_catalog.py --check               # Verify docs/CATALOG.md is in sync
python scripts/import_workflow.py --file workflows/01-ai-agents-and-mcp/01-mcp-server-tool-bridge.json
# Add --apply (with N8N_API_KEY env var) to push directly to your n8n instance
python -m pytest -v                                   # Run all 5 automated test suites
```

---

## Documentation

| Document | Purpose |
| :--- | :--- |
| [docs/README.md](./README.md) | 25-workflow overview, AI Agent setup prompt, and quickstart |
| [docs/CATALOG.md](./CATALOG.md) | Auto-generated table of triggers, node counts, and required credentials |
| [docs/ARCHITECTURE.md](./ARCHITECTURE.md) | 5×5 taxonomy, LangChain/MCP connection rules, and Sticky Note convention |
| [docs/SECURITY.md](./SECURITY.md) | Zero-secret policy, webhook auth, and human-in-the-loop safety gates |
| [docs/CONTRIBUTING.md](./CONTRIBUTING.md) | Workflow quality checklist and automated pytest verification |

---

<div align="center">
  <sub>MIT License · 25 validated n8n workflows · Zero hardcoded credentials.<br />If these templates saved you hours of node wiring, a ⭐ star helps other automation builders find them.</sub>
</div>
