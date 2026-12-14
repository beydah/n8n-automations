<div align="center">

<img src="./assets/banner.svg" alt="n8n-automations — 25 Hardened Production n8n Workflows" width="100%" />

<br />

[![Workflows: 25 Verified](https://img.shields.io/badge/workflows-25%20verified-ea4b71?style=flat-square)](./CATALOG.md)
[![CodeQL: 0 Alerts](https://img.shields.io/badge/CodeQL-0%20alerts-22c55e?style=flat-square)](https://github.com/beydah/n8n-automations/security/code-scanning)
[![Categories: 5×5](https://img.shields.io/badge/structure-5%20categories%20%C3%97%205-27272a?style=flat-square)](#workflow-library-55)
[![MCP + AI Agents](https://img.shields.io/badge/MCP%20%2B%20AI%20Agents-ready-22c55e?style=flat-square)](#01--ai-agents--mcp)
[![License: MIT](https://img.shields.io/badge/license-MIT-eab308?style=flat-square)](../LICENSE)
[![Release](https://img.shields.io/github/v/release/beydah/n8n-automations?style=flat-square)](https://github.com/beydah/n8n-automations/releases)

<p>
  <strong>25 battle-tested, CI-validated &amp; CodeQL-clean n8n workflows across 5 categories.</strong><br />
  Includes <strong>MCP Server &amp; Client Agents</strong>, <strong>RAG</strong>, <strong>Content &amp; Social</strong>, <strong>Sales &amp; CRM</strong>, <strong>DevOps &amp; GitHub</strong>, and <strong>Personal Ops</strong> — hardened with <code>retryOnFail</code>, 15s HTTP timeouts, <code>headerAuth</code> webhooks, zero orphan nodes, and a bulk upsert CLI.
</p>

<p>
  <a href="#set-up-with-an-ai-agent">AI Agent Prompt</a> &nbsp;·&nbsp;
  <a href="#workflow-library-55">25 Workflows</a> &nbsp;·&nbsp;
  <a href="#quickstart--cli">CLI &amp; Upsert</a> &nbsp;·&nbsp;
  <a href="./CATALOG.md">Full Catalog</a> &nbsp;·&nbsp;
  <a href="#documentation">Docs</a>
</p>

</div>

---

## Set up with an AI Agent

Paste this prompt into **Claude Code**, **Codex**, **Cursor**, **Antigravity**, or **OpenBot** to pick, audit, and deploy any workflow to your n8n instance:

```text
Inspect https://github.com/beydah/n8n-automations:
1. Run `python scripts/search_workflows.py --json` (or filter by keyword, `--category`, `--trigger`, or `--credential`) to find the best matching workflow(s) for my use case.
2. Run `python scripts/validate_workflows.py --json`, `python scripts/scan_secrets.py --json`, and `python -m pytest -q` to verify DAG reachability, `$('Node')` expressions, retry/timeout policies, webhook headerAuth, and zero leaked secrets.
3. Show me the exact environment variables and n8n credentials required by the selected workflow's Sticky Note before importing via `python scripts/import_workflow.py --file <path> --n8n-url <url>` (dry-run first; add `--apply --upsert` only after my confirmation).
```

---

## Architecture Preview (`02 · MCP Multi-Tool Research Agent`)

Every AI Agent template enforces valid LangChain/MCP sub-node directionality (`ai_*` sub-nodes connect **into** their parent agent), zero orphan nodes, and structured output parsing (full per-category diagrams in [`docs/CATALOG.md`](./CATALOG.md)):

```mermaid
flowchart LR
    T(["Chat Trigger"]) --> A["Research AI Agent"]
    M["OpenAI Chat Model"] -. "ai_languageModel" .-> A
    Mem["Window Buffer Memory"] -. "ai_memory" .-> A
    MCP["MCP Client Tool"] -. "ai_tool" .-> A
    P["Structured Output Parser"] -. "ai_outputParser" .-> A
    A --> F["Format Cited Answer"]
```

---

## Workflow Library (5×5)

Every template ships **inactive by default** (`active: false`), carries a deterministic UUIDv5 `id`, embeds a color-coded **Sticky Note** setup guide, enables **`retryOnFail`** across 73 external API/AI/messaging nodes (plus **15s timeouts** on all 18 HTTP Request nodes), locks all **7 Webhook triggers** with `headerAuth`, and uses `{{$env.*}}` + `REPLACE_WITH_*` placeholders.

### 01 · AI Agents & MCP
| # | Workflow | Highlights | Import JSON |
| :-: | :--- | :--- | :--- |
| 01 | **MCP Server Tool Bridge** | Expose n8n SQL & HTTP automations as live MCP tools (`MCP Server Trigger`) | [`01-mcp-server-tool-bridge.json`](../workflows/01-ai-agents-and-mcp/01-mcp-server-tool-bridge.json) |
| 02 | **MCP Multi-Tool Research Agent** | Autonomous agent + external `MCP Client Tool` + memory + JSON citations | [`02-mcp-multi-tool-research-agent.json`](../workflows/01-ai-agents-and-mcp/02-mcp-multi-tool-research-agent.json) |
| 03 | **RAG Knowledge Base Assistant** | `headerAuth` document webhook ingest → splitter → embeddings → RAG agent | [`03-rag-knowledge-base-assistant.json`](../workflows/01-ai-agents-and-mcp/03-rag-knowledge-base-assistant.json) |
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
| 12 | **AI Support Ticket Triage** | `headerAuth` webhook → urgency/category classification → Slack escalation | [`12-ai-support-ticket-triage-router.json`](../workflows/03-sales-crm-and-leads/12-ai-support-ticket-triage-router.json) |
| 13 | **WhatsApp & Telegram Omni-Agent** | Unified customer AI bot with per-user session memory & `[HANDOFF]` gate | [`13-whatsapp-telegram-omni-assistant.json`](../workflows/03-sales-crm-and-leads/13-whatsapp-telegram-omni-assistant.json) |
| 14 | **CRM Stalled Deal Reviver** | Detects HubSpot deals silent >7 days & sends AI follow-up drafts to reps | [`14-crm-stalled-deal-reviver.json`](../workflows/03-sales-crm-and-leads/14-crm-stalled-deal-reviver.json) |
| 15 | **Invoice PDF OCR to Sheets** | Gmail PDF invoice trigger → strict JSON extraction → Finance Google Sheet | [`15-invoice-pdf-ocr-to-sheets.json`](../workflows/03-sales-crm-and-leads/15-invoice-pdf-ocr-to-sheets.json) |

### 04 · DevOps & GitHub
| # | Workflow | Highlights | Import JSON |
| :-: | :--- | :--- | :--- |
| 16 | **GitHub PR AI Code Reviewer** | `headerAuth` PR webhook → diff review → posts structured PR comment | [`16-github-pr-ai-code-reviewer.json`](../workflows/04-devops-and-github/16-github-pr-ai-code-reviewer.json) |
| 17 | **CI Failure Root-Cause Analyzer** | GitHub Actions failure → job log inspection → AI RCA & fix to Discord | [`17-ci-failure-root-cause-analyzer.json`](../workflows/04-devops-and-github/17-ci-failure-root-cause-analyzer.json) |
| 18 | **GitHub Issue Auto-Triage** | Auto-classifies issues (`bug`, `enhancement`, `docs`, `question`) & applies labels | [`18-github-stars-and-issue-triage.json`](../workflows/04-devops-and-github/18-github-stars-and-issue-triage.json) |
| 19 | **Uptime, SSL & Endpoint Watchdog** | Zero-AI 5-min multi-URL HTTP health probe with instant Telegram alerts | [`19-uptime-ssl-and-endpoint-watchdog.json`](../workflows/04-devops-and-github/19-uptime-ssl-and-endpoint-watchdog.json) |
| 20 | **Docker & Server Disk Monitor** | `headerAuth` VPS/NAS telemetry webhook alerting on >85% disk or unhealthy containers | [`20-docker-and-server-disk-monitor.json`](../workflows/04-devops-and-github/20-docker-and-server-disk-monitor.json) |

### 05 · Data & Personal Ops
| # | Workflow | Highlights | Import JSON |
| :-: | :--- | :--- | :--- |
| 21 | **Meeting Transcript to Tasks** | `headerAuth` transcript webhook → summary, decisions & owner/due items to Notion | [`21-meeting-transcript-to-action-items.json`](../workflows/05-data-and-personal-ops/21-meeting-transcript-to-action-items.json) |
| 22 | **E-Commerce Order Sync** | Deterministic Shopify/WooCommerce webhook → Sheets ledger + Slack notify | [`22-ecommerce-order-sync-and-notify.json`](../workflows/05-data-and-personal-ops/22-ecommerce-order-sync-and-notify.json) |
| 23 | **Voice Note to Structured Tasks** | Telegram voice memo → Whisper transcription → prioritized task checklist | [`23-voice-note-to-structured-tasks.json`](../workflows/05-data-and-personal-ops/23-voice-note-to-structured-tasks.json) |
| 24 | **Competitor Price Monitor** | Scheduled pricing page extractor → AI tier diff table posted to Slack | [`24-competitor-price-and-change-monitor.json`](../workflows/05-data-and-personal-ops/24-competitor-price-and-change-monitor.json) |
| 25 | **Weekly Executive KPI Report** | Monday cron reads KPI sheet → 3 wins / 2 risks executive Slack brief | [`25-weekly-executive-kpi-report.json`](../workflows/05-data-and-personal-ops/25-weekly-executive-kpi-report.json) |

---

## Quickstart & CLI

### Option A — Import in n8n UI (10 seconds)
1. Open your n8n canvas → **Menu (⋮) → Import from File** (or copy raw JSON and press `Ctrl/Cmd + V`).
2. Read the blue **Setup Guide** Sticky Note inside the canvas.
3. Attach your credentials (including `httpHeaderAuth` for Webhook templates) and set required `$env.*` variables before toggling **Active**.

### Option B — Validate, Audit, Search & Bulk Upsert via Zero-Dependency CLI
```bash
git clone https://github.com/beydah/n8n-automations.git
cd n8n-automations

python scripts/validate_workflows.py --json            # Schema, BFS DAG, $('Node') exprs & retry/auth checks
python scripts/scan_secrets.py --json                  # CWE-312 redacted secret, binding & webhook audit
python scripts/search_workflows.py --trigger webhook   # Filter by keyword, --category, --trigger, or --credential
python scripts/build_catalog.py --check                # Verify docs/CATALOG.md & Mermaid previews are in sync

# Safe dry-run by default (single file, category, or all 25):
python scripts/import_workflow.py --category ai-agents
python scripts/import_workflow.py --all --n8n-url https://n8n.example.com
# Add --apply --upsert (with N8N_API_KEY env var) to idempotently update/create workflows via REST API

python -m pytest -v                                    # Run all 5 automated test suites (14 tests)
```

---

## Documentation

| Document | Purpose |
| :--- | :--- |
| [docs/README.md](./README.md) | 25-workflow overview, Mermaid preview, AI Agent setup prompt, and CLI quickstart |
| [docs/CATALOG.md](./CATALOG.md) | Auto-generated table of triggers, node/retry counts, credentials, and Mermaid diagrams |
| [docs/ARCHITECTURE.md](./ARCHITECTURE.md) | 5×5 taxonomy, DAG reachability, retry/timeout resilience, and LangChain/MCP rules |
| [docs/SECURITY.md](./SECURITY.md) | CWE-312 redacted scanning, webhook `headerAuth`, SSRF URL validation, and HITL gates |
| [docs/CONTRIBUTING.md](./CONTRIBUTING.md) | Quality checklist, verification commands, and release changelog |

---

<div align="center">
  <sub>MIT License · 25 hardened n8n workflows · CodeQL 0 alerts · Zero hardcoded credentials.<br />If these templates saved you hours of node wiring, a ⭐ star helps other automation builders find them.</sub>
</div>
