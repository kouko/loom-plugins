---
title: "Engineering quality: shared standards and independent assessment entry"
type: loom-research
status: concluded
created: 2026-11-29
updated: 2026-11-29
tags:
  - loom/research
---

# Engineering quality: shared standards and independent assessment entry

## Question and scope

Can one capability own shared engineering standards used during implementation and independent review, and also provide a user-facing assessment of existing code? Revisit the explicit deferral in [shared standards intent](../intent/2026-11-28-shared-standard-files.md) and [first Matt Pocock research](2026-11-28-mattpocock-skills.md). The [application architecture pilot](2026-11-28-mattpocock-architecture-pilot.md) supplied a separate use case: proactively inspect existing code without starting a change. Research only; do not amend the earlier accepted intent or runtime contracts.

Evidence conditions: one authoritative rule text; continued direct access by implementer, plan, adversary and reviewers without implicit skill invocation; existing independent review and attestations unchanged; meaningful additional assessment output without turning a survey into a gate; compare a wrapper with relocating the references and with merging station workflows. Distinguish source/package feasibility from model behavior and host execution.

## Method and rationale

Inspect actual Loom sources at `9250013d8d8d23f743fd013f3d3b84eb3019f3fc`, compare the previous decisions, check official host invocation documentation, and run a narrow isolated package-layout and registration experiment. A complete functional implementation or full package suite is not necessary to answer the packaging design question; behavioral efficacy remains open.

## Findings

### Shared rules are already separate from execution procedures

| Concern | Current source and role | Proposal boundary |
|---|---|---|
| Test, code and prose quality | [tests](../../../loom-code/references/tests-standard.md), [code design](../../../loom-code/references/code-design-standard.md), [docs](../../../loom-code/references/docs-standard.md) | One authoritative text per topic, whether under plugin root or a skill folder. |
| How to implement | [engineering baseline](../../../loom-code/references/engineering-baseline.md) and [build](../../../loom-code/skills/build/SKILL.md); implementer reads baseline before writing | Retain TDD/debugging, task execution and evidence contracts. Do not make an implementation task execute a survey. |
| How to independently judge a committed change | [reviewer contract](../../../loom-code/agents/reviewer.md), [lenses](../../../loom-code/skills/closing-review/references/lenses.md), [closing-review](../../../loom-code/skills/closing-review/SKILL.md) | Retain distinct identities, intent/plan comparison, changed scope, acceptance/attestation, checker-derived reviewer floor, scoring. |
| Assess an existing project | Application pilot traced speaker-store writes outside a prior fix's narrow scope | A user-requested assessment can use applicable shared standards, hotspot scope, concrete callers and history, observable maintenance/testability friction, smaller alternatives and limitations. Findings are advisory; no PASS/attestation, no automatic fixes. |

A skill can own a common capability and be reused by multiple agents; it does not need to own all their execution procedures. Existing branch-review agent requires an intent, a base/target and lens input, and its findings include change-specific obligations (e.g. new behavior absent from intent). An existing-code survey cannot honestly supply those fields or count as closing review. Do not fabricate an intent or weaken mandatory review to reuse its format. The common rules can be read directly in both settings. Use an independent assessment agent when requested or when existing workflow requires independence; a standalone read-only survey should report its actual scope and not imply fresh-context validation when none occurred.

### Physical placement and cross-plugin scope

Current runtime path mentions of the three standards occur in seven documents: engineering-baseline, implementer, adversary, write-plan, lenses, adversarial reference, and the docs standard's internal link to the code standard. There are 35 textual path mentions (including duplicate link labels/targets), not 35 distinct callers. Four focused test files contain exact path assertions: `test_code_design_standard_text.py`, `test_docs_standard_text.py`, `test_prose_pin_rule_text.py`, `test_tests_standard_text.py`; `test_write_plan_entry_definition.py` also mentions the standard. A migration must update actual path assertions and retain semantics, not delete coverage. No cross-plugin consumer needs a physical file reference for the proposed behavior. [Product principles](../../../PRINCIPLES.md) and [install layout tests](../../../tests/test_loom_plugin_install_layout.py) explicitly preserve separate plugin packaging; another plugin may invoke the public skill by name but should not read another plugin's private skill folder by path.

