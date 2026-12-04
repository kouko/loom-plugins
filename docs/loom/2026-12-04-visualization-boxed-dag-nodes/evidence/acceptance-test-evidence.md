# loom-visualization boxed DAG nodes, wide diagrams, prose-pipe fix — acceptance test evidence

Tried on 2026-12-04, in a clean copy of the project at 4ba9d74 (full SHA
4ba9d74f35e16323b3e70b576d2b90cfdc455b5b), made with
`git worktree add --detach <scratch>/at-clean 4ba9d74f3`. The branch base
649849689 was checked out the same way (`<scratch>/at-base`) for before/after
comparisons. Nothing in either copy was edited.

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
- Drawing behaviour was then exercised through fresh drafter agents that read
  only `loom-workflow/skills/loom-visualization/SKILL.md`, the files inside the
  skill it routes to, and the input data — no tests, no change store, no prior
  drawings.

## 1. 一段一般文字中 `|` 正下方是含 `v` 的單字（例如 `run a | b` 下一行 `via ssh`），對齊檢查回報沒有問題；之前能抓到的純 ASCII 斷線，仍然回報錯誤。

- How I tried it: piped eight inputs through
  `python3 loom-workflow/skills/loom-visualization/scripts/align.py -` in the
  HEAD copy and in the base copy.
- What came back:

| # | Input | Base exit | HEAD exit | HEAD output |
|---|---|---|---|---|
| 1 | `run a \| b` / `      via ssh` (v under the pipe) | 1 (`'\|' ends in blank space at display-col 6`) | 0 | `✓ no drift` |
| 2 | `Pick a \| b here` / `       v1 is next` | 1 | 0 | `✓ no drift` |
| 3 | `see ^x` / `    \| y` | 1 | 0 | `✓ no drift` |
| 4 | `Use cmd \| grep foo` / `        verbose output follows` | 1 | 0 | `✓ no drift` |
| 5 | `+--+--+` box with the `\|` shifted one column off its `v` | 1 | 1 | `line 4: col 4: seam kink …`, `line 5: col 3 …` |
| 6 | same box with a blank row between `\|` and `v` | 1 | 1 | `line 4: col 3: '\|' ends in blank space`, `line 6 …` |
| 7 | bare `A` / `\|` / ` v` (arrow drifted right) | 1 | 1 | `line 2: col 2 …`, `line 3: col 3 …` |
| 8 | `A    B` / `\|     \|` / `\|    \|` / `C    D` | 1 | 1 | `line 2: col 6 …`, `line 3: col 5 …` |

  Broken diagrams 5–8 report the same lines and columns at base and HEAD.
- Criterion tests: `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -p no:cacheprovider loom-workflow/tests/loom-visualization/test_ascii_checks.py loom-workflow/tests/loom-visualization/test_templates.py loom-workflow/tests/loom-visualization/test_references.py loom-workflow/tests/loom-visualization/test_adversarial_boxed_dag.py loom-workflow/tests/scripts/test_release_metadata.py`
  → `115 passed in 0.21s` (covers rows 1, 2, 3, 4, 7, 8).

## 2. Skill 提供框內樣式：每個節點一個框，框內第一行是名稱，接一條分隔線，再接最多三行說明；畫出來的圖通過對齊檢查。

- How I tried it: read `templates/12-task-dependencies.md` at HEAD (boxed style
  paragraph and the `raw_orders … fct_orders` boxed example); piped every
  non-Mermaid code block of the template through `align.py -`; and had a fresh
  drafter draw the fixture from the user request
  「每個 model 一個框，框內寫名稱和說明（說明用 Purpose 欄）」.
- What came back: template blocks 1–5 all exit 0 (widest 37, 46, 43, 43, 64).
  The drafter's reply (`acceptance-draft-boxed.md`) uses name / `├──┤` /
  description in every box; 4 code blocks, `align.py` exit 0, 0, 0, 0.
