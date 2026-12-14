"""Repository layout symmetry & docs/CATALOG.md synchronization contract tests."""

from __future__ import annotations

from scripts.build_catalog import render_catalog_md
from scripts.validate_workflows import REPO


def test_repository_five_file_symmetry_and_no_issue_templates() -> None:
    scripts = sorted(p for p in (REPO / "scripts").glob("*.py"))
    tests = sorted(p for p in (REPO / "tests").glob("test_*.py"))
    docs = sorted(p for p in (REPO / "docs").iterdir() if p.is_file())
    doc_dirs = sorted(p.name for p in (REPO / "docs").iterdir() if p.is_dir())

    assert len(scripts) == 5, f"expected 5 scripts, found {[p.name for p in scripts]}"
    assert len(tests) == 5, f"expected 5 test suites, found {[p.name for p in tests]}"
    assert doc_dirs == ["assets"], f"docs/ should only contain assets/, found {doc_dirs}"
    assert [p.name for p in docs] == [
        "ARCHITECTURE.md",
        "CATALOG.md",
        "CONTRIBUTING.md",
        "README.md",
        "SECURITY.md",
    ], f"unexpected docs/ files: {[p.name for p in docs]}"
    assert not (REPO / ".github" / "ISSUE_TEMPLATE").exists()


def test_docs_catalog_is_in_sync_with_workflows() -> None:
    catalog_path = REPO / "docs" / "CATALOG.md"
    assert catalog_path.exists()
    actual = catalog_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    expected = render_catalog_md()
    assert actual == expected, "docs/CATALOG.md is out of sync; run `python scripts/build_catalog.py --write`"
    assert "```mermaid" in actual
