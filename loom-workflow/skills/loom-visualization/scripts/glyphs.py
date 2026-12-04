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

    Shared word-context predicate: alphanumerics, '_' and any non-ASCII
    character (CJK, fullwidth) are word content; spaces, box-drawing glyphs
    and other punctuation are not, so a real arrow keeps its stem (─v─, │v│,
    └─┬ stay arrows).
    """
    return ch.isalnum() or ch == "_" or not ch.isascii()
