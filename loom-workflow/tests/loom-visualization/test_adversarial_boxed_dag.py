# concern: align.py reported as the verification of template 12's boxed DAG style, yet blind to the style's own defects (edge off its column, node without separator or body) and newly misreading adjacent plain-ASCII arrowheads as a word
"""Adversarial probes for change 2026-12-04-visualization-boxed-dag-nodes.

Template 12 tells the drawer to verify a boxed DAG with `align.py`, and the
spec makes "passes align.py" the evidence that a boxed diagram is right.
Each case below is a one-edit near miss of a boxed or plain-ASCII diagram
that is visibly wrong, and asks the oracle's entry (`align.analyze`) to
report it.
"""

import pathlib
import sys

sys.dont_write_bytecode = True
sys.path.insert(
    0,
    str(pathlib.Path(__file__).resolve().parents[2] / "skills" / "loom-visualization" / "scripts"),
)

from align import analyze  # noqa: E402

# Two layered boxed nodes, laid out as template 12's boxed example lays them
# out (layer label at the left); on its own it reports no drift.
BOXED_EDGE = """\
source   ┌────────────┐
         │ raw_orders │
         ├────────────┤
         │ 原始訂單   │
         └─────┬──────┘
               ▼
staging  ┌─────┴──────┐
         │ stg_orders │
         ├────────────┤
         │ 統一欄位   │
         └────────────┘"""

# The same two nodes, the edge's ▼ and ┴ one column right of its ┬.
BOXED_EDGE_OFF_BY_ONE = """\
source   ┌────────────┐
         │ raw_orders │
         ├────────────┤
         │ 原始訂單   │
         └─────┬──────┘
                ▼
staging  ┌──────┴─────┐
         │ stg_orders │
         ├────────────┤
         │ 統一欄位   │
         └────────────┘"""

# A boxed node whose separator is followed directly by the bottom border.
BOXED_EMPTY_BODY = """\
mart     ┌────────────┐
         │ fct_orders │
         ├────────────┤
         └────────────┘"""

# A plain-ASCII fan-out whose two lanes run in adjacent columns.
ADJACENT_ARROWS = "AB\n||\nvv\nCD"


def test_boxed_edge_shifted_one_column_reports_drift():
    """An edge whose arrow and landing tee leave the upstream tee's column is drift."""
    assert analyze(BOXED_EDGE)[1] == []  # control: the unshifted edge is clean
    assert analyze(BOXED_EDGE_OFF_BY_ONE)[1] != []


def test_boxed_node_empty_body_in_layer_reports_drift():
    """A separator followed by the bottom border is flagged beside a layer label too."""
    assert analyze(BOXED_EMPTY_BODY)[1] != []


def test_adjacent_ascii_arrows_correct_fanout_reports_no_drift():
    """Two arrowheads side by side are arrows, not a word, so their lanes are connected."""
    assert analyze(ADJACENT_ARROWS)[1] == []
