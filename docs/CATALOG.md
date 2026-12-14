# Workflow Catalog (25 Production Templates)

Auto-generated from `workflows/` via `python scripts/build_catalog.py --write`. Total: **25 verified workflows** across **5 categories** (every template hardened with `active: false`, `retryOnFail`, `headerAuth` webhooks, and zero orphan nodes).

## 01 · AI Agents & MCP

| Workflow | Trigger | Nodes | Retry Nodes | Credentials | File |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **01 · MCP Server Tool Bridge** | `mcpTrigger` | 4 | 0 | `postgres` | [`01-mcp-server-tool-bridge.json`](../workflows/01-ai-agents-and-mcp/01-mcp-server-tool-bridge.json) |
| **02 · MCP Multi-Tool Research Agent** | `chatTrigger` | 7 | 1 | `openAiApi` | [`02-mcp-multi-tool-research-agent.json`](../workflows/01-ai-agents-and-mcp/02-mcp-multi-tool-research-agent.json) |
| **03 · RAG Knowledge Base Assistant** | `webhook, chatTrigger` | 9 | 1 | `httpHeaderAuth`, `openAiApi` | [`03-rag-knowledge-base-assistant.json`](../workflows/01-ai-agents-and-mcp/03-rag-knowledge-base-assistant.json) |
| **04 · WordPress AI Chatbot** | `chatTrigger` | 5 | 2 | `googlePalmApi` | [`04-wordpress-ai-chatbot.json`](../workflows/01-ai-agents-and-mcp/04-wordpress-ai-chatbot.json) |
| **05 · Self-Healing AI Error Triage** | `errorTrigger` | 5 | 2 | `openAiApi`, `telegramApi` | [`05-self-healing-ai-error-triage.json`](../workflows/01-ai-agents-and-mcp/05-self-healing-ai-error-triage.json) |

<details><summary>Mermaid preview — 01 · MCP Server Tool Bridge</summary>

```mermaid
flowchart LR
    N1(["MCP Server Trigger"])
    N2["Query Internal Metrics Tool"]
    N3["Fetch Service Health Tool"]
    N4["Audit Log Call"]
    N1 --> N4
    N2 -.-> N1
    N3 -.-> N1
```

</details>

## 02 · Content & Social

| Workflow | Trigger | Nodes | Retry Nodes | Credentials | File |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **06 · AI Content Creator Studio** | `manualTrigger` | 13 | 6 | `googleDriveOAuth2Api`, `googlePalmApi`, `linkedInOAuth2Api`, `wordpressApi` | [`06-ai-content-creator-studio.json`](../workflows/02-content-and-social/06-ai-content-creator-studio.json) |
| **07 · WordPress SEO Auto-Blogger** | `scheduleTrigger` | 17 | 13 | `googlePalmApi`, `httpBasicAuth`, `wordpressApi` | [`07-wordpress-seo-auto-blogger.json`](../workflows/02-content-and-social/07-wordpress-seo-auto-blogger.json) |
| **08 · YouTube to Social Repurposer** | `rssFeedReadTrigger` | 6 | 3 | `openAiApi`, `telegramApi` | [`08-youtube-to-social-repurposer.json`](../workflows/02-content-and-social/08-youtube-to-social-repurposer.json) |
| **09 · LinkedIn Human-in-the-Loop Publisher** | `scheduleTrigger` | 7 | 4 | `googleSheetsOAuth2Api`, `linkedInOAuth2Api`, `openAiApi`, `telegramApi` | [`09-linkedin-human-in-the-loop-publisher.json`](../workflows/02-content-and-social/09-linkedin-human-in-the-loop-publisher.json) |
| **10 · Daily AI News & GitHub Digest** | `scheduleTrigger` | 7 | 4 | `openAiApi`, `telegramApi` | [`10-daily-ai-news-digest-newsletter.json`](../workflows/02-content-and-social/10-daily-ai-news-digest-newsletter.json) |

<details><summary>Mermaid preview — 06 · AI Content Creator Studio</summary>

