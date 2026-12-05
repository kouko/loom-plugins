# boxed-DAG follow-ups — acceptance test evidence

Tried on 2026-12-05, in a clean copy of the project at 1d6474f24d2aa83c12c25d6013a2d6679f0f1ecb.

## Setup and environment

- Clean copy: `git worktree add --detach /tmp/boxed-dag-at-1d6474f2 1d6474f24d2aa83c12c25d6013a2d6679f0f1ecb` from the change worktree `/Users/kouko/GitHub/loom-plugins/.claude/worktrees/boxed-dag-followups`; verified `git rev-parse HEAD` = `1d6474f24d2aa83c12c25d6013a2d6679f0f1ecb` and `git status --porcelain` empty in the fresh copy. All commands below ran in `/tmp/boxed-dag-at-1d6474f2` (the fresh copy), except the store grep which also ran against the same tree.
- Branch range under test: `f0415751ce2d8de6f9bc0118ba8b4d63de19f529..1d6474f24d2aa83c12c25d6013a2d6679f0f1ecb` (7 commits: intent 9a169e101, plan 70481af9f + re-pin be70b51a9, fixes f448526b7 / 67d94c4ae / d78d6e974, release 1d6474f24).
- Setup check (docs/metadata change — no install step): the repo's own tooling runs from the clean copy with no extra setup — pytest executes, the memory validator script executes (section 3), and the release-metadata test parses all manifests (section 4). No failure here.
- All pytest runs used `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID` (both leak into nested pytest on this host).
- Package suite command for the record (not rerun here; `finalize-review` executes it and blocks acceptance on failure): `python3 scripts/run_package_tests.py --loom-family`.

## 1. `docs/loom/memory/word-context-for-v-glyphs-lives-in-one-shared-predicate.md` 的差異比對計數敘述與 change 2026-12-04-visualization-boxed-dag-nodes 證據檔記錄的輸入計數一致（或移除該括號計數）；sources 線同時記錄修正 commit（0a193d635）與窄化 commit（1caee2aa7）。

- How I tried it:
  1. Read the memory entry at HEAD: `docs/loom/memory/word-context-for-v-glyphs-lives-in-one-shared-predicate.md`.
  2. Read the recorded runs in `docs/loom/2026-12-04-visualization-boxed-dag-nodes/evidence/acceptance-test-evidence.md` (sed lines 280–290 and 500–515; grep for `N[1-8]|23.input|24.input|differential`).
  3. Verified both cited commits exist and their subjects match their described roles: `git cat-file -t 0a193d635 && git cat-file -t 1caee2aa7 && git log --oneline -1 <each>`.
  4. Grepped the whole tree for the stale claim: `grep -rn '14 here' --include='*.md' .`.
- What came back:
  - Entry line 33 now reads: `differential the fixed scripts against the base over the pinned broken-diagram shapes (8 inputs N1–N8 inside the recorded 23/24-input differential runs here)` — the "(14 here)" claim is gone.
  - Evidence file line 284: `23 inputs through both copies' align.py -` with `N1–N8 are broken diagrams that must still be reported`; evidence file line 508: `a probe outside the repo ran both copies' align.py - over 24 inputs` with the same `N1–N8` set (lines 511–512, table at 529–536). The entry's "8 inputs N1–N8 inside the recorded 23/24-input differential runs" matches both recorded runs exactly.
  - Entry line 6 sources: `fix in commit 0a193d635, narrowed in 1caee2aa7` — both commits exist: `0a193d635 fix(loom-workflow): share one word-context predicate for v/^ standalone checks` (the fix) and `1caee2aa7 fix(loom-workflow): narrow word-context predicate to alphanumerics and underscore` (the narrowing). Roles match the citation.
  - `grep '14 here'` hits only `docs/loom/intent/2026-12-05-boxed-dag-followups.md:14` and `docs/loom/2026-12-05-boxed-dag-followups/plan.md:8,19` — the defect description in this change's own intent/plan, not a live claim. No stale count remains anywhere.
- Evidence: memory entry :6, :33; prior-change evidence :284–288, :508–512, :529–536; `git log` output above.
- Verdict: works.

## 2. `loom-workflow/skills/loom-visualization/references/node-structure.md` 的 width budget 段落加上範圍限定，與 template 12 不再矛盾：40-cell 預設屬於產生器 payload，template 12 的框內樣式在寬度上限內換行到框寬；現有 pin（`test_references.py` 要求該檔含字串 "40" 與 "width budget"）仍通過。

- How I tried it:
  1. Read the width-budget section: `loom-workflow/skills/loom-visualization/references/node-structure.md` lines 36–42.
  2. Read template 12's own scoping sentences: `loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md` lines 35–36 and 43–45.
  3. Ran the pin tests: `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest loom-workflow/tests/loom-visualization/test_references.py -q`.
