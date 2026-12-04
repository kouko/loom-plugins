"""checks_ascii.py — plain-ASCII connector check (+ - | v ^).

Verification-class scaffolding: the model draws, this measures and reports
drift, the model fixes. It does NOT lay out and does NOT edit the diagram.

The box-drawing checks know only box-drawing glyphs, so a connector diagram
drawn with + - | v ^ passed them vacuously. The input is split into regions
at blank lines and code-fence lines. A region holding a GFM delimiter row
(cells of `:?-+:?` between pipes, such as `|---|:--:|` or `---|---`) is a
markdown table and is skipped whole; this is the one place tables are
recognised. Any other region is checked only when it carries a real
connector: a `+` with a `|`, `v` or `^` directly above or below, a `|`
directly over a `v` (or a `^` over a `|`), or a line made only of `|`, `v`
and `^`. Prose pipes, `+-` tolerances and Mermaid edge labels
(`-->|label|`) never trigger the check; a region that holds a real
connector is checked as a whole, so keep prose and tables apart from a
diagram by a blank line. An ASCII grid table with `+---+` borders has no
delimiter row and is checked as a diagram, which a correct grid passes.
Inside such a region:

- a `|` needs a `|`, `+`, `v` or `^` directly above or below, must not
  land on a `-`, `<` or `>` (a trunk off beside its `+` joint) and must not end
  in blank space (a label above or below may end it);
- a `+` touching any connector must join at least two directions
  (`-` left / right, `|` `+` `v` `^` above / below);
- a standalone `v` needs a `|` or `+` directly above, a standalone `^`
  one directly below;
- a `-` run must not stop at blank space and resume with `-` on the same
  line (a gap in a horizontal connector).

Display columns come from the shared width primitive (CJK Wide = 2 cells).
"""

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from glyphs import is_word_char  # noqa: E402
from width import char_width  # noqa: E402

VERTICAL = frozenset("|+v^")
STEMS = frozenset("|+")
BLANK = frozenset((None, " "))
HORIZONTAL = frozenset("-<>")
LONE_GLYPHS = frozenset("|v^")
# GFM table delimiter row: `:?-+:?` cells with at least one pipe, as in
# `|---|`, `---|---` or `| :-- | --: |`.
_CELL = r"\s*:?-+:?\s*"
DELIMITER_ROW = re.compile(rf"\|?{_CELL}(\|{_CELL})*\|?")


def _is_delimiter_row(line: str) -> bool:
    text = line.strip()
    return "|" in text and DELIMITER_ROW.fullmatch(text) is not None


def _cells(line: str) -> dict[int, str]:
    """Map display-column -> char for each char on the line."""
    out, col = {}, 0
    for ch in line:
        out[col] = ch
        col += char_width(ch)
    return out


def _regions(lines: list[str]):
    """Yield (offset, lines) for each run split at blank and fence lines."""
    start = 0
    for i, line in enumerate([*lines, ""]):
        if not line.strip() or line.lstrip().startswith("```"):
            if i > start:
                yield start, lines[start:i]
            start = i + 1


def _has_connector(grid: list[dict[int, str]]) -> bool:
    for i, cells in enumerate(grid):
        below = grid[i + 1] if i + 1 < len(grid) else {}
        glyphs = {ch for ch in cells.values() if ch != " "}
        if glyphs and glyphs <= LONE_GLYPHS:
            return True
        for col, ch in cells.items():
            pair = (ch, below.get(col))
            if "+" in pair and set(pair) <= VERTICAL and set(pair) != {"+"}:
                return True
            if pair == ("|", "v") and _standalone(below, col):
                return True
            if pair == ("^", "|") and _standalone(cells, col):
                return True
    return False


def _gaps(cells: dict[int, str]) -> list[int]:
    """Columns of '-' runs that stop at blank space and resume with '-'."""
    row = sorted(cells.items())
    out = []
    for k, (col, ch) in enumerate(row[:-1]):
        if ch != "-" or row[k + 1][1] != " ":
            continue
        rest = [c for _col, c in row[k + 1:] if c != " "]
        if rest and rest[0] == "-":
            out.append(col)
    return out


def _standalone(cells: dict[int, str], col: int) -> bool:
    """True when the glyph at col is not part of a word (e.g. 'via', 'v1').

    A neighbouring v or ^ is another arrowhead (adjacent lanes), not a letter,
    so the scan steps over a run of them and the glyph that ends the run
    decides, with the shared word-content predicate: word content at either
    end ('vvverbose', 'v_value', '中v') makes the whole run letters, blank
    space or the line end ('vv', 'v^') keeps it arrows. Neighbours are the
    raw-string chars beside col, so a wide char is seen across its span.
    """
    starts = sorted(cells)
    i = starts.index(col)
    for step in (-1, 1):
        j = i + step
        while 0 <= j < len(starts) and cells[starts[j]] in ("v", "^"):
            j += step
        if 0 <= j < len(starts) and is_word_char(cells[starts[j]]):
            return False
    return True


def _glyph(cells: dict[int, str], col: int) -> str | None:
    """The cell at col, with a v or ^ inside a word read as a letter, not an arrowhead.

    The letter marker "a" is neither a connector nor blank, so a word ends a
    `|` like any label.
    """
    ch = cells.get(col)
    if ch in ("v", "^") and not _standalone(cells, col):
        return "a"
    return ch


def find_issues(lines: list[str]) -> list[tuple[int, int, str]]:
    """Return [(line_no_1based, display_col_0based, message), ...]."""
    issues: list[tuple[int, int, str]] = []
    for offset, region in _regions(lines):
        if any(_is_delimiter_row(line) for line in region):
            continue
        grid = [_cells(line) for line in region]
        if _has_connector(grid):
            issues.extend(
                (offset + ln, col, msg) for ln, col, msg in _region_issues(grid)
            )
    return issues


def _region_issues(grid: list[dict[int, str]]) -> list[tuple[int, int, str]]:
    issues: list[tuple[int, int, str]] = []
    for i, cells in enumerate(grid):
        above = grid[i - 1] if i > 0 else {}
        below = grid[i + 1] if i + 1 < len(grid) else {}
        for col in _gaps(cells):
            issues.append(
                (i + 1, col, f"seam kink: '-' run breaks off at display-col {col} and resumes")
            )
        for col, ch in cells.items():
            up, down = _glyph(above, col), _glyph(below, col)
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
