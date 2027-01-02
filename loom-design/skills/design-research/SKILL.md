---
name: design-research
description: |
  Resolve consequential evidence gaps about user problems, usage context, outcome priorities, behavior alternatives or architecture decisions. Return bounded findings to the design task; adequate evidence needs no new study.
---

# Design research

Use enough evidence to support the pending design decision, preserving the
user's established outcome, decisions and authorization. This is an on-demand
capability, not a station or an additional confirmation point.

Acquire evidence only by reading repository and supplied materials, through
online research and through dialogue with the current user. Do not recruit or contact
other participants, collect survey responses, convene groups or workshops,
conduct field observation, operate a product walkthrough, build or test a
prototype, run participant usability/accessibility tests, or run experiments
or benchmarks. These activities are outside this skill, not options awaiting
an authorization question. Published studies of them may be read and attributed;
reading a study does not mean conducting it.

## Bound the question

Identify what decision could change and the missing evidence. Inspect the
conversation, supplied artifacts and relevant repository material (past notes in
`docs/loom/research/` and each change's `docs/loom/<change-id>/research/`,
source code and existing implementations) first, then external sources where
they matter; do not add unrelated sources to fill a group. When the conclusion
depends on an external source cited by a past note, reopen the original and list
both; if it cannot be opened, state that only the past note was read. Reuse
adequate, applicable evidence; routine facts and immaterial uncertainty need no new
investigation. Do not reopen settled preferences or impose an interview quota.

Own questions about affected people, workflow, outcome priorities, behavior
options and design-owned architecture tradeoffs. Classify by the question,
not the station or whether code appears in it. Architecture research may inspect
technical sources to assess boundaries and consequences. A question about an
implementation's actual capability, compatibility, execution feasibility or
security controls belongs to engineering: separate it from the design question and identify a
bounded handoff for the host's code-owned research skill selection by skill name
at the task boundary. Do not relabel it design, read another plugin's internal
files or automatically delegate. Reuse existing applicable records for mixed
questions rather than repeating research.

## Choose the smallest useful investigation

After reuse, choose only an approach that can resolve the consequential gap.
Use these reasoning aids when useful, not as mandatory phases or a checklist:

| Pending question | Smallest useful source/dialogue approach |
|---|---|
| What problem or progress matters? | Separate problem from solution (Double Diamond); ask about a concrete past/current episode, desired progress, barriers and alternatives (Jobs to Be Done). |
| Which option serves the outcome? | Connect outcome, need and option (Opportunity Solution Tree reasoning); label unsupported needs/links as hypotheses, not validated opportunities. |
| Which premise could reverse the choice? | Identify the important weakly supported assumption; seek supporting and contradicting sources or a current-user fact, not an experiment. |
| Where might a handoff fail? | Describe steps, roles and exceptions with the user (journey/service-blueprint reasoning); a map is a described workflow, not observed performance. |
| Which quality or architecture consequence matters? | Ask what should happen under a concrete condition (quality-scenario reasoning inspired by QAW/ATAM); no workshop, formal evaluation or runtime proof is implied. |
| Does usability/accessibility guidance or a reported improvement apply? | Read original guidance/studies; compare population, task and conditions with the described design, without claiming a local test, audit or causal improvement. |

Frameworks supply questions and organization, not evidence or required outputs.
The quality-scenario prompts adapt the Quality Attribute Workshop (QAW) and
Architecture Tradeoff Analysis Method (ATAM); they do not execute those formal
methods. Use a plain focused question or source comparison when it is sufficient.

Inspect supplied workflow descriptions, observations, feedback and architecture
documents relevant to the gap. Where external evidence matters, read original
studies, official documentation or applicable firsthand reports. Retain the
inspected source's population, context, date/version and transfer limits. Search
results and inaccessible sources are leads, not inspected evidence; reconcile
contradictory accounts against their conditions instead of averaging certainty.

When a search for external sources is needed, run separate English, Japanese and
French queries for the same gap, in parallel when the tool allows it. Word each
query naturally in its language instead of translating English keywords, and keep
exact names unchanged. Add another language when primary material on the topic,
region or product is in it, from the first round if that is already known, or
when a consequential gap remains. Do not search merely to reach a language count
when repository material, known official sources or existing evidence suffice.
State in the limitations any default language that was searched and yielded
nothing usable, and in Method and rationale any default language an external
search left out and why. Translations and republished copies of one source are
not independent sources.

