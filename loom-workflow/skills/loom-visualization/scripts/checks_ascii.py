"""checks_ascii.py — plain-ASCII connector check (+ - | v ^).

Verification-class scaffolding: the model draws, this measures and reports
drift, the model fixes. It does NOT lay out and does NOT edit the diagram.

The box-drawing checks know only box-drawing glyphs, so a connector diagram
drawn with + - | v ^ passed them vacuously. This check runs only on a block
that carries an ASCII connector signature — a `-+` or `+-` joint, or a line
that is just `|`, `v` or `^` — so prose pipes, GFM tables (`|---|`) and
Mermaid edge labels (`-->|label|`) are never read as seams. Inside such a
block:

- a `|` needs a `|`, `+`, `v` or `^` directly above or below, must not
  land on a `-`, `<` or `>` (a trunk off beside its `+` joint) and must not end
  in blank space (a label above or below may end it);
- a `+` touching any connector must join at least two directions
  (`-` left / right, `|` `+` `v` `^` above / below);
- a standalone `v` needs a `|` or `+` directly above, a standalone `^`
  one directly below.

Display columns come from the shared width primitive (CJK Wide = 2 cells).
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from width import char_width  # noqa: E402

VERTICAL = frozenset("|+v^")
STEMS = frozenset("|+")
BLANK = frozenset((None, " "))
HORIZONTAL = frozenset("-<>")
LONE_GLYPH_LINES = frozenset(("|", "v", "^"))


def _cells(line: str) -> dict[int, str]:
    """Map display-column -> char for each char on the line."""
    out, col = {}, 0
    for ch in line:
        out[col] = ch
        col += char_width(ch)
    return out


def _has_signature(lines: list[str]) -> bool:
    return any(
        "-+" in line or "+-" in line or line.strip() in LONE_GLYPH_LINES
        for line in lines
    )


def _standalone(cells: dict[int, str], col: int) -> bool:
    """True when the glyph at col is not part of a word (e.g. 'via', 'v1')."""
    return not any(cells.get(col + d, " ").isalnum() for d in (-1, 1))


def find_issues(lines: list[str]) -> list[tuple[int, int, str]]:
    """Return [(line_no_1based, display_col_0based, message), ...]."""
    if not _has_signature(lines):
        return []
    grid = [_cells(line) for line in lines]
    issues: list[tuple[int, int, str]] = []
    for i, cells in enumerate(grid):
        above = grid[i - 1] if i > 0 else {}
        below = grid[i + 1] if i + 1 < len(grid) else {}
        for col, ch in cells.items():
            up, down = above.get(col), below.get(col)
            if ch == "|" and up not in VERTICAL and down not in VERTICAL:
                msg = "'|' has no | + v ^ directly above or below"
            elif ch == "|" and {up, down} & HORIZONTAL:
                msg = "'|' lands on a horizontal '-', '<' or '>' instead of a '+'"
            elif ch == "|" and {up, down} & BLANK:
                msg = "'|' ends in blank space"
            elif ch == "+":
                joins = (
                    (cells.get(col - 1) == "-")
                    + (cells.get(col + 1) == "-")
                    + (up in VERTICAL)
                    + (down in VERTICAL)
                )
                if joins != 1:
                    continue
                msg = "'+' joins only one direction"
            elif ch == "v" and _standalone(cells, col) and up not in STEMS:
                msg = "'v' has no | or + directly above"
            elif ch == "^" and _standalone(cells, col) and down not in STEMS:
                msg = "'^' has no | or + directly below"
            else:
                continue
            issues.append((i + 1, col, f"seam kink: {msg} at display-col {col}"))
    return issues
