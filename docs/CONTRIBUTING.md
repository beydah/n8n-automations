# Contributing

Pull requests for new workflows, bug fixes, and improved Sticky Note documentation are welcome.

## Quality Checklist

Before submitting a PR:

1. Place your workflow under the matching category folder in `workflows/` with lowercase hyphenated naming (`NN-workflow-name.json`).
2. Ensure `"active": false`, `"settings": { "executionOrder": "v1" }`, and a clear Setup Guide `stickyNote`.
3. Scrub all real credential IDs (`REPLACE_WITH_*_CREDENTIAL_ID`), personal domains, and API keys.
4. Regenerate the catalog and run the full test suite:

```bash
python scripts/n8n_tool.py validate --json
python scripts/n8n_tool.py build-catalog --write
python -m pytest -v
```
