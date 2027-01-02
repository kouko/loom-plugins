---
name: engineering-research
description: |
  Resolve evidence gaps in Loom tasks or standalone engineering discussions when an unresolved premise could change a decision, including a small capability or version check. Routine lookups without a consequential gap remain ordinary work.
---

# Engineering research

Use evidence proportionate to the engineering question.

1. Check the premise. Identify the object being discussed, the question to
   answer, and the user's established outcome and constraints. Check these
   against the available conversation and artifacts. Resolve factual gaps
   yourself when possible. Ask only when an unresolved ambiguity would change
   the work's direction or requires a user preference or authorization;
   continue independent work while waiting. Do not invent a new goal.

2. Set evidence conditions before choosing methods. Identify the concrete
   unknowns that could change the pending decision and what evidence would
   sufficiently answer each under the established outcome and constraints.
   Check existing support for the same behavior, project context, version and
   conditions. A simple question can state its unknown and sufficient evidence
   in one sentence. Recheck applicability when the question changes; similar
   terminology or an earlier report alone does not establish equivalence.

3. Fill consequential gaps. Initial conversation and artifact orientation may
   establish the question, current revision and existing evidence. Before
   collecting new substantive evidence or executing a new experiment, read
   [research methods](references/research-methods.md) and
   [source policy](references/source-policy.md). Reused evidence still requires
   applicability checks. Choose the smallest method or combination that resolves
   the consequential gap; do not run every method or visit a fixed number of
   sites. Record the chosen method and why it fits.

   Gather evidence when a factual uncertainty, contradiction, repeated
   failed attempt, or unverified assumption could change the decision. Check
   relevant repository material first: past notes in `docs/loom/research/` and
   each change's `docs/loom/<change-id>/research/`, source code and existing
   implementations. For current project behavior, inspect local code,
   configuration, tests, and history. Then, for external support or practice, use
   applicable original documentation and relevant implementations or reports;
   do not infer industry consensus from a few examples. When feasibility
   depends on the environment or execution, use the smallest permitted
   experiment that answers the question. After the repository check, further
   reading, external research, and measurement are alternatives or complements,
   not mandatory steps in order; do not add unrelated sources to fill a group.
   When the conclusion depends on an external source cited by a past note,
   reopen the original and list both; if it cannot be opened, state that only
   the past note was read.
   Use an existing research tool when its scope fits. Routine lookups do not
   require this capability when no consequential gap exists. A low-cost check
   still warrants research when its unresolved premise could change the
   decision; once invoked, retain the bounded research record required below.

4. Conclude against those conditions. Relate each material condition to what
   the actual evidence supports, does not support or leaves unresolved, keeping
   observed behavior, source-supported claims, inference and untested behavior
   distinct. Stop with sufficient support; do not broaden research merely
   because more sources exist. If permitted investigation cannot settle a
   condition, retain the missing evidence and affected decision without counting
   it as met or lowering the requirement to claim completion. Keep the record
   proportionate; a short investigation can have a short record.

5. Verify this research's claims and records. Before declaring a finding,
   experiment or research document complete, inspect the actual evidence and
   use a read operation to return the saved record's substantive content:
   conclusion, question/conditions, findings, sources/provenance and
   limitations. Read a short record in full; for a longer update, inspect the
   changed content and the claims it affects. Run the checks in the
   `Sources` section of [the template](templates/research.md). A header, hash,
   file existence or successful write alone does not inspect those contents; a
   tool's completion message does not waive this check. Reuse adequate
   verification and report only checks actually performed, including any
   remaining uncertainty. If saving is prohibited or unavailable, return the
   explicitly unsaved draft instead. Ordinary implementation and delivery
   verification remains the owning task's responsibility.

## Repository research

For GitHub/GitLab repository research about behavior or implementation, inspect
the relevant source code and connected execution path. README, documentation,
search snippets, stars and discussion status alone are not implementation
verification. Follow the repository-specific requirements in the source policy.

## Building a candidate list