- Evidence: `evidence/acceptance-draft-boxed.md`; template
  `loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md`
  ("Two styles draw the nodes …" and "In the boxed style the name stays on the
  box's first line …").

## 3. Skill 寫明框內樣式與「圖＋表格」樣式各自在什麼條件下使用；使用者明確要求其中一種時，照使用者的要求畫。

- How I tried it: three fresh drafters, same fixture, different user wording.
  - A: asked for boxes with name and description → drew boxed (quoted "When the
    user explicitly asks for either style, follow that request.").
  - B: 「圖裡只要寫 model 名稱就好，每個 model 的說明另外放一張表格」 → drew
    names-only boxes (0 `├` separators in the file), 5 code blocks, then a
    `Model | 說明` table with all 29 Purpose strings verbatim. Edge trace 35/35,
    `align.py` exit 0 ×5.
  - C: no style named, width 120 → drew boxed, quoting the written condition
    ("Use the boxed style when every description fits in three lines … and
    each layer row fits within the width ceiling … after any fan-in split").
- Evidence: `evidence/acceptance-draft-boxed.md`,
  `evidence/acceptance-draft-table.md`, `evidence/acceptance-draft-width120.md`.
- Note from drafter C: because the boxed condition is checked after the split,
  and the split is the drafter's own choice, the condition is close to
  circular for a big fan-in. Recorded as a nit, not a failure.

## 4. 寬圖的寬度上限預設 180 欄，使用者可以改成別的數字；圖在上限內就不拆成多張。

- How I tried it:
  - Default: a synthetic 5-model lineage with long names
    (`evidence/acceptance-draft-small-lineage.md`, made up for this test, not
    from any real project) drawn by a fresh drafter with no width named.
  - User-named: drafter C was told 「我的終端機只有 120 欄寬，圖不要超過 120 欄」.
- What came back:
  - Default: 1 code block, widest 163 columns, `align.py` exit 0; drafter quoted
    "The width ceiling is 180 display columns by default." Under the old
    ~72-column rule this would have been split.
  - User-named: 7 blocks, widest 99, 91, 50, 93, 74, 90, 84 (all ≤ 120);
    drafter quoted "A width the user names in the conversation … replaces the
    default".
  - The fixture drawings split only because one model takes 15 incoming lines,
    which the template's fan-in rule splits regardless.
- Evidence: `evidence/acceptance-draft-small-wide.md`,
  `evidence/acceptance-draft-width120.md`; `grep -rnE '\b72\b'` over the skill
  at HEAD finds 72 only in template 02 (linear steps), which the spec keeps
  narrower on purpose.
- Side observation (drafter of the small lineage): the user's own global
  instructions ask for ASCII diagrams "≲72 cols". The skill's override names
  only "the conversation or the project's instructions", so whether the global
  ≲72 preference replaces 180 in a real session is not settled — raised as an
  open question.

## 5. 用框內樣式重畫匿名化 lineage（29 個 model、35 條邊，說明取自 fixture 的用途欄）：每個 model 都在圖上、每條邊都畫出來、名稱完整、說明不超過三行、最寬一行不超過 180 欄、通過對齊檢查。

- How I tried it: restored the edge tracer from commit 96307f5b5 to a scratch
  directory outside the repo (mirroring its relative depth, with
  `loom-workflow` symlinked to the clean copy), checked its payload
  `fixture-dag.json` equals the fixture (29 models, 35 edges, Purpose strings —
  `nodes match True edges match True`), then ran
  `python3 probes/trace_edges.py <draft>.md fixture-dag.json` and the per-block
  `align.py -` loop on drafter A's reply.
- What came back (drafter A, boxed):
  - `block 1: widest 117, 35 lines, 9 boxes` / `block 2: widest 152` /
    `block 3: widest 174` / `block 4: widest 172`
  - `edges: 35 correct, 0 missing, 0 extra (payload has 35)`
  - `names drawn in full: 29 of 29`
  - description lines: 33 boxes × 1 line (repeated boxes counted each time)
  - all 29 Purpose strings appear verbatim
  - `align.py` exit 0 on all 4 blocks.
- Also traced: drafter C (width 120) 35/0/0, 29/29, bodies ≤ 2 lines, align 0 ×7;
  drafter B (table) 35/0/0, 29/29, align 0 ×5.
- Drafter A's own prose report said "34 edges"; the tracer counts 35 and the
  reply text itself says 15 incoming lines split 4 + 3 + 3 + 5. The miscount
  was in the drafter's note to me, not in the user-facing reply.

## 6. 自動排版產生器與手畫範例兩種做法都在同一份匿名化 lineage 上試過，比較結果（邊是否正確、寬度、是否通過對齊檢查）記錄在 repo 裡；Skill 採用的做法與比較結果一致。

- How I tried it: read `comparison.md`; re-ran the tracer and `align.py` on
  `evidence/generated.md` and `evidence/hand-drawn.md`; checked the repo for
  the spike generator.
- What came back: generated — `block 1: widest 178, 198 lines, 29 boxes, 240
  turns`, 35/0/0, 29/29, align 0. Hand-drawn — 5 blocks widest 101/145/99/83/172,
  35/0/0, 29/29, align 0 ×5. Both match the comparison table exactly.
  `git ls-files | grep -iE 'gen_dag|trace_edges'` → nothing; template 12 still
  says "No generator covers a join" and teaches hand drawing, matching the
  recorded winner. `gen_flow.py` remains, but it predates this change and does
  not draw joins.
- Evidence: `docs/loom/2026-12-04-visualization-boxed-dag-nodes/comparison.md`
  ("Winner: the hand-drawn template"); spike removed after commit 9a2a5317a.

## 7. Skill 列出對齊檢查會跑的項目時，包含純 ASCII 連線檢查，並寫明表格與圖之間要空一行。

- How I tried it: read SKILL.md Step 4 at HEAD.
- What came back: "… node structure (`scripts/checks_nodes.py`) and the
  plain-ASCII connector check (`scripts/checks_ascii.py`). Separate a table
  from a diagram with a blank line, because a block holding a connector is
  checked whole." (`loom-workflow/skills/loom-visualization/SKILL.md:163-166`).
  `test_references.py` in the criterion run passed.

## 8. 完整套件測試通過；loom-workflow 版號、CHANGELOG 與 README 版號同步更新。

- How I tried it: grepped versions; ran the release-metadata test.
- What came back: `5.30.0` in `.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json`, `plugin.json`, `package.json`, the three
  loom-workflow READMEs and both root README spots (table row line 18,
  section line 136); `loom-workflow/CHANGELOG.md` has
  `## [5.30.0] — 2026-12-04 — loom-visualization boxed DAG nodes, …`.
  `loom-workflow/tests/scripts/test_release_metadata.py` passed in the 115-test
  criterion run.
- Full suite: not run here by design. It is run by finalize-review, which
  refuses the attestation on failure. Command:
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

## Notes on the evidence copies

- The `acceptance-draft-*.md` files are the drafters' replies copied unedited,
  except that two links pointing into my local scratch directory were rewritten
  to repo-relative links (`acceptance-draft-table.md` line 1,
  `acceptance-draft-small-wide.md` line 25).
- The drafters placed glyphs with throwaway helper scripts outside the repo;
  only the skill's `align.py` judged the result. Those scripts are not
  committed.
- Ambiguities all three fixture drafters reported: the A2 Purpose text
  "reads A1 and A3" uses fixture codes the drawing never defines, and "copied
  as given" keeps them; nothing says how to group a fan-in split; boxes may
  grow very wide just so a straight line can reach them.
