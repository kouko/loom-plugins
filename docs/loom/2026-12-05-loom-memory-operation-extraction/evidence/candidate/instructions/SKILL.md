---
name: loom-memory
description: |
  Record repo-wide lessons when saving to your own memory or asked to remember; recall, reconcile, or forget them when a task needs it.
---

# loom-memory

One public surface for durable repository lessons: an OKF v0.2-compatible
directory of Markdown concepts and generated `index.md`. The store is
`docs/loom/memory/` at the repository root unless the repository already keeps
its loom memory store elsewhere; initialize it there when absent through Record.
Only four operations exist. Validation/index generation use `scripts/loom_memory.py`
relative to this skill directory. `${CLAUDE_PLUGIN_ROOT}` is the plugin root
on Claude Code; elsewhere use the directory two levels above this SKILL.md.
All operations work wherever skills and repository files are available,
without other plugins, host-private paths or APIs.

## Boundary against git-memory

`git-memory` owns commit/PR-bound Decision, Learning and Gotcha carriers,
captured per change and retrieved through Git/PR history. This skill owns
durable practices, habits and recurring gotchas surviving that change.
Neither depends on the other; no automatic content transfer occurs. A
`Gotcha:` trailer becomes a concept only through deliberate Record.

## When this skill activates

Three triggers, all passive:

1. **Explicit user request** — the user asks to remember, recall,
   reconcile, or retire repository knowledge, in any language.
2. **Host memory save** — the agent is about to save a lesson to its own
   host-managed memory, on any agent host. Run Record's classification
   first: a repo-wide lesson is recorded here as well; anything else stays
   only in host memory.
3. **Independent agent judgement** — mid-task, the agent identifies a
   concrete need for prior repository experience (not a hunch, not a
   completeness ritual).

Apart from the host memory save in trigger 2, reaching any particular point in
a workflow is not, by itself, a reason to invoke it — this skill has no
fixed-station calling convention and installs no gate on anyone else's
process.


## Select the operation

Read the selected procedure in full before acting; do not load unrelated
procedures. On a cross-operation handoff, read the destination procedure first.
Reference paths below are relative to this skill directory.

| Operation and trigger | Full procedure |
|---|---|
| Recall: requested or prior experience needed | `references/recall.md` |
| Record: requested, host memory save, or discovery worth keeping beyond this change | `references/record.md` |
| Reconcile: new lesson equivalent to, contradicting or narrowing an existing entry | `references/reconcile.md` |
| Retire: entry no longer true, without replacement value | `references/retire.md` |

## Shared safeguards

Read `index.md` before concept bodies; select a bounded matching set, never
open every concept or guess filenames. Missing store/empty Recall results
are normal no-memory results; concept files without an index are corruption.
Stop that operation explicitly and direct the user to `scripts/loom_memory.py
validate <store>` or explicit legacy migration; never bypass the index.
Retire requires explicit user approval before any deletion. Other operations
may run on the agent's judgement of need.

After writes run `scripts/loom_memory.py regenerate-index <store>` then
`validate <store>`; completion requires clean validation.

## Failure behavior

A requested operation that finds malformed frontmatter, a missing
required field, duplicate concept identity, index drift, or a broken
index target stops with every offender named — never a first-match-only
report — and never installs another plugin or blocks unrelated work.

A store that turns out to be a legacy README-indexed store (no generated
`index.md`; concept files still shaped by the pre-OKF format) is reported
as needing an explicit migration, without modifying any file. This skill
never reads or writes that legacy format itself; migration is a separate,
explicit operation, never an implicit side effect of installation, session
start, Recall, or any other station.


## Legacy stores

A legacy README-indexed store — one predating this profile, whose
"index" is hand-written prose in `README.md` rather than a generated
`index.md`, and whose concept files may carry a legacy `origin` field
instead of `sources` — is out of scope for every operation above. Detect
it the way the migration command itself does — a `README.md` carrying a
`## Index` heading and no generated `index.md` present — and report that an
explicit migration is required, without modifying any file. This skill never reads or writes
that legacy format itself; migration is a separate, explicit operation
performed on request, never an implicit side effect of installation,
session start, Recall, or any other station.


## Resources

- `references/okf-profile.md`: compatibility clauses, minimum schema, lesson
  body contract and omission of `log.md`; read when authoring a concept.
- `references/operations.md`: compatibility routing index.
- `scripts/loom_memory.py`: `init`, `validate`, `regenerate-index <store>`.
- `templates/memory-store-README.md`, `templates/memory-store-index.md`:
  bundled starting templates instantiated as `README.md`, `index.md` by init.

## License

MIT — see repository root `LICENSE`.