When a design, library or tool decision needs candidates and no credible list
exists yet, read [discovery guide](references/discovery-guide.md) before
choosing an evaluation approach. It covers package-registry, code-host and
curated-list search, production-use evidence, security and license filters, and
the user's own starred projects, and returns a candidate table for the trade
study. When credible candidates already exist, skip it and use the evaluation
approach below. Discovery builds the candidate list; it does not judge fit, and
a candidate's presence or popularity is not evidence of superiority.

## Choosing an evaluation approach

When proposing or materially restructuring an important engineering solution,
actively check for a smaller alternative preserving the same confirmed outcomes
and mandatory constraints, including applicable correctness, security and
compatibility requirements. Consider keeping the current approach, removing
unnecessary components or dependencies, narrowing abstractions, or combining
overlapping responsibilities where applicable; do not require a quota of
alternatives or deletion. For each material recommendation, identify credible
alternatives (including the current approach where viable) and compare them on
common criteria relevant to the pending decision. Separate mandatory constraints, user preferences,
supported facts, inference and unknowns. Apply comparable versions and conditions;
choose dimensions such as capability, compatibility, operating burden, failure
behavior or reversibility only when consequential. No fixed dimension count or
matrix is required. Evidence for a top-level integration does not settle a
nested tool choice: support each material choice separately. Capability counts,
popularity or a user's challenge alone do not establish superiority. Disclose
decision-critical unverified context before recommending. If a preference
reverses with an unknown condition, give conditional alternatives or leave it
unresolved; investigation tools do not establish the target caller, workflow or
runtime. Missing comparison evidence does not prove an option better.
For important additions, explain the concrete need each serves, the evidence
that a credible smaller option cannot adequately serve it, and consequential
maintenance, operating, failure or reversal burdens. Retain necessary complexity
when a smaller option fails a mandatory condition; fewer components alone is not better.
Keep this comparison in the retained findings and decision impact. Revisit
inquiry only when a consequential unresolved premise could change this
comparison; stop with sufficient support or return the
explicit unknown when permitted investigation cannot settle it. No fixed rounds
are required; routine facts and reuse of adequate evidence still return directly.

For an assessment of alternatives, design/change quality, experimental effects
or operational risks, read [evaluation selection](references/evaluation-selection.md).
Choose by the pending decision and missing evidence, not by a preferred framework
name. A factual question can be settled directly without a named framework.
Record why the selected approach fits; combine approaches only for distinct,
consequential gaps. Preserve the existing proportionate-method and source rules.

## Optional structural relationships

When branches, dependencies, interactions, state changes or competing causal
hypotheses are easier to inspect as relationships, read
[structured relationships](references/structured-relations.md). Add a compact
Mermaid diagram only when it improves the research record. Simple facts and
comparisons can remain prose or a table. Keep the findings and evidence readable
without rendering; a diagram does not establish causality or replace sources.

## Retained research records

Every invocation produces or updates a Markdown research record, including an
inconclusive investigation or a finding that existing evidence is sufficient.
Use [the research template](templates/research.md). Right before writing the
record, read it again in full, even if you read it earlier. Keep metadata flat
and the body readable in Obsidian, GitHub and plain Markdown editors. No
Obsidian plugin is required. Use standard relative Markdown links to project
artifacts and ordinary URLs for external sources; paths must resolve from the
record.

- **Split by question, not invocation.** Create one file for each independently
  answerable question. Split unrelated questions from the same invocation.
  Reopen the existing file for a continuation of the same question under the
  same conditions, or when the user asks to continue or update a named record,
  adding evidence and updating the conclusion and date. Keep every source it
  already has, and renumber the list and the body citations together. If it
  uses an older layout, move only that record to the current template and keep
  its content and links.
- **Preserve earlier decisions.** If materially different versions,
  environments or assumptions make the earlier answer inapplicable, keep its
  basis visible: in a record the user asked to update, keep the dated earlier
  conclusion and its evidence and state what changed; otherwise retain that
  record and create a separately scoped revalidation, linking the two. Do not
  silently replace the evidence on which an earlier decision depended. Respect
  frozen trial records and explicit no-edit boundaries.
- **Keep the current conclusion consistent.** A follow-up challenge calls for
  reassessing support, not agreement or invented new evidence. Change evidence
  conditions or recommendations only on an explained evidentiary basis or
  correction, not the challenge alone. Before delivering the revision, update
  the matching record's conclusion, question/conditions, findings, decision impact,
  limitations, sources and date as affected. Explicitly withdraw an unsupported earlier
  recommendation when necessary.
