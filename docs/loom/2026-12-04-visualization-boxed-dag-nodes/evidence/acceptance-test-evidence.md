# loom-visualization boxed DAG nodes, wide diagrams, prose-pipe fix — acceptance test evidence

Tried on 2026-12-04, in a clean copy of the project at bb2084d (full SHA
bb2084d55115b9098de253ac93c9f17a92549e9e), made with
`git worktree add --detach <scratch>/at-clean bb2084d55`. The branch base
649849689 (`<scratch>/at-base`) and the previously tested commit 4ba9d74f3
(`<scratch>/at-prev`) were checked out the same way for before/after
comparisons. Nothing in any copy was edited.

## Setup (README "Install")

- How I tried it: the README installs through the `loom` marketplace
  (`claude plugin install loom-workflow@loom`). I did not install into the
  user's real Claude Code profile; instead I validated the plugin and the
  marketplace from the clean copy and parsed every manifest.
- Commands: `claude plugin validate loom-workflow`, `claude plugin validate .`,
  `json.load` on the four loom-workflow manifests.
- What came back: `✔ Validation passed with warnings` for both; the one warning
  (unquoted `${CLAUDE_PLUGIN_ROOT}` in a PostToolUse hook command) is in a hook
  this change does not touch. All four manifests parse and read `5.30.0`.
- Drawing behaviour was then exercised through four new fresh drafter agents
  that read only `loom-workflow/skills/loom-visualization/SKILL.md` of the
  clean copy, the files inside the skill it routes to, and the input data — no
  tests, no change store, no prior drawings.

## 1. 一段一般文字中 `|` 正下方是含 `v` 的單字（例如 `run a | b` 下一行 `via ssh`），對齊檢查回報沒有問題；之前能抓到的純 ASCII 斷線，仍然回報錯誤。

- How I tried it: piped twelve inputs through
  `python3 loom-workflow/skills/loom-visualization/scripts/align.py -` in the
  base, previous (4ba9d74) and HEAD copies. Inputs 1–8 are the earlier run's;
  9–11 are the code reviewer's case (a label word with `v` or `^` under or
  above a box's stem); 12 is a stem that really ends in blank space.
- What came back:

| # | Input | Base | Prev | HEAD | HEAD output |
|---|---|---|---|---|---|
| 1 | `run a \| b` / `      via ssh` (v under the pipe) | 1 | 0 | 0 | `✓ no drift` |
| 2 | `Pick a \| b here` / `       v1 is next` | 1 | 0 | 0 | `✓ no drift` |
| 3 | `see ^x` / `    \| y` | 1 | 0 | 0 | `✓ no drift` |
| 4 | `Use cmd \| grep foo` / `        verbose output follows` | 1 | 0 | 0 | `✓ no drift` |
| 5 | `+--+--+` box with the `\|` shifted one column off its `v` | 1 | 1 | 1 | `line 4: col 4: seam kink …`, `line 5: col 3 …` |
| 6 | same box with a blank row between `\|` and `v` | 1 | 1 | 1 | `line 4: col 3: '\|' ends in blank space`, `line 6 …` |
| 7 | bare `A` / `\|` / ` v` (arrow drifted right) | 1 | 1 | 1 | `line 2: col 0 …`, `line 3: col 1 …` |
| 8 | `A    B` / `\|     \|` / `\|    \|` / `C    D` | 1 | 1 | 1 | `line 2: col 6 …`, `line 3: col 5 …` |
| 9 | `+---+---+` box, stem `\|`, then `    via ssh` under it | 0 | 1 | 0 | `✓ no drift` |
| 10 | `    via ssh` above a stem into a box top | 0 | 1 | 0 | `✓ no drift` |
| 11 | box, stem `\|`, then `   2^8 hosts` | 0 | 1 | 0 | `✓ no drift` |
| 12 | box, stem `\|`, blank row, `    deploy` | 1 | 1 | 1 | `line 4: col 4: '\|' ends in blank space …` |

  Broken diagrams 5–8 and 12 report byte-identical error lines at base and
  HEAD. Inputs 9–11 were a regression at the previous test commit (a label
  starting with `v` under a stem was flagged) and pass again at HEAD.
