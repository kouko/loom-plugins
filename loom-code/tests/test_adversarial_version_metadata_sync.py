"""Adversarial probes for the loom-code release-metadata bump.

`test_current_release_metadata_is_synchronized` pins three manifest versions
and one changelog heading to a literal string. These probes attack the ways
that pinned test could pass while a real consumer — `claude plugin update`,
the Codex loader, or the Antigravity CLI root manifest reader — still saw an
inconsistent version.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
PLUGIN = REPO / "loom-code"
SSOT = PLUGIN / ".claude-plugin/plugin.json"


def _version(path: Path) -> str:
    return json.loads(path.read_text(encoding="utf-8"))["version"]


def _semver(text: str) -> tuple[int, int, int]:
    major, minor, patch = text.split(".")
    return int(major), int(minor), int(patch)


def test_every_manifest_under_the_plugin_agrees_with_the_ssot() -> None:
    """The pinned test names three files by hand; a fourth manifest copy added
    later would be read by a loader and ignored by that test."""
    versions = {str(p.relative_to(REPO)): _version(p) for p in PLUGIN.rglob("plugin.json")}
    assert len(versions) >= 3, versions
    assert set(versions.values()) == {_version(SSOT)}, versions


def test_no_operative_file_still_carries_the_previous_version() -> None:
    """Outside the changelogs, the docs/loom record and this file, a tracked
    file that still states 3.7.2 is a copy the bump missed."""
    this_file = Path(__file__).resolve().relative_to(REPO).as_posix()
    found = subprocess.run(
        ["git", "grep", "-nIF", "3.7.2", "--", ".", ":!docs", ":!*CHANGELOG.md", f":!{this_file}"],
        cwd=REPO, capture_output=True, text=True,
    )
    assert (found.returncode, found.stdout) == (1, ""), found.stdout + found.stderr


def test_pinned_metadata_test_pins_one_version_not_several() -> None:
    """A second `CURRENT_VERSION` assignment would override the pinned one."""
    pinned = (PLUGIN / "tests/test_write_plan_station_text.py").read_text(encoding="utf-8")
    assert re.findall(r'^\s*CURRENT_VERSION = "(.*)"', pinned, re.M) == [_version(SSOT)]


def test_changelog_top_entry_is_the_shipped_version() -> None:
    """The pinned test asserts only that `## [3.7.3]` appears *somewhere*. An
    entry filed below an older one still satisfies it while a reader looking at
    the top of the changelog sees a stale version."""
    changelog = (PLUGIN / "CHANGELOG.md").read_text(encoding="utf-8")
    headings = re.findall(r"^## \[(\d+\.\d+\.\d+)\]", changelog, re.M)
    assert headings, "loom-code/CHANGELOG.md: no version headings"
    assert headings[0] == _version(SSOT)


def test_changelog_headings_descend() -> None:
    """A bump that lands below an existing entry, or a version that moves
    backwards, is a release-ordering error the pinned test cannot see.

    Scoped to the 3.x line: the pre-1.0 history carries a duplicated
    `## [0.2.1] — 2026-05-16` pair (CHANGELOG.md:7297 and :7434) that predates
    this rule and is not this change's to clean."""
    changelog = (PLUGIN / "CHANGELOG.md").read_text(encoding="utf-8")
    headings = [
        _semver(v) for v in re.findall(r"^## \[(\d+\.\d+\.\d+)\]", changelog, re.M)
    ]
    current_line = [v for v in headings if v >= (3, 0, 0)]
    out_of_order = [(a, b) for a, b in zip(current_line, current_line[1:]) if not a > b]
    assert not out_of_order, out_of_order


def test_marketplace_entry_pins_no_version() -> None:
    """The marketplace manifest is what `claude plugin install loom-code@loom`
    resolves through. If it ever gains its own version field it becomes a fourth
    cached copy; today it carries none, and that is what keeps the bump from
    needing a fifth edit."""
    marketplace = json.loads(
        (REPO / ".claude-plugin/marketplace.json").read_text(encoding="utf-8")
    )
    entry = next(p for p in marketplace["plugins"] if p["name"] == "loom-code")
    assert "version" not in entry, entry


@pytest.mark.parametrize(
    "readme",
    ["loom-code/README.md", "loom-code/README.ja.md", "loom-code/README.zh-TW.md",
     "README.md"],
)
def test_no_readme_states_a_loom_code_version_other_than_the_manifest(
    readme: str,
) -> None:
    """The per-README tests each match one labelled line. A second version
    string elsewhere in the same file — a quoted install example, a migration
    note — would go unseen."""
    text = (REPO / readme).read_text(encoding="utf-8")
    current = _version(SSOT)
    others = [
        f"{readme}:{n}: {line.strip()}"
        for n, line in enumerate(text.splitlines(), 1)
        for found in re.findall(r"\b3\.\d+\.\d+\b", line)
        if found != current
    ]
    assert not others, others


def test_contract_manifest_version_is_untouched_as_the_changelog_claims() -> None:
    """The 3.7.3 entry asserts the contract manifest version stays 2.3.1. Read
    the claim out of the changelog and check it against the file rather than
    trusting the sentence."""
    changelog = (PLUGIN / "CHANGELOG.md").read_text(encoding="utf-8")
    entry = changelog.split("## [3.7.2]")[0]
    claimed = re.search(r"contract manifest version stays (\d+\.\d+\.\d+)", entry)
    assert claimed, "3.7.3 entry: no contract-manifest-version claim to check"
    manifest = (PLUGIN / "contract/manifest.yaml").read_text(encoding="utf-8")
    actual = re.search(r"^version: (\d+\.\d+\.\d+)", manifest, re.M)
    assert actual, "loom-code/contract/manifest.yaml: no version line"
    assert actual.group(1) == claimed.group(1)
