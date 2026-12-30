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
| recovery | Before entering for an absent item, when a program or kept case fails or cannot run after a scope change or trunk sync, or when a fix makes its defect impossible | [Recovery](references/recovery.md) |
| fix | Before deciding on, assigning or making any fix and when repeating checks afterward | [Fixing standard, search and rerun](references/fix.md) |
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
After the user confirms, the main agent must commit the updated intent on its
own, as the commit's only file, with `intent_confirmed_sha` recomputed by
`grep -v -e '^status:' -e '^intent_confirmed_sha:' <intent> | git hash-object --stdin`,
the subject `docs(loom): intent <change-id> confirmed` and the intent's
`needs-design:` line verbatim in the body; the finalizer recognises the
confirmation by that subject.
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

The default is the full flow: skip a step only when the user tells you to in
plain words (spec, plan, implementer, tdd, adversarial, package-tests, or
`acceptance-test`, independent acceptance testing, formerly called "blind run").
A change that looks narrow is no reason to skip; finalization decides that. Tell
the user in one line which step is skipped, append
`skipped-by-instruction: <step> <YYYY-MM-DD>` to the plan's `## Risks`, or to
the intent's `## Constraints` when plan is absent or skipped, and commit it
before dependent checks. Each skip changes only its own step:

- `implementer`: the main agent implements the task itself.
- `adversarial`: dispatch no adversary and run no adversarial program.
- `package-tests`: run no complete package suite.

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

Implementers and the orchestrator never edit an adversarial program or a kept case.
Removing one that no longer applies follows the recovery procedure.
Follow the implementation procedure for each task. If required implementer
dispatch is unavailable, stop and report the blocker. Run focused tests after each task.

## 3. Verify integration

After all tasks land, run the relevant integration checks once to expose
cross-task defects. Follow the integration procedure in order; the adversary
uses the recipes in [`adversarial.md`](references/adversarial.md). On reruns, the
fix and recovery procedures decide whether to dispatch the adversary again.

When a check fails, the fix is made inside Build as §2 assigns implementation
work; the adversary never fixes what it breaks. Every fatal or important
finding the adversary returns is fixed inside Build like a failing check before
hand-off, and any finding left unresolved is listed in the §4 hand-off. Build does not hand off content
for review until every adversarial program, every kept case and the complete
package suite have passed, unless the user skipped that check. Acceptance testing
alone may start while that suite still runs, after the others have passed.

## 4. Hand off to closing-review

Commit functional changes normally. Report the branch base, HEAD, the
`sync-trunk` result with any warning it printed, changed paths, focused test
results, the complete package suite command and its result or that it is still running,
each adversarial program's and reused test's path, command and observed result, or the adversary's no-program outcome and its reason, each adversary re-dispatch with its reason, every unresolved adversary finding, and any unresolved risk. Build never writes `attestation.json` and
never edits it after `closing-review` generates it.
Once functional changes are committed and the required package suite and
adversarial programs satisfy §3, call `loom-code:closing-review` in the same
turn, once over the cumulative branch; if it was already called for acceptance
testing, give it the suite's result instead. A progress report naming Closing Review does not complete the hand-off.
A failed required check blocks dependent review; resolve it in Build first.
