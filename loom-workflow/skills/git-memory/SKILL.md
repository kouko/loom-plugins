---
name: git-memory
description: |
  Classify commit/PR memory before every git commit, gh pr create, or gh pr merge. Also use to recall why an old Git decision was made.
---

# Git Memory

Durable lessons live in the repo's committed memory store
(`docs/loom/memory/` here), the authoritative carrier. Git artifacts provide
commit-bound capture: best-effort, secondary, and never the retrieval path a
durable lesson depends on.

## Invocation policy

> **This skill is an invocation gate, not a trailer gate.**

Two decisions must remain separate:

| Decision | Owner | Rule |
|---|---|---|
| Invoke this skill? | Caller | Before `git commit` / `gh pr create` / `gh pr merge`: always yes in an agent session |
| Add memory content? | This skill | Classify memory on every invocation. Routine changes earn no trailers. |

Never let the caller's pre-judgment replace the classification logic. The gate
must run even when its result is “no memory needed.” `gh pr merge`, especially
with `--squash`, is the last checkpoint before the branch closes and the final
chance to catch an empty memory-worthy branch.

## What to capture

The diff already shows what changed. Capture why it changed when at least one
of these applies:

- **Decision** — a non-obvious choice had a real alternative. Say why this
  approach won.
- **Learning** — the work revealed a surprising constraint or behavior. State
  the specific discovery.
- **Gotcha** — a concrete trap would otherwise catch a future contributor.
  Name the misleading surface and the correct path.

Two links may accompany them: `Related:` names an earlier PR whose context this
change extends; `Supersedes:` names the earlier decision it replaces.

Ask whether the work made a choice future readers could reasonably reopen,
discovered a constraint they cannot infer from the code, or exposed a named
failure mode. Classify each boundary independently. For a PR, include its
procedure's full criteria. If none apply, leave memory empty: routine typos,
formatting, version bumps and obvious implementation changes earn none. Do not
record restatements of the diff, generic advice, or user preferences unrelated
to the repository.

Use the minimum earned set; do not fill every field as a completeness ritual.
One precise `Decision:` is better than three vague trailers. A useful entry
remains actionable after the working context disappears: it names the rejected
alternative, the observed constraint, or the recognizable trap.

## Durable Loom lessons

**For Loom, a durable `docs/loom/memory/` entry must land before
`closing-review`'s `finalize-review` generates the attestation for that
change, never after.** The attestation binds a `content_digest` over the
committed tree. A memory file or index entry committed afterward changes that
digest and invalidates the attestation, so a push fails or the addition has to
be reverted. Fold the entry into whichever fix round is still open; a lesson
that surfaces only after `finalize-review` has run rides the next change's
branch instead of reopening this one.

## Compose at each git boundary

Every commit follows these rules:

- Explain **why** in the commit body; the diff shows what. Avoid restating the
  diff, listing changed files or repeating the subject in longer form.
- Limit the subject to 72 characters and wrap the body at 72.
- If the change alters architecture, data flow or state transitions, consider
  an ASCII diagram, introduced by one sentence explaining it. Do not use
  Mermaid in commit messages.

Finish a commit with empty memory from this file alone. For a memory-bearing
commit or any PR, match the action to a row below and follow the procedure in
full before drafting or finalizing. Only a memory-bearing commit or any non-Loom
PR also reads `standards/memory-conventions.md` before drafting.
If the row is missing or its procedure is unavailable, report the gap and stop
before drafting or publishing. Never invent a substitute or infer publication
consent from classification.
Apply the shared privacy gate to every final text, including routine changes
with empty memory.

The rows cover drafting; a merge needs none. At `gh pr merge`, classify memory,
then for a non-Loom PR using the generic carriers use the checks linked under
"Non-Loom PRs and merges" below.

**Secrets or sensitive context** must stay out of repository history. Use an
ignored note or secret manager instead. Each procedure requires the fail-closed
privacy gate below (`scripts/privacy-scan.py` and `protocols/privacy-judge-spec.md`).

| Action | When | Procedure |
|---|---|---|
| `commit` | Before `git commit` | [Commit](protocols/compose-commit.md) |
| `pr` | Before `gh pr create` | [PR](protocols/compose-pr.md) |

## Privacy gate — fail-closed

Git is public by default. Apply this gate to the exact final text including
title or subject, body and trailers. Recheck after edits.

1. Run `scripts/privacy-scan.py --text-file <composed>`.
2. Layer 2 is conditional: known public identifiers do not dispatch. Only
   ambiguous private-party identifying text follows the fresh-context judge
   procedure in `protocols/privacy-judge-spec.md` over the same text.
3. Continue when the deterministic scan is clean and either no judge is
   required or the dispatched judge returns a conforming `PASS`.

Any deterministic finding, dispatched judge `BLOCK`, script error, required
dispatch failure, or malformed required judge result makes the carrier
**BLOCKED**. Surface the findings, stop, and escalate to the human. Delegated
close-out consent never overrides this stop. Never waive a deterministic match or
replace the fresh judge with the composing agent's own confidence. Prior
authorization cannot broaden what sensitive material may leave the machine.
Only an audited semantic false positive qualifies for the exception in
`protocols/privacy-judge-spec.md`.

## Non-Loom PRs and merges

[Non-Loom PR](protocols/non-loom-pr.md) holds the generic body layout and the
capture checks to run before and after merging a non-Loom PR that uses the
generic carriers.

## Carrier roles

Git artifacts capture the why at the change boundary, so any git-capable tool
or human can recover it without a vendor-specific database. User preferences
across projects belong in the host's agent-native memory, which these carriers
complement rather than replace. Do not distill all git-memory into an
always-loaded context file.

## Recall routing

Past decisions are **pulled** on demand, not preloaded. Read
`protocols/recall.md` when:

- the user asks why an old decision, branch, or PR exists;
- non-trivial work begins in a concrete file or module;
- planning weighs an alternative that may already have been rejected; or
- obeying an earlier decision would need a detour, a special case or a duplicate.

## License

MIT — see repository root `LICENSE`.
