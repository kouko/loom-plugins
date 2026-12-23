# Keep code in replies as written and preview more files — plan
intent: 2026-12-23-fix-file-preview-text-and-paths@a961c31e8
spec: docs/loom/2026-12-23-fix-file-preview-text-and-paths/spec.md@263b7c69f
charter: 1.1

## Task DAG

### Wave 1 — behaviour

**W1-01 Leave code untouched and recognise more path forms**  after: none  acceptance: 1, 2, 4, 5, 6
- Files: claude-only/file-preview/hooks/refs.ts, claude-only/file-preview/hooks/register.tsx, claude-only/file-preview/tests/refs.unit.ts, claude-only/file-preview/tests/local/pane.test.tsx
- Test: A1 positive: command-span-identical; boundary: indented-long-open-fences-identical, indented-code-identical. A2 positive: span-path-line-linked; boundary: span-path-after-fence-linked. A4 positive: home-path-linked; negative: missing-home-path-plain. A5 positive: space-encoded-file-url-linked; boundary: cited-line. A6 positive: code-label-link-kept; boundary: literal-percent-target-kept.
- Risk: REQ-1, REQ-2, REQ-4, REQ-5. agent-decided: entries stay `findFileRefs` and `linkifyText`; one line scanner cuts a reply into code and paragraphs; links and spans match inside one paragraph. `refs.unit.ts` cases are preserved; coverage widens.

**W1-02 Show an untracked file as added**  after: none  acceptance: 3, 6
- Files: claude-only/file-preview/hooks/diff.ts, claude-only/file-preview/tests/diff.unit.ts
- Test: A3 positive: untracked-all-added-both-bases; boundary: untracked-empty-no-changes, untracked-binary, untracked-without-commits, untracked-real-git. A6 positive: tracked-diffs-unchanged; negative: no-main-still-unavailable.
- Risk: REQ-3. agent-decided: entry stays `loadDiff`; git no-index feeds the present parser. `diff.unit.ts` case `untracked-file-unavailable` is replaced, because the spec reverses it; every other case is preserved.

### Wave 2 — release

**W2-01 Release file-preview 0.2.3**  after: W1-01, W1-02  acceptance: 6
- Files: claude-only/file-preview/.claude-plugin/plugin.json, claude-only/file-preview/CHANGELOG.md, claude-only/file-preview/README.md, claude-only/file-preview/README.ja.md, claude-only/file-preview/README.zh-TW.md, README.md, tests/test_file_preview_registration.py
- Test: A6 positive: plugin-listed-versions-synchronized; boundary: existing-registration-suite.
- Risk: agent-decided: patch bump, the repository default for a fix. READMEs state the new path forms, code left as written, and new files in the diff.

### Wave 3 — probe graduation

**W3-01 Move the adversary's cases into the unit suite**  after: W2-01  acceptance: 1, 2, 3
- Files: claude-only/file-preview/tests/refs.unit.ts, claude-only/file-preview/tests/diff.unit.ts
- Test: A1 boundary: fence-left-open-in-list, link-target-left-open-before-fence, indented-code-after-fence, blank-quote-lines-within-two-seconds. A2 boundary: stray-backticks-in-two-table-rows. A3 boundary: a-million-lines.
- Risk: agent-decided: the cases extend existing tests with every input and limit kept, and are confirmed failing on the hooks at 0d6d81b7a before both programs are deleted.

## Simplicity check
- One line scanner in `refs.ts` instead of block regexes or a Markdown parser, because the regexes disagreed with Markdown and were slow — taken
- Try a link target as written before its decoded form, so names with a literal percent sign keep working — taken
- No separate stale-version test; the registration test already fails on one — taken

## Questions asked
① — what — 這是你要的嗎？
② — behaviour — 這樣對嗎？

## Risks
1. Close-out: both confirmation messages said 「對」 carries the change through merge and branch cleanup once checks pass, without another question; the user answered 「對」 twice, a request to finish through the merge.
2. No test here drives a real Claude Code window; the engine suite in `tests/local/` runs the mod on the installed host, locally only. Acceptance testing must say what it did not see on a screen.
3. A long new file becomes one long all-added diff. The pane already draws staged new files that way; Build measures a large one before release.
4. Git runs stay read-only, with the existing flags against repository-configured commands kept on the new call; its exit code 1 means "differs", not failure.
5. A link target is tried as written first and decoded only when that file is missing; a decode failure means no match, never an exception in the reply's drawing.
6. Without commits, an untracked file shows as added in the uncommitted view; a staged one keeps "no commit to compare yet"; the branch view keeps "no main branch found".
7. Text indented four columns past its list item or quote, outside a paragraph, counts as code; an ambiguous line counts as code too, because an unclickable path is better than altered code.
8. The home folder reaches the finder from `register.tsx`; the engine suite holds the case that proves it, because unit tests cannot.
