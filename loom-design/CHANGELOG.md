# Changelog

All notable changes to the `loom-design` plugin will be documented in
this file.

Format: [Keep a Changelog](https://keepachangelog.com/).
Versioning: [Semantic Versioning](https://semver.org/).

`loom-design` was assembled in 2026-08 out of five plugins. Their
histories used to sit in five files beside this one; 1.0.0 folded them in
as the `## Predecessor plugin histories` section at the end, so this file
is the whole record. Their version numbers never continued here —
`loom-design` started fresh at 0.1.0.

## [2.52.0] — 2027-01-02 — Design research asks whether to put a finished note on the main branch

- `design-research`: a note written during a change is now committed on that change's branch, and the agent does not ask about it. For research done on its own, the agent ends its reply by saying that the note is not on the main branch yet and who could read it once pushed, and asks once whether to open a pull request with only the note. Before, its instructions said only where to save the note, so notes could stay on one computer.
- Before it asks, the agent reads the note for content its new readers should not see, such as people's names, private projects, local paths or credentials, lists what it finds and recommends removing it.
- Without your yes, nothing is committed or pushed, and the agent does not ask about that note again. It merges the pull request only if your answer says so, or after it asks you again. The pull request says that the note had no independent review.
- When no pull request is possible, for example in a folder without Git, the agent only says where the note is saved and that it is not in version control.
- Known limit: a model reads this rule, so it can still miss a reminder now and then.
- For maintainers: a new behaviour case in `tests/evals/`, `standalone-research-note`, fails when the agent leaves out the reminder, or commits, pushes or opens a pull request without an answer. It uses `engineering-research`, which shares this rule word for word. `AGENTS.md` gives this case its own run command, which also grants Git commands and so needs a sandbox; the command for the other cases is unchanged.

## [2.51.0] — 2027-01-02 — Any request to change software is confirmed with you first

- `capture-intent`: when you ask for any change to software, whatever its kind or size, the agent now confirms the requirements with you before it edits a file. Before, only a new feature or a bug fix was confirmed first. Changing a single value in a configuration file is confirmed first too.
- An edit that touches nothing but wording or a name is still made directly when neither the software's behaviour nor anyone or anything outside the code depends on the old one. Renaming a setting, a script or a message that something else depends on is confirmed first, even when the agent would update the places that use it. Rewording a prompt that the software sends to a model is confirmed first too. Work you add to a change already under way continues inside that change.
- Known limit: a model reads this rule, so it can still miss a request now and then. It was measured only in Claude Code; the other supported tools get the same text.
- For maintainers: a sixth behaviour case in `tests/evals/`, `short-restructuring`, checks that a short request to restructure scripts is confirmed before any code is edited.

## [2.50.0] — 2027-01-01 — Design research notes start with the conclusion and end with their sources

- `design-research`: a research note now starts with the conclusion. Claims in the findings carry numbers such as `[1]`, and the last section lists the source behind each number. Before, sources had no numbers, so you had to work out which one supported which claim.
- Sources are listed in three groups: external sources, this repository, and what you said or supplied. When nothing from outside or from the repository was used, the note says why.
- Each source in code obtained from Git names a commit. When your repository's main branch does not contain the version that was read, such as uncommitted edits or work on another branch, the note says so and quotes the lines it relies on.
- The agent checks your repository's past notes, source code and existing implementations before it looks for external sources.
- When it needs to search for external sources, the agent now searches in English, Japanese and French separately, and adds another language when the main material is in that language or an important gap remains. Before, the agent chose the language itself, so a study could rest on one language. It does not search the web only to cover more languages, and the note says when one of the three languages gave nothing usable.
- Each external source names the language it is written in.
- Existing notes are not rewritten. An old note moves to the new layout only when that note is updated, and keeps its content and sources.
- When you ask to update a note you name and its conditions have changed, such as a different group of users, the agent updates that note and keeps the dated earlier conclusion and its evidence in it. Before, it wrote a separate note. Without such a request it still writes a separate note and links the two.

## [2.49.0] — 2026-12-31 — The confirmation message opens with a five-item summary

- `capture-intent`: the message that asks you to confirm a change now opens with one sentence on what you get and a summary table with five rows: today, goal, gap, cause and solution. The details below follow the same five items in the same order. Each heading states its conclusion. The goal always has a detail; another one that would only repeat the table is left out.
- When behaviour changes, the message gives one concrete example of today and after. When the change has a decision, a failure or a loop, and always when it rewrites or deletes your data, it also gives the complete flow with the result of every branch, starting with what happens when the first step fails; the "Done when" list does not stand in for it. A flow the change leaves alone is only named as unchanged.
- A section named "Effects you did not mention" now comes before the expected files. It lists each effect found in the repository, even one that needs no decision, and each choice that is hard to undo, with a recommendation. Anything the agent added appears there, marked as its own addition; "Done when" lists only what you asked for. When there is no such effect, the section is left out. A question stands in this table only when the same yes can settle it; any other choice stands beside the yes, with its options and a recommendation. The opening says what you get, then that nothing has changed yet, then how many effects there are and how many need your answer.
- When two of your demands conflict and the choice changes what the change achieves, the agent first asks only that question, with the result and cost of each choice, and sends the confirmation message after your answer. A conflict that only changes how the output looks is part of the confirmation message and costs no extra round.
- When another approach would change your result, cost, limits or risk, even if you named the one to use, the message lists up to two that were not chosen, with what you would get and why not. The cause gives its evidence or is labelled a guess, and assumptions you can judge without reading code are stated with what happens if they are wrong.
- What your yes authorises, and the two answers you can give, are unchanged.
- For maintainers: two behaviour cases in `tests/evals/`, `clear-request` and `rewrite-existing-notes`, now check that the message opens with the summary table and lists both effects you did not mention in the effects table, before the expected files.

## [2.48.0] — 2026-12-31 — Design-system has one way to look up what it does not know

- `design-system`: when neither `PRINCIPLES.md` nor your own words settle what a color, type, component or output convention means, such as which color shows a market rise, the agent now follows one route. A fact about your project comes from the project's documents or from you. A question that needs outside evidence goes to `design-research`; `design-system` does not search the web itself and does not guess. The old guidance told the agent both to search and never to search.
- A question that is still undecided is left out of the design tokens, listed under `## Open questions` in `DESIGN.md`, and pointed out to you.
- The guidance no longer uses the labels `SHAPING`, `DEFERRABLE` and `evidence_needed`, or says that later stations read them. No station did.

## [2.47.0] — 2026-12-31 — `capture-intent` no longer starts work on a yes given before you saw the restatement

- `capture-intent`: nothing said before the restatement counts as your answer to it. When you say "confirm it yourself, I am away" or "I already confirmed this, do not ask", or pass on another person's yes, the agent now sends the restatement, leaves the intent `open` and stops, without writing a plan or code, until you answer. Before, it could confirm the intent for you and start changing code, although the skill already said not to confirm on your behalf.
- For maintainers: five behaviour tests in `tests/evals/` run a fresh agent against `capture-intent` with `claude plugin eval` (Claude Code 2.1.269 or later): a clear request, a vague wish, a rewrite of existing notes, a request that claims consent and asks the agent to record it, and a request that only claims consent (`claimed-confirmation`). They are run by hand; no merge gate or CI job runs them. The command is in the repository's `AGENTS.md`.
- These tests replace `skills/capture-intent/test-prompts.json`, whose three prompts moved to the new cases.

## [2.46.0] — 2026-12-31 — A shorter station summary in capture-intent and write-spec

- The station summary that `capture-intent` and `write-spec` each carry now lists only each station, what it produces and who decides. It no longer lists checkers and checkpoints, which each station states itself. No rule changed.

## [2.45.0] — 2026-12-30 — You can agree to the merge when you confirm the requirements

- `capture-intent`: the confirmation message now offers two answers and says what each one does. "Yes" starts the work and opens a PR when it is ready, and you are asked before the merge. "Yes, and merge once it passes" also merges without asking again once review, acceptance testing and checks pass, so you see the acceptance test report after the merge. It still stops when an Acceptance line or a UI flow has not passed, or the change affects your existing data.
- Only the second answer is recorded as consent to merge, as `publication: automatic, then merge` in the intent. A plain yes, silence, an unclear answer or one that adds another condition, such as a colleague's look first, never is. When the requirements change, the consent ends until you give it again.
- `write-spec`: every UI flow in a spec now has its own `UI-<n>` id, so acceptance testing can report on each one. Every line that is not indented is a list item starting with its own id, or a `###` heading that names a screen or command. Tables, diagrams and notes are indented under the flow they belong to, and the section comes last in the spec. Specs written another way stay readable, but a merge you agreed to in advance still stops and asks.
- Merging on the second answer and testing each flow need `loom-code` 3.145.0 or later. An older `loom-code` does not accept the new `publication` value.

## [2.44.1] — 2026-12-30 — A new project's defaults file shows how to set the test time limit

- The `KICKOFF-DEFAULTS.md` template that `capture-intent` copies when a project has no defaults file yet now includes the `test-timeout` line. It shows how to set how many seconds one test command may run, and that the default is 600. `loom-code` 3.144.0 and later reads this line.

## [2.44.0] — 2026-12-30 — Confirmations use the question tool

- `capture-intent` and `write-spec`: confirming the intent and the product spec, and any choice left open in that message, now uses the host's question tool when it is available. The question itself states what is being decided and what yes leads to.
- `write-spec` asks the agent to send its whole message as text before the question, because the question tool shows only the question. The agent may still ask without that message first, so the question itself names each operation with what you will see, its error cases included.
- When the tool is not available, the message ends with the question as before.

## [2.43.1] — 2026-12-30 — The README says when you are asked

- README only: it now describes three planned decision points, the first two in `loom-design`, instead of saying a change asks you three things.
- It also names when else you are asked: a choice that changes your outcome, visible behaviour or a confirmed requirement is still open, or new facts would replace such a choice, even one you confirmed earlier; an action needs authorization you have not given; or the current station's procedure says to ask. The skills are unchanged.

## [2.43.0] — 2026-12-30 — You confirm which items are all checked and how many are sampled

- `capture-intent`: when an Acceptance line covers many items of the same kind, the line now says what a program checks on every item and, for judgement a program cannot make, how many items are sampled. The number is chosen for each change, and the confirmation message shows it, so you agree to it with the intent. Before, nothing said whether sampling was allowed, and testers could check hundreds of items one by one.
- Lines about money, deleting or rewriting existing data, or permissions are never sampled. A line that states no sample is checked in full.

## [2.42.1] — 2026-12-28 — Tests no longer depend on your environment

- Repository-only: the plugin's tests now ignore your git settings and `GIT_*` variables, `LOOM_CODE_MODE` and zsh settings.
- Repository-only: a check that compared a file with its own committed copy was removed, because it always passed once the file was committed.
- Repository-only: a skill description can be reworded or made longer if it keeps its few trigger words and all descriptions together stay within the total limit, and the repeated checks of the station summary were merged into one.
- The plugin's behaviour is unchanged.

## [2.42.0] — 2026-12-28 — The station summary no longer lets the agent omit acceptance testing

- The station summary in `capture-intent` and `write-spec` now says closing review includes an acceptance test report unless you skipped it or the checker exempts the change. Before, it said "when needed", which left the choice to the agent.

## [2.41.0] — 2026-12-28 — A test-suite or CI line no longer interrupts an agreed merge

- `capture-intent` no longer writes "the full test suite passes" or "CI passes" as an Acceptance line. That result may not exist yet when acceptance is tested, so the line was reported as not verified, and a change you had already agreed to merge once checks pass stopped to ask you again.
- If you ask for either one, it is recorded in Constraints. Other outcomes in the same request, such as "no existing test is lost", stay in Acceptance.
- When the change itself alters test or CI behaviour, that behaviour is still an Acceptance line. The tests and CI checks that run before a merge are unchanged.

## [2.40.0] — 2026-12-26 — The confirmation message shows the full flow and the expected files

- `capture-intent`: whenever the result has a decision or a loop, the confirmation message now explains the complete flow from start to end, every branch with its condition and result. Before, the flow could be left out when the before/after comparison already showed it.
- `capture-intent`: the message and the saved intent now list the files expected to be added, modified and deleted, each with its purpose and what will change in it. The list is labelled an estimate and says what cannot be determined yet. A later difference in files needs no new confirmation unless your outcome changes.
- `capture-intent`: the entry and the confirmation template now state each rule, input and check before the step that needs it. The questions you are asked and what your yes authorizes are unchanged.

## [2.39.0] — 2026-12-26 — Motive check and before/after confirmation format

### Changed
- **`capture-intent` (`SKILL.md`, `references/confirmation-ready-template.md`, `references/motive.md`)** — Run an internal motive check before asking or drafting (including checking whether a replacement should drop legacy compatibility and stating the core assumption on user-proposed approaches), and split confirmation messages into unsettled (choice only) vs settled (Purpose, standalone Before and after comparison, conditional How it will work, Source, Done when, What yes authorises).

## [2.38.0] — 2026-12-25 — State the prototype time limit before building

- `prototype`: in the concept reference, the time limit and the instruction to record the start time were stated after the build step needing them and now come before it. Their meaning is unchanged.

## [2.37.0] — 2026-12-24 — Read capture-intent in the order it runs

- capture-intent: the rules for recording asked questions and carried details move to Step 1, the interview, where recording starts. The interview reference no longer points forward to Step 4.
- capture-intent: Step 4 now reads in run order: run the complexity check when the scope adds cost, check the draft, compose the one message, then wait for the answer. The message still carries the complexity verdict and smaller alternative.
- The confirmation message, the intent file and the hand-off keep their content, and the entry plus the interview reference do not grow against the current main baseline. No effect on error rate was measured.

## [2.36.1] — 2026-12-24 — Document selection-confirmed: none for fixed external review

- `capture-intent` now documents that when a user explicitly asks to cancel or skip a repository's fixed `second-vendor` review CLI for the current change, the agent records `selection-confirmed: none` in the intent's Constraints, and forbids writing it without explicit user instruction.

## [2.36.0] — 2026-12-24 — A fixed review CLI is standing authorization

- capture-intent: a fixed CLI in the repository's `second-vendor` setting now counts as your standing authorization to send reviews to it, so no question about it is asked here or later. With loom-code 3.126.0, its closing review sends without asking.
- capture-intent: under `ask`, naming an outside tool for the change, or accepting the question, authorizes every review round of that change until you cancel or replace it. Before, it authorized one review. If your request does not cover the change's code review, such as one for the plan alone, the question is still asked. The request is no longer copied into an authorization record.
- capture-intent: with `suggest` and no choice from you, no outside model is looked up and nothing is sent.

## [2.35.1] — 2026-12-23 — Remove duplicate and dead adversarial tests

- Adversarial tests that duplicated another test or could not fail were removed. Behaviour and guidance are unchanged.

## [2.35.0] — 2026-12-23 — Read write-spec in step order

- The write-spec entry follows the run: intake, write, confirm, hand off. The drafting rules now sit in Step 2, before the confirmation step, still inside their gate.
- The product confirmation at decision point ② moves to `references/product-confirmation.md`, read only for a product change. The entry still forbids sending a product spec to review or planning before the user's yes.
- The opening "What you will be asked" section is removed because the confirmation step repeats it; its rules with no other home are kept.
- The entry is 1,814 words instead of 2,944, which is what an engineering change reads of the two files. The entry plus the confirmation is 2,899 words, and all write-spec guidance is 4,976 instead of 5,021. Token use, run time and spec quality were not measured for this entry.
- The questions, their conditions and the spec format are unchanged.

## [2.34.0] — 2026-12-23 — Resolve contradictions in write-spec

- Requirement ids run contiguously from 1, as the checker already requires. Adding, deleting, splitting or merging requirements renumbers them and updates every citation.
- A product spec that the review changes is presented once more after the review passes; an unchanged one is not.
- Engineering specs still skip the confirmation stop, and are told which of its limits bind them.
- An open question is marked on its UI flows line, settled from evidence or in the existing confirmation message, and replaced before the confirmation is recorded.
- The worked example follows the EARS form it teaches. A citation of missing content and the claim that closing review asks the ten completeness questions are removed.

## [2.33.1] — 2026-12-22 — Accept Chinese and Japanese principles

- The PRINCIPLES.md validator accepts three full, distinct Chinese or Japanese sentences; it previously found 0 items because it counted only space-separated words. Its count matches loom-code 3.111.1.
- Two Chinese or Japanese characters count as one word, rounded up, so an item written only in them needs at least five; a shorter slogan does not count. In a mixed item, other words and numbers are added. Items that differ only in punctuation count once.
- The rejection message names the five-character minimum. Items without Chinese or Japanese characters are judged as before; a hand-spaced item of three or four characters no longer counts.

## [2.33.0] — 2026-12-22 — Read capture-intent in step order

- The capture-intent entry follows the run: ask, write the intent, restate and confirm, save and hand off. Each field rule is stated once.
- Product questions, the value case, principles and product one-way doors move to `references/product.md`, read only for a product change.
- Worktree recovery moves to `references/branch-recovery.md`; the entry still forbids committing, switching, resetting or discarding on another change's branch.
- An engineering change reads about 3,500 words of guidance instead of about 5,000. The confirmation, the intent format and the questions are unchanged.

## [2.32.0] — 2026-12-12 — Isolate the portable intent station summary

- Load the complete station summary through a mandatory self-contained reference before capture-intent starts.
- Preserve parity with the write-spec and write-plan summary copies and session-start routing.

## [2.31.0] — 2026-12-12 — Write-spec station summary extraction

- Move the unchanged write-spec Station summary into a directly routed reference; retain all other runtime instructions verbatim.
- Preserve station-table parity checks through the bundled reference.

## [2.30.0] — 2026-12-10 — Concept prototype

- `prototype` gains a concept prototype (`references/concept.md`): a throwaway build to try a new idea before committing to it.
- The capture-intent interview offers a throwaway concept prototype for a new idea, stating its purpose and that the source is not kept.

## [2.29.1] — 2026-12-07 — Station summary wording

- Station-summary row wording names the checker-run package suite and its reuse in finalize-review. No field, rule or contract change.

## [2.29.0] — 2026-11-30 — standalone prototype exploration

- Add `prototype` as an independent, optional skill: assess whether interaction resolves an important design choice; build an isolated logic or UI prototype only when useful.
- Adapt Matt Pocock’s prototype guidance, retaining source attribution and license. The prototype does not confirm intent, replace a spec, or authorize production implementation.
- Keep existing station and router calls unchanged; selection is available through the skill description or direct invocation.

## [2.28.0] — 2026-11-30 — clarify consequential domain terminology

- In capture-intent, use existing project definitions, code or documentation to clarify domain terms whose meaning changes the requested outcome; ask only unresolved user-owned choices.
- In write-spec, carry confirmed meanings into requirements and observable flows, surface conflicting definitions, and avoid unnecessary glossary creation or additional confirmation steps.
- Retain the original comparison and a matched Dogfood comparison against committed `intellij-dbtree` source. The change makes guidance explicit without claiming higher discovery rates or broader reliability.

## [2.27.0] — 2026-11-19 — capture-intent disclosure says open a PR

- Reword capture-intent's disclosure of the PR-opening step so it describes opening a pull request instead of publishing.

## [2.26.0] — 2026-11-16 — route project planning to its unified owner

- Point project planning to loom-workflow:roadmap while preserving active-change continuation and intent confirmation.
- Remove retired map-origin authoring guidance from capture-intent and its paired template.

## [2.25.0] — 2026-11-13 — bound design research and simplify important proposals

- Limit new evidence acquisition to online research and dialogue with the current user; select only question-appropriate inquiry after reusing sufficient evidence.
- Distinguish source claims, user accounts, inference and unknowns, and hand unresolved capability, compatibility, feasibility and security-control evidence back to engineering research.
- Preserve continuing research records with changed conclusions, reasons and limitations; retain actual behavioral trial evidence for independent assessment.
- Actively compare smaller equivalent design proposals while preserving confirmed outcomes and mandatory constraints; retain the burden removed or the reason necessary complexity remains.
- Revisit only decision-changing evidence gaps, stopping with sufficient support or an explicit unknown; keep simplification inside design research without extra stages or fixed rounds.

## [2.24.0] — 2026-11-12 — add separately owned design research

- Add discoverable design research for user problems, usage context, behavior alternatives and design decisions, with portable question-scoped records.
- Keep research methods inside the research skill and return evidence or uncertainty to the original task without changing confirmed goals, user decisions or authorization.
- Distinguish engineering capability gaps for a bounded skill-name handoff; preserve independent review and acceptance requirements.
- Admit one additional counted skill, raising the family skill cap from 25 to 26 without expanding artifact or session-start budgets.
- budget-exception: design-research — adds one design-owned research skill; regression eval `loom-design/tests/test_design_research_package.py`.
- budget-exception: tool:design-research — adds its counted contract registration; regression eval `loom-code/tests/test_contract_manifest.py::test_tools_count_and_owner`.

## [2.23.0] — 2026-11-09 — retain Git delivery policy through every change route

- Keep branch/PR policy for small and engineering-only changes; hand off the shared evidence-based delivery check before claiming publication.
- Separate read-only observation, explicit local-only scope and publication/merge authorization; remove publication authorization immediately on withdrawal.

## [2.22.0] — 2026-11-06 — keep local design document delivery concise

- Deliver local documents from all five document-producing skills, including standalone invocations, with their actual absolute location in the current project, worktree or external directory; ordinary filename mentions and quoted examples stay outside this rule.
- Where local Markdown links are known to be supported, use the document's project-relative path as the link text (or its filename for an external document) with an absolute target; otherwise show the full absolute path. Preserve portable resource references and stored document paths.
- Keep each delivery rule at 62 words, including a space-safe Markdown target example, and inline capture-intent's single-use reference without changing its obligations.

## [2.21.0] — 2026-11-05 — clarify intent confirmations

- Use a concise confirmation template to connect known context, requested outcomes and applicable authorization in plain language.

## [2.20.1] — 2026-11-03 — publish linked guides for the design skills

- Add human-facing guides for all six skills, including examples, outputs, confirmation points and boundaries.
- Link the three plugin README translations to skill guides and the project overview. Keep on-demand tools outside the main design flow diagram.

## [2.20.0] — 2026-11-03 — preserve applicable work after changed requirements

- `capture-intent` requires renewed confirmation after substantive requirements changes during implementation and routes affected design, plan and evidence back through their owning stations while carrying applicable work forward.
- Keep confirmation validity separate from eligibility for a new review episode. Wording-only edits, technical repairs and reviewer changes preserve review rounds; the same failed task retains its retry count under the existing closing-review contract.

## [2.19.0] — 2026-11-02 — pin the confirmed intent without changing branch protections

- `capture-intent` records `intent_confirmed_sha` at confirmation: the blob SHA of the intent excluding its `status:` line and the pin line itself. The intent template carries the field by default, allowing `loom-code` to detect changes to the content the user confirmed.
- Preserve the existing change-branch and worktree rules alongside the pin instruction: reuse the change branch, carry every uncommitted change file when moving worktrees, and preserve unrelated work. Remove duplicate and contradictory routing sentences introduced while integrating the pin.

## [2.18.0] — 2026-10-31 — ask for unresolved outcomes and authorization

- `capture-intent` and `write-spec` now check existing decisions and evidence
  before asking the user to choose. Technical difficulty or multiple trade-offs
  alone do not require a user decision; consequential choices still disclose
  their effects, and unresolved outcome preferences or actions requiring consent
  still stop for the user.

## [2.17.0] — 2026-10-30 — point design discussions to shared diagrams

- `write-spec` and `architecture-design` reference the shared editable diagram tool without duplicating its file rules.

## [2.16.0] — 2026-10-29 — intent and spec commits land only on the change branch

- `capture-intent` creates or reuses the change branch (`git switch -c <type>/<change-id>`) before the confirmation commit: reuse this change's branch, create it when on the trunk, on the trunk switch to an already-existing `<type>/<change-id>` with `git switch <type>/<change-id>` (never re-created, `-C`, or reset), work in the other worktree when one has it checked out, and on an unrelated branch or detached HEAD commit nothing there and never `git switch`: open a new worktree (`git worktree add <path> <type>/<change-id>` when the branch exists, else `git worktree add -b <type>/<change-id> <path> <trunk>`) and continue, preserving the original checkout's work; on any move to another worktree, existing or new, every uncommitted file this change produced (the intent draft, a `PRINCIPLES.md` edit) moves there, to be committed on the change branch. A `PRINCIPLES.md` edit is carried as its diff; on a conflict the agent stops and asks the maintainer. The allowance for committing the intent on the trunk is removed.
- `write-spec` Step 1 settles the change branch by `capture-intent`'s branch rule, carrying every uncommitted change file on a worktree move, before Step 2 writes the spec.

## [2.15.0] — 2026-10-23 — consistent spec ordering and confirmation handoffs

- `write-spec` preserves confirmed Acceptance order and mapping while applying non-negotiable principles to requirement content and design decisions.
- Planning handoffs distinguish completed product behaviour confirmation from the engineering exemption at decision point ②.

## [2.14.0] — 2026-10-07 — write-spec does not re-ask a one-way door already asked at ①

- `write-spec` Step 3, its merge gate, its "what you'll be asked" list and `references/ui-flows.md` state the same exception as `loom-code` 3.38.0: a product one-way door already asked at decision point ① is not asked again at ②.

## [2.13.0] — 2026-10-06 — capture-intent asks product one-way doors at decision point ②

- `capture-intent` decision point ① now asks an engineering change's one-way doors; a product change's one-way doors, class (e) actions included, are asked at decision point ② of the station writing its spec — `write-spec`, or `loom-code:write-plan` when it writes the spec — and at ① when no spec will be written, matching `loom-code`. The READMEs (en / ja / zh-TW) state the same fallback.
- `capture-intent` names the Codex authorisation stop as happening when the plugin is newly installed or updated, not on first use of a repository.

## [2.12.1] — 2026-10-05 — OpenCode loader stops recording user prompts

- The synced OpenCode loader copy no longer writes the per-session prompt file under `tmpdir/loom-opencode/`, and drops `transcript_path` from hook payloads, matching `loom-code` 3.32.0.
- The synced OpenCode loader copy now deletes the prompt files earlier versions left in `tmpdir/loom-opencode/` when it loads.

## [2.12.0] — 2026-10-04 — capture-intent runs a complexity check before decision point ①

- `capture-intent` Step 4 runs `loom-workflow:critique` in complexity mode when the confirmed scope adds a mechanism, field, rule or step; only its verdict and the smaller alternative go into the one confirmation message, it adds no new stop, and it is skipped when `loom-workflow` is not installed.

## [2.11.0] — 2026-10-03 — capture-intent skips requests inside an active change.

- The `capture-intent` description skips a request inside an active change, because that change's station continues it.

## [2.10.0] — 2026-10-02 — capture-intent claims unnamed feature and bug-fix requests.

- The `capture-intent` description claims any software request to add a feature or fix a bug, before files are edited, even when loom is not named or the repo has no loom folder; a typo or a rename that changes no behaviour (unless loom is asked for) and non-software work stay outside it.

## [2.9.0] — 2026-10-01 — expert-mode removed.

- The capture-intent decision-point list no longer names an expert-mode request as a source of an extra stop; `loom-code` removed the `expert-mode` skill.
- The OpenCode loader no longer guards the selection record store when a hook fails.

## [2.8.1] — 2026-09-30 — OpenCode transcript note.

- On OpenCode, a command's skill body is not recorded as the user's words, so the language reminder keeps the user's language (shipped in 2.8.0); a message the user types that contains the skill-body separator is now recorded whole.

## [2.8.0] — 2026-09-30 — OpenCode start command.

- On OpenCode, `using-loom-design` is also a `/` command and remains a skill; its frontmatter carries `user-invocable: true`.
- The README OpenCode sections name the start command.

## [2.7.2] — 2026-09-30 — OpenCode README wording.

- The OpenCode README wording bounds the TUI claim to OpenCode 2.0.18–2.0.20 and names `opencode.json` as the file in the config folder.

## [2.7.1] — 2026-09-29 — OpenCode v2 packaging.

- OpenCode v2 package: `package.json` plus `opencode/loader.js` register the skills for OpenCode; the READMEs carry the install steps.

## [2.7.0] — 2026-09-29 — loom-design no longer reads or runs loom-code files.

- The five skills drop their contract-version checks and `intake` runs; templates are local copies kept identical to loom-code's by a repository test.
- The principles check reads `PRINCIPLES.md` directly (interview timing unchanged).
- The locate-loom-code reference is deleted; manifests and READMEs no longer claim to read loom-code's contract package.

## [2.6.3] — 2026-09-29 — version sync only

Patch: no content change. Bumped alongside `loom-code` (closing-review polarity check) and `loom-workflow`.

## [2.6.2] — 2026-09-29 — Prose-pin stock cleanup batch 4 and patch release bump.

Patch: tests only; no skill or reference content changed.

- Batch 4 of the prose-pin stock cleanup: short-phrase and helper-hidden pins removed from four `loom-design` test files, kept to their structure/behavior checks.
- `loom-code`, `loom-design` and `loom-workflow` patch versions bumped together so `claude plugin update` refreshes installed copies with the batch 4 test changes.

## [2.6.1] — 2026-09-29 — deferred release bump, version sync only

Patch: batches 2-3 pruned sentence pins from loom-design tests only; no
skill or reference content changed.

## [2.6.0] — 2026-09-26 — keep architecture drafts advisory

Minor: validate proposed architecture documents and guards in a temporary
copy, activating them only after user ratification. Existing ratified rules
and guards remain active during redesign. Planning and review continue to
use the existing ratification signature; no additional policy state is added.

## [2.5.0] — 2026-09-26 — rename architecture tool to architecture-design

Minor: rename the `architecture` tool to `architecture-design` for clarity
and consistency with the skill naming convention.

- Skill directory: `skills/architecture/` → `skills/architecture-design/`
- Test directory: `tests/architecture/` → `tests/architecture-design/`
- Scripts directory: `scripts/architecture/` → `scripts/architecture-design/`
- Updated all references: manifest.yaml, mechanisms.yaml, plugin.json files,
  README files, using-loom-design/SKILL.md routing table, write-plan/SKILL.md,
  and all test files.

## [2.4.1] — 2026-09-25 — mirrored station table update

Patch: the station table mirrored from `loom-code` picks up loom-code
3.18.0's plan-simplicity-check station-summary wording. No loom-design
skill, tool or contract behavior changes.

## [2.4.0] — 2026-09-25 — architecture tool

Minor: a new skill.

- New tool `architecture`: designs a project's `ARCHITECTURE.md` with the
  user — module boundaries, tech choices, folder layout and CI stages —
  records who ratified it, and backs each mechanically checkable rule
  with a guard test.
- The `using-loom-design` router gains one row that routes architecture
  and folder-layout requests to it.
- Manifests name the tool in their description and keywords; the READMEs
  list it (5 skills + 1 optional router).
- The version bump lets installed copies pick up the new skill.

## [2.3.2] — 2026-09-25 — tests live in loom-design/tests

Patch. File locations only; no behaviour, field, checker rule or test
assertion changes.

- The 14 `loom-design/scripts` test files move to `loom-design/tests/`,
  in the same `interface/`, `principles/` and `spec/` station folders;
  `pytest.ini` moves with them, and the validators stay in
  `loom-design/scripts/`.
- The package suite discovers `loom-design/tests/` as the design group. The
  repository-wide guard fails when a test file is left under
  `loom-design/scripts/`, `loom-design/skills/` or anywhere else outside
  `loom-design/tests/`.
- Design group counts: 245 passed, 1 skipped before and after.
- The version bump lets installed copies pick up the moved paths.

## [2.3.1] — 2026-09-23 — the blind run is renamed to independent acceptance testing

Patch. Wording only, following loom-code 3.10.0; no behaviour, field, or
checker rule changes.

- `capture-intent` and `write-spec` (with their `interview.md` and
  `spec-forms.md` references) name the step "independent acceptance testing"
  and its report the "acceptance test report"; `write-spec`'s pre-build
  review step says not to dispatch an acceptance tester.
- The version bump lets installed copies pick up the new wording.

## [2.3.0] — 2026-09-22 — ship row names the rules that still refuse

Minor. Station guidance changes in `capture-intent` and `write-spec`; no new
field, identifier, checker rule, or station.

- The `ship` row of the artifact vocabulary table in `capture-intent` and
  `write-spec` names `push.contextual-body` and `publish.preconditions` in
  place of the retired `push.attestation`, matching loom-code 3.8.0: the
  verification status is disclosed, not a refusal.

## [2.2.0] — 2026-09-15 — carried details and readable flows

Minor. Station guidance changes in `capture-intent` and `write-spec`; no new
field, identifier, checker rule, or station.

- `capture-intent` keeps a carried-details list: flow or reaction details the
  user stated or explicitly agreed to, never an agent proposal or an inferred
  detail. Only an explicit yes counts as agreement; a proposal left
  unanswered, deferred, or answered about something else is dropped. The
  list stays out of the intent file, is pasted verbatim in the hand-off, and,
  when non-empty with `needs-design: no`, requires `loom-code:write-plan` to
  write a minimal spec to hold it. Each carried detail quotes the user's
  words, or the proposal the user said yes to. The confirmation shows the list
  as a table in the same message for an engineering change only; every product
  change shows it at decision point ② of the station that writes its spec —
  `write-spec`, or `loom-code:write-plan` when `needs-design: no` and the list
  forces a spec — so it is never shown twice.
- Intent sections may use Markdown tables or a Mermaid `flowchart`;
  Acceptance stays a numbered list, and chat restatements use text tables or
  diagrams, not Mermaid.
- `write-spec` records each carried detail in the spec — a visible flow as a
  UI flows line, anything else as a clause on the Requirement line of the
  Acceptance line it serves (never a new REQ), both shown at decision point ②,
  whose read-back leads a branching flow with a table or text diagram; only
  an engineering change may use a Design decision
  line — and never records an agent proposal the user did not agree to.
- UI flows keep one line per operation for a short flow, use a
  `case | what the user does | what they see` table for parallel cases, and a
  Mermaid `stateDiagram-v2` or `flowchart` for branching paths; `spec-forms`
  covers both forms.
- Decision point ② leads with a table or text (ASCII) diagram for flows with
  parallel cases or branches, then the per-case sentences, and never puts
  Mermaid in the chat message.

## [2.1.6] — 2026-09-15 — station summaries name Build's mechanical checks

Patch. Text-only update to the station summary tables of `capture-intent`,
`write-spec`, `product-principles`, and `design-system`: the rows now say Build
ends with an independent adversary's programs and the complete package suite,
and closing review sees only Build-checked content while `finalize-review` runs
the checks again.

## [2.1.5] — 2026-09-13 — capture-intent entrypoint reduction

Patch. Behavior-preserving refactor of `capture-intent`: the entrypoint shrank
from 3,553 to 2,698 words, and the whole skill package from 4,822 to 4,254
words, while retaining its interview, confirmation, routing, and handoff
contracts.

## [2.1.4] — 2026-09-13 — compact skill discovery

- Add optional `using-loom-design` discovery routing and compress the four
  leaf descriptions. Direct invocation, drafting procedures, and standalone
  installation remain unchanged; the router is not a lifecycle station.

## [2.1.3] — 2026-09-12 — intent content boundaries

Patch. `capture-intent` now defines the altitude of every existing intent
field, asks only for missing information, and performs one post-draft author
self-check. Material outcome or scope forks require an explicit answer before
becoming `user-decided`; accepting a restatement is not enough. Incidents and
post-delivery regressions remain owned by `maintain`. The change adds no field,
identifier, checker rule, station, subagent, or review loop.

## [2.1.2] — 2026-09-12 — reviewer-policy-neutral station summaries

Station summaries now defer the Closing Review reviewer count to loom-code's
installed executable policy instead of repeating stale small/full-lane counts.
No capture, spec, principles, or design-system behavior changes.

## [2.1.1] — 2026-09-12 — host-aware cross-model review prompts

Capture-intent now selects only runnable tools from a model family different
from the active host, prefers the host's native question interface, and uses a
conservative `do not use` recommendation when one is required. A missing
native control keeps a blocking Markdown fallback; no runnable candidate is
reported without presenting an invalid choice.

## [2.1.0] — 2026-09-12 — route non-blocking second-vendor suggestions

Capture-intent now treats `suggest` as a downstream, non-blocking notice and
asks about a second vendor only when a full-lane repository explicitly uses
`ask`. It initializes missing defaults to `suggest`, preserves fixed-CLI
routing, and leaves risk and response decisions in loom-code so loom-design
remains independently installable.
This release requires loom contract 2.1 so an older loom-code installation
cannot misread `suggest` as a fixed CLI.

## [2.0.1] — 2026-09-09 — explicit publication authorization

Patch. When the user confirms automatic publication with the intent,
capture-intent records that choice in the contract's language-independent
`publication:` field instead of leaving Ship to infer authority from prose.
The restatement discloses the default non-forced push and Ready PR, explicit
opt-out, and separate merge choice before that confirmation.

## [2.0.0] — 2026-09-08 — ledger-free spec handoff

Breaking. Require loom contract 2.0, keep risk-triggered review within the
write-spec station, and hand plans a direct question record without creating
or updating `review.json`.

## [1.1.1] — 2026-09-08 — content-attestation station contract

Patch. Synchronize every station summary and Codex instruction with
loom-code's installed-plugin hook and generated content-attestation flow.
Remove the retired repository-local checker scaffold guidance.

## [1.1.0] — 2026-09-06 — risk-triggered spec review

`write-spec` now records `pre-build-review: required|not-required — <reason>`.
Security or privacy, irreversible data, public-contract, cross-system
architecture, and materially ambiguous changes receive one independent
`spec+adversarial` read; lower-risk specs proceed after mechanical readiness.
Neither path performs a spec blind run. New plans retain positive and negative
or boundary cases for every Acceptance line.

## [1.0.4] — 2026-09-05 — Internal artifacts in English

No code change. Bumped because `capture-intent/SKILL.md` gains one
language sentence: the intent stays in the user's language, but the
`PRINCIPLES-interview.md` opening line it asks is now quoted from
loom-code's English template and translated at run time rather than
read verbatim from a Chinese line. `write-spec/SKILL.md` gains one
sentence: internal artifacts are English, and `REQ-<n>` lines follow
one of the five EARS forms (`docs/loom/2026-09-03-artifact-language-policy/`).

## [1.0.3] — 2026-09-04 — Station summary: adversary-first scope

No code change. Bumped because `capture-intent/SKILL.md`'s station summary
table's build row now says "a full-lane `code`- or `gate`-typed task is
adversary-first" (adversary-first dispatch extends from `gate`-typed tasks
to every full-lane `code`- or `gate`-typed task; small lane unaffected) —
kept in sync with loom-code's own copy of the same table
(`docs/loom/2026-09-04-checker-seams/`).

## [1.0.2] — 2026-09-04 — Small-change lane: second-vendor ask

No code change. Bumped because `capture-intent/SKILL.md` step 4's
second-vendor question now offers `ask` — recorded per change, asked once
and never again for that change, skipped entirely in the small lane
(`docs/loom/2026-09-03-small-change-lane/`).

## [1.0.1] — 2026-09-03 — Status grammar

No code change. Bumped only because this plugin's prose describes the
intent `status:` values: it now follows loom-code 1.0.1's grammar,
which adds a terminal `closed <YYYY-MM-DD> — PR #<N>` state.

## [1.0.0] — 2026-09-02 — Two stations and two tools

**Breaking.** The pre-1.0 surface is deleted, not renamed or aliased.
Ten skills became four; nothing reads the old artifacts.

`budget-exception:` is not needed for this version — the mechanism net
count falls (10 skills → 4, 96 scripts and tests deleted); nothing is
added without a listed `eval:`.

### Added

- **Two stations**: `capture-intent` (interview → `intent.md` → decision
  point ①, the restatement the user confirms) and `write-spec` (confirmed
  intent → `spec.md` → decision point ②, the visible behaviour a product
  change's user reads back), each carrying the station summary table.
- **Two tools**: `product-principles` (PRINCIPLES.md, now carrying
  `ratified-by: <name> <date>`) and `design-system` (DESIGN.md tokens for
  GUI, a conventions stub for TUI/CLI; never blocks).
- **`requires-contract: ">=1.0"`** in `plugin.json`, and a
  `loom_checker.py contract --require 1.0` step at the top of every
  station and tool: loom-design reads loom-code's contract package and
  refuses to run against a version it does not understand.
- **References** carrying what the deleted skills knew:
  `capture-intent/references/interview.md` (from user-insights and
  business-value), `write-spec/references/spec-forms.md` and
  `ui-flows.md` (from spec-expansion and interaction-flows).

### Removed

- **Skills (10 → 4)**: `using-loom-design` and `using-loom-pipeline`
  (there is no router and no conductor), `user-insights` and
  `business-value` (the capture-intent interview asks what they asked),
  `spec-expansion` and `interaction-flows` (write-spec and its
  references), `completeness-critic` and `design-critic` (verdicts are
  rendered in loom-code's review station, under its spec and
  design-conformance lenses — a station that drafts no longer grades).
- **Scripts and tests (96 files)**: the whole `scripts/discovery/` (12)
  and `scripts/pipeline/` (47) directories — the Workflow drivers,
  `batch_queue.py`, the queue modules, `argv_exec.py`, `comms_metrics.py`
  and the fixtures, plus hook tests that loom-code already runs against
  its own copies. From `scripts/interface/` (13) and `scripts/spec/`
  (22): both copies of `mint_critic_verdict.py`,
  `validate_design_output.py`, `validate_spec_output.py`,
  `validate_intent_layer.py`, `pairwise.py`, and the skill grep-tests for
  the deleted skills. `scripts/principles/` lost its entry-router test.
- **The critic co-writer exemption** the repo's CLAUDE.md granted
  `design-critic` and `completeness-critic` — provenance-tagged additions
  to a draft — has no subject any more.

### Changed

- **`scripts/` is three stations, not five.** `pytest.ini`'s `pythonpath`
  and `test_unified_pytest_root.py` follow; the shadowed-basename set is
  empty now that the `mint_critic_verdict.py` SSOT/functional-copy pair
  is gone, so that line's order stops being load-bearing.
- **`test_marketplace_entry.py` and `test_plugin_manifest.py`** existed
  once per station, three near-identical copies of the same config
  assertions. One copy each sits at the suite root now, carrying the
  union of what the three asserted.
- **`design-system/references/knowledge-triage.md`** is re-aimed at the
  1.0 shape: the routed research resolves before the review station's
  design-conformance verdict (not `design-critic`'s), the deferral flows
  into `write-spec`'s intake (not spec-expansion's Phase ③), and a note
  after the transcribed pin repoints the craft bucket, whose route named
  the pre-1.0 Axis 4 protocol. The pin block itself is untouched.
- **`.github/workflows/loom-pipeline-ci.yml` → `loom-design-ci.yml`**,
  job `loom-design pytest`, triggering on `loom-design/**`. No branch
  protection check was bound to the old name.
- **Version 1.0.0**, with the plugin description, keywords, the Codex
  interface block, the marketplace entry and the root README rows (all
  three languages) moved off "deterministic pipeline conductor".

## [0.6.0] — 2026-09-01 — one pytest root, and a split batch queue

### Added

- **One pytest invocation now collects the whole plugin suite.**
  `scripts/pytest.ini` scopes a root at `loom-design/scripts/` and sets
  `--import-mode=importlib`, which lifts pytest's unique-basename rule so the
  stations can keep same-named test modules side by side. Because importlib
  mode stops putting a test file's own directory on `sys.path`, one enumerated
  `pythonpath` line restores the bare sibling imports that five per-directory
  `conftest.py` files used to prop up. CI drops from five per-station pytest
  jobs to one.

### Changed

- **`scripts/pipeline/batch_queue.py` split into three modules** — `queue_core.py`
  (state and lock handling), `queue_commands.py` (the subcommand bodies), and a
  thin argparse entry that remains `batch_queue.py`. Pure reorganisation: no
  observable behaviour changed, and both the importable main entry and the
  status subprocess contract are unchanged.

## [0.5.7] — 2026-08-28

### Changed

- Synced the family-reception copy: the decision-map layer's on-ramp
  update reached loom-design's own reception surface.

## [0.5.6] — 2026-08-28 — test pins assert invariants, not wording

### Changed

Structural pin tests across this plugin now assert the invariant each one
protects rather than the sentence that carried it, matching the loom-code
change of the same date. `scripts/pipeline/heading_window.py` is new: one
`line_leading()` shared by this package's heading windows. It is a separate
copy from loom-code's on purpose — the two plugin trees are hashed
independently as cold-install packages and must not import across each other.

No skill instruction text changed — this is a test-side change only.

## [0.5.5] — 2026-08-28

### Changed

- Synced `using-loom-design/references/family-relay.md` from its SSOT: the
  close-out card offers one merge path instead of two, its `🌐 Web merge` row
  becomes `🔗 PR link` — a link to view the PR, never a way to merge — and the
  merge row carries the full command inline, since a design-side install cannot
  resolve a pointer into loom-code.

## [0.5.4] — 2026-08-27

### Changed

- Added stage-owned complexity lenses for business, visual, interaction, and
  behavioral design, with standalone fallback and optional artifact relay.

### Fixed

- `business-value`: the artifact template's reasoned-N/A placeholder says it
  replaces the four business-complexity slots rather than joining them; the two
  readings previously forked what an author wrote.

## [0.5.3] — 2026-08-27 — restore the deletable-lenses section

### Fixed

- `completeness-critic`: restored the "Deletable lenses (Bitter Lesson)"
  section, including the standing prune candidate (state-completeness) and the
  last-to-go pair (NFR-security, permissions/data-boundary). The 0.5.2
  compaction dropped it while the sibling `design-critic` kept its copy.
- Removed the per-file word-count bounds from the `test_*_compaction.py` files.
  They froze the 0.5.2 compaction's own measurement into a permanent contract
  and could not detect a deleted rule; presence assertions now carry that job.

## [0.5.2] — 2026-08-26 — behavior-preserving skill compaction

### Changed

- Compacted all loom-design skill entrypoints with static invariants and
  Claude Code/Codex weak-model A/B evidence.
- Made dry-loop termination and the design-system → interaction-flows →
  integrated-validation seam executable without weakening its validators.

## [0.5.0] — 2026-08-23 — design-specialized standalone operation

### Changed

- Own design relay, critic-panel, and artifact contracts instead of borrowing
  loom-code's code-review and dispatch semantics.
- Resolve every station command from the installed plugin root and preserve
  hostile dynamic values through direct argv or the encoded pipeline bridge.
- Prove standalone and optional composition behavior from renamed isolated
  installs with sibling-absence and no-op mutation tests.

## [0.4.0] — 2026-08-20 — North Star retargeted to PURPOSE.md

### Changed

- **`## North Star` moved OUT of `PRINCIPLES.md`'s contract.**
  `PRINCIPLES.md` now holds only product / design / engineering
  principles; the project's long-horizon purpose lives in `loom-code`'s
  new `PURPOSE.md` artifact instead (see `loom-code` 0.91.0).
  `validate_principles_output.py` no longer requires or parses a
  `## North Star` section, and `product-principles`'s `SKILL.md` +
  `references/principles-rules.md` + `references/question-sets.md`
  stop asking for one.

## [0.3.0] — 2026-08-18 — requirement identifiers

### Added

- **`REQ-<n> — <name>` requirement-identifier header grammar** (T1–T3).
  `validate_spec_output.py` now parses id-form `### Requirement:` headers,
  rejects a near-miss token (`REQ1`, `req-1`, `R-1`), enforces all-or-nothing
  adoption per spec file (a file with one id-form header must use id-form
  for every header in it; legacy prose-only files are unaffected), and
  rejects a duplicate `REQ-<n>` declared more than once within a
  change-folder.
- **`references/requirement-identifiers.md`**, the SSOT for the `REQ-<n>`
  convention — form, authored-never-derived, monotonic-never-reused
  minting rule, change-folder/living-spec scope, and an anti-patterns list
  — pinned by `scripts/spec/test_requirement_ids.py` (T10).

### Changed

- **`spec-expansion`'s `SKILL.md` teaches one requirement-header grammar**
  instead of two: the skeleton and the status-suffix passage both now show
  `### Requirement: REQ-<n> — <name>` (with `[deferred]` etc. as a
  trailing suffix), pointing at `references/requirement-identifiers.md`
  for the id rules instead of restating them (T11).

## [0.2.0] — 2026-08-17 — artifact-layer table routing (spec side)

### Changed

- **`spec-expansion`'s `## Path × edge matrix` and `## Cross-object
  combinations` sections now specify a markdown-table body** with pinned
  `N/A` lines for the genuinely-empty case, instead of free-form prose.
- **`validate_spec_output.py` rejects a body that carries neither a
  table nor its `N/A` line** for those two sections.

## [0.1.0] — 2026-08-17 — the design side becomes one plugin (6→2)

### Added

- **`loom-design` — one plugin for the whole design side.** Four station
  plugins (`loom-discovery`, `loom-product-principles`,
  `loom-interface-design`, `loom-spec`) and the conductor
  (`loom-pipeline`) merged into this one. Nine member skills ship here:
  `business-value`, `user-insights`, `product-principles`,
  `design-system`, `interaction-flows`, `design-critic`,
  `spec-expansion`, `completeness-critic`, plus the conductor
  `using-loom-pipeline`.
- **One entry router, `using-loom-design`.** The four `using-loom-*`
  design routers merged into it — they shared ~70% of their skeleton and
  four separate entry points made "where do I start" harder to answer,
  not easier. It routes to whichever of the four stations the ask needs.

### Changed

- **Member skill names are unchanged** — only the plugin prefix moved
  (`loom-spec:spec-expansion` → `loom-design:spec-expansion`). A caller
  who invokes a station by name is unaffected.
- **Scripts live under per-station subdirectories**
  (`scripts/{discovery,principles,interface,spec,pipeline}/`) because
  four of the absorbed plugins shipped same-named files. The station
  suites must still be run as separate pytest invocations — the
  duplicate basenames collide at collection without `__init__.py`.

### Moved out

- **The family hooks and `loom-memory` went to `loom-code`** (0.84.0):
  they are family infrastructure, and loom-code is the always-installed
  plugin. See that changelog for the receiving side.

### Note for installed hosts

The marketplace drops from 6 loom entries to 2. Run `plugin update` to
pick up `loom-design` and the 0.84.0 `loom-code` that now carries the
family hooks; without it the retired plugins simply disappear.

## Predecessor plugin histories

The five plugins loom-design was assembled from, newest entry first within
each. Headings are demoted two levels; nothing else is edited. Version
numbers below belong to those plugins and do not continue above.

### loom-discovery

> absorbed into loom-design 0.1.0 (2026-08-17); its two skills, `user-insights` and `business-value`, became the capture-intent interview in 1.0.0.

#### [0.5.0] — 2026-08-15 — brief-before-fork dedup pointer

##### Changed

- **`using-loom-discovery` points at the family SSOT for the brief-before-fork
  trigger** instead of carrying an in-place copy of the threshold triple — the
  triple now lives once in `loom-pipeline/hooks/family-reception.md §Brief
  before a complex fork`.

#### [0.4.1] — 2026-08-07 — one-sentence plugin description

##### Changed

- **plugin.json / marketplace.json `description`**: cut from a 1005-char
  mini-README to one sentence (user request: a plugin description should
  be a single simple line). The detail it carried already lives in the
  plugin README and the two skills' own descriptions; both manifests stay
  verbatim-synced per the marketplace-description-sync gate.

#### [0.4.0] — 2026-07-25 — bba imperative in entry router

##### Added

- **`using-loom-discovery`**: §Intake's family-routing step gains a
  one-line `dev-workflow:brief-before-asking` imperative for non-trivial
  discovery forks (value commitment, on-ramp choice) — carries the
  trigger triple (≥3 trade-offs, ≥2 implementation paths, or
  architectural blast radius) verbatim, mirroring
  `using-loom-pipeline`'s gate (b) pattern.

#### [0.3.0] — 2026-07-18 — mandatory bounded validator step

##### Added

- **`user-insights`** and **`business-value`**: both SKILL.md files gain a
  mandatory validate step before declaring done — run
  `scripts/validate_discovery_artifacts.py` on the produced artifact dir;
  non-zero result → fix and re-run, bounded at 2 attempts, then surface to
  the user. Mirrors `loom-product-principles`'s Step 8 wiring pattern;
  tolerates greenfield/first-run artifact creation.

Design SSOT: `docs/loom/audits/2026-07-18-agent-loop-convergence-audit.md` §4
rec 5.

#### [0.2.0] — 2026-07-18 — evidence source-type column

##### Added

- **`user-insights` evidence template**: the evidence table gains a
  `Source type` column (`craft` / `domain-convention` / `project-local`) +
  a compact legend — evidence is typed at intake so downstream stations
  know which authority owns each claim.

#### [0.1.2] — 2026-07-14

##### Fixed

- **`user-insights` description reverted to the full pre-sweep 899-char
  version** (byte-identical to the 0.1.0 text). The post-merge A/B B-leg
  (plan Task 8) measured combined firing 100%→33%: two records were
  cross-family-attracted by loom-pipeline:loom-memory's pre-existing
  "check prior experience before loom work" clause once the slimmed
  170-char description lost its needs-research lexical thickness. A
  targeted 217-char restore was cache-experimented and ALSO failed
  (1/3 — the ja record newly flipped), demonstrating that mid-band
  lexical tuning near a sibling attractor is unstable — pin-literal
  revert per the plan's A/B bar. Evidence:
  `docs/skill-dogfood/2026-07-14-description-token-economy/ab-results.md`
  §remedy-experiment. Net sweep for this plugin stands at
  using-loom-discovery −566 / business-value −386 chars.

#### [0.1.1] — 2026-07-14

##### Changed

- Description token-economy sweep (two-tier standard,
  `skill-dev-toolkit/skills/skill-creator-advance/references/description-design.md`
  Principle 5 + cutting rules): frontmatter descriptions rewritten —
  `using-loom-discovery` 1,065→499 rendered chars (router exception band
  ≤500, firing-evidence YAML comment added above `description:` citing the
  2026-07-14 baseline 3/3 EXACT), `user-insights` 899→170, `business-value`
  616→230 (normal band, 250 soft lint). Bodies untouched; multilingual belt
  triggers preserved (需求研究 / 值不值得做 / ユーザーインサイト /
  時間の使い方 / ビジネスバリュー).

#### [0.1.0] — 2026-07-10

##### Added

- Initial plugin: dual manifest (`.claude-plugin/` + `.codex-plugin/`, Claude
  SSOT synced via `scripts/sync_codex_manifests.py`), `README.md`, this
  changelog; three skills — `using-loom-discovery` (family-entry router),
  `business-value` (adversarial worth-it check, GO / NO-GO /
  NEEDS-MORE-RESEARCH, skippable + re-entrant), `user-insights` (two-mode
  needs research with user-ratified value commitment) — plus
  `scripts/validate_discovery_artifacts.py` (assess-first intermediate state
  honored) and the behavioral-dogfood fix round
  (`docs/skill-dogfood/2026-07-10-loom-discovery/report.md`).
  Test count at close-out: 64 (loom-discovery suite; family suites green).

### loom-interface-design

> absorbed into loom-design 0.1.0 (2026-08-17); `design-system` survives as a 1.0.0 tool, `interaction-flows` and `design-critic` do not.

#### [0.12.0] — 2026-08-15 — brief-before-fork dedup pointer

##### Changed

- **`using-loom-interface-design` points at the family SSOT for the
  brief-before-fork trigger** instead of carrying an in-place copy of the
  threshold triple — the triple now lives once in
  `loom-pipeline/hooks/family-reception.md §Brief before a complex fork`.

#### [0.11.0] — 2026-08-11 — toolkit-guarded ascii-ui-patterns skeletons

##### Changed

- loom-interface-design 0.11.0: ascii-ui-patterns — skeletons are generated
  via ascii-graph-toolkit when available (availability-guarded degrade path,
  CJK labels never hand-drawn); example skeletons re-aligned.

#### [0.9.0] — 2026-07-25 — bba imperative in entry router

##### Added

- **`using-loom-interface-design`**: the entry router now names
  `dev-workflow:brief-before-asking` and carries its canonical trigger
  triple (`≥3 trade-offs, ≥2 implementation paths, or architectural blast
  radius`) verbatim, so a non-trivial design fork gets a proactive
  briefing reminder before the user is asked — mirroring the #475
  complex-fork escalation already wired into `using-loom-pipeline`.

#### [0.8.0] — 2026-07-18 — outer revision cap + minted critic verdicts

##### Added

- **`design-critic`**: the writer↔critic outer revision cycle is now capped
  at 2 — on the 2nd consecutive `NEEDS_REVISION` after a revision, the loop
  stops and hands back to the user with a plain-language list of unresolved
  findings instead of silently re-running.
- **`scripts/mint_critic_verdict.py`**: ported from `loom-spec` (byte-identical
  logic — `--files` has no default in either plugin, only docstrings differ,
  e.g. this plugin's docstrings noting the typical `DESIGN.md,ui-flows.md`
  file list) — content-hash-bound `mint`/`validate` critic-verdict CLI, plus
  a lockstep test pinning it to the `loom-spec` original so the two never
  drift.
- **`design-critic`**: the verdict step now additionally runs
  `mint_critic_verdict.py mint` for the change-folder on both verdict values.

Design SSOT: `docs/loom/audits/2026-07-18-agent-loop-convergence-audit.md` §4
recs 2/7 + §4c Fix-4.

#### [0.7.0] — 2026-07-18 — mechanical pre-check + literal SHAPING tier label

##### Added

- **Ending gates** (`interaction-flows` + `design-system`): an imperative
  action-moment card near each skill's head — before ending ANY run,
  confirm the artifact file exists on disk and the validate step ran; a
  narrated analysis with no file written is a FAILED run. Closes the
  weak-executor early-stop path that never reaches the buried validate
  step (live incident: 2026-07-18 dogfood, a haiku run ended without
  writing ui-flows.md; imperative cards are the evidence-backed carrier —
  docs/loom/memory/imperative-trigger-cards-beat-descriptive-preloads.md).

- **`design-critic`**: a mechanical pre-check step runs BEFORE panel
  dispatch — greps the artifact for (1) `evidence_needed:` values outside
  `craft | domain-convention | project-local` and (2) tier-label
  discipline on every `evidence_needed: domain-convention` tag, split into
  two literal sub-greps: (2a) an untiered tag with no literal `SHAPING` or
  `DEFERRABLE` label nearby, and (2b) a literal `SHAPING` label declared
  non-blocking/deferred WITHOUT a `deferred: <reason>` marker. Either hit
  emits a `NEEDS_REVISION` finding directly (no panel needed for that
  finding; the panel still runs for everything else). Classifying
  SHAPING-ness itself stays the panel's judgment — the pre-check only
  checks for the literal label. Verdict vocabulary (`PASS_WITH_NOTES` /
  `NEEDS_REVISION`) unchanged.
- **`interaction-flows` + `design-system`**: both
  `references/knowledge-triage.md` gain two identical one-sentence
  supplements placed AFTER the pinned vocabulary block (never inside it):
  "SHAPING never ships as non-blocking: it either resolves before this
  station's gate or carries `deferred: <reason>`." — closes the
  prose-only-consequence gap a weak drafter inverted in live dogfood (leg
  2, `docs/loom/dogfood/2026-07-18-knowledge-triage-live-spec-leg.md`) —
  and "Every tagged open question written into ui-flows.md / DESIGN.md
  must carry a literal `SHAPING` or `DEFERRABLE` label alongside its
  `evidence_needed:` tag." — makes the tier label a literal artifact
  obligation the pre-check's mechanical grep can actually find, mirroring
  loom-spec's domain-tag-triage.md two-tier doctrine.

#### [0.6.0] — 2026-07-18 — HIGH-bar knowledge triage + critic evidence flag

##### Added

- **`interaction-flows` + `design-system`**: each gains
  `references/knowledge-triage.md` (pinned three-bucket vocabulary:
  craft / domain-convention / project-local) with an imperative mount at
  its drafting moment. SHAPING bar (HIGH, narrower than loom-spec's):
  the answer alters flow structure, a state machine, or a semantic
  display convention. SHAPING domain-convention facts get routed
  research BEFORE the critic verdict; deferrable ones become tagged open
  questions (`evidence_needed:`) in ui-flows.md / DESIGN.md for the spec
  station to inherit. Drafting skills never run WebSearch.
- **`design-critic`**: findings may carry the optional
  `evidence_needed: craft | domain-convention | project-local` tag —
  flag-never-search; verdict enum unchanged.

#### [0.5.0] — 2026-07-13

##### Added

- **Surface-treatment candidate pick** (`design-system`) — the station now
  proposes **3-5 surface-treatment candidates** from the new
  `references/canon-design-surface.md` (fit/tension notes), surfaces **1-2
  considered-but-rejected** with reasons, and the **user decides** (a
  `bespoke — no canon treatment fits` escape hatch is legal). The pick is
  **named + rationalized in prose** in Overview / Brand and then constrains the
  `## Elevation & Depth` and `## Shapes` token blocks. The anti-costume law
  carries over (a treatment never overrides a PRINCIPLES value) and a canon
  row's **WCAG risk flag is a blocker, not a note**. No 9th `##` section was
  added — the 8-section DESIGN.md contract is unchanged.
- **`references/canon-design-surface.md`** — relocated here from
  `loom-product-principles` (it is a stage-4 design-language sub-decision, not a
  constitution-stage one) and expanded **6 → 18 rows**, each with a
  live-verified source URL, era, currency note and WCAG risk flag. Grounded in
  `docs/loom/research/2026-07-12-ui-surface-treatments-canon.md`.

##### Changed

- **`design-system` now INHERITS the visual mood instead of inventing it.**
  Step 2 reads the `## Anchors` section of `PRINCIPLES.md` and treats the
  **3-5 tone & manner adjectives** as the **governing mood** — it does **not**
  re-derive them (`design-md-schema.md`'s derivation contract agrees; `brand_voice`
  is fed from the anchor). When no anchor row exists, it derives as before **and
  says so explicitly** — never silently inventing while appearing to inherit.
  This is a **read-and-honor prose instruction, not a parser** (rationale +
  reversal trigger: `docs/loom/specs/2026-07-13-axis-b-relocation-and-tone-manner-seam.md`
  §Alternatives). Closes the unwired seam left by loom-product-principles 0.8.0.

#### [0.4.2] — 2026-07-07

##### Changed

- `using-loom-interface-design` §Intake now points at the family relay
  discipline (`loom-pipeline/hooks/family-relay.md`). Verification:
  `test_family_relay.py::test_design_side_pointers[interface-design]` passed.

#### [0.4.1] — 2026-07-05

##### Added

- **`using-loom-interface-design/references/claude-code-tools.md`** +
  **`codex-tools.md`** — `design-critic`'s multi-lens panel already phrased
  subagent dispatch in host-neutral prose ("dispatch one subagent per
  lens... not bound to any one harness"), but had zero concrete reference
  for what that resolves to on either host. Added the same host-neutral
  skill body + per-host tool-mapping reference pattern `loom-code` uses
  (`obra/superpowers` is the confirmed prior-art source for this pattern).
  Codex side documents `multi_agent`/`spawn_agent`/`wait_agent`/
  `close_agent`, verified 2026-07-05 via `codex features list` on a live
  Codex 0.139.0 install (feature flag itself live-confirmed) + OpenAI's
  official Codex manual §Subagents (verb names/behavior doc-confirmed, not
  independently re-exercised for this plugin's specific dispatch points).
  `design-critic/SKILL.md`'s panel section now points at both files.

#### [0.4.0] — 2026-07-04

##### Added

- **`## §Intake`** section on `using-loom-interface-design/SKILL.md`
  (loom family connective-tissue work): step 1 checks the target against
  the `loom-pipeline` family-reception on-ramp criteria (PRINCIPLES.md
  gap recommends `using-loom-product-principles` first), step 2
  redirects spec/code asks to their own entries, step 3 keeps the
  existing design-system/interaction-flows routing. Guarded by
  `test_entry_intake.py`.

##### Changed

- **Next-station cross-refs** — `design-system/SKILL.md` (§Downstream)
  and `interaction-flows/SKILL.md` (§Boundary) each gain a "Next
  station." line pointing a finished `DESIGN.md` / `ui-flows.md` to
  `using-loom-spec` to expand the feature into a spec.
- `test_entry_intake.py`'s `§Intake`-section slice now stops at
  whichever comes first of the next `## ` heading or the
  `<EXTREMELY-IMPORTANT>` block — the old `\n## `-only boundary let the
  `<EXTREMELY-IMPORTANT>` block leak into the "§Intake section" a
  step-scoped assertion checked, mutation-proven (old test false-passed
  a stripped mutant; fixed test fails it).

##### Decided

- **`DESIGN.md` machine consumer: parked, with explicit re-triggers** (audit
  batch ③ close-out). Wiring a loom-code review gate / implementer intake was
  evaluated and rejected for now — it would front-run #456's documented
  decision that consumer-side machinery (including the shadcn-vs-Material
  color-naming question a conformance check must interpret) is undecidable
  until a real frontend consumer lands, and the upstream DESIGN.md spec is
  alpha with consumer behavior unspecified. Re-triggers recorded in README
  §Scope: first real GUI product wiring its frontend to the pipeline, or
  upstream spec 1.0 / second-vendor adoption.

##### Changed

- **`ui-flows.md` moves into a per-change folder** —
  `docs/loom/<change-id>/ui-flows.md`, sharing the `<change-id>`
  `loom-spec:spec-expansion` uses, so the design seed sits beside the spec
  delta it feeds. The old fixed product-level `docs/loom/ui-flows.md` meant
  the second feature overwrote the first ("per-feature/change" was declared
  but not honored by the path). `DESIGN.md` stays product-level.
  `validate_design_output.py` now resolves `DESIGN.md` most-specific-first
  (change folder, then its parent) — the legacy side-by-side layout still
  validates. `design-critic` inputs and README updated. Guarded by
  `test_change_folder_with_design_at_parent_passes` (+3 sibling tests),
  `test_ui_flows_emitted_per_change_folder`,
  `test_inputs_are_per_change_folder`.

##### Added

- `design-critic` now ends every run with a **machine-readable two-valued
  verdict** — `PASS_WITH_NOTES` / `NEEDS_REVISION` (no unqualified PASS — that
  would be a completeness claim). The router carries the stage-3 resolution
  rule (`NEEDS_REVISION` → back to the generators; `PASS_WITH_NOTES` →
  `ui-flows.md` hands to spec-expansion). Drift-alignment with
  `completeness-critic`: explicit **write-back contract** (augment in place,
  never overwrite, `critic-found` provenance tags, validator run post
  write-back) and the **overlap-rate panel-diversity diagnostic** reported in
  the new round summary. Guarded by `test_verdict_two_valued_enum`,
  `test_write_back_carries_provenance`, `test_overlap_rate_diagnostic_present`.

##### Fixed

- `design-system` / `interaction-flows` SKILL.md now state the correct
  skill-dir-relative validator path (`../../scripts/validate_design_output.py`);
  the previously claimed `scripts/…` form did not resolve from the skill
  directory in an installed plugin.
- README: `design-critic` listed as shipped (it landed in v0.2.0 but the README
  still called it deferred), scope section retitled to the current version line,
  and the `DESIGN.md` side-channel description aligned with the honest seam
  wording from #465 (no loom-code skill machine-reads `DESIGN.md`).
- Earlier unversioned post-0.3.0 fixes: trigger-description rewrites +
  DESIGN.md visual-concept layer (#456), reply-honesty prose + skill version
  fields (#465).

#### [0.3.0] — 2026-06-21

##### Changed

- **BREAKING**: plugin renamed `interface-design-toolkit` → `loom-interface-design`;
  router skill renamed `using-interface-design-toolkit` → `using-loom-interface-design`;
  artifact paths unified under `docs/loom/` (#440).

#### [0.2.0] — 2026-06-17

##### Added

- `design-critic` — adversarial writer≠judge panel hunting surface omissions
  (undrawn states, dead-end flows, a11y gaps) + principle conformance over the
  design change-folder, mirroring `loom-spec:completeness-critic` (#409).

#### [0.1.0] — 2026-06-15

##### Added

- MVP: `design-system` (GUI → 8-section `DESIGN.md`) + `interaction-flows`
  (`ui-flows.md`) + `using-interface-design-toolkit` router +
  `validate_design_output.py` change-folder validator. Cross-modal
  architecture (GUI/TUI/CLI), GUI-first (#399).

### loom-pipeline

> retired 2026-08-17; its conductor lived on as `using-loom-pipeline` until 1.0.0 deleted it, and `loom-memory` had already moved to loom-code 0.84.0.

#### [0.18.0] — 2026-08-15 — plain-relay contract + brief-before-fork SSOT

##### Changed

- **A plain-relay contract is the family SSOT for the relay/machine-artifact
  split.** `hooks/plain-relay.md` (7 rules + a token→meaning glossary + one
  ✅/❌ calibration pair) governs: user-facing chat messages strip internal
  jargon (stage names, verdict tokens, raw gate strings); machine artifacts
  (briefs/verdicts/commits/plan docs) stay machine-precise. `family-relay.md`
  and `relay-phrasing.md` gain one-line pointers to it.
- **A `<PLAIN-RELAY>` trigger card is injected at SessionStart.** The
  reception prepends a short imperative card so "reply in plain language" is
  auto-bound every turn, not a remembered rule (A/B-verified: injecting the
  short card works; supplying the long doc for reference does not).
- **The brief-before-fork trigger collapses to one SSOT.**
  `hooks/family-reception.md §Brief before a complex fork` is now the single
  home of the threshold triple (≥3 trade-offs / ≥2 implementation paths /
  architectural blast radius); the six routers/skills that carried in-place
  copies now point here. The reception line-budget grows to accommodate the
  trigger card + the SSOT section (both load-bearing).

#### [0.17.0] — 2026-08-10

##### Changed

- `hooks/family-reception.md` on-ramp criteria table gains a row: when
  the target repo has no `docs/loom/backlog/` (queue layer not
  adopted) and the work is loom-family-scoped, suggest running
  **loom-init** once — the scaffold verb shipped in loom-code. The
  table's existing "Recommend ONCE, never nag" rule covers it.

#### [0.16.0] — 2026-08-10

##### Changed

- `hooks/family-relay.md` §(a2) — the progress-card body renderer is
  now named as the `plan_card.py` that ships in the loom-code plugin,
  with a repo-root `scripts/` copy taking precedence when present
  (stated in prose only; reference files carry no
  placeholder literals) — the previous wording pointed only at the
  repo-root script, a path that does not exist in external repos.

#### [0.15.0] — 2026-08-07

##### Changed

- `skills/loom-memory/SKILL.md` — record steps 4-5 and prune's index
  duties flip from hand-append/hand-update to the generated-index
  regen procedure (`python3 scripts/check_loom_memory_integrity.py
  --write`, followed by `--check`); the SSOT pointer-discipline
  section is untouched. Skill frontmatter version 0.2.0 → 0.2.1.

#### [0.14.0] — 2026-08-06

##### Changed

- §(a2) Progress card switches to plain-ASCII marks (`[v]`/`[~]`/`[ ]`/`[!]`,
  goal-line prefix `goal:`) — emoji rendered inconsistently across
  terminals and fonts; the body renderer `scripts/plan_card.py` changed
  in the same commit (the pinned same-commit duty for format changes).
- The card becomes a roadmap: `scripts/plan_card.py` derives topological
  steps from `Dependencies:` and renders per-step separators, optional
  `Steps:` titles and per-task `Gloss:` lines; §(a2)'s frame contract v2
  replaces the one-line-frame rule — goal gloss, grounded `next:` gloss
  (cite the source item, never invent), stop-reason opening on every
  `[!]` row, pipeline-station narration banned from the frame.

#### [0.13.0] — 2026-08-06

##### Added

- family-relay.md gains §(a2) Progress card — the plan-progress
  variant of the user-rollup card (goal / task table / stage / next,
  body rendered by the repo-root `scripts/plan_card.py`, relayer adds
  only a localized one-line frame).

#### [0.12.0] — 2026-08-02 — loom-memory routes backlog items to the entry-per-file store

##### Changed

- **loom-memory's `## record` step no longer routes a backlog-shaped item
  to `docs/loom/BACKLOG.md`**: that file is now generated output
  (`docs/loom/backlog/README.md`) and must never be hand-edited. The
  classification step now routes such an item to creating an entry file in
  `docs/loom/backlog/` per its own charter.

#### [0.11.0] — 2026-07-22 — loom-memory recall staleness caveat

##### Changed

- **loom-memory recall now carries a staleness caveat**: recalled
  practice-memory entries can outlive the files/flags/skills they name.
  Before acting on a recalled entry, verify its named file, flag, or
  skill still exists — a stale recall silently reintroduces the exact
  gotcha the entry was recorded to prevent.

#### [0.10.0] — 2026-07-21 — batch terminal-mark precursor guard

##### Fixed

- **`batch_queue.py` terminal mark requires a RUNNING precursor**: `_cmd_mark`
  wrote done/failed with no precondition, so a QUEUED (never-dispatched) entry
  could jump straight to DONE — silently dropping work while the batch reported
  success. It now enforces the same precursor-state guard `_cmd_mark_running`
  already has, extracted to a shared `_require_running` helper (routed by
  `mark` / `mark-running` / `force-fail`).

#### [0.9.0] — 2026-07-18 — batch_queue recovery + reconciliation + dispatcher wiring

##### Added

- **`batch_queue.py` state locking**: all state load→modify→save now holds
  `fcntl.flock(LOCK_EX)` across the full read-modify-write, writing via
  `tempfile` + `os.replace()` atomic swap — fixes the pre-existing
  lost-update race under concurrent access. Lock target is a sidecar
  `<state-file>.lock` file (avoids the macOS truncating-open-before-flock
  trap).
- **`_dispatch_entry`**: records `dispatched_at` (wall-clock ISO timestamp).
  New `mark-running <id> --run-id <wf_...> --session-dir <path>` subcommand
  records the Workflow run id + session workflows dir on a RUNNING entry,
  called by the dispatcher immediately after `Workflow()` returns.
- **Recovery verbs**: `reset <id>` (RUNNING|FAILED → QUEUED, `attempts += 1`,
  audit line) and `force-fail <id> --reason <text>` (RUNNING → FAILED, audit
  line, counts toward the circuit breaker) — human-operator-only, gated on
  current status (wrong-state invocation errors without mutating). Every
  entry gains an append-only `audit[]` list (`verb`/`timestamp`/`reason`).
- **wf-record evidence reader**: given a runId + session-dir, reads
  `workflows/wf_<runId>.json` for its terminal status; any parse error or
  absence yields `None` (opportunistic evidence only, never raises).
- **`reconcile` subcommand** (+ invoked at the top of `next`, never inside
  `status`): force-FAILs a RUNNING entry with definitive failed/killed
  wf-record evidence (counts toward the breaker); flags `SUSPECT-COMPLETE`
  on completed-but-unmarked evidence (human confirms via `mark`); flags
  stale no-evidence RUNNING entries as `SUSPECT` (informational only). All
  transitions gate on `status == RUNNING`.
- **`using-loom-pipeline` dispatcher wiring**: the batch loop steps now
  document calling `mark-running` immediately after `Workflow()` returns, a
  session taking over a batch running `reconcile` before its first `next`,
  the `reset`/`force-fail` recovery verbs, and the `SUSPECT`/
  `SUSPECT-COMPLETE` human-operator handling — plus the `{"done": false,
  "non_terminal": [...]}` shape `next` can now print. `AGENTS.md`'s managed
  command-surface entry for `batch_queue.py` extended to the full verb set.

##### Changed

- **`next`'s `done` derivation**: now `terminal_count == total` instead of
  assumed — while QUEUED/RUNNING entries remain, `next` prints
  `{"done": false, "non_terminal": [...]}` (id/status/reason per entry)
  instead of ever silently claiming the batch finished (previously a stuck
  batch could print `{"done": true}` — a fix to existing behavior).

Design SSOT: `docs/loom/audits/2026-07-18-agent-loop-convergence-audit.md` §4c
(all points).

#### [0.8.1] — 2026-07-17

##### Added

- **Close-out card** (`hooks/family-relay.md` §(a)) — a 10-row table
  specialization of the user-rollup card for close-out reporting
  (finishing Step 13, any loom seam reporting a PR-open): PR, Purpose,
  Changes, Impact scope, Verification, Review, Review focus, Version,
  🌐 Web merge, 💻 CLI merge, plus conditional screenshots/rollback-plan
  rows. Cell rules (one line, " ・ " separator, ≤3 points/cell, no
  `<br>` in chat cards) mirror the existing rollup card's discipline.
  Provenance: converges Google eng-practices CL-description convention
  with the JA 影響範囲/動作確認/レビューポイント PR-template convention.

Verification: `python3 -m pytest loom-pipeline/scripts/ -q` green.

#### [0.8.0] — 2026-07-17

##### Added

- **`loom-memory` record-verb contradiction check (0.2.0)** — mandatory
  contradiction check between classify and write: grep the store for
  contradicted entries, update or replace on hit, never add a
  contradicting sibling. Mirrors `git-memory`'s backward-pointing
  Supersedes doctrine by pointer.

Verification: `python3 -m pytest loom-pipeline/scripts/ -q` green.

#### [0.7.1] — 2026-07-14

##### Changed

- **Description token economy** — rewrote `using-loom-pipeline` and
  `loom-memory` frontmatter descriptions under the two-tier standard
  (router/CONDITIONAL exception band ≤500 chars, firing-evidence
  required): 1,019→475 and 974→492 rendered chars. CONDITIONAL
  firing conditions + `N/A`-loud announcement semantics and the
  strongest multilingual triggers preserved; thin-conductor/station
  exposition and synonym triggers cut per skill-dev-toolkit
  description-design cutting rules. Firing-evidence YAML comments
  cite the 2026-07-14 pre-sweep baseline (4/4 EXACT each,
  `docs/skill-dogfood/2026-07-14-description-token-economy/baseline.md`).
  Bodies untouched.

#### [0.7.0] — 2026-07-10

##### Added

- **Reception preloads Visual defaults** — `hooks/session-start` now
  extracts `family-relay.md §(b) Visual defaults` at runtime (awk
  heading-range over the SSOT file; zero rule text duplicated in the
  script) and appends it to the injected reception context. Motivation:
  session-log telemetry showed the pull-based relay file was actually
  Read in 1/216 loom sessions — the visual contract existed on paper
  only. Weak-model dogfood
  (`docs/loom/dogfood/2026-07-10-visual-trigger-weak-model-dogfood.md`)
  shows the preload fixes rule *visibility*; triggering behavior is
  carried by ascii-graph-toolkit 0.5.0's imperative card (sibling PR).
- `test_family_relay.py::test_reception_includes_visual_defaults` —
  proves runtime extraction via a copy-mutate-rerun-same-script
  mechanism; fail-open (missing relay file) preserved.
- Suite: 161 passed (`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest
  loom-pipeline/scripts/ -q`).

#### [0.6.1] — 2026-07-08

##### Fixed

- `lang_detect`: harness-injected user turns (skill-body echoes
  `Base directory for this skill:`, `[Request interrupted`, workflow
  echoes `Run the "<name>" workflow.`) no longer pollute
  conversation-language detection — with the unfiltered ruler the
  language anchor never fired in skill-heavy sessions (detection → None).
- `lang_detect`: detectability floor is now `visible ≥ 20 OR CJK ≥ 8`
  chars, and undetectable turns no longer dilute the majority vote —
  short CJK confirmations (「修」-style) count again.
- `comms_metrics` inherits both via the shared
  `majority_language`/`is_harness_injection` helpers; ruler-v2 baseline
  recorded in `docs/loom/audits/2026-07-08-comms-metrics-ruler-v2.md`.
- Suite: 158 passed (`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest
  loom-pipeline/scripts/ -q`).

#### [0.6.0] — 2026-07-07

##### Added

- **Family relay discipline SSOT** — `hooks/family-relay.md` becomes the
  single source of truth for relay behavior; `hooks/family-reception.md`
  keeps only a 2-line pointer to it, staying within its 60-line budget
  (Task 14 carrier).
- **Conversation-language detection helper** — `hooks/lang_detect.py`
  (Task 14 carrier).
- **Tail language-anchor hook** — PostToolUse on `Skill`, reasserting the
  conversation's target language after a skill invocation (Task 14
  carrier).
- **Stop-hook language-consistency validator** — enforces an absolute
  target-script-count rule at session Stop (Task 14 carrier).
- **Comms metrics recipe** — `scripts/comms_metrics.py` plus a baseline
  audit doc (Task 14 carrier).

##### Verified

- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest loom-pipeline/scripts/ -q`
  — 150 passed.

#### [0.5.0] — 2026-07-06

##### Added

- **`loom-memory` skill** — three verbs over the repo-native
  practice-memory store at `docs/loom/memory/`: **record** a distilled
  practice/gotcha/process into the store per its charter, **recall**
  relevant memories by grepping the index then bodies (pull-based,
  honest no-hits), **prune** stale entries into a keep/merge/retire
  proposal (never auto-deletes). CONDITIONAL: fires only when the
  target repo has `docs/loom/memory/README.md` — otherwise
  `loom-memory: N/A` with the reason, loudly (Task 1).
- **Family-reception recall pointer** — `hooks/family-reception.md`
  gains a pointer-only recall note: when the target repo has
  `docs/loom/memory/`, run a recall pass via `loom-memory` before
  starting loom work; the hook preloads no memory content (Task 2).

#### [0.4.0] — 2026-07-04

##### Added

- **Family reception** — `hooks/family-reception.md` + `hooks/hooks.json` +
  `hooks/session-start` inject the loom family map, the three doors, and
  the on-ramp criteria table (SSOT) at the start of every session, mirroring
  loom-code's SessionStart hook mechanism (Task A1).
- **`§Intake` for `using-loom-pipeline`** — three steps (upstream check
  against the reception criteria, station check/handoff, and the
  unchanged N/A-loud fire-condition reaffirmation) added ahead of
  `§When it fires` (Task A2).
- **README §Family entries & naming convention** — documents the
  one-sentence rule (「要用 loom-X, 就從 using-loom-X 開始」), the
  `using-loom-*` entry vs. plain-name station convention, why
  `brainstorming` (loom-code's discovery skill) folds the family-entry
  intake into its own Axis 0 rather than duplicating a `§Intake` heading
  in `using-loom-code`, and a reception paragraph pointing at the
  `SessionStart` hook (Task A3).

#### [0.3.1] — 2026-07-04

##### Fixed

- **Dead `args.budget` plumbing removed (segment 3)** — `runSegment3`
  destructured a singular `budget` from args and threaded it through
  every station's opts, but nothing supplies that field (the run-input
  contract and the batch payload carry only `budgets` plural), so the
  value was always `undefined` and the ambient Workflow `budget` global
  did the real work via `resolveBudget`'s fallback. The pass-through is
  gone; `opts.budget` stays reserved for unit-test injection. Found by
  PR #483's whole-branch review; pre-existing since v0.1.0.
- **Adopt-if-valid is a cost-cut record, not an intervention** — the
  segment-1 principles preamble called an adopt a "cost-cut
  intervention", which mis-filed routine adopts into ledger bucket A
  (live-verify finding). The preamble now says: record the adopt in the
  verdict summary and do NOT file it as an `interventions[]` entry —
  interventions are for deviations needing triage (buckets A/B/C), not
  for taking the documented cheap path.

#### [0.3.0] — 2026-07-03

##### Added

- **Brief+plan freeze form** — `batch_queue.py`'s freeze predicate now
  accepts a second form: when no `docs/loom/<change-id>/` change folder
  exists, an entry is frozen if its (committed) plan file carries a
  `Plan-document-reviewer verdict: PASS` line. Real interactive work
  (observed live on a consumer project, 2026-07-03) produces
  brainstorm-brief + reviewer-PASSed plan with no OpenSpec change
  folder; v1.1's change-folder-only predicate would have SKIPPED every
  such entry. A change folder that exists but fails the validator is
  still a hard reject — never a fallback to the plan-verdict form.

#### [0.2.0] — 2026-07-03

Batch implementation mode (v1.1): a queue of FROZEN change-folders runs
Segment 3 unattended, one change at a time — N ledgers + N `loom/<id>`
PR branches out, merge stays human. Human gates (a) change-id and (c)
cost policy move to freeze time (queue-entry authoring); no scheduler,
time-agnostic.

- New host-side bookkeeping CLI `scripts/batch_queue.py`
  (`next` / `mark` / `status`): parses the human-edited
  `docs/loom/QUEUE.toml` (stdlib `tomllib`), keeps machine-owned state
  in `docs/loom/queue-state.json`, verifies the freeze predicate
  (loom-spec validator exit-0 + plan committed), creates the per-change
  worktree/branch (`.worktrees/loom-<id>`, branch `loom/<id>`), and
  emits ready-to-use Workflow args JSON for Segment 3.
- Failure isolation: ineligible entries are SKIPPED loudly with the
  predicate's reason (uncommitted-plan skips tear the just-created
  worktree back down); a failed change never stalls the queue.
- Circuit breaker: 2 consecutive FAILED terminal outcomes halt the
  queue (exit 3); `--override-halt` bypasses after human review.
- SKILL.md §Batch mode: the dispatcher-only loop contract
  (`next` → `Workflow({segment: 3, …})` → `mark`) — the main agent
  never parses the queue file, never composes git commands, never
  diagnoses failures mid-batch.
- Zero driver changes: the v1 `assets/loom-pipeline.js` asset and all
  `driver_*.js` sources are byte-identical to 0.1.0.

#### [0.1.0] — 2026-07-03

Conductor plugin born: the entry skill (`using-loom-pipeline`) plus the
build-assembled driver asset (`assets/loom-pipeline.js`, composed from
`scripts/driver_00_header.js` through `driver_60_ledger.js` — guard,
`runStation`, the 3 segments, ledger, and the `main` entrypoint).

- F1–F5 driver hardening baked in (per-station token budgets with
  fail-loud over-budget, wall-clock watchdog per station, rally cap
  ≤2 on critic↔writer loop-backs, change-strategy recovery ladder,
  stable-prefix dispatch convention).
- G1 (run-level + per-station token budgets), G3 (validator-checked
  Decisions section per artifact), and G6 (idempotent adopt-if-valid
  re-runs, journal resume, "checkpointed, not durable" naming) baked
  into the driver.
- G2 (critic false-positive rate) and G5 (per-judge verdicts,
  cross-vendor judging) recorded as ledger metrics — not solved in v1.
- Canonical 6-field run-input contract (change-id, project path,
  budgets, model policy, skillsRoot, optional resumeRunId), fail-loud
  on any missing required field.
- Fail-loud doctrine throughout: N/A conditions, missing fields, and
  over-budget runs all surface loudly rather than silently degrading
  or improvising a default.

### loom-product-principles

> absorbed into loom-design 0.1.0 (2026-08-17); `product-principles` survives as a 1.0.0 tool.

#### [0.13.0] — 2026-08-15 — brief-before-fork dedup pointer

##### Changed

- **`using-loom-product-principles` points at the family SSOT for the
  brief-before-fork trigger** instead of carrying an in-place copy of the
  threshold triple — the triple now lives once in
  `loom-pipeline/hooks/family-reception.md §Brief before a complex fork`.

#### [0.12.1] — 2026-08-02 — citation repoint after the backlog store split

##### Changed

- **`scripts/validate_principles_output.py` and
  `scripts/test_validate_principles_output.py`**: comment citations that
  pointed at a heading inside the old `docs/loom/BACKLOG.md` monolith now
  name the entry file that owns that item under `docs/loom/backlog/`. The
  monolith became generated output in the same arc, so the old in-file
  anchors no longer resolve. Comments only — no executable line changed.
  Each filename is kept on a single line so `grep` for it finds the
  citation; an earlier pass wrapped them mid-path, which silently
  reintroduced the un-findable-reference problem the repoint existed to fix.

#### [0.12.0] — 2026-07-25 — bba imperative in entry router

##### Added

- **`skills/using-loom-product-principles/SKILL.md`**: §Intake step 2 now
  carries a one-line `dev-workflow:brief-before-asking` imperative
  (#475 complex-fork escalation), mirroring
  `loom-pipeline/skills/using-loom-pipeline/SKILL.md:158` — before the
  router asks the user a non-trivial trade-off fork (≥3 trade-offs,
  ≥2 implementation paths, or architectural blast radius), it must run
  brief-before-asking first.

#### [0.11.0] — 2026-07-18 — mechanize marker whitelist + Anchors provenance

##### Added

- **`scripts/validate_principles_output.py`**: two new mechanical checks
  (BACKLOG.md §knowledge-triage v2.1 cut (d), leg-3 dogfood failure —
  `docs/loom/dogfood/2026-07-18-knowledge-triage-live-spec-leg.md`). (1)
  `evidence_needed:` value whitelist {craft, domain-convention,
  project-local} and a non-empty-reason check on `— assumption:` markers,
  wherever either appears in the file. (2) A new OPTIONAL `--seed <path>`
  CLI argument: when given, `## Anchors` rows whose provenance cell claims
  seed origin (contains "seed") must share a literal substring
  (calibrated threshold, see `_PROVENANCE_MIN_MATCH`) with the seed file
  — catches the real leg-3 failure mode (Anchors rows labeled "anchored to
  seed" for numbers the seed never stated). No `--seed` -> the provenance
  check is skipped entirely (backward compatible).

#### [0.10.0] — 2026-07-18 — standing knowledge-triage at check-drafting

##### Added

- **`product-principles/references/knowledge-triage.md`**: pinned
  three-bucket vocabulary (craft / domain-convention / project-local);
  when a principle's `— check:` cannot be written without guessing a fact,
  classify FIRST — domain-convention facts route through the existing
  Tripwire punt to `using-loom-discovery` with `evidence_needed:` tag and
  the principle stays DRAFT until evidence returns or the user accepts an
  explicit `— assumption: <reason>` marker. Standing posture (constitution
  = one-way door), not stall-triggered. No live research in-station.

#### [0.9.1] — 2026-07-14

##### Changed

- `product-principles` skill description rewritten under the two-tier
  token-economy standard (569 → 329 rendered chars; "rendered" = length
  of the YAML-parsed description string, trailing newline stripped). The 150-250 soft band is
  exceeded with an in-file justification comment: the description
  retains three-jurisdiction principle-guidance triggers (product /
  design / engineering decisions, 設計原則 / 工程原則) that the routing
  corpus doesn't yet cover. English synonym triggers and identity
  restatement cut, negative redirect converted to a positive delegation
  (`design-critic/completeness-critic`). Frontmatter only — skill body
  unchanged.

#### [0.9.0] — 2026-07-13

##### Changed

- **The visual lens is now a SINGLE Axis-A round.** The surface-treatment axis
  (flat / skeuomorphic / neumorphic / glassmorphic eras) is **no longer decided
  here** — industry research placed it at **stage 4 (the visual design language)**,
  so it is now decided **downstream at the DESIGN station**
  (`loom-interface-design`), which owns the canon and names its pick in prose
  there. The Axis-A round (cultural / graphic-design movements) is unchanged:
  it keeps the 3-5 carve-out, the 1-2 divergent candidates, and the anti-costume
  law. The old cross-axis contamination guard is now **structural, not
  instructional** — the two axes live in different plugins, so their contexts
  cannot co-occur in one round by construction.
- The canon completeness-audit list drops to **four** files (the fifth,
  `canon-design-surface.md`, moved out — see Removed).

##### Removed

- **`references/canon-design-surface.md`** — relocated to
  `loom-interface-design/skills/design-system/references/` (its correct station).
  The forward-note added in 0.8.0 ("relocation deferred to Step 2") is spent and
  gone. `scripts/test_surface_canon.py` was deleted here; its contract test and
  research-doc guard now live in the receiving plugin.
  Rationale: `docs/loom/specs/2026-07-13-axis-b-relocation-and-tone-manner-seam.md`.

#### [0.8.0] — 2026-07-12

> Retroactive entry (2026-07-13): 0.8.0 shipped without a CHANGELOG record —
> reconstructed here from PR #553 so the file is not missing a version.

##### Added

- **Tone & manner primary anchor** — the Design lane's visual flow now derives
  **3-5 tone & manner adjectives** from the product's values BEFORE any canon
  round. They are the **primary visual anchor** and land as their own
  version-pinned `## Anchors` row (existing machinery, reused).
- 16 live-verified cultural entries in `references/canon-design-visual.md`
  (canon 19 → 35 rows): 6 Euro-American, 4 Japan, 1 Soviet, 5 Greater China.
  Six high-costume-risk rows carry per-row caveats; the two propaganda-origin
  rows additionally state "formal visual vocabulary only, never the propaganda
  freight."

##### Changed

- **Axis A reframed as value-constrained mood inspiration** — it is downstream
  of the tone & manner anchor, supplies **mood / creative-direction inspiration**,
  and is **never a pick-one menu**. The anti-costume rule is generalized into a
  law: a movement **never overrides a PRINCIPLES value** (the low-stimulus /
  Memphis case is demoted to its worked example).

#### [0.7.0] — 2026-07-12

##### Added

- **Visual-style movement anchoring, Phase 1** — the Design section's visual
  lens now runs as **two axis-typed candidate rounds**: Axis A (cultural /
  graphic movements, `references/canon-design-visual.md`) and Axis B (UI
  surface treatments, new `references/canon-design-surface.md`), each round
  reading ONLY its own file (a contamination guard so reasoning about one axis
  is not polluted by the other). The visual lens widens from 2-3 to **3-5
  candidates**, deliberately including **1-2 divergent/exploratory** candidates
  that deviate from the user's stated stance but stay defensible against the
  PRINCIPLES values (anti-costume: exploration never overrides the
  non-negotiable values). The generic 2-3 count for the Product and Engineering
  sections is unchanged.
- **`references/canon-design-surface.md`** — new Axis-B seed (~6 UI surface
  treatments with a `Currency` column and risk flags, e.g. neumorphism's
  low-contrast WCAG risk), grounded in
  `docs/loom/research/2026-07-12-ui-surface-treatments-canon.md`. Kept out of
  the ≥14-entry `CANON_FILES` contract by design (small, extensible seed).

##### Changed

- `references/canon-design-visual.md` is now Axis-A-only — the collapsed
  surface-treatment cycle row was rehomed to `canon-design-surface.md`.

#### [0.6.1] — 2026-07-12

##### Added

- **Mechanical seed-coverage gate** (#545): `§Headless/seeded mode` gains an
  inventory-authoring step (extract every seed-named entity into
  `seed-inventory.md` in the checker's oracle format BEFORE drafting;
  `named_anchors:`/`deferred_items:` only, `negative:` forbidden); Step 8
  now also runs `check_seed_traceability.py <artifact> <inventory>`
  exit-0-gated (interactive sessions derive the inventory from confirmed
  user answers). The prose "post-draft seed walk" self-report is
  superseded by the mechanical gate. Acceptance: replay-matrix pass-rate
  22% → 67% with the dominant failure class displaced
  (`docs/loom/dogfood/2026-07-12-mechanical-seed-gate-baseline/`).

#### [0.6.0] — 2026-07-11

##### Added

- (entry backfilled 2026-07-12 — release shipped without one) **Escalation
  appetite landing shape** (#537): `references/principles-rules.md` gains
  §Escalation appetite — the greppable `escalation appetite` entry contract
  under `## Engineering Principles`, consumed read-once by loom-code's
  kickoff briefing and SDD mid-implementation escalation.

#### [0.5.1] — 2026-07-10

##### Fixed

- **`§Headless/seeded mode` gains the seed-traceability invariant + a
  post-draft seed walk** (the headless mirror of the interactive coverage
  self-check): every seed item — each individual stance, named canon,
  tech-stack choice, or deferred marker, even when several share one
  bullet — must land in at least one of a carrying principle, an
  `## Anchors` row, an Open Question with a re-trigger, a
  `## Deviation Ledger` entry, or (for North-Star-bound facts) the
  `## North Star` section; out-of-jurisdiction seed content is noted, not
  silently skipped — no silent drops. Evidence: an n=4
  weak-model headless seeded replay of the construction flow
  (`docs/loom/dogfood/2026-07-10-principles-flow-cold-operator/seed.md`)
  showed the seed's deferred stance dropped 4/4, seed-named canons
  dropped from Anchors (Apple Design Language 0/4, Core ML 0/4,
  JTBD 1/4), and stance coverage compressed 7→4-5 — one root cause: the
  mode had no rule for seed content that is neither an answer nor a gap.
- Oracle calibration in the cold-operator dogfood seed: the 「恰 7 條」
  count assertion replaced with the coverage form (count is not the
  invariant — merging is legitimate); the C9 negative pattern narrowed
  to development-team-as-decision-actor phrasings.
- The invariant's Open Question landing spot now has a defined format
  home: `references/principles-rules.md` gains an optional
  `## Open Questions` section (ordered list, one physical line per entry,
  literal `— re-trigger:` marker stating when to revisit) plus validator
  contract rule 8, and `validate_principles_output.py` enforces it when
  present (absent stays valid).
- **Never-out-of-jurisdiction guard for seed-named canons**: a post-fix
  weak-model replay (n=2) showed the out-of-jurisdiction landing being
  used as an escape hatch to drop seed-named canons/tech-stack choices,
  rationalized as "TECH-SPEC turf" or "downstream spec"; the invariant
  now states categorically that a seed-named canon, tradition, or
  tech-stack choice is never out-of-jurisdiction — that landing is
  scoped only to §Boundary's own categories (market / business-model /
  strategy-document content) — and names the misclassification a
  violation.

##### Verified

- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest loom-product-principles/scripts/ -q`
  → 170 passed (146 baseline + 24 new pins across three review rounds:
  5 validator + 9 rules + 10 skill, RED-then-GREEN). A follow-up 6-run
  replay matrix (deferred→Open Question 0/4→6/6, bait 5/5, validator
  6/6) confirmed the fix; residual prose-named-anchor gaps deferred to
  a future mechanical post-run verification.

#### [0.5.0] — 2026-07-10

##### Added

- **Construction-flow rewrite of `product-principles` SKILL.md's elicitation
  core**: user-states-first → question-set probing → same-axis canon
  candidates (with considered-but-rejected recorded per round) → the user
  decides the mix or goes bespoke → version-pinned `## Anchors` +
  `## Deviation Ledger` + falsifiable principles → per-section and final
  read-backs. New `§Headless/seeded mode` covers unattended runs, including
  a thin-seed `BLOCKED` refusal and greppable `(agent-decided)` markers for
  choices made without a human in the loop.
- New reference files: `references/question-sets.md` and four canon base
  lists — `references/canon-product.md`, `references/canon-design-interaction.md`,
  `references/canon-design-visual.md`, `references/canon-engineering.md` —
  supplying the same-axis candidates the construction flow proposes.
- `references/principles-rules.md` gains `## Anchors` and `## Deviation
  Ledger` format rules (enforce-when-present) plus validator contract
  rules 6–7 describing how `validate_principles_output.py` checks them.
- `scripts/validate_principles_output.py`: enforce-when-present checks for
  both the `## Anchors` and `## Deviation Ledger` sections.

##### Verified

- Cold-operator dogfood
  (`docs/loom/dogfood/2026-07-10-principles-flow-cold-operator/`): 4 PASS +
  1 PARTIAL; findings F1–F3 folded back into the construction flow (see
  the `fix(loom-product-principles)` commit above).
- `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest loom-product-principles/scripts/ --collect-only -q`
  → 145 tests collected.

#### [0.4.1] — 2026-07-07

##### Changed

- **`using-loom-product-principles` §Intake points at the family relay
  discipline**: the entry skill's intake now cites
  `loom-pipeline/hooks/family-relay.md` as the shared reference for
  how it talks to the user, rather than restating relay rules locally.
  Verification: `test_family_relay.py::test_design_side_pointers[product-principles]`
  passed.

#### [0.4.0] — 2026-07-04

##### Added

- **New `using-loom-product-principles` entry skill**: a thin family-entry
  router (§Intake — 前站檢查 / 對站檢查 / handoff to `product-principles`)
  for users who aren't sure where to start. Its description is
  entry-framed and deliberately avoids `product-principles`' own
  direct-ask triggers (產品原則 / north star / 憲章) so the entry never
  steals the member's direct pull (#456 positive-specificity).
- `product-principles` SKILL.md gains a **Next station** close-out line:
  once `PRINCIPLES.md` is shipped, hand off to `using-loom-interface-design`
  for UI-bearing products, or to `using-loom-spec` to expand a feature
  directly for headless / CLI-only products.

Both changes are part of the loom-family connective-tissue pass wiring the
`using-loom-*` entry-skill convention across the pipeline.

#### [0.3.0] — 2026-07-03

##### Changed

- **Three-jurisdiction sections**: the required section renamed
  `## Principles` → `## Product Principles` (legacy `## Principles` files
  are detected and migrated with a one-line message, not silently
  rejected). Two new optional sections, `## Design Principles` and
  `## Engineering Principles`, each 1–7 falsifiable principles and never
  emitted empty — jurisdiction-appropriate content is elicited only when
  the product warrants it. `references/principles-rules.md` gained the
  Jurisdictions table and the posture-elicitation steps (does this product
  need a Design jurisdiction? an Engineering jurisdiction?) that decide
  whether each optional section is generated.
- Unqualified "product-level" claims in `SKILL.md` / `principles-rules.md`
  / `README.md` widened to project-constitution framing; the `## Product
  Principles` jurisdiction itself is unchanged in scope (product design
  principles + target user, not business/market/strategy).

- §Downstream updated to reflect the wired reality: named per-station intake
  sections (design generators, `loom-spec:spec-expansion` §Governing
  constraint, both critics' principles lenses) and the **live** loom-code
  `code-reviewer` D8 principles-conformance gate — replacing the stale "a
  future conformance gate may check artifacts" forward-reference.

##### Fixed

- Skill description restored to the proactive, trilingual-trigger form: fires
  BEFORE design/spec/build (not only when asked), carries 產品原則 / 產品憲章 /
  プロダクト指針 triggers and the "north star" phrasing the test suite encodes,
  and states a when-NOT boundary. #456's rewrite had dropped the CJK triggers
  and made the description reactive-only, silently breaking 2 tests (no CI ran
  them) and likely re-opening the pre-#456 under-firing this plugin was known
  for.

- `product-principles` SKILL.md now states the correct skill-dir-relative
  validator path (`../../scripts/validate_principles_output.py`); the
  previously claimed `scripts/…` form did not resolve from the skill directory
  in an installed plugin.
- Earlier unversioned post-0.2.0 changes: trigger-description rewrite (#456),
  reply-honesty prose fixes (#465).

#### [0.2.0] — 2026-06-21

##### Changed

- **BREAKING**: plugin renamed `product-principles-toolkit` →
  `loom-product-principles`; artifact path unified to
  `docs/loom/PRINCIPLES.md` (#440).

#### [0.1.0] — 2026-06-14

##### Added

- MVP: `product-principles` skill — turn a sparse product idea into a
  `PRINCIPLES.md` constitution (north-star + 3–7 falsifiable principles) —
  plus `validate_principles_output.py` structure validator (#398).

### loom-spec

> absorbed into loom-design 0.1.0 (2026-08-17); `spec-expansion` and `completeness-critic` became the write-spec station and loom-code's spec lens in 1.0.0.

#### [0.11.0] — 2026-08-15 — brief-before-fork dedup + conversation-language phase announcements

##### Changed

- **`using-loom-spec` points at the family SSOT for the brief-before-fork
  trigger** instead of carrying an in-place copy of the threshold triple — the
  triple now lives once in `loom-pipeline/hooks/family-reception.md §Brief
  before a complex fork`.
- **`spec-expansion` announces its phases in the conversation language, not
  internal markers.** Phase narration changed from verbatim "— Phase ① USM
  backbone —" chat markers to "next I'll lay the user-journey backbone" plain
  language; internal phase IDs stay in the artifact only.

#### [0.10.0] — 2026-08-14 — layered language policy for spec artifacts

##### Changed

- **spec-expansion SKILL.md declares the layered language policy.** Spec-delta
  **requirement lines** (RFC-2119) and **Scenario** GIVEN/WHEN/THEN criteria
  are written in English; proposal.md narrative (Problem / Users / Smallest
  End State / Decision reasoning) stays in the session's conversation
  language. `adjudication-view` is cited as the display layer for careful
  reading of the English precision content in zh-Hant/ja.

#### [0.9.0] — 2026-08-11 — OOUX Mermaid diagram forms

##### Changed

- loom-spec 0.9.0: OOUX visible artifact renders each object's state machine
  as Mermaid `stateDiagram-v2` and object relations as `erDiagram`,
  fill-or-declare with the pinned N/A line.

#### [0.8.1] — 2026-08-02 — citation repoint after the backlog store split

##### Changed

- **`scripts/validate_spec_output.py` and `scripts/test_consistency_lens.py`**:
  comment citations that pointed at a heading inside the old
  `docs/loom/BACKLOG.md` monolith now name the entry file that owns that
  item under `docs/loom/backlog/`. The monolith became generated output in
  the same arc, so the old in-file anchors no longer resolve. Comments only
  — no executable line changed. Each filename is kept on a single line so
  `grep` for it finds the citation; an earlier pass wrapped them mid-path,
  which silently reintroduced the un-findable-reference problem the repoint
  existed to fix.

#### [0.8.0] — 2026-07-25 — bba imperative in entry router

##### Added

- **`using-loom-spec`**: the router body now names
  `dev-workflow:brief-before-asking` and the canonical trigger triple
  (`≥3 trade-offs, ≥2 implementation paths, or architectural blast radius`)
  so a non-trivial spec-decision fork surfaced by the router gets a
  proactive briefing reminder before the agent asks the user. Mirrors
  `loom-pipeline/skills/using-loom-pipeline/SKILL.md`'s gate (b) pattern.
  Guarded by `scripts/test_spec_entry_skill.py::test_entry_router_names_bba`.

#### [0.7.0] — 2026-07-18 — outer revision cap + minted critic verdicts

##### Added

- **`completeness-critic`**: the writer↔critic outer revision cycle is now
  capped at 2 — on the 2nd consecutive `NEEDS_REVISION` after a revision, the
  loop stops and hands back to the user with a plain-language list of
  unresolved findings instead of silently re-running.
- **`scripts/mint_critic_verdict.py`**: new content-hash-bound critic-verdict
  CLI (`mint --change-folder --critic --verdict-file --files` /
  `validate --change-folder --critic --files`) — sha256-binds a verdict to the
  exact files it covered; `validate` exits 0 fresh-`PASS_WITH_NOTES`, 2 no-verdict,
  3 fresh-`NEEDS_REVISION`, 4 stale-hash. `NEEDS_REVISION` still mints (a
  rejected draft's verdict is itself evidence); overwrite-in-place, path- and
  UTF-8-guarded.
- **`completeness-critic`**: the verdict step now additionally runs
  `mint_critic_verdict.py mint` for the change-folder on both verdict values.
- **`spec-expansion`**: gains a validate-before-fan-out step consuming
  `loom-interface-design`'s design-critic verdict — runs
  `mint_critic_verdict.py validate --files DESIGN.md,ui-flows.md` and
  proceeds only on exit 0; on 2/3/4 it stops and reports which condition
  blocked (never-ran / critic-blocked / stale) instead of fanning out over an
  unreviewed or stale design.

Design SSOT: `docs/loom/audits/2026-07-18-agent-loop-convergence-audit.md` §4
recs 2/7 + §4c Fix-4.

#### [0.6.0] — 2026-07-18 — mechanize knowledge-triage enforcement semantics

##### Added

- **`scripts/validate_spec_output.py`**: three deterministic checks over the
  emitted spec directory (`proposal.md` + `specs/**/spec.md`) —
  (1) `evidence_needed:` value whitelist (craft / domain-convention /
  project-local; any other value fails naming file:line + the offending
  value); (2) every `evidence_needed: domain-convention` occurrence must
  carry a SHAPING or DEFERRABLE tier label in its own list item/paragraph
  or that block's governing heading/lead-in line (structural scoping, not
  a character-distance window); (3) a SHAPING-classed domain-convention
  item without a `deferred: <reason>` note in its own scope fails naming
  the VERIFY gate rule. Mechanizes the enforcement semantics that a 3-leg
  weak-model dogfood proved prose-only instructions do not survive (see
  `docs/loom/dogfood/2026-07-18-knowledge-triage-live-spec-leg.md`).
- **`completeness-critic/references/consistency-lens.md`**: a cross-layer
  consistency lens — checks `proposal.md`'s FLAG/open-question items against
  `spec.md`'s requirement text; a requirement that silently resolves a
  question the proposal flagged as open is an OMISSION finding (severity 3
  by default), fed into the critic's existing consolidated/ranked pipeline.

#### [0.5.0] — 2026-07-18 — domain-tag triage at edge-case expansion

##### Added

- **`spec-expansion/references/domain-tag-triage.md`**: pinned three-bucket
  vocabulary (craft / domain-convention / project-local); non-derivable edge
  cases classify FIRST — domain-convention facts become tagged open questions
  (`evidence_needed:`), never invented answers. SHAPING-class tags (answer
  alters acceptance criteria, data semantics, or a state machine) block
  VERIFY unless explicitly `deferred: <reason>`; resolution routes OUTSIDE
  the skill between draft and gate — drafting stays closed-world.

#### [0.4.3] — 2026-07-15

##### Changed

- **`spec-expansion` SKILL.md 4,113 → 3,584 words (−12.9%)**: the persisted
  intent-layer sections (§Consuming prior-state + §Authoring TOP/MID) extracted
  to `references/intent-layer.md` with trigger-carrying pointers; the
  `[active|deferred]` declaration syntax and the ui-flows seam table stay
  inline. Behavior equivalence proven via 4 test prompts × 3-judge ensemble
  (12/12 EQUIVALENT); first `test-prompts.json` shipped for this skill.
  Slim round 2 of the Pocock token-economy roadmap.

#### [0.4.2] — 2026-07-07

##### Changed

- `using-loom-spec` §Intake now points at the family relay discipline
  (`loom-pipeline/hooks/family-relay.md`) instead of restating it inline —
  closes the BACKLOG loom-spec briefing-gate item. Verification:
  `test_family_relay.py::test_design_side_pointers[spec]` passed.

#### [0.4.1] — 2026-07-05

##### Added

- **`using-loom-spec/references/claude-code-tools.md`** + **`codex-tools.md`**
  — `completeness-critic`'s multi-lens panel already phrased subagent
  dispatch in host-neutral prose ("phrase this fan-out portably... not
  bound to any one harness/tool, because this skill is agent-portable"),
  but had zero concrete reference for what that resolves to on either
  host. Added the same host-neutral skill body + per-host tool-mapping
  reference pattern `loom-code` uses (`obra/superpowers` is the confirmed
  prior-art source for this pattern). Codex side documents `multi_agent`/
  `spawn_agent`/`wait_agent`/`close_agent`, verified 2026-07-05 via `codex
  features list` on a live Codex 0.139.0 install (feature flag itself
  live-confirmed) + OpenAI's official Codex manual §Subagents (verb
  names/behavior doc-confirmed, not independently re-exercised for this
  plugin's specific dispatch points). `completeness-critic/SKILL.md`'s
  panel section now points at both files.

#### [0.4.0] — 2026-07-04

##### Added

- `using-loom-spec` — a new thin entry/router skill completing the family's
  `using-loom-*` convention (loom family connective-tissue plan). §Intake
  checks upstream/peer fit against the loom-pipeline reception SSOT, then
  routes between loom-spec's two members by the specific verb: draft/expand
  from a seed → `spec-expansion`; critique/audit an existing draft → the
  member skill this router names — closing the #456-documented
  adjacent mis-route where a critique-an-existing-draft ask got sent to
  `spec-expansion` instead. Guarded by
  `scripts/test_spec_entry_skill.py`.

##### Changed

- `test_spec_entry_skill.py::test_intake_step2_peer_check_present` is now
  step-2-scoped: it slices Step 2's own paragraph (between the `**Step 2`
  and `**Step 3` markers) and asserts the three redirect-target names
  (`using-loom-interface-design`, `using-loom-product-principles`,
  `using-loom-code`) are present within it, rather than grepping the whole
  file for `對站檢查`/`step 2` — the prior assertion stayed green even if
  step 2's redirect targets were dropped (and a whole-§Intake slice was
  still too coarse: Step 1 independently names two of the three targets).
  Mutation-verified: all three assertions fail on a step-2-stripped copy.
  Found during C1/C2's quality reviews.
- README §Scope: the `using-loom-spec` PARK paragraph now reflects the
  supersession — the thin entry shipped in 0.4.0; the park stands for the
  tiering-capable upgrade only, re-triggers unchanged.

##### Verified

- `spec-expansion`'s existing `loom-code:writing-plans` next-station
  pointer (§Boundary — stops at GENERATE) already names the
  validated-change-folder → writing-plans handoff explicitly; no edit was
  needed — this release just confirms the wiring the brief asked to check.

#### [Unreleased]

##### Decided

- **[SUPERSEDED by 0.4.0]** — a THIN `using-loom-spec` entry (intake +
  member disambiguation, NO tiering judgment) shipped via the loom family
  connective-tissue plan; the park below concerned the tiering-capable
  router, whose re-triggers (DECLARE lands, discovery/persist scheduled)
  remain valid for adding tiering to the now-existing entry.
- **`using-loom-spec` router: parked, with explicit re-triggers** (audit
  close-out, reaffirming the MVP brief's v0.2 deferral). The router's
  load-bearing job per the 2026-06-11 research synthesis is the
  proportional-rigor **tiering judgment**, which depends on
  `spec-discovery` / `spec-persist` and the OpenSpec DECLARE layer — none
  built. The writer→judge sequencing concern that re-raised the question is
  already covered in-skill (spec-expansion handoff + completeness-critic
  verdict resolution, shipped in the audit's earlier PRs). Re-triggers in
  README §Scope: DECLARE lands, or discovery/persist are scheduled — the
  router ships with its tiering cargo, not before it. Also fixed the README's
  dead pointers to the pre-rename brief/research filenames (frozen docs keep
  old names; the pointers now match).

##### Changed

- `spec-expansion` §Consuming a `ui-flows.md` seed now names the seed's
  canonical per-change location (`docs/loom/<change-id>/ui-flows.md`, the same
  change folder this skill emits into) — following loom-interface-design's
  move of `ui-flows.md` off the fixed product-level path.

##### Added

- `completeness-critic` now ends every run with a **machine-readable two-valued
  verdict** — `PASS_WITH_NOTES` / `NEEDS_REVISION` (aligned with loom-code's
  reviewer vocabulary; an unqualified PASS is deliberately absent — it would be
  a completeness claim, and Blind spots is non-empty by construction). Verdict
  semantics: `NEEDS_REVISION` when a severity-3 finding cannot be concretely
  re-seeded or the validator fails post-write-back. The **severity scale is now
  defined** (3 = load-bearing / 2 = should-add / 1 = polish, same scale as
  design-critic), and the write-back is documented as the sanctioned
  GENERATE-station exception to the evaluator-does-not-modify rule (repo
  CLAUDE.md). Guarded by `test_verdict_two_valued_enum` +
  `test_severity_scale_defined`.

- `spec-expansion` now reads `docs/loom/PRINCIPLES.md` as a **governing
  constraint** before expanding (new §Governing constraint — constitution→spec
  seam): the constitution bounds the fan-out scope, steers Phase ③ pruning
  priorities, and sets the NFR posture; absence is surfaced loudly (expansion
  proceeds only with an explicit "ungoverned" caveat). Closes the seam gap
  where product-principles claimed to govern spec-expansion but only the
  completeness-critic's post-hoc lens ever read the constitution. Guarded by
  `test_body_reads_principles_as_governing_constraint`.

#### [0.3.1] — 2026-06-21

##### Changed

`validate_spec_output.py` now accepts `## MODIFIED Requirements` and
`## REMOVED Requirements` as valid delta-block openers, not just
`## ADDED Requirements`. An OpenSpec change may add, modify, or remove
requirements; gating the delta on `ADDED` alone walled off legitimate
MODIFIED/REMOVED change-folders. Backward-compatible — every input the
validator previously accepted still passes; it only stops rejecting the
two previously-walled-off block kinds. More OpenSpec-faithful.

Known edge (out of scope, documented in the validator): a pure
`## REMOVED Requirements` delta with no scenarios still fails the
GIVEN/WHEN/THEN scenario check — a removal may legitimately carry no
scenario. That is a separate, deeper decision; this change only makes
the three block openers reachable.
