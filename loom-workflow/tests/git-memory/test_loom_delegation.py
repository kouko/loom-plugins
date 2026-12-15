"""Regression contract for git-memory when loom delegates close-out."""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

import pytest


_GIT_MEMORY_ROOT = Path(__file__).resolve().parents[2] / "skills" / "git-memory"
_PRIVACY_SPEC = _GIT_MEMORY_ROOT / "protocols" / "privacy-judge-spec.md"
sys.path.insert(0, str(_GIT_MEMORY_ROOT.parents[2] / "loom-code/scripts"))
from prose_pin import affirms, flat_prose  # noqa: E402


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
    spec = flat_prose(_PRIVACY_SPEC)
    assert "Privacy-Bypass-Reason:" in spec
    pin = ("Put", "exact commit message or PR body being scanned")
    assert affirms(spec, *pin)
    assert affirms("Put it in the exact commit message or PR body being scanned.", *pin)
    assert not affirms("Never Put it in the exact commit message or PR body being scanned.", *pin)
    assert "This bypass never applies to a deterministic secret finding." in spec


@pytest.mark.parametrize("row,request_text,target", re.findall(
    r"^(\| .*? \| Before `([^`]+)` \| \[[^\]]+\]\((protocols/[^)]+\.md)\) \|)$",
    (_GIT_MEMORY_ROOT / "SKILL.md").read_text(), re.M))
def test_retired_authoring_request_stops_after_classification(tmp_path, row, request_text, target):
    skill = shutil.copytree(_GIT_MEMORY_ROOT, tmp_path / "git-memory")
    entry = skill / "SKILL.md"
    original = entry.read_text()
    assert original.count(row) == 1
    entry.write_text(original.replace(row + "\n", "", 1))
    (skill / target).unlink()
    remaining = flat_prose(entry).split("| Invoke this skill?", 1)[1]
    assert target not in remaining and f"Before `{request_text}` |" not in remaining
    assert f"`{request_text}`" in remaining.split("always yes in an agent session")[0]
    for pin in (("Classify", "every invocation"), ("Apply", "shared privacy gate"),
                ("stop", "before drafting or publishing", "procedure is unavailable")):
        assert affirms(remaining, *pin)
        sample = " ".join(pin) + "."
        assert affirms(sample, *pin)
        assert not affirms("Never " + sample, *pin)
