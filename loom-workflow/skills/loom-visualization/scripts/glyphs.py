# Ported from ascii-graph-toolkit v0.6.0 (monkey-skills e5b978e0), MIT.
"""Canonical box-drawing glyph taxonomy — SSOT for the check modules (de-facto 1-cell: box-drawing/block glyphs are special-cased narrow in ~all terminals)."""

VERTICALS = frozenset("│┃║┆┇┊┋╎╏")           # light, heavy, double, dashed verticals
HORIZONTALS = frozenset("─━═┄┅┈┉╌╍")        # light, heavy, double, dashed horizontals
CORNERS = frozenset("┌┐└┘╭╮╰╯┏┓┗┛╔╗╚╝")    # light, rounded, heavy, double corners
TEES = frozenset("├┤┬┴┼┣┫┳┻╋╠╣╦╩╬")        # light, heavy, double tees/crosses
ARROWS = frozenset("▼▲►◄◀▶→←↑↓")

JUNCTIONS = CORNERS | TEES                  # glyphs that legitimately end/branch a vertical seam
VERTICAL_CONNECTORS = VERTICALS | frozenset("▼▲↑↓")  # participate in a vertical seam run
BOX_BORDER = HORIZONTALS | CORNERS | TEES    # horizontal extent an arrowhead must land within
STRUCTURAL = VERTICALS | JUNCTIONS | HORIZONTALS | ARROWS


def is_word_char(ch: str) -> bool:
    """True when ch counts as word content beside a plain-ASCII v or ^ glyph.

    Shared word-context predicate, exactly `ch.isalnum() or ch == "_"`:
    alphanumerics and '_' are word content — CJK and full-width word
    characters are alphanumerics, so they count too. Everything else is
    not: spaces, other punctuation, box-drawing glyphs and arrows, so a
    real arrow keeps its stem (─v─, │v│, └─┬ stay arrows).
    """
    return ch.isalnum() or ch == "_"
