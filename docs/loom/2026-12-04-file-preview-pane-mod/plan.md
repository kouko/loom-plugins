# File links in replies open a side preview — plan
intent: 2026-12-04-file-preview-pane-mod@6cbe907b1
spec: docs/loom/2026-12-04-file-preview-pane-mod/spec.md@2615c07a4
charter: 1.1

## Task DAG
<!-- When a spec requirement changes after this commit, the un-landed
     tasks it touches are replaced and the reason is named in the commit
     message. Landed tasks stay as they are. -->
Wave 1 builds the plugin shell and three pure modules; wave 2 wires them into the mod's hooks.

**W1-01 Plugin scaffold, registration and release metadata**  after: none  acceptance: 3
- Files: `file-preview/.claude-plugin/plugin.json`, `file-preview/hooks/hooks.json`, `.claude-plugin/marketplace.json`, `scripts/run_package_tests.py`, `tests/test_sync_codex_manifests.py`, `file-preview/CHANGELOG.md`, `file-preview/README*.md`, `README.md`
- Test: A3 positive: `tests/test_file_preview_registration.py::test_plugin_listed_and_versions_synchronized`; boundary: `tests/test_sync_codex_manifests.py` Claude-only plugin excluded from Codex eligibility.
- Risk: `test_sync_codex_manifests.py:273-290,396` assume every plugin is Codex-eligible; narrow to declared plugins, preserving existing cases; version 0.1.0 SSOT in plugin.json (agent-decided).

**W1-02 Reply file-reference finder**  after: W1-01  acceptance: 1, 6
- Files: `file-preview/hooks/refs.ts`, `file-preview/tests/refs.unit.ts`, `file-preview/tests/test-file-preview-unit.sh`
- Test: A1 positive: `refs.unit.ts` four-forms-absolute-and-relative; boundary: `refs.unit.ts` dedupe-and-cap-20. A6 positive: `refs.unit.ts` existing-file-kept; negative: `refs.unit.ts` missing-path-yields-no-ref.
- Risk: entry `findFileRefs(text, cwd, stat)` takes stat injected (code-design §6); bare-prose noise bounded by existence filter (REQ-1, REQ-6; agent-decided).

**W1-03 File preview loader**  after: W1-01  acceptance: 4, 7
- Files: `file-preview/hooks/preview.ts`, `file-preview/tests/preview.unit.ts`
- Test: A4 positive: `preview.unit.ts` markdown-classified-markdown; negative: `preview.unit.ts` code-classified-code. A7 positive: `preview.unit.ts` nul-bytes-classified-binary; boundary: `preview.unit.ts` over-cap-truncated-around-line.
- Risk: entry `loadPreview(read, path, line)` returns a tagged result, no drawing; cap 90,000 chars below the engine's 100,000 (REQ-4, REQ-7; agent-decided).

**W1-04 Side-by-side diff builder**  after: W1-01  acceptance: 5
- Files: `file-preview/hooks/diff.ts`, `file-preview/tests/diff.unit.ts`
- Test: A5 positive: `diff.unit.ts` hunks-aligned-left-right; negative: `diff.unit.ts` empty-diff-no-changes; boundary: `diff.unit.ts` no-main-branch-unavailable.
- Risk: entry `loadDiff(run, file, base)` with process runner injected; base B uses merge-base with main (REQ-5; agent-decided).

**W2-01 Link row, preview pane and diff controls**  after: W1-02, W1-03, W1-04  acceptance: 2, 3
- Files: `file-preview/hooks/register.tsx`, `file-preview/types/index.d.ts`, `file-preview/tests/local/pane.test.tsx`
- Test: A2 positive: `pane.test.tsx` press-opens-pane-scrolled-to-line; boundary: `pane.test.tsx` reply-without-files-no-row. A3 positive: `pane.test.tsx` same-flow-terminal-and-desktop; negative: `pane.test.tsx` unknown-surface-draws-nothing-extra.
- Risk: engine tests need the `claude` CLI so they live in `tests/local/`; package suite covers modules via unit tests (REQ-2, REQ-3; agent-decided).

**W3-01 Graduate adversarial probes into the plugin suite**  after: W2-01  acceptance: 1, 4, 7
- Files: `file-preview/tests/probe-refs-cjk-prose.unit.ts`, `file-preview/tests/probe-preview-markdown-nul.unit.ts`, `file-preview/tests/probe-preview-binary-late-nul.unit.ts`, `docs/loom/2026-12-04-file-preview-pane-mod/evidence/probes/`
- Test: A1 positive: `probe-refs-cjk-prose.unit.ts` cjk-paths-linked; boundary: full-width-parens. A4 positive: `probe-preview-markdown-nul.unit.ts`; negative: binary-late-nul. A7 positive: `probe-preview-binary-late-nul.unit.ts`; boundary: nul-past-8000.
- Risk: probes caught defects on this change, so they move unmodified (import paths only) into the suite harness (agent-decided per closing-review probe graduation).

## Simplicity check
- Merge release metadata (old W3-01) into W1-01, editing marketplace.json once — taken
- Drop README-wording test and the unearned acceptance tag on release metadata — taken
- Remove untracked-file-as-all-added under base A, which went beyond the spec — taken

## Questions asked
① — what — 這個檔案預覽 mod 要放在哪裡開發？（新 git repo／dev-mods／loom-plugins）→ loom-plugins
① — what — 回覆裡哪些寫法的檔案路徑要出現可點的預覽連結？→ 都要，最好支援相對路徑
① — what — 預覽需要支援哪些檔案類型？→ 文字檔；markdown 易讀排版；程式支援左右並排 git diff
① — consequence — terminal 單擊只在全螢幕模式有效：A 只支援全螢幕／B 加 /preview 指令 → A
① — what — git diff 比對哪兩個版本（A 未 commit／B branch vs main／C 本次對話 Claude 改的）→ 想要可切換
① — consequence — 比對基準 C 需額外記錄機制，建議延後；放置 a 進 loom-workflow／b 第四個 plugin（需修 PRINCIPLES 三個 plugin 條款）→ A+B，選 b
① — what — 確認 restatement（含做完自動 push 並開等待合併的 PR）→ 是
② — behaviour — 預覽連結列與側邊欄的操作和畫面（含按鈕名稱與提示文字）對嗎？→ 對

## Risks
1. Engine API is Claude Code 2.1.336; `claude plugin validate` and `tsc -p file-preview` must pass; the READMEs and CHANGELOG state the minimum version.
2. Classic-terminal clicks are not handled by design (user-decided A); acceptance testing must run in the fullscreen renderer.
3. Pane-placement and click behaviour can only be exercised by the engine test kit or a live session, not by the package suite.
4. Adversary fix 83a61a107 scans the whole file for NUL (spec Design decision says first 8000 chars; spec left unchanged to keep confirmed-behavior); agent-decided.
5. Known limits after fix: bare `報告（final）.md` splits at brackets; `請看筆記.md` without separator gets no link; disclose at acceptance.
