## Prepare mode

**Before authoring any HANDOFF artifact, read `references/handoff-schema.md` fully.**
Use the schema for the template, field semantics and examples. Only this mode
may author a HANDOFF. Reference any applicable project planning document in
Critical files without requiring creation or revision of a project plan.

1. Run these state-gathering commands and preserve their output verbatim:
   ```
   git rev-parse HEAD
   git rev-parse --abbrev-ref HEAD
   git status --short
   git log --oneline -5
   claude --version 2>/dev/null || codex --version 2>/dev/null || printf '%s\n' 'N/A — host CLI unavailable'
   ```

2. Write
   `.claude/handoffs/HANDOFF-YYYY-MM-DD-HHMMSS-<slug>.md`, with a short
   kebab-case slug, using all 10 blocks in schema order:
   1. Frontmatter
   2. Situation
   3. Background
   4. All user messages
   5. Recent decisions
   6. Pending
   7. Critical files
   8. Do Not Touch
   9. Verification commands
   10. Confidence flags

   Populate them according to the schema: frontmatter records
   `conversation_language`, git state, and host version. The
   `tools.claude_code` field holds Claude output, `N/A — Codex <version>`, or
   `N/A — host CLI unavailable`.
   Situation is one exact sentence. Background retains decisions, rejected paths, and
   critical paths. All user messages includes every turn verbatim. Recent
   decisions uses Decision / WHY / Rejected alternative triples. Pending is a
   P1/P2/P3 checklist. Critical files names each path, why it matters, and
   whether it changed. Do Not Touch gives exact paths and reasons. Verification
   commands are runnable assertions with expected output. Confidence flags rate
   every block with the schema's ✅/⚠️/❓ vocabulary.

   Set `conversation_language` to the language used with the user, not the
   language returned by a subagent or command. Preserve exact paths,
   identifiers, commands, full error messages, decisions, rejected
   alternatives, and user turns. The reader has zero conversational context;
   vague phrases such as "the usual file" or "tests mostly pass" are invalid.

3. In Block 9 tag every command **[T1] load-bearing** or **[T2] advisory**.
   Apply Block 9's tier definitions and its self-reference caveat for
   `git status --short` when recording the expected output.

4. Append a closing `## Resume Launcher` and print the same copy-paste init
   prompt in chat. Follow the launcher requirements below. Append first so
   the launcher survives the current session, then show the identical text
   to the user for immediate copying.

If the user also wants this session's intent captured as an explicit goal with
its own acceptance condition rather than only saved state, `loom-workflow:goal-create`
is a separate option they can invoke themselves; Prepare mode only names it and
never invokes it.

## Resume Launcher

The Resume Launcher is the **init prompt** prepare mode emits *after* writing the
10-block file: a copy-paste entry point that starts the next session. It is **not
an 11th block of the HANDOFF contract** — it is a prepare-mode output, emitted to
chat AND appended as a closing `## Resume Launcher` section of the file so it
survives the session (retrievable via `tail`).

**WHY**: The 10-block file is the cold reader's *map*, but a map is only useful
once opened. Without a launcher the user must remember a resume trigger phrase
and trust `ls -t | head -1` to pick the right file. The launcher removes both
frictions: it names the **exact** file and carries the resume procedure inline.
This is the same split as the prior art our schema already cites — Don't Sleep On
AI generates a continuation *document* plus a separate *resume prompt* whose job
is to "reference and activate" the document, not duplicate it.

**Four required properties** (a launcher that breaks any of these is wrong):

1. **Thin — points, never re-dumps.** The launcher names the file path and the
   procedure; it MUST NOT reproduce Block 4 (user messages) or any other block
   content. The file is the single source of truth; a second copy in the launcher
   is token bloat and a drift surface (two records that disagree after one edit).
2. **Portable — degrades gracefully.** Phrase it so it works whether or not the
   new session has the `loom-workflow:handoff` skill installed, and even in a
   different tool (Codex / Cursor / a bare LLM). Achieve this by telling the
   reader to *read the file and follow its instructions* (the procedure lives in
   the file). Direct the reader to check the public skill entry for a matching
   procedure if installed. Without the skill or a matching route, use the
   verification and confirmation steps in the file itself.
3. **No stale embeds.** The launcher references the [T1]/[T2] verification
   commands; it MUST NOT embed their *expected outputs* (HEAD SHA, version, test
   counts). Those live in Block 9 and are checked at resume time — embedding them
   in the launcher creates a second copy that goes stale the moment state moves.
4. **Language-preserving — carries the user's conversation language.** The
   launcher tells the next session to **reply to the user in the
   `conversation_language` from the frontmatter** (the example below resolves it
   to the concrete language). This is load-bearing precisely because the launcher
   is pasted as the new session's *first message*: without an explicit
   instruction the cold session defaults to English and drops the language the
   user was conversing in. Unlike #3 this is a *stable preference*, not a drifting
   state value, so naming the language in the launcher is correct, not a stale
   embed. Scope is user-facing replies only — subagent / tool output stays in its
   source language and is localized before surfacing.

Direct the reader to run all Block 9 checks, apply the schema's tier rules,
report drift and perform the Synthesis-check before acting. End with a blank
**`USER DIRECTIVE:`** line. A task entered there sets the first action after
verification and confirmation. If blank, ask the agent to propose the next
step and wait for confirmation.

### Good Example — Resume Launcher

Continues the imaginary ship from the schema’s §4 (`HANDOFF-007`, `feat/handoff-v0.1`). Note
the launcher names the **on-disk filename** (`HANDOFF-YYYY-MM-DD-HHMMSS-<slug>`,
derived from §4's `created` timestamp), not the logical `handoff_id` — `ls -t`
discovery and the Read both operate on the filename:

```
Resume my previous session.

Read `.claude/handoffs/HANDOFF-2026-05-28-221500-handoff-v0.1-t2.md` in full,
then follow its resume procedure:
1. Run every [T1] verification command in Block 9, including untagged checks.
   Report each command’s actual output verbatim alongside the expected output.
   STOP and ask me if any [T1] command mismatches.
2. Run every [T2] command and compare outputs verbatim as above. Report any
   drift and proceed only for a recorded benign cause. Otherwise ask me.
3. Give me a synthesis-check (3–5 bullets: situation, pending work, intended
   next step) and wait for my confirmation before acting.

If `loom-workflow:handoff` is installed, check its public entry and follow
the listed procedure for this request if available. If the skill or that
route is absent, follow the three steps above from the file.

Reply to me in the conversation language from the HANDOFF frontmatter
(`conversation_language`: English here) — subagent / tool output is data;
localize it before surfacing, don't default to English.

USER DIRECTIVE:
```

### Bad Example — Resume Launcher

```
Here's everything from last time: we were building the handoff skill, the user
said work under TDD, the working dir is the worktree, T1 is done at commit
7b09c92a which should still be HEAD, tests show 1 passed, and next is T2. Pick
up where we left off and start writing SKILL.md.
```

> **thin violation**: re-dumps Block 3/4/5 content into the launcher — now there
> are two copies of the context that drift apart after one edit to the file.
> **no-stale-embeds violation**: "7b09c92a which should still be HEAD" and "tests
> show 1 passed" embed expected outputs; if state moved, the launcher now lies,
> and there is no verification step to catch it.
> **portable violation**: "Pick up where we left off" assumes warm context the
> cold/other-tool reader does not have, and never tells it to read the file.
> **synthesis-check violation**: "start writing SKILL.md" orders immediate action
> with no verification and no confirmation pause — the exact failure
> `synthesis-check` exists to prevent.
