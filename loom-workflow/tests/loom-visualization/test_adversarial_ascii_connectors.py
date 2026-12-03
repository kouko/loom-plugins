# concern: plain-ASCII connector check scoped to the whole input, not the diagram — misreads tables/prose beside a diagram and skips broken connectors that lack its signature
"""Adversarial probes for change 2026-12-03-visualization-dag-drawing.

checks_ascii decides whether to read '+ - | v ^' as connectors from a
signature anywhere in the input, then reads every line of that input.
These cases go through align.analyze, the oracle's entry.
"""

import pathlib
import sys

sys.dont_write_bytecode = True
sys.path.insert(
    0,
    str(pathlib.Path(__file__).resolve().parents[2] / "skills" / "loom-visualization" / "scripts"),
)

from align import analyze  # noqa: E402

# A correct plain-ASCII join; on its own it reports no drift.
_JOIN = "A --+\n    |\n    +--> B"


def test_align_diagram_beside_table_mermaid_prose_no_issues():
    """A correct diagram plus a GFM table, Mermaid edge label or prose pipe in one reply stays clean."""
    assert analyze(_JOIN)[1] == []
    neighbours = (
        "| Step | Owner |\n|---|---|\n| A | 產品 |",
        "flowchart LR\n  A -->|handoff| B",
        "Run `a | b` to pipe, as in Roe v. Wade.",
    )
    for other in neighbours:
        assert analyze(_JOIN + "\n\n" + other)[1] == [], other


def test_align_prose_plus_minus_no_issues():
    """Prose with a '+-' tolerance and a shell pipe is not a connector diagram."""
    assert analyze("Tolerance is +-5%; run a | b to filter.")[1] == []


def test_align_parallel_trunks_misaligned_flagged():
    """Two arrows whose right trunk drifts one column off its 'v' are a broken diagram."""
    broken = "  A        B\n  |         |\n  v        v\n  C        D"
    assert analyze(broken)[1] != []


def test_align_horizontal_gap_flagged():
    """A horizontal connector with a gap in its run is a broken line."""
    assert analyze("A\n|\n+---   ---> B")[1] != []
