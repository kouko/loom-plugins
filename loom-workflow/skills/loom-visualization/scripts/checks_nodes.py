# Ported from ascii-graph-toolkit v0.6.0 (monkey-skills e5b978e0), MIT.
"""Node-structure checks for ASCII/Unicode boxed diagrams.

Checks that every box follows the structured format:
  ┌──────┐
  │title │
  ├──────┤
  │* item│
  │* item│
  └──────┘

Flags exactly two deviations:
  a. Unstructured multi-line box: two or more content lines in title part without separator
  b. Empty-separator padding: separator immediately followed by bottom border

Each box is found by its column span (top-left corner to top-right corner)
and its rows are read within that span, so a layer label left of the box or
a second box on the same lines does not hide it.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from glyphs import BOX_BORDER, HORIZONTALS, TEES, VERTICALS
from width import char_width

TOP_LEFT = frozenset("┌╭┏╔")
TOP_RIGHT = frozenset("┐╮┓╗")
BOTTOM_LEFT = frozenset("└╰┗╚")
BOTTOM_RIGHT = frozenset("┘╯┛╝")


def _cells(line: str) -> dict[int, str]:
    """Map display-column -> character (a wide character holds its first column)."""
    out, col = {}, 0
    for ch in line:
        out[col] = ch
        col += char_width(ch)
    return out


def _row_kind(seg: list[str]) -> str | None:
    """Classify one interior row of a box from its cells within the box's span."""
    first, last, inner = seg[0], seg[-1], seg[1:-1]
    if first in TEES and last in TEES and all(c in BOX_BORDER for c in inner):
        return "separator"
    if first in VERTICALS and last in VERTICALS:
        return "content" if any(c != " " for c in inner) else "blank"
    return None


def _boxes(grid: list[dict[int, str]]):
    """Yield (left_col, [(line_idx, kind), ...]) for every closed box."""
    for top, cells in enumerate(grid):
        for left, ch in sorted(cells.items()):
            if ch not in TOP_LEFT:
                continue
            right = left + 1
            while cells.get(right) in HORIZONTALS | TEES:
                right += 1
            if right == left + 1 or cells.get(right) not in TOP_RIGHT:
                continue
            rows = []
            for r in range(top + 1, len(grid)):
                seg = [grid[r].get(c, " ") for c in range(left, right + 1)]
                if seg[0] in BOTTOM_LEFT:
                    if seg[-1] in BOTTOM_RIGHT and all(c in BOX_BORDER for c in seg[1:-1]):
                        yield left, rows
                    break
                if seg[0] not in VERTICALS | TEES:
                    break
                rows.append((r, _row_kind(seg)))


def find_issues(lines: list[str]) -> list[tuple[int, int, str]]:
    """Find node-structure deviations in ASCII/Unicode diagrams.

    Returns list of (1-based line number, display-column, message) tuples.
    """
    grid = [_cells(line) for line in lines]
    issues = []
    for left, rows in _boxes(grid):
        issues.extend(_check_box_interior(rows, left))
    return issues


def _check_box_interior(rows: list[tuple[int, str | None]], left: int) -> list[tuple[int, int, str]]:
    """Check one box's interior rows (top to bottom) for node-structure deviations."""
    issues = []
    has_seen_separator = False
    seen_content_in_title = False
    prev_line_was_separator = False

    for k, (line_idx, kind) in enumerate(rows):
        if kind == "separator":
            # Defect 1: separator as first interior line (no title content before it)
            if not has_seen_separator and not seen_content_in_title:
                issues.append((
                    line_idx + 1,
                    left,
                    "separator row with no content line before it (missing title)"
                ))

            # Defect 2: two consecutive separators (no content between them)
            if prev_line_was_separator:
                issues.append((
                    line_idx + 1,
                    left,
                    "separator row with no content line after it before box's bottom border"
                ))

            has_seen_separator = True
            prev_line_was_separator = True

            # No content line between this separator and the bottom border
            if not any(later == "content" for _idx, later in rows[k + 1:]):
                issues.append((
                    line_idx + 1,
                    left,
                    "separator row with no content line after it before box's bottom border"
                ))

        elif kind == "content":
            prev_line_was_separator = False
            if not has_seen_separator:
                # We are in the Title part. Only ONE content line allowed.
                if seen_content_in_title:
                    issues.append((
                        line_idx + 1,
                        left + 1,
                        "box interior with two or more content lines in title part and no separator row between them"
                    ))
                seen_content_in_title = True

        elif kind == "blank":
            prev_line_was_separator = False

    return issues
