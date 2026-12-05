# Ported from ascii-graph-toolkit v0.6.0 (monkey-skills e5b978e0), MIT.
"""Kink + arrowhead-landing checks for ASCII connector seams.

Catches what the plain seam check misses:

1. Seam-straightness — in a vertical run of connectors (│ ┬ ┴ ▼ ▲ on
   consecutive lines), a connector whose display-column shifts between
   adjacent lines WITHOUT a junction glyph to justify the bend is a kink
   (the off-by-one case where a box's ┬ sat at col 9 but the trunk │ at
   col 10).

2. Arrowhead-into-box — a ▼ (or ▲) whose display-column is not within the
   horizontal span of the box it points into (next line for ▼, previous
   line for ▲) is flagged as a misaimed arrowhead.

Heuristics stay conservative: shifts justified by a junction glyph
(┬ ┴ ├ ┤ ┼ └ ┘ ┌ ┐) on either endpoint are not flagged, with one exception:

3. Tee-drift — a vertical connector one column off the ┬ directly above it
   or the ┴ directly below it, with no connector or junction at its own
   column there, has left the tee's column (┬ │ ▼ ┴ must stay in one
   column). A corner bend (└──┐) is not a tee and stays unflagged.
   Known ceiling: only a drift of exactly one column is checked, so a
   connector two or more columns off its tee is not flagged.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from glyphs import BOX_BORDER, JUNCTIONS, STRUCTURAL, VERTICAL_CONNECTORS  # noqa: E402
from width import display_width  # noqa: E402

# Connectors that participate in a vertical seam run (light/heavy/double/dashed
# verticals plus arrowheads) — canonical taxonomy from glyphs.py.
CONNECTORS = VERTICAL_CONNECTORS
# Arrowheads and the direction (line offset) of the box they point into.
ARROW_TARGET_OFFSET = {"▼": +1, "▲": -1}
# Tees that open toward a vertical run below them / above them.
DOWN_TEES = frozenset("┬┳╦┼╋╬")
UP_TEES = frozenset("┴┻╩┼╋╬")
# Glyphs a vertical run may continue through or end on at its own column.
RUN_GLYPHS = CONNECTORS | JUNCTIONS


def _connector_columns(line: str) -> dict:
    """Map display-column -> connector glyph for each connector on the line."""
    cols = {}
    col = 0
    for ch in line:
        if ch in CONNECTORS:
            cols[col] = ch
        col += display_width(ch)
    return cols


def _structural_columns(line: str) -> dict:
    """Map display-column -> structural glyph for each structural glyph.

    Used to decide whether a connector's seam continues or terminates on the
    line below: a corner/junction or horizontal rule at the same column is a
    legitimate seam end, not a kink.
    """
    cols = {}
    col = 0
    for ch in line:
        if ch in STRUCTURAL:
            cols[col] = ch
        col += display_width(ch)
    return cols


def _box_span(line: str):
    """Return (start_col, end_col) display-column span of box border on a line.

    Returns None when the line has no box-border glyphs. The span covers the
    leftmost to the rightmost border cell — the horizontal extent an
    arrowhead must land within to be considered aimed into the box.
    """
    start = None
    end = None
    col = 0
    for ch in line:
        if ch in BOX_BORDER:
            if start is None:
                start = col
            end = col
        col += display_width(ch)
    if start is None:
        return None
    return (start, end)


def find_issues(lines: list[str]) -> list[tuple[int, int, str]]:
    """Return [(line_no_1based, display_col_0based, message), ...]."""
    issues = []
    per_line = [_connector_columns(ln) for ln in lines]
    per_line_structural = [_structural_columns(ln) for ln in lines]

    for idx, cols in enumerate(per_line):
        below = per_line[idx + 1] if idx + 1 < len(per_line) else {}
        below_structural = (
            per_line_structural[idx + 1] if idx + 1 < len(per_line) else {}
        )

        for col, glyph in cols.items():
            # --- Arrowhead-into-box ---------------------------------------
            if glyph in ARROW_TARGET_OFFSET:
                tgt = idx + ARROW_TARGET_OFFSET[glyph]
                if 0 <= tgt < len(lines):
                    span = _box_span(lines[tgt])
                    if span is not None and not (span[0] <= col <= span[1]):
                        issues.append(
                            (
                                idx + 1,
                                col,
                                f"arrowhead '{glyph}' at col {col} misses target "
                                f"box span {span[0]}..{span[1]}",
                            )
                        )

            # --- Tee-drift -----------------------------------------------
            # A connector one column off the tee it leaves (┬ above) or lands
            # on (┴ below), with no glyph of its own run at its column, has
            # drifted: the tee is the run's end, not a bend.
            for nidx, tees in ((idx - 1, DOWN_TEES), (idx + 1, UP_TEES)):
                if not 0 <= nidx < len(lines):
                    continue
                near = per_line_structural[nidx]
                if near.get(col) in RUN_GLYPHS:
                    continue
                for delta in (-1, 1):
                    if near.get(col + delta) in tees:
                        issues.append(
                            (
                                idx + 1,
                                col,
                                f"seam kink: connector at col {col} is off the "
                                f"'{near[col + delta]}' at col {col + delta}",
                            )
                        )

            # --- Seam-straightness ----------------------------------------
            # A plain connector at `col` is fine if the seam either continues
            # or terminates at SOME structural glyph (connector, corner/
            # junction, or horizontal rule) directly below at the same column.
            # Only an off-by-one bend — a structural glyph at col±1 below with
            # no junction to justify it — is a genuine kink.
            if not below_structural or glyph in JUNCTIONS:
                continue
            if col in below_structural:
                continue  # seam continues or terminates straight below
            for delta in (-1, 1):
                bcol = col + delta
                if bcol not in below_structural:
                    continue
                if below_structural[bcol] in JUNCTIONS:
                    continue  # the shift is justified by a junction
                issues.append(
                    (
                        idx + 2,
                        bcol,
                        f"seam kink: connector drifts from col {col} to "
                        f"col {bcol} with no junction glyph",
                    )
                )

    # Unboxed task joins use a trailing -+, a | trunk, then -+-->.
    # Check that specific three-line shape without treating prose pipes or
    # unrelated ASCII plus signs as connector seams.
    for idx in range(len(lines) - 2):
        upper, middle, lower = (line.rstrip() for line in lines[idx:idx + 3])
        join_at = lower.rfind("-+")
        if not (
            upper.endswith("-+")
            and middle.endswith("|")
            and middle.count("|") >= 2
            and join_at >= 0
            and lower[join_at + 2:join_at + 3] == "-"
        ):
            continue
        cols = (
            display_width(upper[:-1]),
            display_width(middle[:-1]),
            display_width(lower[:join_at + 1]),
        )
        if len(set(cols)) != 1:
            issues.append(
                (idx + 2, cols[1], f"seam kink: unboxed join drifts across cols {cols}")
            )

    # Owned-work handoffs use a bare |, a labelled |, and a bare v.
    for idx in range(len(lines) - 2):
        upper, middle, lower = lines[idx:idx + 3]
        if not (
            upper.strip() == "|"
            and middle.lstrip().startswith("| handoff:")
            and lower.strip() == "v"
        ):
            continue
        cols = (
            display_width(upper[:upper.index("|")]),
            display_width(middle[:middle.index("|")]),
            display_width(lower[:lower.index("v")]),
        )
        if len(set(cols)) != 1:
            issues.append(
                (idx + 3, cols[2], f"seam kink: unboxed handoff drifts across cols {cols}")
            )

    return issues
