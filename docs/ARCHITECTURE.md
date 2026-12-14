# Architecture & Workflow Standards

This repository treats n8n workflow JSON files as **versioned, testable production code** with strict 5-file directory symmetry.

## 5×5 Repository Layout

```text
n8n-automations/
├── workflows/
│   ├── 01-ai-agents-and-mcp/       # 5 workflows
│   ├── 02-content-and-social/      # 5 workflows
│   ├── 03-sales-crm-and-leads/     # 5 workflows
│   ├── 04-devops-and-github/       # 5 workflows
│   └── 05-data-and-personal-ops/   # 5 workflows
├── scripts/                        # 5 zero-dependency Python CLIs
│   ├── validate_workflows.py       # Schema, BFS DAG, $('Node') exprs & retry/auth validator
│   ├── scan_secrets.py             # CWE-312 redacted secret, binding & webhook auditor
│   ├── build_catalog.py            # docs/CATALOG.md + Mermaid diagram generator & drift checker
│   ├── search_workflows.py         # Keyword, --category, --trigger & --credential search
│   └── import_workflow.py          # Bulk dry-run & idempotent --upsert REST API importer
├── tests/                          # 5 pytest suites (schema, connections, security, CLI, layout/catalog)
└── docs/                           # 5 core uppercase markdown guides + matte carbon assets
```

## Non-Negotiable JSON Quality Rules

1. **Deterministic Workflow & Node UUIDs (`executionOrder: "v1"`):** Every workflow and node carries a deterministic UUIDv5 `id`, runs on n8n's `v1` execution engine, and exports with `"active": false`.
2. **BFS DAG Reachability & Expression Integrity:** Starting from trigger entrypoints, every non-StickyNote node must be reachable via valid connections (**zero orphan nodes**). Every `$('Node Name')` and `$node['Node Name']` expression is verified against actual node names (`scripts/validate_workflows.py`, `tests/test_connections.py`).
3. **Correct LangChain / MCP Sub-Node Directionality:** Sub-nodes (`lmChatOpenAi`, `memoryBufferWindow`, `mcpClientTool`, `outputParserStructured`, `embeddingsOpenAi`, `vectorStoreInMemory`) always connect **into** their parent Agent or Vector Store via `ai_languageModel`, `ai_memory`, `ai_tool`, `ai_outputParser`, `ai_embedding`, `ai_document`, or `ai_textSplitter`.
4. **Resilience Defaults (Retry & Timeouts):** All external API, AI/LLM, messaging, CRM, and database action nodes (73 nodes across the library) configure `retryOnFail: true`, `maxTries: 3`, `waitBetweenTries: 2000`. All 18 HTTP Request nodes additionally enforce `parameters.options.timeout: 15000` (15s) to prevent hung executions.
5. **Authenticated Webhooks:** All 7 Webhook trigger templates configure `parameters.authentication: "headerAuth"` with a placeholder `httpHeaderAuth` credential (`REPLACE_WITH_HTTP_HEADER_AUTH_CREDENTIAL_ID`).
6. **Color-Coded In-Canvas Sticky Notes:** Every workflow embeds a Setup Guide Sticky Note documenting prerequisites, required credentials, and `$env.*` variables (blue `#5` for setup, green `#4` for deterministic ops, red/amber `#3` for error/alerting gates).
7. **Placeholder-Only Credentials:** Credential references always use `REPLACE_WITH_<TYPE>_CREDENTIAL_ID` — never real instance IDs or API keys.
