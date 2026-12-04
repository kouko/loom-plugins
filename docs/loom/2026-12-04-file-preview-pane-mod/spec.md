# File links in replies open a side preview — spec
intent: 2026-12-04-file-preview-pane-mod@6cbe907b1
confirmed-behavior: 2026-12-04 @79a6e49
pre-build-review: not-required — read-only local tool: reads files and runs read-only git, sends nothing off the machine, rewrites no user data, adds no public contract to the loom plugins, and the confirmed Acceptance lines are concrete

## Requirements
REQ-1 — Link row under a reply
  WHEN an assistant reply mentions a file that exists, written as a Markdown link, a path with a line (`a.ts:12`, `a.ts#L12-L20`), a backtick-quoted path, or a bare path in prose, absolute or relative to the session directory, the file-preview mod shall show a clickable link for that file in a row under that reply ("都要 最好還要能支援相對路徑"; "回覆裡這四種寫法的路徑都會在回覆下方變成可以點的連結") → Acceptance #1
REQ-2 — Click opens a docked preview in the fullscreen terminal
  WHEN the user single-clicks a link in that row in the fullscreen terminal, the file-preview mod shall show the file's content in a pane beside the conversation, scrolled to the cited line when the link carries one; in the classic terminal the mod offers no click handling ("先選Ａ"; "在全螢幕模式下點一下，對話旁邊就會出現預覽；路徑有行號的話，會直接跳到那一行") → Acceptance #2
REQ-3 — Same behaviour on the desktop app
  WHEN the user clicks the same link in the Claude Code desktop app, the file-preview mod shall open the same preview from the same plugin code → Acceptance #3
REQ-4 — Markdown is rendered
  WHEN the previewed file is Markdown, the preview shall show it rendered — headings, lists, tables and fenced code drawn as formatted text, not raw markup ("markdown 要能用易讀的樣式做排版") → Acceptance #4
REQ-5 — Side-by-side diff with two switchable bases
  WHEN the user switches a code file's preview to the diff view, the preview shall show the old text on the left and the new text on the right, line-aligned, against the selected base — (A) uncommitted changes or (B) the current branch against main — and shall show "沒有改動" when that base has no difference ("程式最好能夠支援左右並排的 git diff 檢視"; "可以做成 A/B/C 可切換嗎" → agreed "A+B") → Acceptance #5
REQ-6 — No link for a missing file
  IF a path mentioned in a reply does not resolve to an existing file, THEN the file-preview mod shall show no link for it → Acceptance #6
REQ-7 — Non-text files say so
  IF the clicked file is not text (for example an image or a PDF), THEN the preview shall show a one-line notice that the file cannot be previewed, never its raw bytes → Acceptance #7

## Design decision
- A new standalone plugin `file-preview/` at the repo root, a Claude Code mod only (`hooks/hooks.json` → `modules`), with no Codex/OpenCode/Antigravity manifests and no dependency on any loom plugin — user-decided at ① (option b) with the PRINCIPLES.md Fixed-choices amendment in the intent commit.
- Link row: a `ui.render` hook on `AssistantMessage` returns the engine's own drawing untouched (`await next(e)`) followed by one dim `Markdown` row of `file://` links with `pressableLinks` + `onLinkPress`; the reply's own text is never rewritten — agent-decided: same proven shape as the MIT-licensed reference mod, and rewriting reply text would change what the user reads.
- Path detection: four extractors (Markdown link target, `path:line[-end]` / `path#Lline[-Lend]`, backtick span, bare token containing `/` or a file extension), each candidate resolved against the session directory (`$.session.cwd()`) when relative, deduplicated, capped at 20 per reply, and kept only when `$.fs.stat` reports a regular file — agent-decided: the existence check is what keeps the bare-prose extractor from producing noise links.
- One pane id (`file-preview`), reused: a later click replaces the previewed file; opened from the press handler, so it is placed at any width (docked beside the fullscreen transcript from 110 columns) — agent-decided: one preview at a time matches the ask; tabs were not requested.
- Text read with `$.fs.read`; non-text detected by a NUL byte in the first 8000 characters; content capped at 90,000 characters with a visible "truncated" note, windowed around the cited line — agent-decided: the engine draws at most 100,000 characters per drawing.
- Markdown rendered with the engine's `Markdown` element; other text with `Code` (language from `path`, `startLine` gutter); scroll to the cited line with `$.ui.scroll` to a keyed line — agent-decided.
- Diff: `git diff --no-color -U3 -- <file>` for base A and `git diff --no-color -U3 <merge-base main HEAD> -- <file>` for base B, run with `$.process.run` and a timeout; the unified hunks are parsed into aligned left/right row pairs drawn as two columns of `Code` rows — agent-decided: `Code format:'diff'` draws unified diffs only, not side-by-side.
- Controls in the pane: buttons `內容` / `差異：未 commit` / `差異：branch vs main`, the default view `內容` — agent-decided: the minimum control set the switchable-base Acceptance line needs.
- Tests: `file-preview/tests/` with `claude plugin test` suites run over `['terminal', 'desktop']`, plus pure-function tests of the extractors and the diff aligner; `file-preview/tests` added to `TEST_ROOTS` — agent-decided per AGENTS.md Test Location.
- Release metadata: plugin version `0.1.0`, `CHANGELOG.md`, README (en / ja / zh-TW), a marketplace entry and a root README row — agent-decided per AGENTS.md Versioning & Release.

