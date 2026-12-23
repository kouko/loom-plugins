"""The code recipe's own check: `adversarial-code.md` keeps its table of case classes."""
from __future__ import annotations

from pathlib import Path

from prose_pin import has_negation

RECIPE = Path(__file__).resolve().parents[2] / "loom-code/skills/build/references/adversarial-code.md"


def test_recipe_table_keeps_every_case_class() -> None:
    """Five classes to draw cases from; the count is checked, not their wording."""
    _, header, rest = RECIPE.read_text(encoding="utf-8").partition("| Class | The question |\n|---|---|\n")
    rows = rest.split("\n\n", 1)[0].splitlines()
    assert header and len(rows) >= 5, rows
    assert not [row for row in rows if has_negation(row.split("|")[1])], rows
