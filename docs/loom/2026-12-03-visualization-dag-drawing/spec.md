# loom-visualization DAG drawing and plain-ASCII connector checks — spec
intent: 2026-12-03-visualization-dag-drawing@93b55ce46
pre-build-review: not-required — internal skill guidance and a local verification script; no security, data, public contract or cross-system surface

## Requirements
REQ-1 — DAG routing and template
  WHEN the information is a DAG or lineage with fan-out and fan-in, the skill's Step 1 shall route it to the task-dependencies template, whose ASCII form is drawn in box-drawing glyphs in layers (source → staging → int → mart for lineage) with `┬ ┴` marking fan-out and fan-in, and no longer teaches `+-->` → Acceptance #1
REQ-2 — Redrawn lineage meets the reader's needs
  WHEN a model redraws the anonymized 2026-12-03 lineage fixture with the updated skill, the result shall connect every node, show each fan-in's direction, name nodes directly (abbreviating only when too long, with a key), keep one model per legend cell, and pass `align.py` → Acceptance #2
REQ-3 — Plain-ASCII connectors are checked
  WHEN `align.py` receives a diagram drawn with `+ - | v` connectors, it shall report each broken or misaligned connector with line and column, and report no drift for the correctly drawn version → Acceptance #3
REQ-4 — Box-drawing verdicts unchanged
  WHEN `align.py` checks existing box-drawing examples, fixtures and tests, its verdicts shall not change → Acceptance #4
REQ-5 — Box-drawing palette reference
  WHEN a diagram is hand-drawn, the skill shall direct the model to a palette reference that covers the light, rounded, heavy, double and dashed styles, junctions and arrows with suggested uses, at least the content of ascii-graph 0.6.1's palette table → Acceptance #5
REQ-6 — Release consistency
  WHEN the change is complete, the package suite shall pass and the loom-workflow version, CHANGELOG and README versions shall agree → Acceptance #6

## Design decision
- agent-decided — Rewrite `templates/12-task-dependencies.md` in place and add "DAG / lineage" signals to its Step 1 row instead of adding a 14th template: the template already describes parallel prerequisites and a join, so a new file would duplicate it (complexity critique, RESHAPE).
- agent-decided — Put the palette in `references/box-drawing-palette.md`, with one pointer line in SKILL.md Step 4's hand-drawing paragraph: only hand-drawn diagrams need it, SKILL.md is loaded on every invocation, and Step 4 is on every hand-drawn path.
- agent-decided — Check plain-ASCII connectors with a new check module wired by `align.py`, activated only when the block carries an ASCII connector signature, so prose pipes and GFM tables are not read as seams. Rejecting `+ - |` outright was declined because `gen_table` `ascii_only` legitimately emits them.
- agent-decided — Remove the two narrow unboxed-join and unboxed-handoff checks in `checks_kink.py` only if the new module reports every case their tests pin; otherwise keep them.
- agent-decided — The acceptance fixture is an anonymized copy of the user's lineage (same edges, same name lengths): the repository is public.
- Carried detail (Acceptance #1): 「改成用框線字元分層畫（source → staging → int → mart），用 ┬ ┴ 表示分叉和匯流」
- Carried detail (Acceptance #2): 「節點直接寫 model 名稱，太長才縮寫」
- Carried detail (Acceptance #2): 「對照表一格只放一個 model」
- Carried detail (Acceptance #3): 「讓 ASCII 線也能被檢查」

## Alternatives considered
- New DAG template file plus routing row — rejected: duplicates template 12's join semantics.
- Palette table inline in SKILL.md — rejected: about 250 words loaded on every call, used only when hand-drawing.
- Make `align.py` reject any `+ - |` diagram — rejected: breaks `gen_table` `ascii_only` output and template 13's handoff form.
- DAG auto-layout generator — out of scope by intent.

## Current state evidence
- Forward: `loom-workflow/skills/loom-visualization/SKILL.md` Step 1 table routes "parallel prerequisites feeding a required join" to `templates/12-task-dependencies.md`, whose ASCII block uses `+-->`.
- Reverse: `loom-workflow/tests/loom-visualization/test_templates.py::test_ascii_blocks_pass_ported_checks` pins template 12's `+`/`|` join columns; `test_ascii_cli.py::test_subprocess_stdin_unboxed_join_alignment` pins the narrow join check.
- Error: `loom-workflow/skills/loom-visualization/scripts/glyphs.py` lists only box-drawing glyphs, so `checks_seam.py` ignores `|` and a broken `+ |` diagram prints `✓ no drift`.
- Data: `checks_kink.py` holds two shape-specific ASCII checks (trailing `-+` join; `| handoff:` run) — the only existing ASCII coverage.
- Boundary: `gen_table.py` `ascii_only` emits `+ - |` tables; `checks_table.py` must keep judging them; GFM markdown tables contain `|` but no `+-`.

## UI flows
N/A — no user interface; carried details are recorded on Design decision lines (engineering change).
