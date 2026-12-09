# Document the herdr hyperlink setting for file-preview — plan
intent: 2026-12-07-file-preview-paths-clickable-in-herdr@417cd4daf
charter: 1.1

## Current State Evidence
- Forward: file-preview/hooks/register.tsx:167 draws reply paths as Markdown links answered by onLinkPress; Claude Code decides OSC 8 support itself.
- Reverse: Claude Code 2.1.337 supportsHyperlink checks FORCE_HYPERLINK, then TERM_PROGRAM (iTerm.app, WezTerm, vscode, ghostty); herdr is absent, so links fall back to text.
- Error: in herdr, links draw as "label (url)" and a plain click on the label never raises the mod's press (user screenshot 2026-12-07).
- Data: user test 2026-12-07: `FORCE_HYPERLINK=1 claude` in herdr opened the pane on click and dropped the URL suffix.
- Boundary: file-preview/README.md:22 Requirements section; tests/test_file_preview_registration.py pins version 0.2.0.

## Task DAG
One wave: a docs-and-release task; no plugin code changes.

**W1-01 README herdr setting section and 0.2.1 release**  after: none  acceptance: 1, 2, 3
- Files: `file-preview/README.md`, `file-preview/README.ja.md`, `file-preview/README.zh-TW.md`, `file-preview/CHANGELOG.md`, `file-preview/.claude-plugin/plugin.json`, `README.md`, `tests/test_file_preview_registration.py`
- Test: A1 positive: three-readmes-name-force-hyperlink; boundary: section-under-requirements. A2 positive: snippet-sets-in-herdr; negative: snippet-unset-elsewhere. A3 positive: pin-test-0.2.1; boundary: changelog-top-entry-0.2.1.
- Risk: patch bump 0.2.1 via SSOT plus sync script; snippet checked by sourcing it under two TERM_PROGRAM values; existing pin test rewritten, coverage preserved (agent-decided).

## Simplicity check
- Document one terminal (herdr) instead of listing every unrecognized terminal — taken
- Skip the release bump and ship docs only — declined: installed copies update only on a version change
- Drop marketplace.json from Files (its entry carries no version) — taken
- Drop the no-code-changed test; the diff shows it — taken

## Questions asked
① — what — 你點藍色路徑時，是在哪個介面？（answer: herdr 終端）
① — consequence — A 裝好就能用（做不到就停下回報）或 B 接受一次性環境變數設定？（answer: 先試試看 A）
① — done — 確認驗收條件並授權審查通過後自動開 PR？（answer: 先試試看 A 好嗎）
① — consequence — A 做不到；1 只改你的設定／2 再加 README 說明／3 只限 herdr？（answer: 2 搭配 3）

## Risks
1. user-decided — plugin-only fix impossible; document a herdr-only FORCE_HYPERLINK setting instead (kouko 2026-12-07, "2 搭配 3").
2. FORCE_HYPERLINK also makes other CLIs emit OSC 8 in herdr; herdr swallows it, so no visible side effect was observed.