- Criterion tests: `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -p no:cacheprovider loom-workflow/tests/loom-visualization/test_ascii_checks.py loom-workflow/tests/loom-visualization/test_templates.py loom-workflow/tests/loom-visualization/test_references.py loom-workflow/tests/loom-visualization/test_adversarial_boxed_dag.py loom-workflow/tests/scripts/test_release_metadata.py`
  → `115 passed in 0.27s` (covers rows 1, 2, 3, 4, 7, 8).

## 2. Skill 提供框內樣式：每個節點一個框，框內第一行是名稱，接一條分隔線，再接最多三行說明；畫出來的圖通過對齊檢查。

- How I tried it: read `templates/12-task-dependencies.md` at HEAD (boxed style
  paragraph, the new box-width sentence and the `raw_orders … fct_orders`
  boxed example); piped every non-Mermaid code block of the template through
  `align.py -`; had a new fresh drafter (A) draw the fixture from the user
  request 「每個 model 一個框，框內寫名稱和說明（說明用 Purpose 欄）」.
- What came back: template blocks 1–5 all exit 0. Drafter A's reply
  (`acceptance-draft-boxed.md`) uses name / `├──┤` / description in every
  box; 5 code blocks, `align.py` exit 0 ×5; longest body 2 lines (one
  description wrapped).
