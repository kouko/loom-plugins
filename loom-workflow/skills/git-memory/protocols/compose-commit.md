# Protocol: Composing a commit message with memory

When you are about to create a commit, follow this flow.

## Step 1 — Decide if this commit is memory-worthy

Ask yourself three filter questions. **Memory-worthy = any "yes".**

1. **Decision filter** — did this change make a non-obvious choice where
   the alternative was a real contender? (Not "add function X" — that's
   trivial. "Chose approach A over B because of Y" is.)
2. **Learning filter** — did the work reveal something a future reader
   would want to know? (Undocumented API behavior, surprising constraint,
   non-obvious interaction.)
3. **Gotcha filter** — is there a specific trap future self or others
   should avoid? (A failure mode we hit, an edge case, a policy limit.)

If all three answers are "no" → write a normal commit, no memory
trailers. This is the common case (roughly 70–80% of commits).

## Step 2 — Draft the body first (the WHY)

Write the body in prose, focused on **why**, not **what**. The diff
shows what. Limit the subject to 72 characters and wrap the body at 72.
One paragraph is often enough. Bullet lists are fine for multi-aspect changes.

Anti-patterns to avoid in the body:

- Restating the diff ("added function foo to file bar")
- Listing files changed ("25 files, +2189 / −1775")
- Restating the subject in longer form

## Step 3 — Add trailers for the memory-worthy bits

Pick from the three trailer types. Use the minimum that captures the
signal. Put trailers alongside `Co-Authored-By:` in the last paragraph,
separated from the body by one blank line. Follow the shared trailer schema
and folding rules in `standards/memory-conventions.md`.

### `Decision:`

One or two sentences answering: **why this approach, not the obvious
alternative?** Reference the alternative inline if it tightens the
reasoning.

```
Decision: Chose git-trailer-based memory over a separate MEMORY.md
  file because trailers survive squash-merge and are readable by
  any tool that understands git.
```

### `Learning:`

A surprise, constraint, or insight. Prefer concrete specifics over
general statements.

```
Learning: Google Auth Platform Console (2025-01 UI refresh) localizes
  to ブランディング / 対象 / クライアント in JP — keep untranslated
  in walkthroughs so users see the same strings.
```

### `Gotcha:`

A specific trap with enough context to recognize it. Include the
misleading surface feature, not just the correct answer.

```
Gotcha: gws flag `-s` is a service filter, not a scope specifier;
  use `--scopes=<URL>,<URL>` for scope elevation.
```

### `Related:`

Link to an earlier PR when the current commit builds on its context.
Validate this target just as for `Supersedes:` below. Use a PR number only.

```
Related: PR #135
```

### `Supersedes:`

Use when this commit **reverses or replaces** a decision recorded
earlier. Because commit messages are immutable, the pointer lives on the
*new* commit and points backward; retrieval computes liveness from it
(`memory-grep.sh` hides superseded decisions unless `--history`).

```
Decision: switch to a single-pass parser after the two-pass approach
  blew the latency budget under load.
Supersedes: PR #135
```

- Prefer `PR #<N>`; a SHA works but gets rewritten by rebase/squash.
- **Validate before committing**: confirm the referenced PR/SHA exists
  and actually carries a `Decision:`/`Learning:`/`Gotcha:`. A pointer to
  nothing is a silently broken chain — the top failure mode of immutable
  decision logs. `memory-grep.sh --verify <ref>` is a quick
  existence-and-memory check, but it needs a **git-resolvable ref** — it
  cannot resolve `PR #135`, so resolve the PR to its merge/squash commit
  SHA first (e.g. `gh pr view 135 --json mergeCommit`) and verify that.

## Step 4 — Diagram, if change is architectural

If the change alters architecture, data flow, or state transitions,
consider adding an ASCII diagram to the commit body. Use ASCII, not
Mermaid, for commit messages.

Skip the diagram for trivial changes.

```
       before                          after
     ┌───────────┐                   ┌───────────┐
     │ technical │──CJK mixed──────▶ │ technical │  EN-native
     └───────────┘                   └───────────┘
     ┌───────────┐                   ┌───────────┐
     │  design   │──ZH only────────▶ │  design   │  EN/JP/ZH anchors
     └───────────┘                   └───────────┘
```

## Step 4.5 — Privacy gate (fail-closed)

**Privacy gate (fail-closed).** After composing the commit message text,
apply the shared privacy gate in SKILL.md to the final message:

1. **Layer 1 — deterministic scan.** Run
   `scripts/privacy-scan.py --text-file <composed>` (exit 0 = clean;
   exit 3 = secrets/deny-list findings printed as JSON).
