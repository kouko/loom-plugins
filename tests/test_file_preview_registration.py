# concern: list drift — a Claude Code-only plugin reaches Codex, or a shared plugin goes missing from one host's marketplace list.
"""file-preview is published to Claude Code only, and its version pins agree.

Codex reads `.agents/plugins/marketplace.json` in preference to the Claude list,
so the Claude Code-only plugins are left out there and the shared ones repeated.

The installer only refetches a plugin when its version changes, so a manifest,
CHANGELOG entry or README version string left behind by a bump ships content
that never reaches installed copies.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
from sync_codex_manifests import CLAUDE_ONLY  # noqa: E402

PLUGIN = REPO / "claude-only/file-preview"
CURRENT = "0.2.6"
SHARED = {"loom-code", "loom-design", "loom-workflow"}


def _marketplace(path: str) -> dict:
    return json.loads((REPO / path).read_text(encoding="utf-8"))


def test_claude_list_sources_each_hold_the_named_plugin() -> None:
    plugins = _marketplace(".claude-plugin/marketplace.json")["plugins"]
    assert {p["name"] for p in plugins} == SHARED | {"file-preview"}
    for plugin in plugins:
        assert plugin["source"].startswith("./"), plugin  # else Claude Code refuses to install it
        manifest = REPO / plugin["source"] / ".claude-plugin/plugin.json"
        assert manifest.is_file(), plugin
        assert json.loads(manifest.read_text(encoding="utf-8"))["name"] == plugin["name"]


def test_codex_list_is_the_claude_list_without_claude_only_plugins() -> None:
    claude = _marketplace(".claude-plugin/marketplace.json")
    codex = _marketplace(".agents/plugins/marketplace.json")
    assert codex["name"] == claude["name"] == "loom"
    for plugin in codex["plugins"]:
        assert plugin["source"]["source"] == "local", plugin
        assert plugin["source"]["path"].startswith("./"), plugin  # else Codex drops the plugin
        assert plugin["policy"]["installation"] == "AVAILABLE", plugin

    shared = {p["name"]: (REPO / p["source"]).resolve()
              for p in claude["plugins"] if p["name"] not in CLAUDE_ONLY}
    offered = {p["name"]: (REPO / p["source"]["path"]).resolve() for p in codex["plugins"]}
    assert offered == shared
    assert len(codex["plugins"]) == len(offered)
    assert "file-preview" not in offered


def test_plugin_listed_and_versions_synchronized() -> None:
    marketplace = _marketplace(".claude-plugin/marketplace.json")
    sources = {p["name"]: p["source"] for p in marketplace["plugins"]}
    assert sources.get("file-preview") == "./claude-only/file-preview/"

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
    row = re.search(r"^\| \[`file-preview`\]\(claude-only/file-preview/README\.md\) \| (\d+\.\d+\.\d+) \|", root, re.M)
    assert row and row.group(1) == CURRENT
    section = root.split("\n## file-preview\n", 1)[1].split("\n## ", 1)[0]
    line = re.search(r"^Version (\d+\.\d+\.\d+)\.", section, re.M)
    assert line and line.group(1) == CURRENT
