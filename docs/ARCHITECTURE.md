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
│   ├── validate_workflows.py       # Schema & LangChain/MCP connection validator
│   ├── scan_secrets.py             # Secret & placeholder credential scanner
│   ├── build_catalog.py            # docs/CATALOG.md generator & drift checker
│   ├── search_workflows.py         # Keyword & category workflow search
│   └── import_workflow.py          # Dry-run / REST API workflow importer
├── tests/                          # 5 pytest suites (schema, connections, security, CLI, layout/catalog)
└── docs/                           # 5 core markdown guides + matte carbon assets
```

## Non-Negotiable JSON Quality Rules

1. **Stable UUIDs & `executionOrder: "v1"`:** Every node carries a deterministic UUIDv5 ID and every workflow runs on n8n's `v1` execution engine with `active: false`.
2. **Correct LangChain / MCP Sub-Node Directionality:** Sub-nodes (`lmChatOpenAi`, `memoryBufferWindow`, `mcpClientTool`, `outputParserStructured`, `embeddingsOpenAi`, `vectorStoreInMemory`) always connect **into** their parent Agent or Vector Store via `ai_languageModel`, `ai_memory`, `ai_tool`, `ai_outputParser`, `ai_embedding`, `ai_document`, or `ai_textSplitter` — enforced by `tests/test_connections.py`.
3. **Color-Coded In-Canvas Sticky Notes:** Every workflow embeds a Setup Guide Sticky Note documenting prerequisites, required credentials, and `$env.*` variables (blue `#5` for setup, green `#4` for deterministic ops, red/amber `#3` for error/alerting gates).
4. **Placeholder-Only Credentials:** Credential references always use `REPLACE_WITH_<TYPE>_CREDENTIAL_ID` — never real instance IDs or API keys.