- **Use the active change.** Save under
  `docs/loom/<change-id>/research/<sequence>-<topic>.md`. Read existing records
  before allocating the next unused sequence; a matching filename alone is not
  proof that two records answer the same question. Use descriptive lowercase
  hyphenated filenames. Do not overwrite a different question on a collision.
- **Without an active change**, save under
  `docs/loom/research/<YYYY-MM-DD>-<topic>.md`, even when the note holds private
  content: saving sends nothing, and you ask before sending. Only a place named
  by the user or a project rule replaces this path. Add a distinguishing suffix
  on a collision. Do not invent a goal or intent just to obtain a directory.
- **Metadata:** require `title`, `type: loom-research`, `status`, `created`,
  `updated` and a `tags` list containing `loom/research`. Add `change` only when
  an actual active change is known. Dates use YYYY-MM-DD. Preserve `created`
  when updating. Keep property names and value types consistent.
- `status` is `in-progress`, `concluded` or `superseded`; it describes the work,
  not evidence quality or user acceptance. `concluded` can still mean that a
  consequential question cannot currently be settled. Explain that in the body.
- Retain every required section of the template, and every source or experiment
  with the data its `Sources` section requires. Do not fabricate missing
  observations. Save a useful summary and links, not an entire browsing
  transcript.
- Specs and plans reference relevant research records; do not duplicate their
  evidence. A separate index is optional and contains links rather than a
  second copy of the conclusions.
- An explicit no-write request or unavailable write access takes precedence:
  provide an unsaved draft and identify the missing saved artifact. Do not claim
  it was retained, override that boundary, or treat a schema check as proof of
  research quality.

## Get the note to the main branch

A note helps later work only once it is on the main branch. It goes there with
the change that uses it; for any other note, the user alone decides whether it
leaves this machine.

- **During an active change**, commit the note on that change's branch with its
  other records and ask nothing.
- **When no pull request is possible** (no Git repository, no remote that takes
  one, or Git ignores the note's path), say only where the note is saved and that
  it is not in version control.
- **Otherwise**, first look up whether the repository is public, for example with
  `gh repo view --json visibility`, and read the note and its attachments for
  anything its new readers should not see, such as people's names, private
  projects, local paths or credentials. Then end the reply with where the note
  is, that it is not on the main branch, who could read it once pushed (say so if
  the lookup failed), what you found and that you recommend removing it, and one
  question: open a pull request holding only these files, open it and merge once
  its checks pass, or leave the note where it is. This is an offer, not a
  decision point; nothing waits for the answer.

The first two cases are facts you find, never ones you bring about by starting a
change, altering the remote or what Git ignores, or choosing an ignored folder
yourself. If you did, the third case applies.

Only the user's explicit yes to sending such a note permits committing or pushing
it. An explicit request about the note itself counts; a general instruction to
commit or push finished work, wherever it is written, does not. If the yes does
not mention merging, ask about the merge once the checks finish. Without a yes,
leave the files where they are and do not ask about that note again. After a yes,
branch from the current main branch, commit only those files, follow the
repository's pull request conventions, state in the description that the note had
no independent review, and stop and report if a check fails.

## Return to the owning task

Return the decision, the actual saved record path, and remaining material
uncertainty in the conversation; resume the owning task within its
authorization. Do not start a new goal, install tools, publish anything the
user's explicit yes above does not cover, or advance a human decision point on
the user's behalf.

Research during review edits no reviewed artifact and replaces no reviewer or
acceptance testing; during Maintain it implements no fix and replaces no intent
capture. It creates no missing execution or delivery evidence: source
definitions cannot prove a past execution, and a fresh check cannot reconstruct
its output. Questions about users, outcomes or behavior priorities stay with the
owning design capability; separate mixed questions.

## Optional long-term preservation

Only when finishing a merged change with relevant research, or explicitly asked
to preserve research from an earlier merged change, read
[preservation guidance](references/preservation.md). This optional proposal
does not block the owning task or authorize a Vault write. Ordinary research
does not load this reference.
