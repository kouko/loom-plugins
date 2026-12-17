## 2. Prepare PR text

Ship owns one top-level PR body schema. Reconstruct it from the current intent,
the spec when one exists, plan, recomputed Git change, generated attestation,
and available CI evidence; do not depend on conversation recall. Use these headings exactly once:

```markdown
## Context
<original problem, relevant history, and why the change is being made now>

## Intended outcome
<the confirmed outcome and success conditions>

## Scope
<included work and explicitly excluded work>

## Decisions
<auditable decision summaries>

## Implementation
<what changed and which components own each responsibility>

## Behaviour change
<observable before-and-after behaviour>

## Verification
<review, tests, attestation, available CI evidence, and known limits>

## Risks and rollback
<one-way or two-way door, citing every recorded one-way door: user-decided
lines (the spec's Design decision when a spec exists, else the plan's Risks)
and agent-decided ones (the plan's task Risk lines and the acceptance test
report's "I decided for you" section), where an agent-decided line is a
one-way door when it falls in one of the five classes of
`references/one-way-door.md`, checked line by line since none
is marked one-way; two-way only when none is recorded or found;
blast radius: what could break and for whom;
a concrete rollback or recovery path; remaining risks>

## Follow-ups
<deferred work, or "None">
```
Use a Markdown table for any list‑type or comparison‑type information (options, trade‑offs, decision summaries, etc.). Do not use inline ①②③ lists or plain‑text enumerations.

Under the Verification heading, write the line `Verification status: <status>`,
where `<status>` is the status `open-pr` computes locally and prints on its
`Verification <status> for <head>` line: `valid`,
`absent`, or `stale (<reason>)`. When `open-pr` refuses the line, copy the
`Verification status:` line the refusal prints into the body. When the
attestation records that the adversarial step's outcome is no program, write
the line
`Adversarial outcome: no program — <reason>` with the recorded reason. Build the line
`Skipped by instruction: <steps>` from the intent's and plan's `skipped-by-instruction:`
lines plus any skip decided at Ship (entry §1), not from conversation recall; with
none recorded or decided, write no such line,
and the recomputed `(missing: …)` clause still discloses the absent records.
Report automatic narrow-change simplification from the generated attestation's
verification evidence, rather than inferring it from station entry.
List each finding of severity `important` or worse that closing review
dismissed after the acceptance tester's last dispatch, with its reason, as
closing review's hand-off reports them.

In the `<steps>` of the `Skipped by instruction:` line,
write `acceptance-test` as `acceptance-test (independent acceptance testing)`;
every other step reads as recorded. The `Verification status:` line already
arrives in that form from the checker.

Every decision summary states the chosen option, material alternatives,
trade-offs, supporting evidence, and observed or expected outcome. This is an
auditable rationale, never private or hidden chain-of-thought. Omit or label
unsupported claims as limitations instead of inventing an explanation.

Graph-bearing changes require a Mermaid diagram when they contain meaningful
decision branches, component interactions, state transitions, or
before-and-after behaviour flows and the relationship carries information.
Select the matching decision, architecture, sequence, state, or comparison
diagram and introduce it with accessible prose. Simple changes must omit
Mermaid diagrams; exactly one of those outcomes applies. Never add a fixed
diagram count or decorative graph.

Use `loom-workflow:git-memory` to classify the change and contribute durable
Decision, Learning, and Gotcha material inside this schema when earned. It does
not replace or reorder Ship's headings.
Always run its deterministic secrets scan. Known public repository, PR, issue,
task, and vendor identifiers need no semantic privacy judge; ambiguous
private-party text does. A semantic false positive needs an audited
`Privacy-Bypass-Reason`; secret findings cannot be bypassed.
Use `loom-workflow:loom-memory` to route a qualifying durable repository lesson
when one is earned. It does not replace or reorder Ship's headings. Zero to one
durable lesson per change is the normal outcome. When loom-workflow is not
installed, this routing is silently skipped.

**Memory write timing:** `loom-workflow:git-memory` requires a durable
`docs/loom/memory/` entry to land **before** `closing-review`'s
`finalize-review` generates the attestation, never after. A memory file
committed after finalize-review is itself functional content: it changes the
functional content digest and invalidates the attestation the branch already
has, forcing either another review round (full package suite plus two
reviewers, bounded by the three-digest episode limit) or opening the PR with
`Verification status: stale`. Therefore Ship **does not write memory
entries** after finalize-review has run; `loom-workflow:loom-memory` routes
qualifying lessons discovered at or after Ship to the next change's branch
instead of reopening this one.

Before opening the PR, reject a body with a missing heading, evidence source that
was silently ignored, unsupported decision claim, hidden-reasoning claim, or a
diagram that is required by the relationships above but absent. Retired review
and probe accounting ledgers and their fields are not valid inputs.

Publication-only edits (PR title and body text) do not change the functional digest and do not return to
`closing-review`. Functional edits invalidate the attestation and do.
