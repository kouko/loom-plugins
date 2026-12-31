# Writing the minimal spec yourself

Loaded by step 4 of `../SKILL.md`. Relative paths use this file's directory. Add no
behaviour the user did not ask for.

**Write.** Fill `docs/loom/<change-id>/spec.md` from `spec-minimal.md` when a
`needs-design: yes` spec is missing and `loom-design` is not installed, or carried details
exist. Map each Acceptance line one-to-one to `REQ-<n> — <name> → Acceptance #<n>`. Put each
carried detail on a UI flows line when visible, else on the Requirement it serves; it is
never a new REQ. Decide `pre-build-review: required|not-required — <reason>` yourself;
require it for security/privacy, irreversible data, public contracts, cross-system
architecture, or ambiguous requirements. Without `loom-design`, tell
the user in one line that installing it gives a fuller spec.

**Review, when required.** Follow `dispatch-profile.md`, then dispatch one fresh-context
`loom-code:reviewer` with lens `spec+adversarial`, `<spec-commit>^` as `reviewed_sha`, and
the intent and spec as ground truth. It must pass before planning; the same
reviewer checks fixes.

**Confirm, product only.** Show parallel cases or branches first, as a table or text (ASCII)
diagram, never Mermaid. Ask in this order, in one turn:

1. Write this whole message as reply text: the question tool shows only its
   question.
2. Ask for the yes and any choice with the host's question tool when it is
   available; otherwise end the message with that question. The question itself
   states what is being decided, naming each operation with what the user will
   see, its error cases included, and what yes leads to.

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
present again, and recompute the hash.
<!-- /gate -->
