"""loom-workflow version pins stay in step with each other.

concern: split-version release -- a manifest, CHANGELOG entry or README version string left behind by a patch bump

The installer only refetches a plugin when its version changes, so a content
change shipped under a stale or split version never reaches installed copies.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
PLUGIN = REPO / "loom-workflow"
CURRENT = "5.45.1"


@pytest.mark.parametrize(
    "manifest",
    ["plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json", "package.json"],
)
def test_manifest_version_is_current(manifest: str) -> None:
    data = json.loads((PLUGIN / manifest).read_text(encoding="utf-8"))
    assert data["version"] == CURRENT


def test_changelog_has_current_entry() -> None:
    changelog = (PLUGIN / "CHANGELOG.md").read_text(encoding="utf-8")
    assert re.search(r"^## \[([^\]]+)\]", changelog, re.M).group(1) == CURRENT
    assert "## [5.9.0]" in changelog
    assert "Migration: `retro` → `project-retro`; `distill-sessions` → `skill-retro`." in changelog


@pytest.mark.parametrize("readme", ["README.md", "README.ja.md", "README.zh-TW.md"])
def test_plugin_readme_version_is_current(readme: str) -> None:
    text = (PLUGIN / readme).read_text(encoding="utf-8")
    match = re.search(r"^\*\*Version\*\*[:：]\s*(\d+\.\d+\.\d+)", text, re.M)
    assert match, f"{readme}: version line missing"
    assert match.group(1) == CURRENT


def test_root_readme_table_row_is_current() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    row = re.search(
        r"^\| \[`loom-workflow`\]\(loom-workflow/README\.md\) \| (\d+\.\d+\.\d+) \|", text, re.M
    )
    assert row, "README.md: loom-workflow plugin table row missing"
    assert row.group(1) == CURRENT


def test_root_readme_section_line_is_current() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    section = text.split("\n## loom-workflow\n", 1)[1].split("\n## ", 1)[0]
    line = re.search(r"^Version (\d+\.\d+\.\d+)\.", section, re.M)
    assert line, "README.md ## loom-workflow: version line missing"
    assert line.group(1) == CURRENT


def test_discovery_metadata_names_both_retros() -> None:
    for manifest in ("plugin.json", ".claude-plugin/plugin.json",
                     ".codex-plugin/plugin.json", "package.json"):
        data = json.loads((PLUGIN / manifest).read_text(encoding="utf-8"))
        assert "project-retro" in data["description"], manifest
        assert "skill-retro" in data["description"], manifest
    for manifest in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
        data = json.loads((PLUGIN / manifest).read_text(encoding="utf-8"))
        assert "project-retro" in data["keywords"], manifest
        assert "skill-retro" in data["keywords"], manifest
        assert "retro" not in data["keywords"], manifest
        assert "distill-sessions" not in data["keywords"], manifest
    codex = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
    assert "project-retro" in codex["interface"]["longDescription"]
    assert "skill-retro" in codex["interface"]["longDescription"]
    skills = PLUGIN / "skills"
    assert (skills / "project-retro" / "SKILL.md").is_file()
    assert (skills / "skill-retro" / "SKILL.md").is_file()
    assert not (skills / "retro").exists()
    assert not (skills / "distill-sessions").exists()


@pytest.mark.parametrize("readme", ["README.md", "README.ja.md", "README.zh-TW.md"])
def test_readmes_explain_direct_name_migration(readme: str) -> None:
    text = (PLUGIN / readme).read_text(encoding="utf-8")
    assert "`retro` | `project-retro`" in text
    assert "`distill-sessions` | `skill-retro`" in text


def test_next_action_advice_is_discoverable() -> None:
    for manifest in ("plugin.json", ".claude-plugin/plugin.json",
                     ".codex-plugin/plugin.json", "package.json"):
        data = json.loads((PLUGIN / manifest).read_text(encoding="utf-8"))
        assert "whats-next" in data["description"], manifest
    for manifest in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
        data = json.loads((PLUGIN / manifest).read_text(encoding="utf-8"))
        assert "whats-next" in data["keywords"], manifest
    codex = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
    assert "whats-next" in codex["interface"]["longDescription"]
    for readme in ("README.md", "README.ja.md", "README.zh-TW.md"):
        text = (PLUGIN / readme).read_text(encoding="utf-8")
        assert "[`whats-next`](skills/whats-next/README" in text, readme
        assert "whats-next/" in text, readme
    assert "whats-next" in (REPO / "README.md").read_text(encoding="utf-8")