```mermaid
flowchart LR
    N1["Create Content"]
    N2["Get Content"]
    N3["Output Parse"]
    N4["Writer"]
    N5["Parser"]
    N6["Get Post"]
    N7["Memory"]
    N8["Designer"]
    N9["Clear Content"]
    N10["Create Blog"]
    N11["Create Post"]
    N12(["Click"])
    N13["Upload file"]
    N12 --> N6
    N1 --> N8
    N1 --> N9
    N2 --> N1
    N3 -.-> N1
    N4 -.-> N1
    N5 -.-> N3
    N6 --> N2
    N7 -.-> N1
    N8 --> N13
    N9 --> N10
    N9 --> N11
```

</details>

## 03 · Sales, CRM & Leads

| Workflow | Trigger | Nodes | Retry Nodes | Credentials | File |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **11 · B2B Lead Scraper & Enricher** | `formTrigger` | 26 | 7 | `googleSheetsOAuth2Api`, `httpBasicAuth` | [`11-b2b-lead-scraper-and-enricher.json`](../workflows/03-sales-crm-and-leads/11-b2b-lead-scraper-and-enricher.json) |
| **12 · AI Support Ticket Triage & Router** | `webhook` | 7 | 3 | `googleSheetsOAuth2Api`, `httpHeaderAuth`, `openAiApi`, `slackApi` | [`12-ai-support-ticket-triage-router.json`](../workflows/03-sales-crm-and-leads/12-ai-support-ticket-triage-router.json) |
| **13 · WhatsApp & Telegram Omni-Assistant** | `telegramTrigger, webhook` | 7 | 2 | `httpHeaderAuth`, `openAiApi`, `telegramApi` | [`13-whatsapp-telegram-omni-assistant.json`](../workflows/03-sales-crm-and-leads/13-whatsapp-telegram-omni-assistant.json) |
| **14 · CRM Stalled Deal Reviver** | `scheduleTrigger` | 6 | 3 | `hubspotAppToken`, `openAiApi`, `slackApi` | [`14-crm-stalled-deal-reviver.json`](../workflows/03-sales-crm-and-leads/14-crm-stalled-deal-reviver.json) |
| **15 · Invoice PDF OCR to Sheets** | `gmailTrigger` | 6 | 2 | `gmailOAuth2`, `googleSheetsOAuth2Api`, `openAiApi` | [`15-invoice-pdf-ocr-to-sheets.json`](../workflows/03-sales-crm-and-leads/15-invoice-pdf-ocr-to-sheets.json) |

<details><summary>Mermaid preview — 11 · B2B Lead Scraper & Enricher</summary>

```mermaid
flowchart LR
    N1["Form End"]
    N2(["Form Start"])
    N3["Wait 2"]
    N4["Wait 4"]
    N5["Get Table"]
    N6["Wait 5"]
    N7["Get Leads"]
    N8["Add Table"]
    N9["Maps Location"]
    N10["Variable"]
    N11["Maps Page 2"]
    N12["Maps Page 3"]
    N13["Page 1"]
    N14["Page 2"]
    N15["Page 3"]
    N16["Wait 1"]
    N17["Maps Page 1"]
    N18["Merge Page"]
    N19["Aggregate Page"]
    N20["Wait 3"]
    N21["Filter Phone"]
    N22["Get Unique"]
    N23["Get Formatted"]
    N24{"If"}
    N25["Aggregate Insert"]
    N26["Count Insert"]
    N2 --> N10
    N3 --> N14
    N3 --> N12
    N4 --> N22
    N5 --> N4
    N7 --> N6
    N6 --> N21
    N8 --> N25
    N9 --> N17
    N10 --> N9
    N11 --> N3
    N12 --> N20
    N13 --> N18
    N14 --> N18
    N15 --> N18
    N16 --> N13
    N16 --> N11
    N17 --> N16
    N18 --> N19
    N19 --> N5
    N20 --> N15
    N21 --> N23
    N22 --> N7
    N23 --> N24
    N24 --> N8
    N24 --> N25
    N25 --> N26
    N26 --> N1
```

</details>

