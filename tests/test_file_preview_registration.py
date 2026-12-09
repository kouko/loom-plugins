"""file-preview is published by the marketplace and its version pins agree.

The installer only refetches a plugin when its version changes, so a manifest,
CHANGELOG entry or README version string left behind by a bump ships content
that never reaches installed copies.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PLUGIN = REPO / "file-preview"
CURRENT = "0.2.1"


def test_plugin_listed_and_versions_synchronized() -> None:
    marketplace = json.loads((REPO / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    sources = {p["name"]: p["source"] for p in marketplace["plugins"]}
    assert sources.get("file-preview") == "./file-preview/"

    manifest = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    assert manifest["version"] == CURRENT

    changelog = (PLUGIN / "CHANGELOG.md").read_text(encoding="utf-8")
    top = re.search(r"^## \[(\d+\.\d+\.\d+)\]", changelog, re.M)
    assert top and top.group(1) == CURRENT

    for readme in ("README.md", "README.ja.md", "README.zh-TW.md"):
        text = (PLUGIN / readme).read_text(encoding="utf-8")
        line = re.search(r"^\*\*Version\*\*[:：]\s*(\d+\.\d+\.\d+)", text, re.M)
        assert line and line.group(1) == CURRENT, readme

    root = (REPO / "README.md").read_text(encoding="utf-8")
    row = re.search(r"^\| \[`file-preview`\]\(file-preview/README\.md\) \| (\d+\.\d+\.\d+) \|", root, re.M)
    assert row and row.group(1) == CURRENT
