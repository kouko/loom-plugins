---
name: build
description: |
  Implement a committed plan with test-first changes. Use when a confirmed intent and plan are ready to build.
version: 1.2.0
---

# Build

Build produces functional content. It does not maintain review accounting or
generate publication evidence.

`<loom-code>` (this plugin's root) is `${CLAUDE_PLUGIN_ROOT}` on Claude Code.
On any other host it is the directory two levels above this SKILL.md.
Before every host-native dispatch, the station must resolve the model-and-effort
profile as the [shared dispatch profile](references/dispatch-profile.md)
defines and apply its result. On Antigravity CLI or OpenCode, map tool and
agent names with the [Antigravity CLI](references/antigravity-tools.md)
or [OpenCode](references/opencode-tools.md) guide for the current host only.

Read and follow each applicable procedure before the indicated action.

| Procedure | When to read | Guide |
|---|---|---|
| recovery | Before entering for an absent item, or when a program fails or cannot run after a scope change or trunk sync | [Recovery](references/recovery.md) |
| fix | Before assigning or making any fix and when repeating checks afterward | [Defect search and rerun](references/fix.md) |
| implementation | Before assigning or implementing any task, including fixes | [Test-first implementation](references/implementation.md) |
| integration | Before end-of-Build checks, including reruns and recovery | [Ordered checks](references/integration.md) |

Internal plans, commits, and verification evidence are written in English.
Every message to the user, including a relayed implementer, adversary or
reviewer result, is written in the user's conversation language, even on a
turn with no new user message, such as a background agent's completion or a
resume after compaction.

## 1. Establish scope

Read the confirmed intent, retained spec and plan when present, current branch,
and branch base. Preserve unrelated and untracked work. Work only on scoped paths.

When the user changes requirements during implementation, the main agent must
obtain renewed intent confirmation before implementing the changed requirements.
The main agent must record the substantive difference, affected obligations and
task-continuity rationale in the retained spec, plan and evidence, updating
affected design and tasks before continuing (or intent Constraints when those
artifacts are omitted). The main agent must preserve applicable implementation
and distinguish still-applicable evidence from evidence that needs replacement;
earlier passing evidence proves only the requirements it tested. Apply
the `review.bounded-episode` rule to episode eligibility and retry
continuity: reconfirmation alone resets neither review rounds nor the same
failed task's retry count. Treating work as a new task requires a concrete
changed obligation and recorded rationale.

At entry, omit the steps the user told you to skip in plain words (spec, plan,
implementer, tdd, adversarial, package-tests, `acceptance-test` (independent
acceptance testing)). Words that ask to skip independent acceptance testing —
"acceptance testing", or the step formerly called "blind run" — mean the
`acceptance-test` step. At station entry, keep the full flow unless the user
instructed a skip. Automatic narrow-change simplification belongs
to finalization and attestation validation. The default is the full
flow: skip a step only when the user tells
you to in plain words, then tell the user in one line which step is skipped and
continue. When you honour such a skip, append one line
`skipped-by-instruction: <step> <YYYY-MM-DD>` to the plan's `## Risks` section,
or the intent's `## Constraints` section when plan is absent or skipped, and commit it
before dependent checks.

Hand each agent the
confirmed intent path, the retained artifact paths and the omitted steps; never demand the omitted artifact.

Use the confirmed intent when spec or plan is skipped. When plan is skipped, omit the plan command and hand the implementer the intent
path plus a bounded task, files, Acceptance references, test command and risks
directly; create no replacement plan. Remaining dispatch, TDD and verification
requirements still apply. Resolve open intent questions before implementation.

When plan is retained, run `"<loom-code>/scripts/loom-python" --repair plan docs/loom/<change-id>/plan.md`; a
BLOCK or any other non-zero exit stops Build until the plan passes.

If no task remains, continue to §3. Check for missing items before repeating work.

## 2. Implement test first

Load `loom-code:engineering-quality` for standards consultation on `baseline`
and its dependencies before applying implementation rules or implementing a task
yourself. Use the host's named
skill loader or its advertised public `SKILL.md` entry, resolved from the
active loom-code installation, not the target repository.
Report an incomplete consultation and stop rather than claiming Build passed.

Implementers and the orchestrator never edit an adversarial program.
Follow the implementation procedure for each task. If required implementer
dispatch is unavailable, stop and report the blocker. Run focused tests after each task.

## 3. Verify integration

After all tasks land, run the relevant integration checks once to expose
cross-task defects. Follow the integration procedure in order: sync trunk,
dispatch the adversary using the recipes in
[`adversarial.md`](references/adversarial.md), commit, run the complete
package suite, then run the adversarial programs. On reruns, apply the
dispatch limits for the triggering condition in the table above.

When `adversarial` is skipped by the user's plain-words
instruction, dispatch no adversary and run no adversarial
program. When `package-tests` is skipped by the user's plain-words
instruction, run no complete package suite.

When a check fails, the fix is made inside Build as §2 assigns implementation
work; the adversary never fixes what it breaks. Every fatal or important
finding the adversary returns is fixed inside Build like a failing check before
hand-off, and any finding left unresolved is listed in the §4 hand-off. Build does not hand off to
`closing-review` until the complete package suite has passed or `package-tests`
is skipped by the user's plain-words
instruction, and until every adversarial program has passed or `adversarial`
is skipped by the user's plain-words
instruction, each skip waiving only its own check.

## 4. Hand off to closing-review

Commit functional changes normally. Report the branch base, HEAD, the
`sync-trunk` result with any warning it printed, changed paths, focused test
results, the complete package suite command and its result,
each adversarial program's path and command, or the adversary's no-program outcome and its reason, each adversary re-dispatch with its reason, every unresolved adversary finding, the station sequence entered so far when this run recovered from an absent item, and any unresolved risk. Call `loom-code:closing-review`
once over the cumulative branch. Build never writes `attestation.json` and
never edits it after `closing-review` generates it.
Once functional changes are committed and the required package suite and
adversarial programs satisfy §3, call `loom-code:closing-review` in the same
turn. A progress report naming Closing Review does not complete the hand-off.
A failed required check blocks dependent review; resolve it in Build first.
