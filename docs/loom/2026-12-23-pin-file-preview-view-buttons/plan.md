# Keep the preview's view buttons in place while scrolling — plan
intent: 2026-12-23-pin-file-preview-view-buttons@836aeb830
spec: docs/loom/2026-12-23-pin-file-preview-view-buttons/spec.md@cf1908709
charter: 1.1

## Task DAG

### Wave 1 — behaviour and release

**W1-01 Scroll only the view below the buttons, and release 0.2.4**  after: none  acceptance: 1, 2, 3
- Files: claude-only/file-preview/hooks/register.tsx, claude-only/file-preview/hooks/diff.ts, claude-only/file-preview/tests, claude-only/file-preview/.claude-plugin/plugin.json, claude-only/file-preview/CHANGELOG.md, claude-only/file-preview/README*.md, README.md, tests/test_file_preview_registration.py
- Test: A1 positive: terminal-buttons-outside-scroller; boundary: diff-at-node-limit-whole, view-press-asks-for-start. A2 positive: cited-element-inside-scroller; boundary: cited-first-line. A3 positive: desktop-no-scroller; negative: refused-prop-draws-plain-tree.
- Risk: REQ-1, REQ-2, REQ-3. agent-decided: one Box and one `.catch` in the pane hook; `PANE.nodes` in `diff.ts` grows by one. Existing `pane.test.tsx` and `diff.unit.ts` cases are preserved; coverage widens.

## Simplicity check
- Set the scrolling prop on every surface and rely on the fallback alone — declined: the user was told the desktop app stays as it is, and a real desktop window cannot be checked here

## Questions asked
① — what — 要照這樣做嗎？
② — behaviour — 要照這樣做嗎？

## Risks
1. Decision points ① and ② were one message, which listed the visible behaviour; the user answered 「好」. Its yes covers work up to the merge; the acceptance question is still asked, because the spec has UI flows.
2. The test kit neither lays out rows nor answers `$.ui.scroll`, so the fixed row, the cited line and the start position are proved only on a real terminal, in acceptance testing.
3. The fallback is proved by running the mod on Claude Code 2.1.337, or on the oldest version that can be obtained, in a scratch folder with no change to the installed one.
4. A diff's column width comes from `bodyColumns`; the scrollbar shows only in right padding, and none is added, so the widths stay as they are.
5. A `.catch` also answers when the hook fails for another reason; it draws the same view without the fixed row, never an empty pane.