## Alternatives considered
- Rewrite the reply's own links into pressable ones — rejected: only Markdown links can be pressed in place, so backtick and bare paths would still need a row, and rewriting what Claude wrote changes the transcript the user reads.
- Unified diff via `Code format:'diff'` — rejected: the user asked for side-by-side.
- Base C (changes Claude made this conversation) — rejected at ① by the user (A+B).
- Install the reference mod as-is — rejected at ① by the user: it recognizes only paths with a line, adds a file tree and adds prompt context.
- Put the mod inside loom-workflow — rejected at ① by the user (option b).

## Current state evidence
- Forward: N/A — greenfield; nothing in this repo draws or previews files today (no plugin under the repo root has `hooks/hooks.json` `modules`).
- Reverse: N/A — greenfield; the only consumer is the host's plugin loader via `.claude-plugin/marketplace.json:6`.
- Error: N/A — greenfield; today a clicked `file://` link is opened by the terminal or OS, outside Claude Code.
- Data: `.claude-plugin/marketplace.json:6` — the `plugins` array the new entry joins.
- Boundary: `scripts/run_package_tests.py:53` (`TEST_ROOTS` gains `file-preview/tests`), `PRINCIPLES.md:22` (Fixed choices amended in the intent commit); loom-code, loom-design and loom-workflow are untouched.

## UI flows
Surfaces: the link row under a reply; the preview pane.

```
+---------------------------------+------------------------------+
| conversation                    | file-preview                 |
| * reply text ...                | docs/x.md                    |
|   in files: x.md  a.ts:12       | [content] [diff: uncommitted]|
|                                 | [diff: branch vs main]       |
|                                 | rendered markdown / code ... |
+---------------------------------+------------------------------+
```

Link row
- Success: Claude's reply mentions existing files → a dim row under the reply lists one link per file, labelled by path (plus `:line` when cited).
- Empty: the reply mentions no existing file → no row appears.
- In progress: N/A — the row appears with the reply; existence checks are local.
- Error: a mentioned path does not exist → that path gets no link; the rest of the row is unchanged.

Preview pane
| case | what the user does | what they see |
|---|---|---|
| Markdown file | clicks its link (fullscreen terminal or desktop) | the pane beside the conversation shows the document rendered: headings, lists, tables, code blocks |
| Code file with a line | clicks `a.ts:12` | the pane shows the code with line numbers, scrolled to line 12 |
| Code file, switch view | presses `差異：未 commit` or `差異：branch vs main` | left column old text, right column new text, changed lines coloured; pressing `內容` returns to the content |
| No difference | selects a diff base with no changes | the pane says "沒有改動" |
| Diff unavailable | selects a diff base outside a git repo, or base B when the repo has no `main` | the pane says "無法比對：<reason>" (e.g. "不是 git repository", "找不到 main branch"); pressing `內容` returns to the content |
| Non-text file | clicks a PNG or PDF link | the pane says "無法預覽這個檔案類型" |
| Very large file | clicks a link to a huge text file | the pane shows the part around the cited line (or the start) and a line saying the file was truncated |
| File gone | the file was deleted after the reply | the pane says "檔案已不存在：<path>" |
| Classic terminal | single-clicks a link | nothing from the mod; cmd-click still opens the file the terminal's usual way |
| In progress | a diff takes time | the pane shows "讀取中…" until the diff appears |

Paths
- Clicking another link while the pane is open → the pane switches to that file, view reset to `內容`.
- Esc, or the pane's close mark → the pane closes; clicking any link again reopens it.
- Links in older replies keep working; each click re-reads the file from disk.
