# loom-visualization boxed DAG nodes, wide diagrams, prose-pipe fix — acceptance test evidence

Tried on 2026-12-05, in clean copies of the project at
1caee2aa78f4cec80e8d3cea7f7c1c283c0923e5 (`<scratch>/at-clean`, the commit
under test) and 0dd3fe8715d002e58e6a58ca415e1b4f4f76bf0e (`<scratch>/at-prev`,
the pre-fix comparison), both made with `git worktree add --detach`, both
unedited, both removed after the run. The sections below are kept as history:
sections 1–8 were captured at bb2084d55; "Re-run on 2026-12-04, at bb2084d" and
"Re-run on 2026-12-05, at 0dd3fe871…" carry those runs' measurements; the
final section "Re-run on 2026-12-05, at 1caee2aa7…" carries every measurement
of the current run and is what its re-tested rows cite. Nothing in any copy
was edited.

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

## Re-run on 2026-12-05, at 0dd3fe8715d002e58e6a58ca415e1b4f4f76bf0e

Earlier run: bb2084d55, all 8 rows `works`. Why this re-run exists: an external
audit (Finding 1) found that prose pipes over `v_value`, `vvverbose` and `中v`
were still flagged at bb2084d55; the user decided to fix before merge. Finding 2
(a style-choice discretion on box width) was recorded as a follow-up by user
decision and is not re-tested as a defect.

Fix range bb2084d55..0dd3fe871 touches four product files:

- `loom-workflow/skills/loom-visualization/scripts/checks_ascii.py` —
  `_standalone` now steps over a run of `v`/`^` neighbours and asks the shared
  predicate about the glyph that ends the run; neighbours are read char-adjacent
  over the raw string instead of by display column.
- `loom-workflow/skills/loom-visualization/scripts/glyphs.py` — new
  `is_word_char`: `ch.isalnum() or ch == "_" or not ch.isascii()`.
- `loom-workflow/tests/loom-visualization/test_ascii_checks.py` — three new
  asserts in `test_prose_pipe_over_v_word_no_issue`.
- `loom-workflow/CHANGELOG.md` — one clause added to the 5.30.0 prose-pipe bullet.

Plus `docs/loom/memory/word-context-for-v-glyphs-lives-in-one-shared-predicate.md`,
`docs/loom/memory/index.md` and the change store. No SKILL.md, template,
reference, width, kink, node or table check file changed:
`git diff --stat bb2084d55..0dd3fe871 -- loom-workflow/skills loom-workflow/tests
loom-workflow/CHANGELOG.md` lists only the four files above.

Differential method for every row below: a probe script kept outside the repo ran
each copy's `align.py` over the same input and compared the exit code plus every
`line …` message. Copies: `<scratch>/at-clean` (0dd3fe871) and `<scratch>/at-prev`
(bb2084d55). Both were created with `git worktree add --detach` and neither was
edited; the tracer scratch (`<scratch>/trace`, mirroring the tracer's relative
depth with `loom-workflow` symlinked to the clean copy) was likewise outside the
repo. The two comparison worktrees were removed after the run; the tracer scratch
and the probe scripts are outside the repo and not committed.

### Setup (repeated on every run)

- Commands: `claude plugin validate loom-workflow`, `claude plugin validate .`,
  `json.load` on the four loom-workflow manifests.
- What came back: `✔ Validation passed with warnings` for both; the single warning
  is the unquoted `${CLAUDE_PLUGIN_ROOT}` in a PostToolUse hook command, in a hook
  this change does not touch. All four manifests parse and read `5.30.0`.
