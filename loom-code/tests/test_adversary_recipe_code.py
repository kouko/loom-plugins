"""The code recipe's own check: `adversarial-code.md` keeps its table of case classes."""
from __future__ import annotations

from pathlib import Path

RECIPE = Path(__file__).resolve().parents[2] / "loom-code/skills/build/references/adversarial-code.md"
# Accepted cost: renaming or adding a class means updating this set.
CLASSES = {"Empty and absent", "Boundary", "Hostile input", "Wrong order", "Failure of a dependency"}


def test_recipe_table_keeps_every_case_class() -> None:
    """Exact names, in any order: a class switched off in any words is a changed name."""
    _, _, rest = RECIPE.read_text(encoding="utf-8").partition("| Class | The question |\n|---|---|\n")
    rows = rest.split("\n\n", 1)[0].splitlines()
    assert {row.split("|")[1].strip() for row in rows} == CLASSES
