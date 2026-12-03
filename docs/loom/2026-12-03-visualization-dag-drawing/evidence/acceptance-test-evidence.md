# loom-visualization DAG drawing and plain-ASCII alignment check — acceptance test evidence

Tried on 2026-12-03, in a clean copy of the project at 3105fd88c.

Clean copy: `git worktree add --detach <scratch>/at-clean 3105fd88c` (a fresh
tree nobody had worked in). Base for comparisons: `git worktree add --detach
<scratch>/at-base 4f95caa25`. Every `align.py` run below is
`python3 loom-workflow/skills/loom-visualization/scripts/align.py -` in the
clean copy, with the diagram on stdin.

Setup check (README "Install"): the README installs from the marketplace or a
clone; nothing to build. In the clean copy `claude plugin validate
./loom-workflow` and `claude plugin validate .` both print "Validation passed
with warnings". The one warning (unquoted `${CLAUDE_PLUGIN_ROOT}` in the
`validate-skill-folder-structure.sh` PostToolUse hook) is in
`loom-workflow/hooks/hooks.json`, which this change does not touch. Every path
SKILL.md names (`templates/*.md`, `references/*.md`, `scripts/*.py`) exists in
the clean copy. The scripts run with plain `python3`, no install.

## 1. Skill 的圖形分類會把 DAG／lineage（多上游分叉、匯流）導到一個用框線字元分層畫、以接點表示分叉和匯流的範例；依賴關係的範例不再教 `+-->` 純 ASCII 畫法。

- How I tried it: read SKILL.md Step 1 as a model would; followed the row to
  the template; grepped the template for plain-ASCII connectors at HEAD and at
  base.
- What came back:
  - SKILL.md Step 1, row "Task dependencies": signals now read "parallel
    prerequisites or a DAG / data lineage (dbt models) feeding a required
    join" → `templates/12-task-dependencies.md`.
  - The template's "When to use" names "any DAG or data lineage (such as dbt
    models) where upstreams fan out and join". Its ASCII section says "Draw in
    box-drawing glyphs, one layer per row", `┬` for fan-out, `┴` under `▼` for
    fan-in, and gives two box-drawing examples (task plan; source → staging →
    int → mart lineage with layer labels).
  - `grep -n -- '+--\|--+\|-->' templates/12-task-dependencies.md` → only the
    Mermaid `-->` edges. At base the same file taught
    `+--> B: 建立 API ----+` / `+--> C: 撰寫用戶端 --+--> D: 執行整合測試`
    (base lines 32, 34).
- Evidence: SKILL.md Step 1 table; `templates/12-task-dependencies.md`
  sections "When to use" and "ASCII"; grep output above.

## 2. 用更新後的 Skill 重畫 2026-12-03 那份 dbt lineage（與對照表相同的 model 與上下游關係），結果是框線字元圖：每個 model 至少有一條連線，每條匯流的方向從圖上可以看出來，節點直接寫 model 名稱（太長時才縮寫，縮寫要有對照）；如果附對照表，一格只放一個 model；這張圖通過對齊檢查。

- How I tried it: acting as a model with only the updated skill. Step 1 →
  shape "Task dependencies" (the fixture is many upstreams fanning out and
  joining into one table). Step 2 → read only
  `templates/12-task-dependencies.md`. Step 4 → no generator, so drew by hand
  after reading `references/box-drawing-palette.md`. Followed the template's
  rules: one box per model, named directly; `┬` on the upstream's bottom edge,
  `▼` then `┴` on the downstream's top edge, one junction per edge; every
  node has an edge; past about 72 columns, split into layers stacked
  vertically. To place glyphs at exact columns I used a scratch placement
  helper (it only writes characters on a grid; it is not the skill's
  generator and does not lay out the graph).
- Layout decisions the template does not settle (recorded as a finding):
  the template only shows joins between adjacent rows. The fixture has an
  edge that skips rows (e.g. `int_xx_lnitem` → `int_xx_aamd__contract__plan`)
  and 15 edges into one table, so I routed skipped-row edges as straight side
  lanes (left side for edges between upstream models, right side for edges
  into the new table), and split the whole lineage into four diagrams
  stacked vertically (contract, sales, campus area, direct inputs), each
  ending at the same new table. The new table therefore appears four times.
- Abbreviations: none. Every box carries the full model name (longest 63
  characters); widest line 72 columns. No key table was needed.
- What came back:
  - `align.py` on the whole redrawn diagram: `✓ no drift`, exit 0. Widest
    line in its width report: 72.
  - Edge check, independent of the drawing helper: a tracer read only the
    rendered text, followed every `┬` down through `│` to its `▼`/`┴` and
    named the box above and below. Its 35 edges, sorted, diff clean against
    the fixture's 35-row edge table (`diff` empty → `TRACED-MATCH`). All 29
    models appear in at least one traced edge.
  - Every join lands with `▼` on a `┴` in the downstream box's top edge, so
    each direction reads from the picture.
- Evidence: the diagram below; fixture
  `docs/loom/2026-12-03-visualization-dag-drawing/lineage-fixture.md`.

