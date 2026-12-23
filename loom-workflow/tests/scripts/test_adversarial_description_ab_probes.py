"""Adversarial probes for the description renderer.

Target: the renderer in tests/test_loom_skill_description_catalog.py that feeds
the description-length budget check. The probes are ordinary tests: each
asserts the behaviour that should hold, and a passing probe records an attack
the change survived.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[3]
CATALOG = REPO_ROOT / "tests/test_loom_skill_description_catalog.py"
SKILL = REPO_ROOT / "loom-workflow/skills/loom-visualization/SKILL.md"


def _load(name: str, path: Path):
    if not path.exists():
        pytest.skip(f"{path} is absent")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def catalog():
    return _load("adversarial_description_catalog", CATALOG)


def test_render_description_trailing_whitespace_renders_identically(catalog) -> None:
    """Trailing spaces on the scalar line render to the same text."""
    text = SKILL.read_text(encoding="utf-8")
    shipped = catalog._render_description(text)
    head, rest = text.split("\n---\n", 1)
    padded = head.replace(shipped, shipped + "   \t") + "\n---\n" + rest
    assert catalog._render_description(padded) == shipped


def test_render_description_folded_scalar_fails_closed(catalog) -> None:
    """A folded (>) or plain scalar is not silently rendered as an empty description."""
    shipped = catalog._render_description(SKILL.read_text(encoding="utf-8"))
    for header in ("description: >\n", "description: "):
        text = f"---\nname: x\n{header}  {shipped}\n---\nbody\n"
        with pytest.raises(AssertionError):
            catalog._render_description(text)
