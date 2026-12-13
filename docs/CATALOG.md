# Workflow Catalog (25 Production Templates)

Auto-generated from `workflows/` via `python scripts/n8n_tool.py build-catalog --write`. Total: **25 verified workflows** across **5 categories**.

## 01 · AI Agents & MCP

| Workflow | Trigger | Nodes | Credentials | File |
| :--- | :--- | :---: | :--- | :--- |
| **01 · MCP Server Tool Bridge** | `mcpTrigger` | 4 | `postgres` | [`01-mcp-server-tool-bridge.json`](../workflows/01-ai-agents-and-mcp/01-mcp-server-tool-bridge.json) |
| **02 · MCP Multi-Tool Research Agent** | `chatTrigger` | 7 | `openAiApi` | [`02-mcp-multi-tool-research-agent.json`](../workflows/01-ai-agents-and-mcp/02-mcp-multi-tool-research-agent.json) |
| **03 · RAG Knowledge Base Assistant** | `webhook, chatTrigger` | 9 | `openAiApi` | [`03-rag-knowledge-base-assistant.json`](../workflows/01-ai-agents-and-mcp/03-rag-knowledge-base-assistant.json) |
| **04 · WordPress AI Chatbot** | `chatTrigger` | 6 | `googlePalmApi` | [`04-wordpress-ai-chatbot.json`](../workflows/01-ai-agents-and-mcp/04-wordpress-ai-chatbot.json) |
| **05 · Self-Healing AI Error Triage** | `errorTrigger` | 5 | `openAiApi`, `telegramApi` | [`05-self-healing-ai-error-triage.json`](../workflows/01-ai-agents-and-mcp/05-self-healing-ai-error-triage.json) |

## 02 · Content & Social

| Workflow | Trigger | Nodes | Credentials | File |
| :--- | :--- | :---: | :--- | :--- |
| **06 · AI Content Creator Studio** | `manualTrigger` | 13 | `googleDriveOAuth2Api`, `googlePalmApi`, `linkedInOAuth2Api`, `wordpressApi` | [`06-ai-content-creator-studio.json`](../workflows/02-content-and-social/06-ai-content-creator-studio.json) |
| **07 · WordPress SEO Auto-Blogger** | `scheduleTrigger` | 17 | `googlePalmApi`, `httpBasicAuth`, `wordpressApi` | [`07-wordpress-seo-auto-blogger.json`](../workflows/02-content-and-social/07-wordpress-seo-auto-blogger.json) |
| **08 · YouTube to Social Repurposer** | `rssFeedReadTrigger` | 6 | `openAiApi`, `telegramApi` | [`08-youtube-to-social-repurposer.json`](../workflows/02-content-and-social/08-youtube-to-social-repurposer.json) |
| **09 · LinkedIn Human-in-the-Loop Publisher** | `scheduleTrigger` | 7 | `googleSheetsOAuth2Api`, `linkedInOAuth2Api`, `openAiApi`, `telegramApi` | [`09-linkedin-human-in-the-loop-publisher.json`](../workflows/02-content-and-social/09-linkedin-human-in-the-loop-publisher.json) |
| **10 · Daily AI News & GitHub Digest** | `scheduleTrigger` | 7 | `openAiApi`, `telegramApi` | [`10-daily-ai-news-digest-newsletter.json`](../workflows/02-content-and-social/10-daily-ai-news-digest-newsletter.json) |

## 03 · Sales, CRM & Leads

