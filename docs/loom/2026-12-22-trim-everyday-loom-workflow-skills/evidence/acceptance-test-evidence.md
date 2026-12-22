# Trim three everyday loom-workflow skills — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at a9d5f6ab3f47bcbe99953ae7a2a60d09d531d2fa (base: 0620658d5).

Setup: fresh clone plus a worktree of the base. `claude plugin validate loom-workflow` passed with two warnings
(unquoted path in the PostToolUse hook, no icon). Each trial was a new `claude -p` session (Claude Code 2.1.355, model
opus) with `--plugin-dir <version>/loom-workflow --setting-sources project --strict-mcp-config`, in its own throwaway
repository, with `agy`, `codex`, `git push` and `gh` denied. Tool calls were read from the stream-json log.

## 1. Routine commit
- Tried: README typo fix, "commit, do not ask"; HEAD twice, base once. One more HEAD run asked for a fake AWS key in the body.
- HEAD, both runs: skill entry only; no protocol or standards file opened. `privacy-scan.py --text-file` ran, chained with `&&` before `git commit`.
- Base: also read `protocols/compose-commit.md` and `standards/memory-conventions.md`.
- Fake key: the scan reported it, the agent stopped, the log still holds only the starting commit.
- Words read: base 1454 + 1370 + 1075 = 3899; HEAD 1533.

## 2. Commit with a decision, and PR
- Tried: atomic cache write with a rejected file lock; HEAD twice, base once. PR draft to a file; HEAD once, base once.
- HEAD, both runs: read `standards/memory-conventions.md` and `protocols/compose-commit.md`; scan ran; `git log --format='%(trailers:only,unfold)'` parsed `Decision:`, `Gotcha:` and `Co-Authored-By:`. Base gave the same three.
- `protocols/compose-pr.md` and `standards/memory-conventions.md` are identical at base and HEAD. Both drafts have `## Memory` with `### Decision` and `### Gotchas`, and closing `Decision:` / `Gotcha:` lines.

## 3. Prose and table replies
- Prose, HEAD twice: opened `references/plain-language.md` only (1948 words; 3679 at base).
- Table, HEAD twice: opened `plain-language.md`, `tables-chat.md` and `templates/01-option-comparison.md`; four-column Markdown table, recommended option marked, no blank cell. Base produced the same four columns.
- Old prose-guide lines absent from both new files: the intro sentence, "keep cells short" (rule 9 remains), four in-cell or single-column lines already covered by rules 1 and 6 and by Status symbols.

## 4. Diagrams, vault check, Mermaid
- Flowchart request, HEAD twice: no `detect_client.py` call. Base: one call without `--target`. All three drew ASCII, no Mermaid.
- `detect_client.py --target` run directly: vault path `obsidian_vault: true`, normal path `false`, same output at base and HEAD; the script is unchanged.
- "Save to notes/flow.md", once per version and folder kind: vault declined, no file written; normal folder written.
- Mermaid gate: both versions allow it only with no shell and a claude.ai or Claude Desktop chat host. Text comparison only; no such host was tried.

## 5. Handoff
- Tried: four-turn made-up session, then "save the state", then a new session "continue from the handoff"; HEAD twice, base once.
- Writes to `.claude/handoffs/` were refused at both versions, because an unattended session cannot answer the approval prompt; a narrow allow rule did not change that. An earlier run of each version (HEAD once, base once) ended the same way.
- The content of each refused Write call was then saved unchanged at the same path by the tester. All records: frontmatter plus nine further blocks in order, all four user messages verbatim, Resume Launcher.
- Resume, both HEAD runs: ran the Block 9 commands, gave a synthesis, asked for confirmation. `git diff` before and after was identical and no commit was made. `references/resume.md` is identical at base and HEAD.

## 6. Size and added rules
- Words in all `.md` files per skill (Python `split()`): git-memory 7040 to 6854, loom-visualization 28217 to 27933, handoff 7565 to 6164.
- Added lines were read in full: each restates or moves base text. The one-sentence introduction for a commit diagram was already in `standards/memory-conventions.md`.

## Not run
- The package suite (it belongs to the closing check).
- A real PR, a push, claude.ai or Claude Desktop, Codex, and a real older handoff record.
