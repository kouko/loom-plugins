## Step 4 — Generate and verify the ASCII

Where the template names a generator, generate; do not hand-pad:

```
printf '%s' '<json input from the template>' | python3 <skill-dir>/scripts/generate.py <shape>
```

Shapes: `table`, `flow`, `seq`, `tree`, `arch`, `bar`. Pass the JSON as the
`printf '%s'` argument so a `\n` inside a label reaches the script as a line
break request rather than a raw newline. `seq` and `bar` labels must be
single-line.

Where there is no generator (branching decision, reasoning chain, state
lifecycle, timeline, task dependencies, cross-role workflow), adapt the
template's ASCII by hand. Before drawing by hand, read
`box-drawing-palette.md` for the line styles, junctions and arrows
to use. The data model has
no ASCII form; use its table substitute.

For how a node's text is structured and verified, see
`node-structure.md`.

Always verify before sending:

```
printf '%s' '<your diagram>' | python3 <skill-dir>/scripts/align.py -
```

It prints a per-line width report, then either `line N: col C: message` for
each drift or `✓ no drift`, exiting 0 when clean and 1 on drift. Fix only the
flagged lines and rerun until it is clean. The checks it runs are the vertical
seam (`../scripts/checks_seam.py`), table equal width
(`../scripts/checks_table.py`), kink plus arrowhead landing
(`../scripts/checks_kink.py`), node structure (`../scripts/checks_nodes.py`) and
the plain-ASCII connector check (`../scripts/checks_ascii.py`). Separate a table
from a diagram with a blank line, because a block holding a connector is
checked whole. The one exception is `seq` output: it is correct
by construction, its blank off-span lifelines sit outside the seam model, and
it is sent unedited.

Width rules the checks depend on:

- Chinese and Japanese characters take two cells; the scripts measure this,
  so never count characters by eye.
- Keep emoji and pictographic symbols out of box labels and table cells.
  Their width differs between terminals, so no check can make them align.
- Keep ambiguous-width symbols (`→`, `★`, `·`, `°`, Greek letters) out of
  the column that sets a box's width. Use the generators' arrows (`▼ ▲ ► ◄`).

## ASCII failures to refuse

- **Hand-padded CJK boxes sent without `../scripts/align.py`.** Eyeballed widths
  break on the first full-width character.
- **Editing generator output by hand.** Change the JSON input and regenerate.
- **Unstructured multi-line box.** A box interior with multiple content lines
  and no separator row — the node structure was skipped.
- **Empty separator.** A separator row with no body line after it — the
  container rule was violated.