Ask the current user only for a missing preference or fact that cannot be
resolved independently and would change direction. Use neutral questions about
concrete experience; do not lead them toward the preferred solution or ask them
to decide technical matters answerable from evidence. Separate source claims,
user accounts/preferences, inference and unknowns. Current-user dialogue may
establish that person's stated needs, not behavior or demand across a population.
Do not invent participants or fill absent population evidence with simulated
answers. A reported preference is not observed behavior; inference is neither
consent nor feasibility evidence. Stop when support is sufficient; otherwise
return the consequential unknown, even when resolving it needs excluded work.

When proposing or materially restructuring an important design solution,
actively check for a smaller alternative that preserves the same confirmed
outcomes and mandatory constraints, including applicable correctness, security,
accessibility and compatibility requirements. Compare keeping the current
approach, narrowing user steps or roles, removing unnecessary elements, or
combining overlapping responsibilities where applicable; do not require a quota
of alternatives or deletion. For this and other material choices, identify
credible alternatives, including the current approach where viable. Choose
common criteria relevant to the outcome: for
example affected users' effort, accessibility, reversibility, operational
burden or architectural boundaries. Separate mandatory constraints from
preferences and source-supported facts from inference and unknowns. Apply the
same conditions and criteria to alternatives; no fixed matrix, dimension count
or numerical score is required. A user's preferred option is a preference,
not proof that it performs better. Support every material nested choice
separately; evidence for an overall architecture does not settle a component
choice. Disclose decision-critical unverified context before recommending. If a
preference reverses with an unknown condition, give conditional alternatives or
leave it unresolved; investigation tools do not establish the target caller,
workflow or runtime. Missing comparative evidence does not prove superiority.
Explain the smaller shape and burden removed, or the concrete reason complexity
is necessary, in the retained findings and decision impact. Revisit research
only when a consequential unresolved premise could change this comparison;
stop with adequate support or return the explicit unknown when permitted inquiry
cannot settle it. No fixed rounds are required; routine facts and reuse of
adequate evidence still return directly.

## Retain and continue the conclusion

Use [the self-contained research template](templates/research.md). Right before
writing the record, read it again in full, even if you read it earlier. Every
invocation creates or updates a Markdown record, including inconclusive work or
reuse of sufficient evidence. Save it under
`docs/loom/<change-id>/research/<sequence>-<topic>.md` for an active change,
otherwise under `docs/loom/research/<YYYY-MM-DD>-<topic>.md`, even when the note
holds private content: saving sends nothing, and you ask before sending. Only a
place named by the user or a project rule replaces this second path. Read
existing records before choosing the next unused sequence or a collision suffix;
do not invent an intent to obtain a directory. Resolve links from the saved
record's directory.

Split independently answerable questions. For the same question and conditions,
or when the user asks to continue or update a named record, read and update
that existing record's conclusion, findings, limitations, sources and `updated`
date, preserving `created` and every source it already has, and renumber the
list and the body citations together. If it uses an older layout, move only
that record to the current template and keep its content and links. A follow-up
challenge calls for reassessing support; it is not new factual evidence or an
instruction to agree. Before delivering a changed recommendation, update the
matching saved conclusion and explain the evidence or reasoning change.
Explicitly withdraw an unsupported earlier recommendation when necessary; do
not fabricate a justification. When conditions materially change, preserve the
earlier decision's basis: in a record the user asked to update, keep the dated
earlier conclusion and its evidence and state what changed; otherwise create a
linked revalidation under the new conditions. Respect frozen records and
explicit no-edit boundaries.

Keep flat metadata: `title`, `type: loom-research`, `status`, `created`, `updated`
and `tags: [loom/research]`; add `change` only for a known active change.
Dates use YYYY-MM-DD. Status is `in-progress`, `concluded` or `superseded`;
concluded may mean the question remains unsettled, not acceptance or certainty.
Summarize evidence rather than copying private documents or complete
transcripts.

Before reporting completion, read back the saved substantive conclusion,
question, conditions, findings, limitations and sources; inspect changed
content and affected claims for a longer update. Run the checks in the
template's `Sources` section. File existence, a header or a successful write
alone does not verify content. If saving is prohibited or unavailable, return
an explicitly unsaved draft and identify the missing retained record.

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

## Return to design

Return findings, the actual record path (or unsaved status) and remaining
material uncertainty to the original task. Preserve confirmed goals, user
decisions and scope. Research does not grant consent, establish implementation
feasibility without evidence, ratify documents or advance a human decision
point. Resume only work already authorized by the owning task.