Three viable layouts:

| Option | Tradeoff |
|---|---|
| A. New assessment entry in `loom-code/skills/engineering-quality/SKILL.md`, keep plugin-level shared references | Smallest delta; same existing reader paths; skill reads them directly. A folder copied alone is not self-contained and depends on the installed plugin. |
| B. Move the three files (unchanged) into `engineering-quality/references/`, with the assessment entry and direct reads from existing stations | Gives skill ownership a concrete location, makes the three documents portable together with the skill folder, and satisfies packaging conventions. Path migration is mechanical but touches six consumers and path-pinning tests. Still no requirement to call the skill at every implementation/review. |
| C. Merge Build and Closing Review into a new quality skill | Not justified: their contracts, evidence, authorization and execution differ. Could share dispatch logic only where an actual duplication warrants it. |
| D. No skill, use engineering-research for each survey | Already works manually, no new activation/maintenance cost; lacks a discoverable dedicated entry. |

A is the minimum reversible pilot if only Loom plugin users need the survey. B is coherent if the product goal explicitly includes a self-contained reusable quality skill or consolidating physical ownership. A separate copy of the same three files or a symlink is unnecessary. The repo's flatness rule explicitly disallows symlinks in skill scope and nested reference subfolders; B uses just `references/*.md`.

### Isolated experiment

In a `tempfile.TemporaryDirectory`, copy the real `loom-code/{agents,references,skills,opencode}`, `index.js` and `package.json` under an arbitrary `cache/loom-code/3.93.0` path. Create a minimal `engineering-quality/SKILL.md` that only lists the three references. Variant A leaves them in the plugin root; B moves them into the skill, then rewrites the matching relative path mentions based on each referring file's parent. Assert byte equality of each standard against the original, resolve every matching mention from its parent (regex `(?<![\w/-])(?:[.\w-]+/)*(?:tests-standard|code-design-standard|docs-standard)\.md`), and copy just the candidate skill folder elsewhere to check the three reference paths. Invoke the actual OpenCode loader via `node --input-type=module -e <stub harness> <temporary index.js>`; stub `skill.transform`, `command.transform`, `agent.transform`, and hook registration, recording IDs but executing no hooks/commands; set TMPDIR to the isolated directory because loader initialization cleans its own old temp path. Test frontmatter `user-invocable: true` with and without `disable-model-invocation: true`. Node v26.12.0.

| Observation | A | B |
|---|---|---|
| Existing standards byte-identical | 3/3 | 3/3 |
| Relative path mentions resolve in copied plugin (includes three new mentions) | 38/38 | 38/38 |
| Existing runtime docs rewritten for migration | 0 | 6: implementer, adversary, baseline, write-plan, lenses, adversarial |
| Reference availability with only skill folder copied | 0/3 | 3/3 |
| OpenCode stub, user-invocable true | model visible, command visible | same |
| OpenCode stub, both flags true | model hidden, command visible | same |

An initial assertion incorrectly interpreted a Markdown link label as a separate path inside the test fixture; using path-only code spans in the minimal fixture resolved that harness defect. The recorded successful run is a structural path/registration test, not installed-host invocation, rule semantics, or an actual assessment quality comparison. No production source was modified, no hooks executed, no install performed. The program did not run the repository test suite and did not test relocated path pins.

### Invocation is not the same as reference access