```
┌───────────────────────────────────────────────────────────┐
│ int_xx_lnitem                                             │
└┬──┬──┬────┬───────────────────────────────────────────────┘
 │  │  │    ▼
 │  │  │ ┌──┴──────────────────────────────────────────────────────────┐
 │  │  │ │ int_xx_acd__contract__plan_length                           │
 │  │  │ └──┬──────────────────────────────────────────────────────────┘
 │  │  │    ▼
 │  │  │ ┌──┴──────────────────────────────────────────────────────────┐
 │  │  │ │ int_xx_acd__contract__plan_length_change                    │
 │  │  │ └────────────────────────────────────────────────────────────┬┘
 │  │  ▼                                                              │
 │  │ ┌┴────────────────────────────────────────────────────────────┐ │
 │  │ │ int_xx_aamd__contract__plan_length                          │ │
 │  │ └───┬─────────────────────────────────────────────────────────┘ │
 │  │     ▼                                                           │
 │  │ ┌───┴─────────────────────────────────────────────────────────┐ │
 │  │ │ int_xx_aamd__contract__plan_length_change                   │ │
 │  │ └────────────────────────────────────────────────────────────┬┘ │
 │  ▼                                                              │  │
 │ ┌┴─────────────────────────────────────────────────────────┐    │  │
 │ │ int_xx_acd__contract__product_ids                        │    │  │
 │ └──────┬───────────────────────────────────────────────────┘    │  │
 │        ▼                                                        │  │
 │ ┌──────┴───────────────────────────────────────────────────┐    │  │
 │ │ int_xx_acd__contract__subsidy_programme                  │    │  │
 │ └──────┬───────────────────────────────────────────────────┘    │  │
 │        ▼                                                        │  │
 │ ┌──────┴──────────────────────────────────────────────────────┐ │  │
 │ │ int_xx_acd__contract__subsidy_programme_change              │ │  │
 │ └────────────────────────────────────────────────────────────┬┘ │  │
 ▼                                                              │  │  │
┌┴────────────────────────────────────────────────┐             │  │  │
│ int_xx_aamd__contract__plan                     │             │  │  │
└┬────────┬───────────────────────────────────────┘             │  │  │
 │        ▼                                                     │  │  │
 │ ┌──────┴───────────────────────────────────────┐             │  │  │
 │ │ int_xx_abmd__contract__plan                  │             │  │  │
 │ └──────┬───────────────────────────────────────┘             │  │  │
 │        ▼                                                     │  │  │
 │ ┌──────┴───────────────────────────────────────────────────┐ │  │  │
 │ │ int_xx_acd__contract__plan                               │ │  │  │
 │ └──────┬──────────────────────────────────────────────────┬┘ │  │  │
 │        ▼                                                  │  │  │  │
 │ ┌──────┴────────────────────────────────────────────────┐ │  │  │  │
 │ │ int_xx_acd__contract__plan_change                     │ │  │  │  │
 │ └──────────────────────────────────────────────────────┬┘ │  │  │  │
 ▼                                                        │  │  │  │  │
┌┴──────────────────────────────────────────────────────┐ │  │  │  │  │
│ int_xx_aamd__contract__plan_change                    │ │  │  │  │  │
└─────────┬────────────────────────────────────────────┬┘ │  │  │  │  │
          ▼                                            │  │  │  │  │  │
┌─────────┴──────────────────────────────────────────┐ │  │  │  │  │  │
│ int_xx_aad__contract__first_contract_start_date    │ │  │  │  │  │  │
└─────────┬──────────────────────────────────────────┘ │  │  │  │  │  │
          ▼                                            │  │  │  │  │  │
┌─────────┴──────────────────────────────────────────┐ │  │  │  │  │  │
│ int_xx_ad__contract__first_contract_start_date     │ │  │  │  │  │  │
└─────────┬──────────────────────────────────────────┘ │  │  │  │  │  │
          ▼                                            ▼  ▼  ▼  ▼  ▼  ▼
┌─────────┴────────────────────────────────────────────┴──┴──┴──┴──┴──┴┐
│ int_xx_ad__new_customer_profile                                      │
└──────────────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────┐
│ int_sd__daily_sales_data              │
└─────────┬─────────────────────────────┘
          ▼
┌─────────┴───────────────────────────────────────────────────┐
│ int_sd__monthly_sales_data__by_platform_service_payment     │
└─────────┬───────────────────────────────────────────────────┘
          ▼
┌─────────┴────────────────────────────────────────────┐
│ int_sd__smd__sales_data_monthly__by_service_type     │
└┬─────────────────────────────────────────────────────┘
 │
 │ ┌─────────────────────────────────────────┐
 │ │ int_xx_ad__product_acme1_store_id       │
 │ └──────┬──────────────────────────────────┘
 ▼        ▼
┌┴────────┴────────────────────────────────────────────────────────┐
│ int_xx_acd__operation_data__sales_data_monthly__by_service_type  │
└─────────┬────────────────────────────────────────────────────────┘
          ▼
┌─────────┴────────────────────────────────────────────────────────────┐
│ int_xx_ad__new_customer_profile                                      │
└──────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────┐
│ int_xx_ad__store_address                                             │
└┬────────────────────────────────────────────────────────────────────┬┘
 │                                                                    │
 │ ┌────────────────────────────────────────────────────────────────┐ │
 │ │ int_xx_aud__near_campuses__by_campus                           │ │
 │ └──────┬─────────────────────────────────────────────────────────┘ │
 ▼        ▼                                                           │
┌┴────────┴─────────────────────────────────────────────────────────┐ │
│ int_xx_ad__near_campuses                                          │ │
└─────────┬─────────────────────────────────────────────────────────┘ │
          ▼                                                           ▼
┌─────────┴───────────────────────────────────────────────────────────┴┐
│ int_xx_ad__new_customer_profile                                      │
└──────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────┐
│ int_xx_ad__region                                                    │
└─────────────────────────────────────────────────────────────────────┬┘
                                                                      │
┌───────────────────────────────────────────────────────────────────┐ │
│ int_xx_ad__store_classification                                   │ │
└──────────────────────────────────────────────────────────────────┬┘ │
                                                                   │  │
┌────────────────────────────────────────────────────────────────┐ │  │
│ int_xx_ad__sales_channel                                       │ │  │
└───────────────────────────────────────────────────────────────┬┘ │  │
                                                                │  │  │
┌─────────────────────────────────────────────────────────────┐ │  │  │
│ int_xx_ad__assignment_status                                │ │  │  │
└────────────────────────────────────────────────────────────┬┘ │  │  │
                                                             │  │  │  │
┌──────────────────────────────────────────────────────────┐ │  │  │  │
│ int_xx_ad__store_open_status_before_received             │ │  │  │  │
└─────────┬────────────────────────────────────────────────┘ │  │  │  │
          ▼                                                  ▼  ▼  ▼  ▼
┌─────────┴──────────────────────────────────────────────────┴──┴──┴──┴┐
│ int_xx_ad__new_customer_profile                                      │
└──────────────────────────────────────────────────────────────────────┘
```

