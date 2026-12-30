# Writing the minimal spec yourself

Loaded by step 4 of `../SKILL.md` when this station writes the spec
itself. Relative paths here are relative to this file's directory; step
numbers are that SKILL.md's.

Write `docs/loom/<change-id>/spec.md` from `spec-minimal.md`, all five sections,
when a `needs-design: yes` spec is missing and `loom-design` is not installed, a
task's rationale outgrows its Risk line, or the carried-details list (from `capture-intent`'s hand-off or your own intake) is
non-empty. An empty list forces no spec. An engineering spec leaves out the
`confirmed-behavior:` line; decision point ② is product-only. With
`needs-design: no`, UI flows is `N/A` unless a carried detail is visible.

- Set `intent: <change-id>@<confirmation-sha>` and agent-decide
  `pre-build-review: required|not-required — <reason>`; require review for
  security/privacy, irreversible data, public contracts, cross-system
  architecture, or materially ambiguous requirements.
- Map each Acceptance line one-to-one to `REQ-<n> — <name> → Acceptance #<n>`.
- Record each carried detail as a UI flows line when visible, else as a clause
  on the Requirement line of the Acceptance line it serves, never a new REQ;
  only an engineering change may put one on a Design decision line instead.

When `loom-design` is not installed, print one line for the user: installing it
gets them a fuller spec than this one. For `pre-build-review: required`, follow `dispatch-profile.md`, then dispatch one
fresh-context `loom-code:reviewer` with lens `spec+adversarial`, the spec
commit's parent (`<spec-commit>^`) as `reviewed_sha`, and the intent and
spec as ground truth; it must pass before planning, with no acceptance testing, adversary, or
`finalize-review`. On NEEDS_REVISION, close each finding, commit, and send
only those fixes back to that reviewer. For `not-required`, proceed without a
formal spec review; `intake.spec-ready` blocks a spec with no declaration.

Running ② on a product spec you wrote: when a flow has parallel cases or
branches, lead with a table or a text (ASCII) diagram, then the per-case
sentences; never put Mermaid in this message — a terminal shows it as raw
code. Ask in this order, in one turn:

1. Write this whole message as reply text: the question tool shows only its
   question.
2. Ask for the yes and any choice with the host's question tool when it is
   available; otherwise end the message with that question. The question itself
   states what is being decided, naming each operation with what the user will
   see, its error cases included, and what yes leads to. Open-ended questions
   stay plain text.

<!-- gate: write-plan.product-spec-needs-confirmed-behavior -->
**A product spec needs `confirmed-behavior:` before it becomes a plan.**
When `kind: product`, decision point ② belongs to whoever wrote the spec.
Present the Requirements, UI flows and product
one-way doors in plain words — "you type ___ and you see ___; when ___
happens it will ___" — and nothing from `## Design decision` down, ever.
Doors asked at ① are not asked again at ②. On
"yes", write `confirmed-behavior: <date> @<spec sha7>` into the spec
frontmatter, where `<spec sha7>` is the first seven characters of
`git hash-object docs/loom/<change-id>/spec.md` after the spec's last
edit, pinning the text the user approved. On a correction, rewrite,
present again, and recompute the hash. Engineering changes skip this.
<!-- /gate -->

When done, return to step 4's intake check.