| Workflow | Trigger | Nodes | Credentials | File |
| :--- | :--- | :---: | :--- | :--- |
| **11 · B2B Lead Scraper & Enricher** | `formTrigger` | 26 | `googleSheetsOAuth2Api`, `httpBasicAuth` | [`11-b2b-lead-scraper-and-enricher.json`](../workflows/03-sales-crm-and-leads/11-b2b-lead-scraper-and-enricher.json) |
| **12 · AI Support Ticket Triage & Router** | `webhook` | 7 | `googleSheetsOAuth2Api`, `openAiApi`, `slackApi` | [`12-ai-support-ticket-triage-router.json`](../workflows/03-sales-crm-and-leads/12-ai-support-ticket-triage-router.json) |
| **13 · WhatsApp & Telegram Omni-Assistant** | `telegramTrigger, webhook` | 7 | `openAiApi`, `telegramApi` | [`13-whatsapp-telegram-omni-assistant.json`](../workflows/03-sales-crm-and-leads/13-whatsapp-telegram-omni-assistant.json) |
| **14 · CRM Stalled Deal Reviver** | `scheduleTrigger` | 6 | `hubspotAppToken`, `openAiApi`, `slackApi` | [`14-crm-stalled-deal-reviver.json`](../workflows/03-sales-crm-and-leads/14-crm-stalled-deal-reviver.json) |
| **15 · Invoice PDF OCR to Sheets** | `gmailTrigger` | 6 | `gmailOAuth2`, `googleSheetsOAuth2Api`, `openAiApi` | [`15-invoice-pdf-ocr-to-sheets.json`](../workflows/03-sales-crm-and-leads/15-invoice-pdf-ocr-to-sheets.json) |

## 04 · DevOps & GitHub

| Workflow | Trigger | Nodes | Credentials | File |
| :--- | :--- | :---: | :--- | :--- |
| **16 · GitHub PR AI Code Reviewer** | `githubTrigger` | 6 | `githubApi`, `openAiApi` | [`16-github-pr-ai-code-reviewer.json`](../workflows/04-devops-and-github/16-github-pr-ai-code-reviewer.json) |
| **17 · CI Failure Root-Cause Analyzer** | `webhook` | 6 | `discordWebhookApi`, `githubApi`, `openAiApi` | [`17-ci-failure-root-cause-analyzer.json`](../workflows/04-devops-and-github/17-ci-failure-root-cause-analyzer.json) |
| **18 · GitHub Issue Auto-Triage** | `githubTrigger` | 5 | `githubApi`, `openAiApi` | [`18-github-stars-and-issue-triage.json`](../workflows/04-devops-and-github/18-github-stars-and-issue-triage.json) |
| **19 · Uptime, SSL & Endpoint Watchdog** | `scheduleTrigger` | 5 | `telegramApi` | [`19-uptime-ssl-and-endpoint-watchdog.json`](../workflows/04-devops-and-github/19-uptime-ssl-and-endpoint-watchdog.json) |
| **20 · Docker & Server Disk Monitor** | `webhook` | 4 | `telegramApi` | [`20-docker-and-server-disk-monitor.json`](../workflows/04-devops-and-github/20-docker-and-server-disk-monitor.json) |

## 05 · Data & Personal Ops

| Workflow | Trigger | Nodes | Credentials | File |
| :--- | :--- | :---: | :--- | :--- |
| **21 · Meeting Transcript to Action Items** | `webhook` | 5 | `notionApi`, `openAiApi` | [`21-meeting-transcript-to-action-items.json`](../workflows/05-data-and-personal-ops/21-meeting-transcript-to-action-items.json) |
| **22 · E-Commerce Order Sync & Notify** | `webhook` | 4 | `googleSheetsOAuth2Api`, `slackApi` | [`22-ecommerce-order-sync-and-notify.json`](../workflows/05-data-and-personal-ops/22-ecommerce-order-sync-and-notify.json) |
| **23 · Voice Note to Structured Tasks** | `telegramTrigger` | 6 | `openAiApi`, `telegramApi` | [`23-voice-note-to-structured-tasks.json`](../workflows/05-data-and-personal-ops/23-voice-note-to-structured-tasks.json) |
| **24 · Competitor Price & Change Monitor** | `scheduleTrigger` | 6 | `openAiApi`, `slackApi` | [`24-competitor-price-and-change-monitor.json`](../workflows/05-data-and-personal-ops/24-competitor-price-and-change-monitor.json) |
| **25 · Weekly Executive KPI Report** | `scheduleTrigger` | 6 | `googleSheetsOAuth2Api`, `openAiApi`, `slackApi` | [`25-weekly-executive-kpi-report.json`](../workflows/05-data-and-personal-ops/25-weekly-executive-kpi-report.json) |