## 3. 對齊檢查對一張用 `+ - |` 畫、有斷線或接點錯位的圖回報錯誤（附行號與欄位），對同一張畫對的圖回報沒有問題。

- How I tried it: drew my own plain-ASCII diagrams (not from the repo tests),
  a correct version and broken variants, and ran `align.py` on each; also put
  one inside a markdown answer with prose (`+-5`, `a|b`) and a GFM table.
- Correct join diagram (`good1`):

  ```
  orders_raw ----+--> stg_orders ----+
                 |                   |
                 +--> stg_refunds    +--> fct_revenue
                           |              ^
                           +--------------+
  ```

  → `✓ no drift`, exit 0.
- Same diagram, the `|` under the first `+` moved one column right
  (`bad1`) → exit 1:
  `line 2: col 16: seam kink: '|' has no | + v ^ directly above or below at display-col 16`
  and `line 3: col 15: seam kink: '+' joins only one direction at display-col 15`.
- Same diagram, a gap in the bottom horizontal run
  (`+-----   ------+`, `bad2`) → exit 1:
  `line 5: col 30: seam kink: '-' run breaks off at display-col 30 and resumes`.
- Correct three-box plain-ASCII chain (`good2`, `+---+` boxes, `|` then `v`
  into a `+` on the next box's top edge) → `✓ no drift`, exit 0.
- Same chain with the `v` shifted one column and the second link's `v`
  missing (`bad3`) → exit 1:
  `line 4: col 7: seam kink: '|' ends in blank space`,
  `line 5: col 8: seam kink: 'v' has no | or + directly above`,
  `line 9: col 7: seam kink: '|' ends in blank space`.
- A stray `|` under a box (`bad5`) → `line 9: col 3: seam kink: '|' has no | + v ^ directly above or below`.
- Mixed markdown (prose with `+-5` and `a|b`, a GFM table, then the diagram in
  a fence): with `good1` → exit 0; with `bad1` → exit 1 with the same two
  findings at lines 9 and 10 of the input.
- Observation, not a defect: a `v` landing on a plain `-` box border with no
  `+` under it (`bad4`) passes; the box-drawing equivalent (`▼` onto `─`)
  passes too, so the two styles are judged the same.

## 4. 對齊檢查對現有所有框線字元範例與測試的判定不變。

- How I tried it:
  - Differential run: every fenced block containing box-drawing glyphs in
    every `.md` under the skill, at base and at HEAD (37 blocks), checked by
    base `align.py` and by HEAD `align.py`; compared exit code and every
    `line N: col C:` finding (scratch script `diff_examples.py`).
  - The pre-change alignment tests (base versions of
    `test_ascii_checks.py`, `test_ascii_cli.py`, plus the unchanged
    `test_adversarial_probes.py`, `test_ascii_generators.py`,
    `test_ascii_width.py`) run against HEAD's scripts in a scratch copy:
    `python3 -m pytest -q <those files>`.
  - HEAD's own skill tests: `python3 -m pytest -q
    loom-workflow/tests/loom-visualization loom-workflow/tests/scripts/test_release_metadata.py`.
- What came back:
  - `37 box-drawing example blocks compared; 0 differ; HEAD exit codes {0: 33, 1: 4}`
    The four exit-1 blocks fail identically at base and HEAD: they are
    `templates/02-linear-steps.md` block 3 (a Python snippet that happens to
    contain box glyphs, not a diagram) and `templates/06-actor-sequence.md`
    block 1 (`seq` output, which SKILL.md exempts from `align.py`), each seen
    once in the base tree and once in the HEAD tree.
  - Base-era tests on HEAD scripts: `1 failed, 184 passed, 5 skipped`. The one
    failure is `test_ported_scripts_import_only_stdlib_and_siblings`:
    `align.py imports non-stdlib module 'checks_ascii'` — the base test's
    allow-list of sibling modules does not know the new file; HEAD's copy of
    that test adds `checks_ascii`. It is an inventory check, not a diagram
    verdict.
  - HEAD skill tests: `278 passed, 5 skipped`.
- Evidence: outputs above.

## 5. Skill 內有完整的框線字元表（細線、圓角、粗線、雙線、虛線、接點、箭頭，以及各自的建議用途），內容涵蓋 monkey-skills ascii-graph 0.6.1 的同一張表；手畫圖時，Skill 會引導模型先讀這張表。

- How I tried it: compared `references/box-drawing-palette.md` with the
  installed ascii-graph-toolkit 0.6.1
  (`~/.claude/plugins/cache/monkey-skills/ascii-graph-toolkit/0.6.1/skills/ascii-graph/SKILL.md`,
  "Box-drawing palette" section, lines 255–276); checked SKILL.md Step 4.
- What came back: both tables have the same six rows with the same glyph
  sets: Light `┌┐└┘ ├┤┬┴┼ │ ─`, Rounded `╭╮╰╯`, Heavy `┏┓┗┛ ┣┫┳┻╋ ┃ ━`,
  Double `╔╗╚╝ ╠╣╦╩╬ ║ ═`, Dashed `┄┅┆┇` / `┈┉┊┋`, Arrows `▼ ▲ ► ◄`, each
  with a suggested use (loom's light row adds how `┬`/`┴` are placed). The
  junction paragraph and the mixing-styles paragraph are carried over, and
  a split-and-join worked example is added. SKILL.md Step 4: "Before drawing
  by hand, read `references/box-drawing-palette.md` for the line styles,
  junctions and arrows to use." `NOTICE.md` credits the MIT source.
- Evidence: the two tables above; SKILL.md Step 4.

## 6. 完整套件測試通過；loom-workflow 版號、CHANGELOG 與 README 版號同步更新。

- How I tried it: in the clean copy,
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`;
  then read every version string.
- What came back:
  - Suite exit 0 in 3:08. Largest pytest block `3050 passed`; every other
    block reports passed only (e.g. `263 passed, 5 skipped`, `213 passed`,
    `164 passed`); no `failed` or `error` line in the 528-line output; Mermaid
    block validation `13/13 mermaid blocks parsed`.
  - `5.27.0` in `loom-workflow/.claude-plugin/plugin.json`,
    `.codex-plugin/plugin.json`, `plugin.json`, `package.json`;
    `loom-workflow/README.md`, `README.ja.md`, `README.zh-TW.md` line 11; root
    `README.md` line 18 (plugin table) and line 136 (section). Base was
    5.26.3.
  - `loom-workflow/CHANGELOG.md` top entry:
    `## [5.27.0] — 2026-12-03 — loom-visualization draws DAG / lineage with box-drawing layers; align.py checks plain-ASCII connectors`.
  - The suite also runs before the change is accepted and blocks it on
    failure.
- Evidence: outputs above.

## Re-run on 2026-12-03, at ab8b74af0

Fix range 6ba438589..ab8b74af0: 7a0fec1d4 (`glyphs.py` VERTICALS gains
`┊┋`; `checks_ascii.py` no longer triggers on an empty GFM table row) and
ab8b74af0 (template 12: own `┬`/`┴` per edge, skipped-layer lane rule, wide
fan-in split into sub-diagrams in separate code blocks ending at the same
downstream box, two new examples). Clean copy: `git worktree add --detach
<scratch>/rt-clean ab8b74af0`; base comparison tree at 4f95caa25.

Setup check: `claude plugin validate ./loom-workflow` → "Validation passed
with warnings": the same unquoted `${CLAUDE_PLUGIN_ROOT}` hook warning as
before, plus a "No icon (ICON_MISSING)" plugin-directory warning. Neither file
is in the fix range. Every path SKILL.md names exists.

- 1: re-tested — SKILL.md Step 1 "Task dependencies" row unchanged (DAG /
  data lineage → `templates/12-task-dependencies.md`); `grep -n -- '+--\|--+'
  templates/12-task-dependencies.md` → no match. Both new examples are
  box-drawing only, with `┬` fan-out and `▼`/`┴` fan-in.
- 2: re-tested — redrew the fixture following only the updated template:
  one box per model, full names; own `┬` and `┴` per edge; skipped-layer
  edges as straight vertical lanes outside the boxes of the layers they pass;
  the 15-line fan-in into `int_xx_ad__new_customer_profile` split into four
  sub-diagrams (contract, sales, campus area, direct inputs), each in its own
  code block, each ending at that same box, together drawing every incoming
  line once. Not done: the template's left-side layer labels (source /
  staging / int / mart) — all 29 models are in one layer (`int_`), so there
  was nothing to tell apart; raised as an open question in the report.
  - `align.py` on the whole answer (four fenced blocks): `✓ no drift`, exit 0.
    Each block alone: exit 0 (×4). The four sub-diagrams in one block
    (to probe the known repeated-box false flag): `✓ no drift`, exit 0.
  - Tracer reading only the rendered text: 35 edges, sorted, `diff` against
    the fixture's 35-row edge table empty (`TRACED-MATCH`); 29 distinct
    models in the traced edges. Widest line 72 columns. No abbreviations,
    no key table.
  - The diagram, as it would be sent:

```
┌───────────────────────────────────────────────────────────┐
│ int_xx_lnitem                                             │
└┬──┬──┬────┬───────────────────────────────────────────────┘
 │  │  │    ▼
 │  │  │ ┌──┴──────────────────────────────────────────────────────────┐
 │  │  │ │ int_xx_acd__contract__plan_length                           │
 │  │  │ └──┬──────────────────────────────────────────────────────────┘
 │  │  │    ▼
 │  │  │ ┌──┴──────────────────────────────────────────────────────────┐
 │  │  │ │ int_xx_acd__contract__plan_length_change                    │
 │  │  │ └────────────────────────────────────────────────────────────┬┘
 │  │  ▼                                                              │
 │  │ ┌┴────────────────────────────────────────────────────────────┐ │
 │  │ │ int_xx_aamd__contract__plan_length                          │ │
 │  │ └───┬─────────────────────────────────────────────────────────┘ │
 │  │     ▼                                                           │
 │  │ ┌───┴─────────────────────────────────────────────────────────┐ │
 │  │ │ int_xx_aamd__contract__plan_length_change                   │ │
 │  │ └────────────────────────────────────────────────────────────┬┘ │
 │  ▼                                                              │  │
 │ ┌┴─────────────────────────────────────────────────────────┐    │  │
 │ │ int_xx_acd__contract__product_ids                        │    │  │
 │ └──────┬───────────────────────────────────────────────────┘    │  │
 │        ▼                                                        │  │
 │ ┌──────┴───────────────────────────────────────────────────┐    │  │
 │ │ int_xx_acd__contract__subsidy_programme                  │    │  │
 │ └──────┬───────────────────────────────────────────────────┘    │  │
 │        ▼                                                        │  │
 │ ┌──────┴──────────────────────────────────────────────────────┐ │  │
 │ │ int_xx_acd__contract__subsidy_programme_change              │ │  │
 │ └────────────────────────────────────────────────────────────┬┘ │  │
 ▼                                                              │  │  │
┌┴────────────────────────────────────────────────┐             │  │  │
│ int_xx_aamd__contract__plan                     │             │  │  │
└┬────────┬───────────────────────────────────────┘             │  │  │
 │        ▼                                                     │  │  │
 │ ┌──────┴───────────────────────────────────────┐             │  │  │
 │ │ int_xx_abmd__contract__plan                  │             │  │  │
 │ └──────┬───────────────────────────────────────┘             │  │  │
 │        ▼                                                     │  │  │
 │ ┌──────┴───────────────────────────────────────────────────┐ │  │  │
 │ │ int_xx_acd__contract__plan                               │ │  │  │
 │ └──────┬──────────────────────────────────────────────────┬┘ │  │  │
 │        ▼                                                  │  │  │  │
 │ ┌──────┴────────────────────────────────────────────────┐ │  │  │  │
 │ │ int_xx_acd__contract__plan_change                     │ │  │  │  │
 │ └──────────────────────────────────────────────────────┬┘ │  │  │  │
 ▼                                                        │  │  │  │  │
┌┴──────────────────────────────────────────────────────┐ │  │  │  │  │
│ int_xx_aamd__contract__plan_change                    │ │  │  │  │  │
└─────────┬────────────────────────────────────────────┬┘ │  │  │  │  │
          ▼                                            │  │  │  │  │  │
┌─────────┴──────────────────────────────────────────┐ │  │  │  │  │  │
│ int_xx_aad__contract__first_contract_start_date    │ │  │  │  │  │  │
└─────────┬──────────────────────────────────────────┘ │  │  │  │  │  │
          ▼                                            │  │  │  │  │  │
┌─────────┴──────────────────────────────────────────┐ │  │  │  │  │  │
│ int_xx_ad__contract__first_contract_start_date     │ │  │  │  │  │  │
└─────────┬──────────────────────────────────────────┘ │  │  │  │  │  │
          ▼                                            ▼  ▼  ▼  ▼  ▼  ▼
┌─────────┴────────────────────────────────────────────┴──┴──┴──┴──┴──┴┐
│ int_xx_ad__new_customer_profile                                      │
└──────────────────────────────────────────────────────────────────────┘
```