## 04 · DevOps & GitHub

| Workflow | Trigger | Nodes | Retry Nodes | Credentials | File |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **16 · GitHub PR AI Code Reviewer** | `githubTrigger` | 6 | 3 | `githubApi`, `openAiApi` | [`16-github-pr-ai-code-reviewer.json`](../workflows/04-devops-and-github/16-github-pr-ai-code-reviewer.json) |
| **17 · CI Failure Root-Cause Analyzer** | `webhook` | 6 | 3 | `discordWebhookApi`, `githubApi`, `httpHeaderAuth`, `openAiApi` | [`17-ci-failure-root-cause-analyzer.json`](../workflows/04-devops-and-github/17-ci-failure-root-cause-analyzer.json) |
| **18 · GitHub Issue Auto-Triage** | `githubTrigger` | 5 | 2 | `githubApi`, `openAiApi` | [`18-github-stars-and-issue-triage.json`](../workflows/04-devops-and-github/18-github-stars-and-issue-triage.json) |
| **19 · Uptime, SSL & Endpoint Watchdog** | `scheduleTrigger` | 5 | 2 | `telegramApi` | [`19-uptime-ssl-and-endpoint-watchdog.json`](../workflows/04-devops-and-github/19-uptime-ssl-and-endpoint-watchdog.json) |
| **20 · Docker & Server Disk Monitor** | `webhook` | 4 | 1 | `httpHeaderAuth`, `telegramApi` | [`20-docker-and-server-disk-monitor.json`](../workflows/04-devops-and-github/20-docker-and-server-disk-monitor.json) |

<details><summary>Mermaid preview — 16 · GitHub PR AI Code Reviewer</summary>

```mermaid
flowchart LR
    N1(["GitHub PR Trigger"])
    N2{"Filter Opened / Synced"}
    N3["Fetch PR Diff"]
    N4["Senior Reviewer Agent"]
    N5["Reviewer Model"]
    N6["Post PR Review Comment"]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N6
    N5 -.-> N4
```

</details>

## 05 · Data & Personal Ops

| Workflow | Trigger | Nodes | Retry Nodes | Credentials | File |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **21 · Meeting Transcript to Action Items** | `webhook` | 5 | 2 | `httpHeaderAuth`, `notionApi`, `openAiApi` | [`21-meeting-transcript-to-action-items.json`](../workflows/05-data-and-personal-ops/21-meeting-transcript-to-action-items.json) |
| **22 · E-Commerce Order Sync & Notify** | `webhook` | 4 | 2 | `googleSheetsOAuth2Api`, `httpHeaderAuth`, `slackApi` | [`22-ecommerce-order-sync-and-notify.json`](../workflows/05-data-and-personal-ops/22-ecommerce-order-sync-and-notify.json) |
| **23 · Voice Note to Structured Tasks** | `telegramTrigger` | 6 | 3 | `openAiApi`, `telegramApi` | [`23-voice-note-to-structured-tasks.json`](../workflows/05-data-and-personal-ops/23-voice-note-to-structured-tasks.json) |
| **24 · Competitor Price & Change Monitor** | `scheduleTrigger` | 6 | 3 | `openAiApi`, `slackApi` | [`24-competitor-price-and-change-monitor.json`](../workflows/05-data-and-personal-ops/24-competitor-price-and-change-monitor.json) |
| **25 · Weekly Executive KPI Report** | `scheduleTrigger` | 6 | 3 | `googleSheetsOAuth2Api`, `openAiApi`, `slackApi` | [`25-weekly-executive-kpi-report.json`](../workflows/05-data-and-personal-ops/25-weekly-executive-kpi-report.json) |

<details><summary>Mermaid preview — 21 · Meeting Transcript to Action Items</summary>

```mermaid
flowchart LR
    N1(["Transcript Webhook"])
    N2["Meeting Analyst Agent"]
    N3["Analyst Model"]
    N4["Action Items Parser"]
    N5["Create Notion Page"]
    N1 --> N2
    N2 --> N5
    N3 -.-> N2
    N4 -.-> N2
```

</details>
