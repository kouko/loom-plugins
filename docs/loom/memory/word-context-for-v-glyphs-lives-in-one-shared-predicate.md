---
name: word-context-for-v-glyphs-lives-in-one-shared-predicate
description: The prose-pipe guard in loom-visualization's checks_ascii misread three shapes of word-adjacent v/^ — a v after `_`, an adjacent v-run (vvverbose), and a CJK neighbour invisible in display-column cell lookup — because word context was a single isalnum cell test; the fix put the predicate in glyphs.py (isalnum or `_` only — box-drawing glyphs and arrows stay outside word content), made neighbour lookup char-adjacent, and made the guard step over v/^ runs bounded by word content; pin one counter-example per shape
type: gotcha
sources:
  - resource: change 2026-12-04-visualization-boxed-dag-nodes (2026-12-04) — external Codex audit Finding 1; counter-examples re-run and verified at HEAD by the orchestrator; fix in commit 0a193d635, narrowed in 1caee2aa7, squash-merged to main as d86c989f2 (PR #199)
---

Acceptance 1 of that change says a prose `|` above a word containing `v`
reports no issue. The standalone guard that satisfied the worked example
(`via ssh`) still misread three other shapes, each defeating a different
plausible implementation:

1. **`v_value`** — the neighbour `_` is not `isalnum`, so the `v` read as an
   arrow and the prose pipe was flagged.
2. **`vvverbose`** — both `v`s sit beside each other; a guard keyed on one
   neighbour cell classifies the run's interior `v`s through the run, not the
   word, and the standalone rule fired (`'v' has no | or + directly above`).
   This was not `checks_kink`: its connector set is box-drawing-only.
3. **`中v`** — the CJK neighbour occupies two display cells, so the cell at
   the neighbour's display column is empty and a display-column lookup never
   sees the neighbour at all.

The durable shape: a glyph guard whose word context is one cell test fails on
underscore, runs, and full-width text independently of each other. The fix
moves the predicate to glyphs.py (the taxonomy SSOT the check modules already
import): a neighbour is word content when alphanumeric or `_` — CJK and
full-width word characters are alphanumeric, while box-drawing glyphs and
arrows are not; neighbour lookup is char-adjacent over the raw string, so a
CJK neighbour is seen across its span; and the guard steps over a v/^ run bounded by word
content before deciding arrow vs word. Verification technique worth keeping:
differential the fixed scripts against the base over the pinned broken-diagram
shapes (8 inputs N1–N8 inside the recorded 23/24-input differential runs here)
and require byte-identical stdout and exit codes, so the widening provably
cannot swallow a stem (`─v─`, `│v│`, adjacent `vv` fan-out stay clean; broken
diagrams keep their line and column).