```
┌───────────────────────────────────────┐
│ int_sd__daily_sales_data              │
└─────────┬─────────────────────────────┘
          ▼
┌─────────┴───────────────────────────────────────────────────┐
│ int_sd__monthly_sales_data__by_platform_service_payment     │
└─────────┬───────────────────────────────────────────────────┘
          ▼
┌─────────┴────────────────────────────────────────────┐
│ int_sd__smd__sales_data_monthly__by_service_type     │
└┬─────────────────────────────────────────────────────┘
 │
 │ ┌─────────────────────────────────────────┐
 │ │ int_xx_ad__product_acme1_store_id       │
 │ └──────┬──────────────────────────────────┘
 ▼        ▼
┌┴────────┴────────────────────────────────────────────────────────┐
│ int_xx_acd__operation_data__sales_data_monthly__by_service_type  │
└─────────┬────────────────────────────────────────────────────────┘
          ▼
┌─────────┴────────────────────────────────────────────────────────────┐
│ int_xx_ad__new_customer_profile                                      │
└──────────────────────────────────────────────────────────────────────┘
```

```
┌──────────────────────────────────────────────────────────────────────┐
│ int_xx_ad__store_address                                             │
└┬────────────────────────────────────────────────────────────────────┬┘
 │                                                                    │
 │ ┌────────────────────────────────────────────────────────────────┐ │
 │ │ int_xx_aud__near_campuses__by_campus                           │ │
 │ └──────┬─────────────────────────────────────────────────────────┘ │
 ▼        ▼                                                           │
┌┴────────┴─────────────────────────────────────────────────────────┐ │
│ int_xx_ad__near_campuses                                          │ │
└─────────┬─────────────────────────────────────────────────────────┘ │
          ▼                                                           ▼
┌─────────┴───────────────────────────────────────────────────────────┴┐
│ int_xx_ad__new_customer_profile                                      │
└──────────────────────────────────────────────────────────────────────┘
```

