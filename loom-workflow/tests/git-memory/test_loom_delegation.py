"""Regression contract for git-memory when loom delegates close-out."""

from __future__ import annotations

import re
from pathlib import Path


_GIT_MEMORY_ROOT = Path(__file__).resolve().parents[2] / "skills" / "git-memory"
_PRIVACY_SPEC = _GIT_MEMORY_ROOT / "protocols" / "privacy-judge-spec.md"


def test_composition_routes_are_the_only_runtime_links() -> None:
    entry = (_GIT_MEMORY_ROOT / "SKILL.md").read_text(encoding="utf-8")
    routes = re.findall(r"^\| .*?\]\((protocols/[^)]+\.md)\) \|$", entry, re.M)
    assert routes
    for path in (_GIT_MEMORY_ROOT / "protocols").glob("compose-*.md"):
        assert f"protocols/{path.name}" in routes
    for route in routes:
        owner = _GIT_MEMORY_ROOT / route
        assert owner.is_file()
        assert entry.count(owner.name) == 1
        for path in _GIT_MEMORY_ROOT.glob("*/*.md"):
            if path != owner:
                assert owner.name not in path.read_text(encoding="utf-8")


def test_privacy_spec_names_the_bypass_trailer() -> None:
    spec = _PRIVACY_SPEC.read_text(encoding="utf-8")
    assert "Privacy-Bypass-Reason:" in spec