Official [Claude Code skills documentation](https://code.claude.com/docs/en/skills) distinguishes model-invocable and user-invocable skills: `disable-model-invocation: true` prevents implicit activation and preloading into subagents; `user-invocable: false` hides the human command, so the earlier reference-only proposal cannot directly serve a user-facing survey. [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills) describes explicit invocation and `agents/openai.yaml` policy `allow_implicit_invocation: false`; it is not evidence that Claude frontmatter controls Codex. [OpenAI plugin skill authoring docs](https://developers.openai.com/plugins/build/skills) recommend separate supporting reference files loaded as needed. Loom's actual [OpenCode loader](../../../loom-code/opencode/loader.js) implements the two flags as seen in the experiment. Antigravity install layout is structurally checked in the repo; invocation routing not experimentally verified in this round. A single flag is not a proven universal visibility contract.

### Follow-up: compose skills by name rather than reading their private files

The user's challenge identifies a third access strategy not exercised by the layout experiment. In the pinned Matt Pocock snapshot, [tdd](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/tdd/SKILL.md) explicitly calls `codebase-design` when the shape of an interface is in question; [improve-codebase-architecture](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/improve-codebase-architecture/SKILL.md) calls the same skill for vocabulary and principles, while [retro](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/retro/SKILL.md) calls `writing-for-agents`. The [skill mechanics reference](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/productivity/writing-for-agents/SKILL-MECHANICS.md) explicitly identifies model-invocable reference skills as a shared knowledge home, and recommends plain external files when consumers cannot invoke one another. These are source-level design choices, not measured invocation reliability.

The earlier direct-private-file design is technically feasible within the same plugin, but feasible is not equivalent to desirable encapsulation. A named public capability lets its owning skill change its internal reference layout without changes to consumers. It also gives `engineering-quality` a distinct purpose beyond a survey wrapper: expose the quality standards for callers and run a user-requested quality assessment. Two explicit purposes (consult standards, assess existing code) can share the three bundled reference files; requesting standards neither starts a survey nor performs implementation. The writer and independently dispatched reviewer each obtain the relevant standards in their own context. Keep station/attestation ownership unchanged.

Loom already specifies composition by skill name across plugins in [product principles](../../../PRINCIPLES.md). Its [OpenCode tools mapping](../../../loom-code/references/opencode-tools.md) describes name-based `skill` use; [Antigravity tools mapping](../../../loom-code/references/antigravity-tools.md) instead loads the resolved skill entry file. Claude supports named Skill calls per its official docs; the Codex documentation establishes explicit user/model invocation, but not guaranteed nested skill invocation inside every dispatched agent. Treat a named dependency as a deliberate load of the public skill entry, using the host's supported equivalent, not as hoping the host's relevance classifier triggers it and not as a private-reference-file path. The skill must permit model invocation if other skills are to reach it; the earlier manual-only recommendation conflicts with that purpose on supported hosts. Test actual reader access in implementer and reviewer contexts on each supported host before replacing existing standards reads. Until then, keep current direct shared-file readers rather than declaring the named route verified.

## Decision impact

Recommend **one shared engineering-quality capability, separate execution authorities**. The new user-facing entry can combine standards access and independent existing-code assessment; do not merge or duplicate Build/Closing Review into it. Reprioritize a named-capability pilot with references inside the owning skill, rather than treating direct private-file dependencies as the target architecture. The layout simulation supports both physical placements but did not test named skill composition. A remains the conservative smaller fallback if named access cannot reliably deliver the existing rules; B with direct private-file dependencies is physically viable but less encapsulated. The previously deferred reference-only proposal now has real callers and should remain user-invocable, as well as model-invocable for composition. The existing #183 accepted behavior remains intact until a new explicit change is confirmed.

Behavioral pilot before adoption: compare the same two or more ordinary project snapshots and task prompts between a generic whole-module review with current standards and the focused assessment entry; adjudicate actionable source-grounded findings, false positives, effort, and ordinary build/review routing noninterference. Include the transcription case as a known positive control and at least one held-out case; do not count repeated discovery of the known issue as general superiority. No permanent gate, new attestation scheme, or automatic issue creation. Decide whether to keep, narrow or remove the entry based on the results.

## Follow-up invocation evidence

[Synthetic host capability pilot](2026-11-29-engineering-quality-skill-invocation-pilot.md) subsequently observed two successful separate reader-role sessions each on Codex, OpenCode and Antigravity; OpenCode used its native Skill tool, while Codex and Antigravity resolved the named public entry. One actually spawned Codex reviewer child also succeeded, verified against persisted parent and child session logs. The earlier ephemeral dispatch attempt remains unconfirmed. Claude registered both temporary plugin skills but was logged out. This supports prototyping the named interface, not migrating production readers without the remaining host/real-contract checks.

## Limitations

The original path experiment was structural; the separately linked follow-up supplies limited live host capability evidence, not full installed-plugin/real-contract compliance. No live Claude model invocation or full four-host dispatched-agent test, and no fresh-context comparative engineering assessment. The application pilot is one source-grounded case, not comparative performance evidence. This record adds research only; no shared standards were moved or published.