```
┌──────────────────────────────────────────────────────────────────────┐
│ int_xx_ad__region                                                    │
└─────────────────────────────────────────────────────────────────────┬┘
                                                                      │
┌───────────────────────────────────────────────────────────────────┐ │
│ int_xx_ad__store_classification                                   │ │
└──────────────────────────────────────────────────────────────────┬┘ │
                                                                   │  │
┌────────────────────────────────────────────────────────────────┐ │  │
│ int_xx_ad__sales_channel                                       │ │  │
└───────────────────────────────────────────────────────────────┬┘ │  │
                                                                │  │  │
┌─────────────────────────────────────────────────────────────┐ │  │  │
│ int_xx_ad__assignment_status                                │ │  │  │
└────────────────────────────────────────────────────────────┬┘ │  │  │
                                                             │  │  │  │
┌──────────────────────────────────────────────────────────┐ │  │  │  │
│ int_xx_ad__store_open_status_before_received             │ │  │  │  │
└─────────┬────────────────────────────────────────────────┘ │  │  │  │
          ▼                                                  ▼  ▼  ▼  ▼
┌─────────┴──────────────────────────────────────────────────┴──┴──┴──┴┐
│ int_xx_ad__new_customer_profile                                      │
└──────────────────────────────────────────────────────────────────────┘
```

- 3: re-tested — all my own plain-ASCII cases from the first run re-run at
  ab8b74af0 with the same results: `good1`, `good2`, `bad4`, `mixed_good`
  exit 0; `bad1`, `bad2`, `bad3`, `bad5`, `mixed_bad` exit 1 with the same
  `line N: col C:` findings (e.g. `line 2: col 16: seam kink: '|' has no | +
  v ^ directly above or below at display-col 16`). New cases for the fix:
  - A GFM table with an empty row (`|  |  |`) alone → exit 0. The same table,
    a blank line, then `good1` → exit 0; then `bad1` → exit 1 with
    `line 8: col 16: …` and `line 9: col 15: '+' joins only one direction`.
  - Box-drawing chain with a dashed `┊` trunk under a `┬`, `▼` and `┴` in the
    same column → exit 0; the `┊` moved one column right → exit 1:
    `line 4: col 7: '┊' at display-col 7 connects to nothing vertically` and
    `line 5: col 6: seam kink: connector drifts from col 7 to col 6 with no junction glyph`.
- 4: re-tested — differential run of base `align.py` vs ab8b74af0
  `align.py` over every box-drawing fenced block in every `.md` of the skill
  at base and at HEAD: `39 box-drawing example blocks compared; 0 differ;
  HEAD exit codes {0: 35, 1: 4}` (the same four non-diagram / `seq` blocks as
  before; the two new template examples pass). Base-era alignment tests
  against ab8b74af0 scripts: `1 failed, 184 passed, 5 skipped`, the one
  failure again `test_ported_scripts_import_only_stdlib_and_siblings`
  (`align.py imports non-stdlib module 'checks_ascii'`), an inventory check.
  HEAD's skill tests plus release metadata: `python3 -m pytest -q
  loom-workflow/tests/loom-visualization loom-workflow/tests/scripts/test_release_metadata.py`
  → `279 passed, 5 skipped`.
- 5: carried over — `git diff --stat 6ba438589 ab8b74af0 --
  SKILL.md references/ NOTICE.md` is empty: the palette table and the Step 4
  pointer are untouched. The `glyphs.py` change only adds `┊┋`, which the
  palette already lists, to the checker's verticals.
- 6: re-tested — no version, CHANGELOG or README file is in the fix range;
  `loom-workflow/.claude-plugin/plugin.json` still `5.27.0`. The criterion's
  own test `loom-workflow/tests/scripts/test_release_metadata.py` passed
  (inside the 279 above). I did not run the full package suite this time;
  the suite check is the full package run
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`,
  which finalize-review executes and which refuses the attestation on
  failure.

## Re-run on 2026-12-03, at 9121f78d4

Fix range ab8b74af0..9121f78d4: a1b48f8b5 changes only
`loom-workflow/skills/loom-visualization/scripts/checks_ascii.py` (tables
recognised per region by a GFM delimiter row and skipped whole; the
line-level empty-row exemption removed) and its test; 9121f78d4 is a plan
note. SKILL.md, templates, references and version files are untouched. Clean
copy: `git worktree add --detach <scratch>/r3-clean 9121f78d4`; base tree at
4f95caa25. Setup check: `claude plugin validate ./loom-workflow` →
"Validation passed with warnings" (same two warnings as the previous run).

- 1: carried over — template 12 and SKILL.md are not in the fix range.
- 2: re-tested — the template is unchanged, so following it yields the same
  four sub-diagrams recorded in the previous re-run section. `align.py` at
  9121f78d4 on the four-fenced-block answer → exit 0; on all four in one
  block → exit 0. Edge trace unchanged: 35 edges, `diff` against the
  fixture empty, 29 models.