- The README's install path (`claude plugin marketplace add …` / `claude plugin
  install loom-workflow@loom`) was not run against the user's real Claude Code
  profile, as in the earlier run.

### 1: re-tested

- How I tried it: 23 inputs through both copies' `align.py -`. P1–P11 are prose
  that must report nothing (P5–P7 are the audit's three counter-examples, the
  literals the fix pins); N1–N8 are broken diagrams that must still be reported
  (N1–N4 are the pinned literals of `test_ascii_broken_pipe_flagged_with_line_col`,
  N5–N8 are equivalents of the earlier run's inputs 5–8 and 12); M1–M4 mix
  box-drawing glyphs with ASCII connectors.

  | # | Input | prev | clean | Note |
  |---|---|---|---|---|
  | P1 | `run a \| b` / `      via ssh` | 0 | 0 | ✓ no drift |
  | P2 | `Pick a \| b here` / `       v1 is next` | 0 | 0 | ✓ no drift |
  | P3 | `see ^x` / `    \| y` | 0 | 0 | ✓ no drift |
  | P4 | `Use cmd \| grep foo` / `        verbose output follows` | 0 | 0 | ✓ no drift |
  | P5 | `x \| y` / `  v_value` | **1** | **0** | prev: `line 1: col 2 … '\|' ends in blank space` |
  | P6 | `x \| y` / `  vvverbose` | **1** | **0** | prev: `line 1: col 2 …`, `line 2: col 3 … 'v' has no \| or + directly above` |
  | P7 | `x   \| y` / `  中v` | **1** | **0** | prev: `line 1: col 4 … '\|' ends in blank space` |
  | P8 | box, stem `\|`, `    via ssh` | 0 | 0 | ✓ no drift |
  | P9 | `    via ssh`, stem `\|`, box top | 0 | 0 | ✓ no drift |
  | P10 | box, stem `\|`, `   2^8 hosts` | 0 | 0 | ✓ no drift |
  | P11 | `A` / `\|B` / `v^` / `C\|` / ` D` | 0 | 0 | ✓ no drift (adjacent arrowheads) |
  | N1 | `A --+` / `      \|` / `   \|` / ` B -+` | 1 | 1 | identical: (1,4), (2,6), (3,3), (4,4) |
  | N2 | `X ---+` / `     \|` / `Y ----+--> Z` | 1 | 1 | identical: `line 2: col 5 … lands on a horizontal` |
  | N3 | `X ---+` / `     \|` / `Y-+-> Z` | 1 | 1 | identical: `line 2: col 5 … ends in blank space` |
  | N4 | `A    B` / `\|     \|` / `\|    \|` / `C    D` | 1 | 1 | identical: `line 2: col 6`, `line 3: col 5` |
  | N5 | bare `A` / `\|` / ` v` | 1 | 1 | identical: `line 2: col 0`, `line 3: col 1` |
  | N6 | `+--+--+` box, blank row between `\|` and `v` | 1 | 1 | identical: 5 issues incl. `line 4: col 3 … ends in blank space` |
  | N7 | box, stem `\|`, blank row, `    deploy` | 1 | 1 | identical: `line 4: col 4 … ends in blank space` |
  | N8 | box, stem `\|`, `  v` one column off | 1 | 1 | identical: `line 4: col 4`, `line 5: col 2` |
  | M1 | box-drawing DAG, ASCII stem and `v`, everything aligned | 1 | 1 | identical (my stubs are deliberately short) |
  | M2 | box-drawing box, ASCII `\|`, `─v─` seam line | 1 | 1 | identical messages |
  | M3 | box-drawing box, ASCII `\|`, `│v│` seam line | 1 | 1 | identical messages |
  | M4 | CJK labels, ASCII join and `v` | 1 | 1 | identical messages |

  The three counter-examples are the fix: each was flagged at bb2084d55 and
  reports nothing at 0dd3fe871. Every broken diagram reports byte-identical
  messages and the same exit code in both copies.
- Whole-repo sweep: a probe script outside the repo extracted every fenced
  code block of 34 markdown files that carry diagrams (all 13 templates,
  SKILL.md, the 9 references, `comparison.md`, the 5 evidence drawings and the
  lineage fixture) and ran both copies' `align.py` over each block.
  `blocks checked: 69, verdict differences: 0` — no committed diagram changes
  verdict, and no committed block contains an ASCII `v`/`^` adjacent to a
  non-ASCII character.
- Criterion tests: `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run
  --isolated --with-requirements requirements-package-tests.lock python -m pytest
  -q -p no:cacheprovider loom-workflow/tests/loom-visualization/test_ascii_checks.py
  loom-workflow/tests/loom-visualization/test_templates.py
  loom-workflow/tests/loom-visualization/test_references.py
  loom-workflow/tests/loom-visualization/test_adversarial_boxed_dag.py
  loom-workflow/tests/scripts/test_release_metadata.py` → `115 passed in 0.28s`.
- Whole skill test folder (the criterion's own tests, not the package suite):
  same command with `loom-workflow/tests/loom-visualization/` →
  `281 passed, 5 skipped in 1.81s`.

### 2: re-tested

- How I tried it: `git diff --stat bb2084d55..0dd3fe871` confirms no template or
  SKILL.md text changed, so the boxed style's written form and the earlier
  drafter's drawing stand as captured; every fenced block of
  `templates/12-task-dependencies.md` and of `evidence/acceptance-draft-boxed.md`
  was re-measured with the fixed check.
- What came back: template 12 blocks all exit 0; drafter A's reply
  `block 1: rc=0 widest=108` / `block 2: rc=0 widest=145` / `block 3: rc=0
  widest=100` / `block 4: rc=0 widest=78` / `block 5: rc=0 widest=172`, 0 issues
  each. The tracer still reports name / separator / description boxes with
  `body_lines` 1–2.

### 3: carried over

- Reason checked against the fix: the row is about which style the skill's written
  condition chooses and whether an explicit user request wins. The fix changed no
  SKILL.md, template or reference text, and the three drafter replies are the
  committed files this run re-measured (all blocks exit 0), so nothing the row
  rests on moved.

### 4: carried over

- Reason checked against the fix: the row is about the 180-column ceiling, a
  user-named replacement and not splitting inside the ceiling. `width.py`, the
  width-ceiling wording and the generator are untouched by the fix; the two
  drawings behind the row were re-measured with the fixed check and keep their
  recorded widths (`acceptance-draft-small-wide.md` block 1 widest 158,
  `acceptance-draft-width120.md` blocks 104/96/102/94/102/107, all exit 0).

### 5: re-tested

- How I tried it: restored `trace_edges.py` from commit 96307f5b5 into a scratch
  copy outside the repo (its relative depth mirrored, `loom-workflow` symlinked to
  the clean copy), then ran
  `python3 probes/trace_edges.py <draft>.md fixture-dag.json` on
  `evidence/acceptance-draft-boxed.md` and `evidence/acceptance-draft-width120.md`,
  the per-block `align.py -` loop, a `body_lines` read per box, and a verbatim
  check of every payload Purpose string against the drawing.
- What came back (drafter A, boxed): `block 1: widest 108` … `block 5: widest 172`,
  `edges: 35 correct, 0 missing, 0 extra (payload has 35)`,
  `names drawn in full: 29 of 29`, every box `body_lines` 1 or 2, `align.py`
  exit 0 on all 5 blocks. Purposes: `29 checked, 28 on one line verbatim, 1 present
  but wrapped ("population: any module under contract this month"), 0 missing`.
  Drafter C (width 120): same 35/0/0 and 29/29, widest 104/96/102/94/102/107,
  align 0 ×6, same single wrap.
- Identical to the earlier run's numbers, so the changed check neither hid nor
  invented an edge.

### 6: re-tested

- How I tried it: re-ran the tracer and both copies' `align.py` on
  `evidence/generated.md` and `evidence/hand-drawn.md`, then re-read
  `comparison.md` and checked the repo for the spike generator.
- What came back: generated — `block 1: widest 178, 198 lines, 29 boxes, 240
  turns`, 35/0/0, 29/29, align exit 0. Hand-drawn — 5 blocks widest
  101/145/99/83/172, 35/0/0, 29/29, align 0 ×5. Both match the comparison table
  (`Edges correct / missing / extra (of 35)`: 35/0/0 both; `Widest line (display
  columns, ceiling 180)`: 178 vs 172). `git ls-files | grep -iE 'gen_dag|trace_edges'`
  → nothing; template 12 still teaches hand drawing, matching the recorded winner.
- Evidence: `docs/loom/2026-12-04-visualization-boxed-dag-nodes/comparison.md`
  ("Winner: the hand-drawn template").

### 7: carried over

- Reason checked against the fix: the row is about what SKILL.md Step 4 lists.
  SKILL.md is byte-identical between bb2084d55 and 0dd3fe871, so the listed
  items — including the plain-ASCII connector check and the blank-line rule —
  are unchanged; `test_references.py` passed in the criterion run.

### 8: re-tested

- How I tried it: grepped the version string in the four loom-workflow manifests,
  the three loom-workflow READMEs and both root-README spots; read the 5.30.0
  CHANGELOG section; ran `loom-workflow/tests/scripts/test_release_metadata.py`.
- What came back: `5.30.0` in `.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json`, `plugin.json`, `package.json`; `README.md:11`,
  `README.ja.md:11`, `README.zh-TW.md:11`; root `README.md:18` (table row) and
  `README.md:136` (section). `loom-workflow/CHANGELOG.md:7` carries
  `## [5.30.0] — 2026-12-04 — loom-visualization boxed DAG nodes, 180-column DAG
  ceiling, prose-pipe fix`, and the prose-pipe bullet now reads "… no longer reads
  a `v` or `^` inside a word as a connector — word context now includes `_` and
  full-width characters, and adjacent arrows are not read as a word — …". The
  metadata test passed inside the 115-test criterion run.
- Full suite: not run here by design. It is run by finalize-review, which refuses
  the attestation on failure. Command:
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements
  requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

### New observation from this run (finding, severity nit)

The new predicate counts every non-ASCII character as word content, so a box-drawing
glyph beside an ASCII `v`/`^` makes that glyph read as a letter — the opposite of
what `glyphs.py`'s own docstring states ("spaces, box-drawing glyphs and other
punctuation are not, so a real arrow keeps its stem (`─v─`, `│v│`, `└─┬` stay
arrows)"). Probe output, same input through both copies:

```
--- clean (0dd3fe871)                     --- prev (bb2084d55)
mixed: rc=1, 3 issue(s)                   mixed: rc=1, 2 issue(s)
  line 4: col 4: '|' has no | + v ^         (absent)
         directly above or below
  line 6: col 6: '+' joins only one …       line 6: col 6: '+' joins only one …
  line 7: col 5: '|' lands on a horizontal  line 7: col 5: '|' lands on a horizontal
