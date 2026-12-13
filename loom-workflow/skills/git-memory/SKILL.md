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

## Carrier hierarchy

Use the committed memory store for durable knowledge. Use git artifacts to
capture the why at the change boundary so any git-capable tool or human can
recover it without a vendor-specific database. These layers complement, rather
than replace, user-level agent memory.

| Layer | Scope | Retrieval |
|---|---|---|
| Committed memory store | Durable repo lesson | Repository files and their index |
| Commit messages + PR bodies | Change-bound capture | `git log`, PR history, and `scripts/memory-grep.sh` |
| Agent-native memory | User preferences across projects | Host-managed, session-loaded memory |

Do not distill all git-memory into an always-loaded context file. Project
decisions are pulled on demand; user preferences can remain pushed by the host.

## What to capture

The diff already shows what changed. Capture why it changed when at least one
of these applies:

- **Decision** — a non-obvious choice had a real alternative.
- **Learning** — the work revealed a surprising constraint or behavior.
- **Gotcha** — a concrete trap would otherwise catch a future contributor.

Use the minimum earned set of structured trailers:

- `Decision:` — why this approach won over the alternative.
- `Learning:` — the specific discovery worth retaining.
- `Gotcha:` — the misleading surface and the correct path.
- `Related:` — an earlier PR whose context this change extends.
- `Supersedes:` — the earlier live decision this change replaces.

Routine typos, formatting, version bumps and obvious implementation changes
earn no memory. Do not record restatements of the diff, generic advice,
or user preferences unrelated to the repository. The full schema, wrapping,
liveness rules, and examples live in `standards/memory-conventions.md`.

### Classification discipline

Ask whether the work made a choice future readers could reasonably reopen,
discovered a constraint they cannot infer from the code, or exposed a named
failure mode. Classify each boundary independently. Include the matching
procedure's full criteria when available. If none apply, leave memory empty.

Do not fill every field as a completeness ritual. One precise `Decision:` is
better than three vague trailers. A useful entry remains actionable after the
working context disappears: it names the rejected alternative, the observed
constraint, or the recognizable trap. `Related:` links supporting context;
`Supersedes:` declares replacement and lets recall hide the retired decision by
default.

## Compose at each git boundary

For authoring, match the requested action to a row below. If the row is
missing or its procedure is unavailable, report the gap and stop before
drafting or publishing. Never invent a substitute or infer publication
consent from classification. When a matching procedure is available, read
`standards/memory-conventions.md` and follow the procedure in full before
drafting or finalizing.
Apply the shared privacy gate to every final text, including routine changes
with empty memory. For merge verification, use the checks below.

**Secrets or sensitive context** must stay out of repository history. Use an
ignored note or secret manager instead. Each procedure requires the fail-closed
privacy gate below (`scripts/privacy-scan.py` and `protocols/privacy-judge-spec.md`).

| Action | When | Procedure |
|---|---|---|
| `commit` | Before `git commit` | [Commit](protocols/compose-commit.md) |
| `pr` | Before `gh pr create` | [PR](protocols/compose-pr.md) |

## Durable Loom lessons

**For Loom, a durable `docs/loom/memory/` entry must land before
`closing-review`'s `finalize-review` generates the attestation for that
change, never after.** The attestation binds a `content_digest` computed over
the committed tree; a memory file (and its index entry) committed afterward
is itself functional content, so it changes that digest and invalidates the
attestation the branch already has — a push then fails on the mismatch, or
the addition has to be reverted to keep the digest the reviewers actually
read. Fold the memory entry into whichever fix round is still open, before
`finalize-review` runs; a lesson that surfaces only after it has run rides
the next change's branch instead of reopening this one.

## Merge and capture verification

For a non-Loom PR using the generic carriers, verify capture rather than
assuming the authoring step worked:

- Run `scripts/memory-grep.sh --verify <ref>` for the commit carrier. Exit `0`
  means at least one memory key is text-retrievable; exit `4` means empty.
- Confirm its PR `## Memory` section is present.
- Use `--verify-merged <ref>` after merge to catch a heading whose keys were
  silently dropped, including a title-only squash result.
- Use `--verify-strict <ref>` only as a footer-parse diagnostic; it is not the
  durable-lesson path.

An empty result is a flag for that non-Loom caller to fix **before** merge.
This verification proves commit-bound capture landed; it does not create a
Loom lifecycle gate or mean that a durable lesson was filed.

Interpret the checks narrowly. Plain `--verify` proves a key is visible in the
message text, including the mid-body produced by squash. `--verify-merged`
guards the merged carrier against a PR body or Memory section being discarded.
Strict verification asks whether git still recognizes a real trailing footer;
its failure can coexist with successful grep-level capture. None of these
checks promotes a broadly reusable lesson into `docs/loom/memory/`; durable
filing is a separate repository workflow.

## Squash-merge caveat

> **On a squash-merged default branch, `%(trailers)` is unreliable.**

A squash can relocate per-commit trailers into the merged commit's mid-body.
GitHub may also append a divider and `Co-authored-by:` block, or hard-wrap a
line, after the authored PR footer (live-observed on PR #576). Footer-only
parsing through `%(trailers)` or
`git interpret-trailers --parse` can therefore miss valid capture even when
the PR body followed the best-effort placement mandate.

`git log --grep` and `memory-grep.sh --verify` still find keys that begin at a
line start. A non-Loom PR's `## Memory` section remains human-readable on
GitHub. Both
are commit-bound evidence; the committed memory store remains authoritative.
Never promise that a raw PR trailer footer guarantees structured parsing. Its
guaranteed floor is grep-level retrieval. A merge commit is also valid when
preserving each commit's real footer matters.

Keep raw trailer lines short and consecutive, separated from preceding prose
by one blank line, with no authored heading, comment, fence, or ordinary text
after them. That placement gives structured parsing its best chance before the
hosting platform performs its own squash transformation. On feature branches,
merge-commit histories, and rebase-merge histories, a genuine footer remains
available to `%(trailers)`; on squash `main`, prefer the robust retrieval paths
above.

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

## Recall routing

Past decisions are **pulled** on demand, not preloaded. Read
`protocols/recall.md` when:

- the user asks why an old decision, branch, or PR exists;
- non-trivial work begins in a concrete file or module; or
- planning weighs an alternative that may already have been rejected.

Recall once with a scoped `--path` or `--match`, cap the result with `--top`,
and accept empty output as normal. Default retrieval is live-only; add
`--history` only to explain a superseded chain. Surface the answer in the
user's language, point-first, citing the PR or commit rather than dumping raw
trailers. If new work intentionally reverses a live decision, say so and treat
it as a candidate `Supersedes:` relation.

For proactive work, use one scoped path recall before changing a non-trivial
area. For alternative analysis, use one topic recall before recommending the
approach. Do not broaden or loop because a query returned nothing; absence is a
normal result, not an operational failure. A live match should prevent silent
re-litigation. A superseded match should be presented with its replacement so
the retired choice is not accidentally revived. Recall supports the current
task; it is not a transcript dump or session-start priming ritual.

## Resource map

- `protocols/privacy-judge-spec.md` — fresh-context privacy judge contract.
- `protocols/recall.md` — scoped pull triggers, commands, liveness, and user
  reporting.
- `standards/memory-conventions.md` — schema, examples, supersession, line
  length and retrieval doctrine.
- `scripts/memory-grep.sh` — scoped recall plus normal, merged, and strict
  capture verification.
- `scripts/privacy-scan.py` — deterministic first privacy layer.

## License

MIT — see repository root `LICENSE`.