- 3: re-tested — every earlier own case, same result: `good1`, `good2`,
  `bad4`, `mixed_good`, `tbl_empty`, `tbl_empty_good`, `dash_good` exit 0;
  `bad1`, `bad2`, `bad3`, `bad5`, `mixed_bad`, `tbl_empty_bad`, `dash_bad`
  exit 1 with the same `line N: col C:` findings. New cases:
  - `|`-only parallel trunks, correct (`pipes_good`):

    ```
    raw_a   raw_b
      |       |
      |       |
      |       |
      v       v
     stg     stg2
    ```

    → exit 0. Same with the left trunk's third row drifted one column right
    (`   |      |`, `pipes_bad`) → exit 1:
    `line 3: col 2: seam kink: '|' ends in blank space at display-col 2`,
    `line 4: col 3: seam kink: '|' has no | + v ^ directly above or below at display-col 3`, …
  - GFM table with an empty row (`| a | b |` / `|---|---|` / `|   |   |` /
    `| 1 | 2 |`) alone → exit 0; then a blank line and `pipes_good` → exit 0;
    then a blank line and `pipes_bad` → exit 1 at lines 8 and 9.
  - ASCII grid table with `+-------+` borders and no delimiter row → exit 0.
  - Gap found: the same GFM table immediately followed by `bad1` with no
    blank line between (`glued_bad`) → `✓ no drift`, exit 0; wrapping that
    in one code fence gives the same exit 0. The whole region is skipped as
    a table. The `checks_ascii.py` docstring says to "keep prose and tables
    apart from a diagram by a blank line", but SKILL.md Step 4 does not say
    so (it does not list this check at all). Severity nit: a diagram sent in
    its own fenced block is a separate region and is checked.
  - Rows of empty cells without a delimiter row, inside prose (`nodelim`) →
    exit 1 (`'|' ends in blank space`). Not GFM, so not a table; noted only.
- 4: re-tested — `39 box-drawing example blocks compared; 0 differ; HEAD
  exit codes {0: 35, 1: 4}` (base vs 9121f78d4 `align.py`, same four
  non-diagram / `seq` blocks). Base-era alignment tests against 9121f78d4
  scripts: `1 failed, 184 passed, 5 skipped`, the failure again
  `test_ported_scripts_import_only_stdlib_and_siblings` (inventory).
  HEAD's `loom-workflow/tests/loom-visualization` plus
  `test_release_metadata.py` → `279 passed, 5 skipped`.
- 5: carried over — palette, SKILL.md and NOTICE.md are not in the fix range.
- 6: re-tested — version files not in the fix range; still 5.27.0;
  `test_release_metadata.py` passed (in the 279 above). The full package
  suite is not run here; finalize-review executes it and refuses the
  attestation on failure.

## Re-run on 2026-12-04, at 9b6798a253964fdba97cfcd4eaa744a4dbce89fe

Range 091bae92d..9b6798a25 (091bae92d has the same functional content as
9121f78d4): 52431df8f drops the 5.27.0 bump, 04c191b1d merges origin/main
(#196 "extend conversation guidance to prose", #198 "continue authorized
work after reassessment"), 9b6798a25 releases 5.29.0. Inside
`loom-workflow/skills/loom-visualization/` the range touches `SKILL.md`
(description, title, opening paragraph, routing-table first row, Step 1
lead sentence, one failure-mode bullet), `README.md`,
`references/plain-language.md` (§5, §6, §7), `assets/trigger-card.md` and
`assets/trigger-card-coexist.md`; tests touched are
`tests/loom-visualization/test_references.py` and
`tests/scripts/test_visualization_card_hook.py`.
`git diff --stat 091bae92d 9b6798a25 -- loom-workflow/skills/loom-visualization/scripts loom-workflow/skills/loom-visualization/templates loom-workflow/skills/loom-visualization/references/box-drawing-palette.md loom-workflow/skills/loom-visualization/NOTICE.md`
is empty.

Clean copy: `git worktree add --detach <scratch>/r4-clean 9b6798a253964fdba97cfcd4eaa744a4dbce89fe`;
base tree `<scratch>/r4-base` at 4f95caa25; a third copy `<scratch>/r4-mix`
at 9b6798a25 with the base-era test files dropped in.

Setup check: in the clean copy `claude plugin validate ./loom-workflow` and
`claude plugin validate .` both → "✔ Validation passed with warnings"
(the unquoted `${CLAUDE_PLUGIN_ROOT}` PostToolUse hook warning and "No icon
(ICON_MISSING)", same as earlier runs; `hooks/hooks.json` and the icon are
outside this change). Every `templates/`, `references/`, `scripts/`,
`assets/` path SKILL.md names exists (scripted check, no MISSING line).

- 1: re-tested — SKILL.md opening at HEAD: "A trivial one-line answer can
  follow the per-prompt reminder directly. For other chat replies, read
  `references/plain-language.md` first. … Follow the visual steps below when
  a useful table or diagram is needed". Step 1 now opens "For a visual reply,
  name the one shape …"; SKILL.md:79 row unchanged:
  `| Task dependencies | parallel prerequisites or a DAG / data lineage (dbt models) feeding a required join | templates/12-task-dependencies.md | none |`.
  `references/plain-language.md` §6 at HEAD: "Use a table or diagram for …
  flows of three or more steps, branches and state changes when it helps,
  following loom-visualization's `SKILL.md`" — it sends a lineage back to
  the visual steps. Template 12: line 8 "any DAG or data lineage (such as
  dbt models) where upstreams fan out and join"; line 27 "Draw in
  box-drawing glyphs, one layer per row"; line 34 `┬` fan-out / `┴` fan-in.
  `grep -n -- '+--\|--+\|-->' templates/12-task-dependencies.md` → only the
  four Mermaid edges at lines 116–119.