```

Input (the ASCII `|` stem is correct in both copies; only the seam line's glyphs
are flanked):

```
┌───────┐
│  src  │
└───┬───┘
    |
   ─v─
A ----+
     |
  B -+--> C
```

`is_word_char` returns True for `─`, `│`, `└`, `┬` and `▼`, False for space, `-`
and `.`. Scope of the harm: no committed diagram contains an ASCII `v`/`^` next to
a non-ASCII character (sweep above), all 281 skill tests pass, and the pattern
needs a region that mixes box-drawing glyphs with ASCII connectors — so no
Acceptance line is affected. It also means the memory entry's closing claim
("`─v─`, `│v│`, adjacent `vv` fan-out stay clean") does not hold for the first two
shapes as written. Either exclude box-drawing and arrow glyphs from `is_word_char`
or correct the two docstrings.

## Re-run on 2026-12-05, at 1caee2aa78f4cec80e8d3cea7f7c1c283c0923e5

Previous run: 0dd3fe871, all 8 rows `works`. Why this re-run exists: the previous
run recorded one nit against its own fix — `glyphs.is_word_char` counted every
non-ASCII character as word content, so a box-drawing glyph beside an ASCII
`v`/`^` made that glyph read as a letter, contradicting `glyphs.py`'s own
docstring (─v─/│v│/└─┬ stay arrows). Commit 1caee2aa7 narrowed the predicate to
`ch.isalnum() or ch == "_"` (CJK and full-width word characters are alphanumerics;
box-drawing glyphs and arrows are not), corrected the docstring, the CHANGELOG
bullet and the memory entry, and pinned the region with the new test
`test_ascii_v_on_box_drawing_run_keeps_its_stem`. No finding of severity
important or worse was dismissed for this run.

Fix range 0dd3fe871..1caee2aa7 holds two commits: 76ee03e57 (docs only — the
previous run's report and evidence) and 1caee2aa7 (the fix; five files:
`scripts/glyphs.py`, `tests/loom-visualization/test_ascii_checks.py`,
`loom-workflow/CHANGELOG.md`, the memory entry and its index).
`git diff --name-only 0dd3fe871..1caee2aa7` lists no SKILL.md, template,
reference, `comparison.md`, `width.py`, `align.py` or `checks_*` file (grep over
the name list → 0 matches): the check's seam, kink, node, table and width logic
is byte-identical to the run that passed all 8 rows, and the only product change
is the shared word-content predicate.

Copies: `<scratch>/at-clean` (1caee2aa7) and `<scratch>/at-prev` (0dd3fe871),
both `git worktree add --detach`, unedited, removed after the run. Probe scripts
(`differential.py`, `sweep.py`, `widths.py`) live in `<scratch>` outside both
copies; the edge tracer was restored from 96307f5b5 (dropped from the store in
4ba9d74f3) into `<scratch>/trace` mirroring its relative depth, `loom-workflow`
symlinked to at-clean. Every run used
`env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID`.

### Setup (repeated on every run)

- Commands: `claude plugin validate loom-workflow`, `claude plugin validate .`,
  `json.load` on the four loom-workflow manifests (all in at-clean).
- What came back: `✔ Validation passed with warnings` for both; the single warning
  is the unquoted `${CLAUDE_PLUGIN_ROOT}` in a PostToolUse hook command, in a hook
  this change does not touch. All four manifests parse and read `5.30.0`.

### 1: re-tested (full)

- How I tried it: a probe outside the repo ran both copies' `align.py -` over 24
  inputs: P1–P11 prose that must report nothing (P5–P7 the audit's three
  counter-examples, the literals the fix pins; P1 the intent's own `run a | b` /
  `via ssh`), N1–N8 broken diagrams that must still be reported (N1–N4 the pinned
  literals of `test_ascii_broken_pipe_flagged_with_line_col`; N5–N8 equivalents of
  the earlier runs' broken inputs), M1–M5 box-drawing/ASCII mixed regions where
  the fix acts.

  | # | Input | prev | clean | Note |
  |---|---|---|---|---|
  | P1 | `run a \| b` / `      via ssh` | 0 | 0 | identical, clean |
  | P2 | `Pick a \| b here` / `       v1 is next` | 0 | 0 | identical, clean |
  | P3 | `see ^x` / `    \| y` | 0 | 0 | identical, clean |
  | P4 | `Use cmd \| grep foo` / `        verbose output follows` | 0 | 0 | identical, clean |
  | P5 | `x \| y` / `  v_value` | 0 | 0 | identical, clean — counter-example 1, not regressed |
  | P6 | `x \| y` / `  vvverbose` | 0 | 0 | identical, clean — counter-example 2, not regressed |
  | P7 | `x   \| y` / `  中v` | 0 | 0 | identical, clean — counter-example 3, not regressed |
  | P8 | box, stem `\|`, `    via ssh` | 0 | 0 | identical, clean |
  | P9 | `    via ssh`, stem `\|`, box top | 0 | 0 | identical, clean |
  | P10 | box, stem `\|`, `   2^8 hosts` | 0 | 0 | identical, clean |
  | P11 | `A` / `\|B` / `v^` / `C\|` / ` D` | 0 | 0 | identical, clean (adjacent arrowheads) |
  | N1 | `A --+` / `      \|` / `   \|` / ` B -+` | 1 | 1 | identical: (1,4), (2,6), (3,3), (4,4) |
  | N2 | `X ---+` / `     \|` / `Y ----+--> Z` | 1 | 1 | identical: `line 2: col 5 … lands on a horizontal` |
  | N3 | `X ---+` / `     \|` / `Y-+-> Z` | 1 | 1 | identical: `line 2: col 5 … ends in blank space` |
  | N4 | `A    B` / `\|     \|` / `\|    \|` / `C    D` | 1 | 1 | identical: `line 2: col 6`, `line 3: col 5` |
  | N5 | bare `A` / `\|` / ` v` | 1 | 1 | identical: `line 2: col 0`, `line 3: col 1` |
  | N6 | box, stem `\|`, blank row, `  v` | 1 | 1 | identical: `line 4: col 2`, `line 6: col 2` |
  | N7 | box, stem `\|`, blank row, `    deploy` | 1 | 1 | identical: `line 4: col 4 … ends in blank space` |
  | N8 | box, stem `\|`, `  v` one column off | 1 | 1 | identical: `line 4: col 4`, `line 5: col 2` |
  | M1 | the new test's region: `┌───────┐` / `│  src  │` / `└───┬───┘` / `    \|` / `   ─v─` | **1** | **0** | prev: the spurious `line 4: col 4: '\|' has no \| + v ^ directly above or below`; clean: no issue — the nit's region, closed |
  | M2 | same region with `v` one column off (`  ─v──`) | 1 | 1 | both flag; clean adds the true drift (`line 5: col 3: 'v' has no \| or + directly above`) — the new test's drift guard holds |
  | M3 | the nit's recorded input (M1 region + `A ----+` / `     \|` / `  B -+--> C`) | 1 | 1 | prev: 3 issues incl. the spurious one; clean: the 2 genuine ones only (`line 6: col 6`, `line 7: col 5`) |
  | M4 | CJK-label DAG, ASCII join and `v` (pinned literal of `test_ascii_aligned_dag_no_drift`) | 0 | 0 | identical, clean |
  | M5 | probe: `└─┬─┘` seam running `│` / `v` / `▼`, the arrowhead landing on nothing | 1 | 1 | identical messages (`line 5: col 2: 'v' has no \| or + directly above`) — see observation below |

  The three counter-examples are clean in both copies — the previous fix did not
  regress. Every broken diagram reports byte-identical messages and exit codes.
  The mixed region the fix targets changes exactly as claimed: clean now, flagged
  with the one spurious issue before; the true drift (M2) and the genuine stub
  issues (M3) are still reported.
- Whole-repo sweep: a probe extracted every fenced block of 364 markdown files
  (the whole skill folder, this change's store, the 2026-12-03 DAG-drawing store,
  `docs/loom/memory` and the intent) and ran both copies' `align.py` over each:
  `blocks checked: 101, verdict differences: 0` on exit codes, and exactly one
  message-level difference — `evidence/acceptance-test-evidence.md` block 2, this
  file's own record of the nit's probe input (exit code unchanged 1 → 1; the
  spurious issue gone, the two genuine ones kept). No committed diagram changes
  verdict. Four blocks are flagged in the clean copy, identically in both copies:
  the two evidence-file probe records (deliberately broken/mixed inputs) and two
  template code/example texts (`templates/02-linear-steps.md` block 4, a shell
  recipe the check reads literally; `templates/06-actor-sequence.md` block 2, a
  sequence-diagram example) — none of them a DAG diagram any Acceptance line
  rests on, and none changed by the fix.
- Criterion tests: `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run
  --isolated --with-requirements requirements-package-tests.lock python -m pytest
  -q -p no:cacheprovider loom-workflow/tests/loom-visualization/test_ascii_checks.py
  loom-workflow/tests/loom-visualization/test_templates.py
  loom-workflow/tests/loom-visualization/test_references.py
  loom-workflow/tests/loom-visualization/test_adversarial_boxed_dag.py
  loom-workflow/tests/scripts/test_release_metadata.py` → `116 passed in 0.30s`
  (the previous round's 115 plus the new box-drawing pin).
- Whole skill test folder (the criterion's own tests, not the package suite):
  same command with `loom-workflow/tests/loom-visualization/` →
  `282 passed, 5 skipped in 2.14s` (previous round 281 plus the new pin).

### 2: re-tested (focused confirmation)

- How I tried it: the fix touches no template or SKILL.md text, so the written
  style stands as captured; every fenced block of
  `templates/12-task-dependencies.md` and of `evidence/acceptance-draft-boxed.md`
  was re-measured with the fixed check, and the tracer re-run on the drawing.
- What came back: template 12 — 6 blocks, all `rc=0`, widest 37/46/43/43/64/45.
  Drafter A's reply — `block 1: rc=0 widest=108`, `block 2: rc=0 widest=145`,
  `block 3: rc=0 widest=100`, `block 4: rc=0 widest=78`, `block 5: rc=0
  widest=172`; tracer: every box name/separator/description with `body_lines`
  1–2, `edges: 35 correct, 0 missing, 0 extra`, `names drawn in full: 29 of 29`,
  exit 0. The boxed structure (name first line, separator, at most three
  description lines) is pinned by `test_templates.py` and `test_references.py`,
  which passed in the criterion run.

### 3: carried over

- Reason checked against the fix: the row is about which style the skill's written
  condition chooses and whether an explicit user request wins. The fix range
  touches no SKILL.md, template or reference file, and the three drafter replies
  were re-measured with the fixed check — every block exits 0 (boxed 5 blocks
  widest 108/145/100/78/172; table 4 blocks widest 101/145/167/172; width-120 6
  blocks widest 104/96/102/94/102/107) — so nothing the row rests on moved.

### 4: carried over

- Reason checked against the fix: the row is about the 180-column ceiling, a
  user-named replacement and not splitting inside the ceiling. No width file,
  ceiling wording or generator is in the fix range; the two drawings behind the
  row were re-measured with the fixed check and keep their recorded widths and
  verdicts (`acceptance-draft-small-wide.md` block 1 `rc=0 widest=158`;
  `acceptance-draft-width120.md` 6 blocks `rc=0`, widest 104/96/102/94/102/107).

### 5: re-tested (focused confirmation)

- How I tried it: the drawing files are byte-identical to what the previous run
  verified verbatim (they are not in the fix range), so this run re-traced the
  committed drawing and re-judged every block: the restored tracer on
  `evidence/acceptance-draft-boxed.md` against `evidence/fixture-dag.json`, the
  per-block `align.py -` loop, and a `body_lines` read.
- What came back: `edges: 35 correct, 0 missing, 0 extra (payload has 35)`,
  `names drawn in full: 29 of 29`, every box `body_lines` 1 or 2, widths
  108/145/100/78/172 (all ≤ 180), `align.py` exit 0 on all 5 blocks, tracer
  exit 0 — identical to the previous run's numbers. The verbatim-Purpose check
  (28 verbatim, 1 wrapped over two lines, 0 missing) stands because the drawing
  text did not change.

### 6: carried over

- Reason checked against the fix: the row is about the recorded comparison and
  the style the skill adopts. `comparison.md`, both comparison drawings and the
  skill's text are not in the fix range; both drawings were re-measured with the
  fixed check and re-traced: generated — `block 1: rc=0 widest=178`, tracer
  `35/0/0`, `29/29`, exit 0; hand-drawn — 5 blocks `rc=0`, widest
  101/145/99/83/172, tracer `35/0/0`, `29/29`, exit 0 — matching the comparison
  table (178 vs 172, 35/0/0 both). `git ls-files | grep -icE 'gen_dag|trace_edges'`
  → 0; template 12 still teaches hand drawing, matching the recorded winner.

### 7: carried over

- Reason checked against the fix: the row is about what SKILL.md Step 4 lists.
  SKILL.md is not in the fix range (byte-identical between 0dd3fe871 and
  1caee2aa7), so the listed items — including the plain-ASCII connector check
  and the blank-line rule — are unchanged; `test_references.py` passed in the
  criterion run.

### 8: re-tested (focused confirmation)

- How I tried it: grepped the version string in the four loom-workflow manifests,
  the three loom-workflow READMEs and both root-README spots; read the 5.30.0
  CHANGELOG section; ran the release-metadata test.
- What came back: `5.30.0` in `.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json`, `plugin.json`, `package.json`; `README.md:11`,
  `README.ja.md:11`, `README.zh-TW.md:11`; root `README.md:18` (table row) and
  `README.md:136` (section). `loom-workflow/CHANGELOG.md:7` carries
  `## [5.30.0] — 2026-12-04 — loom-visualization boxed DAG nodes, 180-column DAG
  ceiling, prose-pipe fix`; the prose-pipe bullet (line 11) now reads "… word
  context now includes `_` and CJK/full-width word characters (alphanumerics;
  box-drawing glyphs and arrows are not word content) …". The fix corrects the
  unreleased 5.30.0 entry's wording instead of bumping — no version moved, and
  `test_release_metadata.py` passed inside the 116-test criterion run.
- Full suite: not run here by design. It is run by finalize-review, which refuses
  the attestation on failure. Command:
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements
  requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

### New observations from this run

- No new defect. The nit is confirmed closed on both the pinned region (M1) and
  the recorded input (M3), and the only committed block whose output changed is
  the evidence file's own record of that probe — the fix acting as recorded.
- M5 note: the word-context predicate is consulted only for same-line neighbours
  (`checks_ascii.py:124`, its single caller), so a vertical seam reading (`│`
  above `v`) is untouched by the fix — M5 flags identically in both copies, and
  seam shapes of this class were flagged identically at bb2084d55 in the previous
  run's M2/M3 probes ("my stubs are deliberately short"). Recorded so the next
  reader does not mistake it for fix fallout; it is not an Acceptance line's
  surface.
- The scratch copies were removed after the run; the probe scripts and the tracer
  mirror stay in `<scratch>` outside the repo and are not committed.