2. **Layer 2 — conditional semantic judge.** Apply
   `protocols/privacy-judge-spec.md`: known public identifiers do not
   dispatch; only ambiguous private-party identifying text does.
3. **Verdict.** Any layer-1 finding OR a dispatched layer-2 BLOCK → the commit
   message is BLOCKED: surface findings, do not proceed, escalate to
   the human.
4. **Audited false-positive path.** Apply `protocols/privacy-judge-spec.md`
   for an audited semantic false positive only, with
   `Privacy-Bypass-Reason: <specific reason>` in the exact commit message
   being scanned. Never bypass a layer-1 secret finding.
5. **Fail-closed (explicit).** A layer-1 script error, or a required layer-2
   dispatch failure, or a non-conforming judge output → treat as BLOCK
   (never as PASS). This is an explicit branch, not an emergent default.

**Quality advisory (non-blocking).** In the commit carrier, the layer-2
supply the judge with these criteria for the optional `quality_note` defined in
`protocols/privacy-judge-spec.md` (body anti-patterns:
restates the diff / lists files / restates subject / body is
what-not-why). ADVISORY ONLY — it never blocks and never escalates;
carry it into the close-out report as a note.

## Step 5 — Determine whether confirmation is needed

### Delegated loom close-out exception

Evaluate this condition before any confirmation action. When
`loom-code:ship` delegates this protocol and the
initiating request already authorizes the commit and any requested push or PR,
the close-out orchestrator owns consent. Git-memory drafts the memory carrier
and does not re-confirm that authorized publish action. It may proceed only
after the privacy gate PASSes. Privacy BLOCK remains a required human stop;
delegation never authorizes a blocked carrier.

### All other calls — confirm before finalizing

Otherwise — including a direct git-memory invocation, a non-loom caller, or a
loom close-out whose initiating request does not authorize publication — briefly
tell the user what you are about to add and give them a chance to edit or veto:

> "I'm going to add `Decision:` + `Gotcha:` trailers about the gws
> scope-flag issue. OK to commit?"

## Quick reference — minimum viable memory commit

```
<type>(<scope>): <subject, imperative, ≤72 chars>

<one or two paragraphs of WHY, 72-char wrap>

Decision: <one or two sentences>
Learning: <one sentence>
Gotcha: <one sentence>
Related: PR #<N>
Co-Authored-By: Claude <version> <noreply@anthropic.com>
```

Omit any trailer that doesn't earn its line. A commit with only
`Decision:` + `Co-Authored-By:` is a valid memory-worthy commit.

### Good examples

```
refactor(slides-toolkit): i18n — EN-native tech + trilingual design

API surface is natively English, so forcing CJK into technical skills
hurts LLM readability. Design layer, in contrast, benefits from
trilingual anchors to align with the user's spoken language.

Decision: Two-layer i18n split — technical EN-native, design trilingual,
  docs kept in origin language (ZH). The alternative of single-policy
  (full-EN or full-trilingual) was rejected because the two layers have
  fundamentally different language needs.
Learning: Google Auth Platform Console (2025-01 UI refresh) localizes
  to ブランディング / 対象 / クライアント in JP — keep untranslated
  in walkthroughs so users see the same strings.
Gotcha: gws flag `-s` is a service filter, not a scope specifier;
  use `--scopes=<URL>,<URL>` for scope elevation.
Related: PR #135
Co-Authored-By: Claude Opus 4.7 <noreply@anthropic.com>
```

### Bad examples

```
# Bad: what, not why
Decision: Added new i18n policy.

# Bad: redundant with diff
Learning: Changed 25 files, 2189 insertions.

# Bad: too vague to be useful later
Gotcha: Be careful with scopes.

# Bad: ALL CAPS
MEMORY: Two-layer split adopted.

# Bad: X- prefix
X-Decision: ...
```

## Anti-patterns

- **Filling all three trailers to look thorough** — each trailer must
  carry real signal; empty ritualism dilutes the grep output later
- **Restating the diff in a trailer** — if it's visible in the diff,
  it does not need a trailer
- **Vague trailers** — `Gotcha: Be careful with scopes.` is noise;
  specify the actual trap
- **Trailer chains referencing SHAs** — SHAs get rewritten by rebase;
  always use `Related: PR #N`, never `Related: abc1234`

## Escalation

If the change is so large that a single commit can't capture the
memory cleanly, that's a signal to split the commit. One decision per
commit scales better than one commit with five decisions crammed into
one `Decision:` trailer.