- 2: re-tested — followed the HEAD skill as a model would: opening →
  `references/plain-language.md` (§6 → visual steps) → Step 1 "Task
  dependencies" → `templates/12-task-dependencies.md` → Step 4 →
  `references/box-drawing-palette.md`. Template and palette are byte-identical
  to the previous run (empty diff above), so the drawing their rules yield is
  the four sub-diagrams in the 2026-12-03 ab8b74af0 re-run section (copied
  from this file's lines 348–482 into `<scratch>/answer4.md`; the same four
  in one fence as `<scratch>/answer1.md`).
  - HEAD `align.py -` on `answer4.md` → `✓ no drift`, exit 0; on
    `answer1.md` → `✓ no drift`, exit 0; each fenced block alone → exit 0 (×4).
  - New tracer written for this run (`<scratch>/trace_edges.py`, reads only
    the rendered text: from each `┬` finds the enclosing `└…┘` box name
    above, follows `│` to a `▼`, requires `┴` directly under it, reads the
    `┌…┐` box name below; parses the fixture's Models and Edges tables) →
    `traced 35 edges; fixture 35 edges; models in traced edges 29` /
    `TRACED-MATCH`. Glyph counts `┬ 35`, `┴ 35`, `▼ 35`: no dangling arrow
    or junction. Widest line 72 columns. No abbreviation, no key table.
- 3: carried over — `scripts/` (`align.py`, `checks_ascii.py`, `glyphs.py`)
  is not in the range (empty diff above); the verdicts recorded at 9121f78d4
  stand, including the `glued_bad` gap.
- 4: re-tested — `python3 -I <scratch>/diff_examples.py <scratch>` (every
  fenced block with a U+2500–U+257F glyph in every `.md` under the skill, in
  the base tree and the HEAD tree, each run through base `align.py` and HEAD
  `align.py`, comparing exit code and every `line N: col C:` finding) →
  `39 box-drawing example blocks compared; 0 differ; HEAD exit codes {0: 35, 1: 4}`.
  The four exit-1 blocks fail at both: `templates/02-linear-steps.md` (a
  Python snippet with box glyphs) and `templates/06-actor-sequence.md` (`seq`
  output, exempt from `align.py`), once per tree.
  Base-era `test_ascii_checks.py`, `test_ascii_cli.py`,
  `test_adversarial_probes.py`, `test_ascii_generators.py`,
  `test_ascii_width.py` against HEAD scripts in `r4-mix`:
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -p no:cacheprovider <those five>`
  → `1 failed, 184 passed, 5 skipped`; the failure is again
  `test_ascii_cli.py::test_ported_scripts_import_only_stdlib_and_siblings`
  (`align.py` imports sibling `checks_ascii`, unknown to the base allow-list).
  HEAD's own `loom-workflow/tests/loom-visualization` +
  `loom-workflow/tests/scripts/test_release_metadata.py` → `279 passed, 5 skipped`;
  adding `loom-workflow/tests/scripts/test_visualization_card_hook.py`
  (touched by the merge) → `337 passed, 5 skipped`.
- 5: re-tested — glyph column of each palette row compared with
  `~/.claude/plugins/cache/monkey-skills/ascii-graph-toolkit/0.6.1/skills/ascii-graph/SKILL.md`
  lines 264–269: Light `┌┐└┘ ├┤┬┴┼ │ ─`, Rounded `╭╮╰╯`, Heavy
  `┏┓┗┛ ┣┫┳┻╋ ┃ ━`, Double `╔╗╚╝ ╠╣╦╩╬ ║ ═`, Dashed `┄┅┆┇` / `┈┉┊┋`,
  Arrows `▼ ▲ ► ◄` — all six "glyphs identical". Suggested-use column is
  present in every row, reworded from the source (e.g. "soft / start–end
  nodes" → "soft nodes, such as start and end"; Light adds how `┬`/`┴` are
  placed). `references/box-drawing-palette.md:46` and `NOTICE.md:12-14`
  credit ascii-graph-toolkit 0.6.1 (MIT). SKILL.md:144-146 at HEAD: "Before
  drawing by hand, read `references/box-drawing-palette.md` for the line
  styles, junctions and arrows to use."
- 6: re-tested — `"version": "5.29.0"` in `loom-workflow/.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json`, `plugin.json`, `package.json`;
  `loom-workflow/README.md`, `README.ja.md`, `README.zh-TW.md` line 11
  `Version … 5.29.0`; root `README.md` line 18 (table) and line 136
  (`Version 5.29.0.`). No `5.27.0` left in those files or in
  `.claude-plugin/marketplace.json`. `loom-workflow/CHANGELOG.md:7`
  `## [5.29.0] — 2026-12-04 — loom-visualization draws DAG / lineage with box-drawing layers; align.py checks plain-ASCII connectors`,
  above trunk's `[5.28.0]` and `[5.27.0]`. `test_release_metadata.py` passed
  (in the 279 above). I did not run the full package suite; the suite check
  is `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`,
  which finalize-review executes and which refuses the attestation on
  failure.