- What came back:
  - node-structure.md:38–41: `The 40-cell default belongs to generator payloads; template 12's boxed style instead wraps each description at the box's width, within the width ceiling templates/12-task-dependencies.md states.`
  - template 12:35–36: `the 40-cell budget in references/node-structure.md is for generator payloads, not this template`; :43: `The width ceiling is 180 display columns by default.` The two files now say the same thing: 40-cell default = generator payloads; template 12 boxed style = box width within the stated ceiling. No contradiction.
  - Pin source confirmed at `loom-workflow/tests/loom-visualization/test_references.py` (:624–626 region: required strings `"40"`, `"width budget"`; :642–644 region: forbids `docs/loom` citations; plus a `SKILL.md` pointer test). node-structure.md still contains `40` (line 37), `width budget` (lines 36, 41), no `docs/loom` path, and `SKILL.md` (line 42).
  - pytest result: `30 passed in 0.17s`.
- Evidence: node-structure.md :36–42; templates/12-task-dependencies.md :35–36, :43–45; test_references.py pins; pytest output above.
- Verdict: works.

## 3. `docs/loom/memory/` 新增一條目記錄框寬裁量與使用者 2026-12-05 的延後決定，`index.md` 有對應行；該條目在 change store 之外可被檢索到。

- How I tried it:
  1. Read the new entry: `docs/loom/memory/boxed-style-choice-depends-on-drafter-chosen-box-width.md` (exists; frontmatter name/description/type: gotcha/sources present; Why + How to apply sections; records the 2026-12-05 deferral and the 180-column default).
  2. Checked the index line: `grep -n 'boxed-style-choice' docs/loom/memory/index.md` → line 107 carries the entry with its description.
  3. Ran the store validator from the clean copy: the suggested installed path `/Users/kouko/.claude/plugins/cache/loom/loom-workflow/5.31.1/...` does not exist (cache tops out at 5.30.0 — `ls /Users/kouko/.claude/plugins/cache/loom/loom-workflow/`), so I ran the repo's own script at the tested commit: `python3 loom-workflow/skills/loom-memory/scripts/loom_memory.py validate docs/loom/memory`.
  4. Findability grep outside the old change store: `grep -rn 'boxed-style-choice-depends-on-drafter' --include='*.md' . | grep -v 'docs/loom/2026-12-04-'`.
- What came back:
  - Validator: `loom_memory validate: OK — OKF v0.2-compatible Loom memory profile holds.` Per the script's own contract (its module docstring), index.md MUST be exactly what a fresh regeneration produces — drift is a validation failure — so the passing validate also proves the index line is in sync, not hand-edited.
  - Findability hits outside `docs/loom/2026-12-04-*`: `docs/loom/memory/index.md:107`, the entry file itself (`:2`), and `docs/loom/2026-12-05-boxed-dag-followups/plan.md:27` (this change's own plan naming the files it creates — not the merged store the deferral was previously trapped in). The entry is findable outside any change store via the memory index.
- Evidence: entry file :1–38; index.md :107; validator output above; grep output above.
- Verdict: works.

## 4. 完整 package suite 通過；loom-workflow 版號依 repo 規則 bump（patch）、CHANGELOG 加區段、三份 loom-workflow README 與 root README 的版本字串同步。

- How I tried it:
  1. Checked the version string in every manifest: `grep -n '"version"'` on `loom-workflow/.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `plugin.json`, `package.json`.
  2. Checked the READMEs: `grep -n '5\.31\.1' loom-workflow/README.md loom-workflow/README.ja.md loom-workflow/README.zh-TW.md README.md`.
  3. Checked the CHANGELOG section: `sed -n '1,15p' loom-workflow/CHANGELOG.md`.
  4. Ran the release pin test: `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest loom-workflow/tests/scripts/test_release_metadata.py -q`.
  5. Full package suite: not rerun here (per the station's dispatch, Build already ran it green at this HEAD, exit 0); the gating suite run belongs to `finalize-review`. Command for the record: `python3 scripts/run_package_tests.py --loom-family`.
- What came back:
  - All four manifests read `"version": "5.31.1"` (each at :3).
  - READMEs: `loom-workflow/README.md:11`, `loom-workflow/README.ja.md:11`, `loom-workflow/README.zh-TW.md:11` all carry `5.31.1`; root `README.md:18` (plugin table row) and `:136` (version line) both carry `5.31.1`.
  - CHANGELOG opens with `## [5.31.1] — 2026-12-05 — boxed-DAG follow-up fixes: memory-entry count and sources, 40-cell width budget scoped to generator payloads, width-discretion deferral recorded` plus three bullet entries matching the three fixes.
  - pytest result: `15 passed in 0.12s`.
- Evidence: manifests :3 each; README anchors above; CHANGELOG :7–11; pytest output above; suite command above.
- Verdict: works — release metadata synchronized and its pin test passed; the full-suite criterion is covered by the automated test suite, which runs before the change is accepted and blocks it on failure.

## Diff surface (what the change touched, for the data paragraph)

`git log --stat f0415751..HEAD`: new files — intent, plan, the deferral memory entry; modified existing committed content — `docs/loom/memory/word-context-for-v-glyphs-lives-in-one-shared-predicate.md` (count + sources), `loom-workflow/skills/loom-visualization/references/node-structure.md` (width-budget paragraph), `docs/loom/memory/index.md` (+1 generated line), loom-workflow version metadata (5.30.0 → 5.31.1 across manifests/READMEs/CHANGELOG) and `loom-workflow/tests/scripts/test_release_metadata.py` (pin rewrite). Old forms remain readable from git history at base `f0415751ce2d8de6f9bc0118ba8b4d63de19f529`.
