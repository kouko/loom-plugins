# Box-drawing palette

Read this before drawing a diagram by hand. Every glyph below takes one cell
in practice and is recognised by `scripts/align.py`; the glyph taxonomy lives
in `scripts/glyphs.py`, which the checks import. Use line style to carry
meaning: the verifier still checks seams and junctions across every style.

| Style | Glyphs | Suggested use |
| --- | --- | --- |
| Light (default) | `┌┐└┘ ├┤┬┴┼ │ ─` | normal boxes, trunks, branches and merges (`┬` split: one per outgoing line on the upstream box's bottom edge; `┴` join: each incoming `▼` lands on one in the downstream box's top edge; `┼` cross, `├` `┤` side branch) |
| Rounded | `╭╮╰╯` | soft nodes, such as start and end |
| Heavy | `┏┓┗┛ ┣┫┳┻╋ ┃ ━` | highlight a critical box or path |
| Double | `╔╗╚╝ ╠╣╦╩╬ ║ ═` | system or trust boundary, emphasis frame |
| Dashed | `┄┅┆┇` / `┈┉┊┋` | async, optional or planned (solid means sync or required) |
| Arrows | `▼ ▲ ► ◄` | flow direction; one cell, safe for alignment |

## Junctions beat faked corners

A junction glyph (`┬ ┴ ├ ┤ ┼` and their heavy and double variants) tells both
the reader and `scripts/align.py` that a seam legitimately branches or ends
there. Draw a real junction instead of faking a corner with a plain `│` or
`─`: a faked corner reads as a gap, and the seam check cannot tell it from
drift.

A split and a join in light lines:

```
┌────────────────┐
│ Build          │
└──┬──────────┬──┘
   ▼          ▼
┌──┴──┐   ┌───┴──┐
│ API │   │ Docs │
└──┬──┘   └───┬──┘
   ▼          ▼
┌──┴──────────┴──┐
│ Release        │
└────────────────┘
```

Mixing styles in one diagram is fine, for example a double-line outer
boundary around light inner boxes. The width rules in `ascii-execution.md` still
apply: line glyphs are safe, while ambiguous-width symbols stay out of the
column that sets a box's width.

Source: the box-drawing palette of ascii-graph-toolkit 0.6.1 (MIT); see
`NOTICE.md`.