- Evidence: `evidence/acceptance-draft-boxed.md`; template
  `loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md`
  ("Two styles draw the nodes …", "A box may be as wide as its layer row
  allows within the width ceiling …", "In the boxed style the name stays on
  the box's first line …").

## 3. Skill 寫明框內樣式與「圖＋表格」樣式各自在什麼條件下使用；使用者明確要求其中一種時，照使用者的要求畫。

- How I tried it: three new fresh drafters, same fixture, different wording.
  - A: asked for boxes with name and description → drew boxed, quoting "Use
    the boxed style when every description fits in three lines at the box's
    width and each layer row fits within the width ceiling".
  - B: 「圖裡只要寫 model 名稱就好，每個 model 的說明另外放一張表格」 → drew
    names-only boxes (0 `├` in the file), 4 code blocks, then a
    `Model | 圖 | Purpose` table of 29 rows; quoted "When the user explicitly
    asks for either style, follow that request." Edge trace 35/0/0, align 0 ×4.
  - C: no style named, 「每個 model 的用途也要看得到」, width 120 → drew boxed,
    quoting the condition and "Check the row condition after any fan-in
    split (below)".
- Evidence: `evidence/acceptance-draft-boxed.md`,
  `evidence/acceptance-draft-table.md`, `evidence/acceptance-draft-width120.md`.
- Observation: in the table, drafter B replaced the codes in "reads A1 and A3"
  with the two model names (it cited the template's listed mistake "Replacing
  names with codes that need a separate legend") and told the user so. The
  "copied as given" rule covers boxed bodies only, so this is not a failure;
  it feeds the existing open question on verbatim codes. B also added a
  "圖" column the user did not ask for, to satisfy the table rule's
  three-attribute minimum.

## 4. 寬圖的寬度上限預設 180 欄，使用者可以改成別的數字；圖在上限內就不拆成多張。

- How I tried it:
  - Default: the synthetic 5-model long-name lineage
    (`evidence/acceptance-draft-small-lineage.md`, made up for this test, not
    from any real project) drawn by a new fresh drafter (D) with no width named.
  - User-named: drafter C was told 「我的終端機只有 120 欄寬，圖不要超過 120 欄」.
- What came back:
  - Default: 1 code block, widest 158 columns, `align.py` exit 0, no name
    abbreviated; drafter quoted "The width ceiling is 180 display columns by
    default." and "A diagram within the ceiling stays in one code block."
  - User-named: 6 blocks, widest 104, 96, 102, 94, 102, 107 (all ≤ 120);
    drafter quoted "A width the user names in the conversation or in the
    project's instructions replaces the default."
  - The fixture drawings split only because one model takes 15 incoming
    lines, which the fan-in rule splits regardless.
- Evidence: `evidence/acceptance-draft-small-wide.md`,
  `evidence/acceptance-draft-width120.md`.
- Side observation (drafter D): 180 is wider than many chat panes; the reply
  told the user the width and offered a narrower version. Ties to the
  existing open question on the user's global "≲72 cols" instruction, which
  the skill's override ("the conversation or the project's instructions")
  does not name.

## 5. 用框內樣式重畫匿名化 lineage（29 個 model、35 條邊，說明取自 fixture 的用途欄）：每個 model 都在圖上、每條邊都畫出來、名稱完整、說明不超過三行、最寬一行不超過 180 欄、通過對齊檢查。

- How I tried it: restored the edge tracer from commit 96307f5b5 to a scratch
  directory outside the repo (mirroring its relative depth, with
  `loom-workflow` symlinked to the clean copy), then ran
  `python3 probes/trace_edges.py <draft>.md fixture-dag.json`, the per-block
  `align.py -` loop, a body-line count per box, and a verbatim check of every
  Purpose string on drafter A's reply.
- What came back (drafter A, boxed):
  - `block 1: widest 108` / `block 2: widest 145` / `block 3: widest 100` /
    `block 4: widest 78` / `block 5: widest 172`
  - `edges: 35 correct, 0 missing, 0 extra (payload has 35)`
  - `names drawn in full: 29 of 29`
  - longest body: 2 lines
  - 28 of 29 Purpose strings appear on one line verbatim; the 29th
    ("population: any module under contract this month") is wrapped over two
    lines word-for-word ("… under contract" / "this month").
  - `align.py` exit 0 on all 5 blocks.
- Also traced: drafter C (boxed, width 120) 35/0/0, 29/29, bodies ≤ 2 lines,
  same wrap, align 0 ×6; drafter B (table) 35/0/0, 29/29, align 0 ×4.

## 6. 自動排版產生器與手畫範例兩種做法都在同一份匿名化 lineage 上試過，比較結果（邊是否正確、寬度、是否通過對齊檢查）記錄在 repo 裡；Skill 採用的做法與比較結果一致。

- How I tried it: read `comparison.md`; re-ran the tracer and the HEAD
  `align.py` on `evidence/generated.md` and `evidence/hand-drawn.md`; checked
  the repo for the spike generator.
- What came back: generated — `block 1: widest 178, 198 lines, 29 boxes, 240
  turns`, 35/0/0, 29/29, align 0. Hand-drawn — 5 blocks widest 101/145/99/83/172,
  35/0/0, 29/29, align 0 ×5. Both match the comparison table, so the changed
  check does not alter the recorded result.
  `git ls-files | grep -iE 'gen_dag|trace_edges'` → nothing; template 12 still
  says "No generator covers a join" and teaches hand drawing, matching the
  recorded winner. `gen_flow.py` remains, but it predates this change and does
  not draw joins.
- Evidence: `docs/loom/2026-12-04-visualization-boxed-dag-nodes/comparison.md`
  ("Winner: the hand-drawn template").

## 7. Skill 列出對齊檢查會跑的項目時，包含純 ASCII 連線檢查，並寫明表格與圖之間要空一行。

- How I tried it: read SKILL.md Step 4 at HEAD.
- What came back: "… node structure (`scripts/checks_nodes.py`) and the
  plain-ASCII connector check (`scripts/checks_ascii.py`). Separate a table
  from a diagram with a blank line, because a block holding a connector is
  checked whole." (`loom-workflow/skills/loom-visualization/SKILL.md:163-166`).
  `test_references.py` in the criterion run passed.

## 8. 完整套件測試通過；loom-workflow 版號、CHANGELOG 與 README 版號同步更新。

- How I tried it: grepped versions; read the CHANGELOG entry; ran the
  release-metadata test.
- What came back: `5.30.0` in `.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json`, `plugin.json`, `package.json`, the three
  loom-workflow READMEs (line 11 each) and both root README spots (table row
  line 18, section line 136); `loom-workflow/CHANGELOG.md:7` has
  `## [5.30.0] — 2026-12-04 — loom-visualization boxed DAG nodes, …`, now
  including the `checks_kink.py` / `checks_nodes.py` bullet.
  `loom-workflow/tests/scripts/test_release_metadata.py` passed in the 115-test
  criterion run.
- Full suite: not run here by design. It is run by finalize-review, which
  refuses the attestation on failure. Command:
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

## Notes on the evidence copies

- The four `acceptance-draft-*.md` replies (boxed, table, width120,
  small-wide) are this re-run's drafters' replies, copied unedited; the
  earlier run's copies are in git history. `acceptance-draft-small-lineage.md`
  is the unchanged synthetic input.
- The drafters placed glyphs with throwaway helper scripts outside the repo;
  only the skill's `align.py` judged the result. Those scripts are not
  committed.
- Ambiguities the fixture drafters reported: the A2 Purpose text
  "reads A1 and A3" uses fixture codes the drawing never defines while
  "copied as given" keeps them (A copied and added a prose line, C copied,
  B rewrote in its table); nothing says how to group a fan-in split or how
  many blocks to make (A: 5, B: 4, C: 6, all by subject); "copied as given"
  does not say whether English descriptions are translated for a Chinese
  reply (all kept English); "A box may be as wide as its layer row allows"
  does not say whether boxes should be as narrow as possible.

## Re-run on 2026-12-04, at bb2084d

Earlier run: 4ba9d74, all 8 rows `works`. Fix range 553342e5e..bb2084d55:
d97e3186a (`checks_ascii.py` `_glyph` reads a word's `v`/`^` as a letter, so
it ends a `|` stem like a label; `checks_kink.py` docstring notes the ±1
ceiling) and bb2084d55 (CHANGELOG bullet for `checks_kink.py`/`checks_nodes.py`;
template 12 wording: box width up to the width ceiling, the 40-cell budget
scoped to generator payloads, the supplied-description rule unconditional in
the boxed style, "width ceiling" in the abbreviation rule; one pinned test
literal). Setup check repeated (plugin and marketplace validate, manifests
parse). Every row was re-tested in full; none carried over.

- 1: re-tested — `align.py` changed; 12 inputs at base, previous and HEAD
  (section 1): prose cases pass, the reviewer's label cases 9–11 pass again,
  broken diagrams 5–8 and 12 report identical errors.
- 2: re-tested — boxed-style wording and `align.py` changed; template blocks
  and new drafter A's reply checked (section 2).
- 3: re-tested — the condition paragraph gained the box-width sentence;
  new drafters A, B, C over all three wordings (section 3).
- 4: re-tested — width-ceiling wording changed; new drafters D (default) and
  C (120) (section 4).
- 5: re-tested — depends on rows 1–2; drafter A's reply traced in full
  (section 5).
- 6: re-tested — the check changed, so both comparison diagrams were
  re-measured with the HEAD check (section 6).
- 7: re-tested — SKILL.md Step 4 read at HEAD (section 7).
- 8: re-tested — CHANGELOG changed; versions and entry re-read, metadata test
  re-run (section 8).
- Earlier drawings: all four earlier drafter replies, re-checked with the HEAD
  `align.py` before being replaced, still exit 0 on every block; the three
  fixture replies still trace 35/0/0 and 29/29.
