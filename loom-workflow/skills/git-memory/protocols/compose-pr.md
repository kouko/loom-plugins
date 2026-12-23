# Protocol: Contributing durable memory to a PR body

Before `gh pr create`, classify the entire change independently of individual
commits. A series of routine commits can still reflect a significant decision.

## Step 1 — Identify the caller's body schema

For a memory-worthy PR, the caller owns the body schema and publication consent.
For Loom, contribute earned rationale inside Ship's contextual sections and
never add `## Memory`, a second footer contract, or another confirmation.
Preserve Ship's complete headings. Do not add a competing Summary/Test-plan
hierarchy.

For a non-Loom caller, read `protocols/non-loom-pr.md` as part of this
procedure, and `standards/memory-conventions.md` when the PR carries memory.

Do not rewrite or reorder a caller-owned body merely to carry memory.

## Step 2 — Decide if the PR is memory-worthy

The PR-level filter is slightly different from the commit-level filter.
A PR is memory-worthy if **any** of these is true:

- The PR encodes a design decision that future readers will ask "why"
  about (scope change, tool choice, architecture adjustment, policy
  change)
- The PR discovered a non-obvious constraint or surprising behavior
  that shaped the implementation
- The PR hit gotchas worth warning future authors about
- The PR touches architecture / flow / state in a way a diagram would
  clarify

If any apply, memory is required. Use the caller's existing location for
rationale; only a non-Loom caller without an owning schema uses the two
carriers in its procedure.

If none apply, add neither memory prose nor raw memory trailers; the diff
speaks for itself. Typical cases are dependency bumps, formatting-only PRs,
typo fixes, routine docs updates, and tests-only PRs that don't change behavior.

## Step 3 — Choose the diagram format

For a Loom change, follow Ship's conditional Mermaid rule exactly. For a
non-Loom caller, use the formats in its procedure. Introduce any diagram with
one sentence explaining it, so screen readers have context.

## Step 4 — Draft the durable contribution

For Loom, express the chosen option, alternatives, evidence, trade-offs, and
outcome under Ship's `## Decisions`; place earned Learning or Gotcha content in
the most relevant existing section. For a non-Loom body without an owning
schema, use the Memory layout in its procedure.

Lead each entry with its point. Expand labels coined in this session, which a
later reader cannot resolve; shared codebase terms need no expansion. Reorder
to do this, without dropping facts.

## Step 5 — Privacy gate (fail-closed)

**Privacy gate (fail-closed).** Apply the shared gate in SKILL.md to the
final PR title and body before publication:

1. **Layer 1 — deterministic scan.** Run
   `scripts/privacy-scan.py --text-file <composed>` (exit 0 = clean;
   exit 3 = secrets/deny-list findings printed as JSON).
2. **Layer 2 — conditional semantic judge.** Apply
   `protocols/privacy-judge-spec.md`: known public identifiers do not
   dispatch; only ambiguous private-party identifying text does.
3. **Verdict.** Any layer-1 finding OR a dispatched layer-2 BLOCK → the PR body
   is BLOCKED: surface findings, do not proceed, escalate to the
   human.
4. **Audited false-positive path.** Apply `protocols/privacy-judge-spec.md`
   for an audited semantic false positive only, with
   `Privacy-Bypass-Reason: <specific reason>` in the exact PR body
   being scanned. Never bypass a layer-1 secret finding.
5. **Fail-closed (explicit).** A layer-1 script error, or a required layer-2
   dispatch failure, or a non-conforming judge output → treat as
   BLOCK (never as PASS). This is an explicit branch, not an emergent
   default.

## Step 6 — Apply caller-owned consent

For a Loom Ship caller, git-memory never re-confirms a Loom publication. Ship
passes either canonical intent authorization or a single legacy Ship decision;
git-memory only contributes content and runs the privacy gate. A privacy BLOCK
still stops publication.

An independent non-Loom caller without prior publication authorization must
confirm before firing `gh pr create`. Summarize the `## Memory` draft:

> "PR body includes a `## Memory` section with 1 Decision, 1 Learning,
> 1 Gotcha, and a before/after architecture diagram. OK to open?"

Adjust based on user feedback. Err on the side of less — deleting a
sub-heading is cheaper than over-drafting.
