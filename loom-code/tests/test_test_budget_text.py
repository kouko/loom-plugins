# concern: the test-budget guidance being turned into a line cap
"""Test-budget structure checks (change 2026-09-25-keep-mechanical-tests-small).

The budget's wording in implementer.md, adversarial.md and the lenses `tests`
row is review-only; this file keeps the no-line-cap check.
"""
from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
IMPLEMENTER = REPO / "loom-code/agents/implementer.md"


def _read(path: Path) -> str:
    return " ".join(path.read_text(encoding="utf-8").split())


def test_budget_not_a_number_threshold():
    assert re.search(r"\b\d+\s+(?:net\s+)?(?:test\s+)?lines\b", _read(IMPLEMENTER)) is None
