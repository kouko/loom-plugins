# loom-visualization boxed DAG nodes, wide-diagram width and prose-pipe fix — spec
intent: 2026-12-04-visualization-boxed-dag-nodes@c1f91075b
pre-build-review: not-required — internal skill guidance, a local generator and a local verification script; no security, data, public contract or cross-system surface

## Requirements
REQ-1 — Prose pipes are not connectors
  WHEN a prose line carries `|` directly above a word containing `v` (or `^` above `|`), `align.py` shall report no issue for that block, and shall still report every broken plain-ASCII diagram it reported before → Acceptance #1
REQ-2 — Boxed node style
  WHEN a DAG or lineage is drawn in the boxed style, each node shall be one box whose first line is the name, then a `├──┤` separator, then at most three description lines, with edges leaving through `┬` and entering through `▼` and `┴`, and the result shall pass `align.py`; carried: 「每個 model 一個框，框內寫名稱和說明」, 「對 這就是我要的 說明最多三行」 → Acceptance #2
REQ-3 — Written style choice
  WHEN a DAG or lineage is drawn, the skill shall state the condition that selects the boxed style or the names-plus-table style, and shall follow the user's explicit request for either → Acceptance #3
REQ-4 — Width ceiling
  WHEN a DAG or lineage is drawn, the width ceiling shall default to 180 display columns, a width the user names shall replace it, and a diagram within the ceiling shall not be split; carried: 「我們先用 180 試試看」 → Acceptance #4
REQ-5 — Fixture redraw
  WHEN the anonymized lineage fixture (29 models, 35 edges, descriptions from its Purpose column) is drawn in the boxed style, every model and edge shall appear, names in full, descriptions at most three lines, no line wider than 180 columns, and `align.py` shall pass → Acceptance #5
REQ-6 — Generator versus hand-drawn comparison
  WHEN both the auto-layout generator and the hand-drawn template have drawn the fixture, the comparison (edge correctness, width, `align.py` result) shall be recorded in the change directory and the skill shall keep only the winning approach; carried: 「兩個方案都試試看」 → Acceptance #6
REQ-7 — Step 4 completeness
  WHEN SKILL.md lists the checks `align.py` runs, it shall include the plain-ASCII connector check and state that a table and a diagram are separated by a blank line → Acceptance #7
REQ-8 — Release consistency
  WHEN the change is complete, the package suite shall pass and the loom-workflow version, CHANGELOG and README versions shall agree → Acceptance #8

## Design decision
- user-decided — The style choice is a written condition, not free agent judgment; an explicit user request for either style wins (2026-12-04).
- user-decided — Compare generator and hand-drawn template on the fixture, then keep only the winner and delete the other within this change (2026-12-04).
- user-decided — Fixed default width 180, replaceable by a width the user names; no terminal-width detection (2026-12-04).
- agent-decided — Selection condition: boxed when every description fits three lines at the box's width and each layer row fits the ceiling; otherwise names in the diagram and descriptions in a table, one model per cell. This is checkable against the drawn output, so acceptance can test it.
- agent-decided — "The user can change the width" means the user names a number in the conversation or the project's instructions; no environment variable or config file, because nothing else reads one (code-design §2).
- agent-decided — The 180 ceiling applies to DAG / lineage diagrams (template 12) only; other templates keep their narrower rules, because the evidence and the user's request concern lineage.
- agent-decided — The generator, if built, reuses `width.render_structured_node` for the box interior instead of a second node renderer (code-design §4: gen_flow and gen_arch already share it).
- agent-decided — REQ-1 restores the standalone guard for the `|`/`v` and `^`/`|` pairs, the fix both closing reviewers of PR #197 named.

## Alternatives considered
- Free agent choice between the two styles — rejected by the user: inconsistent output, untestable.
- Keep both generator and hand-drawn template — rejected by the user: every rule change would land twice.
- Detect terminal width with a hook — rejected by the user; in-session `tput cols` reports 80 against a real 202.
- Boxed style only, dropping names-plus-table — rejected: 29 models with long descriptions or narrow destinations need the table form.

## Current state evidence
- Forward: `loom-workflow/skills/loom-visualization/SKILL.md:79` routes DAG / lineage to `templates/12-task-dependencies.md`, whose boxes carry names only.
- Reverse: `loom-workflow/tests/loom-visualization/test_templates.py:147` pins template 12's four ASCII blocks; `test_ascii_checks.py:480` pins table/prose exclusions in `checks_ascii`.
- Error: `loom-workflow/skills/loom-visualization/scripts/checks_ascii.py:87` accepts `("|","v")` without the standalone guard, so `run a | b` over `via ssh` is flagged.
- Data: `docs/loom/2026-12-03-visualization-dag-drawing/lineage-fixture.md` holds 29 models with a Purpose column and 35 edges; longest name 55 characters.
- Boundary: `loom-workflow/skills/loom-visualization/scripts/width.py:197` `render_structured_node` already renders title, `├──┤` separator and wrapped body for gen_flow and gen_arch.

## UI flows
N/A — no user interface; carried details are recorded on Requirement lines (engineering change).
