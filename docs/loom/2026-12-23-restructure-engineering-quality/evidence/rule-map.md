# Rule map — engineering-quality, base 4e607e4e8 to this change

"Verbatim" means the same words; line wrapping may differ unless stated.
"Rewritten" rows compare the text clause by clause. Files are under
`loom-code/skills/engineering-quality/`; a bare `*.md` name is in `references/`.

## Words per consultation

Counted with `wc -w` over the entry and every reference that consultation
requires, run in the skill's directory; for example, code only:

`cat SKILL.md references/{engineering-baseline,tests-standard,code-design-standard}.md | wc -w`

| Consultation | References after `SKILL.md` | Base | Now | Change | Limit |
|---|---|---|---|---|---|
| Code only | baseline, tests, code-design (base also required docs) | 3130 | 2011 | -35.8% | 2347 |
| Code only, when `backfill-rules.md` applies | the same plus backfill-rules | 3130 | 2211 | -29.4% | 2347 |
| `tests` | tests | 1202 | 872 | -27.5% | 1021 |
| `code-design` | code-design | 1135 | 807 | -28.9% | 964 |
| `docs` | docs, code-design | 1606 | 1225 | -23.7% | 1365 |
| Code plus docs | baseline, tests, code-design, docs | 3130 | 2429 | -22.4% | 2660 |
| Code plus docs, when `backfill-rules.md` applies | the same plus backfill-rules | 3130 | 2629 | -16.0% | 2660 |
| `fixing` | fixing | 1040 | 761 | -26.8% | none set |
| Whole skill | `SKILL.md` and all references | 3563 | 3371 | -5.4% | below base |

Not in the rows: an assessment also reads `existing-code-assessment.md` (309).

## Total lines

`wc -l` over tracked text of each kind.

| Kind | Files counted | Base | Now |
|---|---|---|---|
| Guidance | `*.md` in `loom-code/skills`, `loom-code/agents` | 7012 | 7006 |
| Scripts | `loom-code/scripts`, `scripts` | 19469 | 19469 |
| Tests | `*.py`, `*.sh` in `loom-code/tests`, `tests` | 52935 | 52918 |
| Total | | 79416 | 79393 |

## SKILL.md

| Base text | Now |
|---|---|
| Frontmatter | Verbatim |
| "Select the requested mode before reading project code." | Kept |
| "A named call requesting standards is a consultation, not an assessment." | Verbatim |
| "If the request does not make the mode clear, distinguish consultation from existing-code assessment before continuing." | "if the request does not make it clear, settle it before continuing"; the two modes are the two sections below |
| Topics by caller role; reviewer lenses | Verbatim, except that "and its `code-design` dependency" is carried by "`docs` depends on `code-design`" below |
| "The provider owns the topic-to-file mapping:" | Removed: the table is that mapping |
| Topic-to-file table | Verbatim; the `baseline` row also names `backfill-rules.md`, in the cases the baseline's §1 names |
| "Read the selected references in full in the current caller's context, including references needed to follow their rules" | Rewritten: "in the caller's context, including the topics they depend on", followed by the list |
| "`baseline` depends on `tests`, `code-design` and `docs`" | Rewritten: `tests` and `code-design` always; `docs` when the work writes docs, a SKILL.md, an agent contract, a reference or rule text. The condition is the base's own: baseline §5 item 9, plus the agent contracts the docs standard's introduction names |
| "`docs` on `code-design`" | Kept |
| "Preserve every rule and its conditions." | Verbatim |
| Missing reference or topic: report what is missing, consultation incomplete; do not claim full retrieval | Kept, plus "and stop", which spells out the base's "Otherwise supply …": nothing was supplied when incomplete |
| "Otherwise supply … to the caller with their topics and sources. Return to the caller's task without …" | One sentence; the four prohibitions are verbatim |
| "Each caller retrieves the standards independently." | Kept |
| "This skill supplies the quality rules; the caller retains its planning, implementation, or review procedure and authority." | "return to the caller's task under its procedure and authority" |
| "Existing-code assessment", whole section | `existing-code-assessment.md`, verbatim, same line breaks; only "the mapping above" became "the mapping in SKILL.md" with a link |
| Its trigger, "an explicit request to assess an existing project" | Also in the entry, as the only condition for reading that file; an unavailable file is reported and stops the mode, like any missing reference |
| "Keep the project read-only; propose improvements without implementing them." | Verbatim in the moved file, which every assessment reads in full; the entry keeps "Keep the project read-only." |

## references/engineering-baseline.md

| Base text | Now |
|---|---|
| "Advisory reference, not a gate." | "Advisory, not a gate" |
| Every `loom-code:implementer` works under it; a reviewer reads the work against it | Kept, and "each standard it names" now carries the three "the reviewer judges … against it" clauses of base §5 |
| "Nothing here blocks a push; the checker does that, and it never reads this file." | Carried by "not a gate" |
| §1 The law; delete, write the test, start over; not afterwards, not next round; the deletion restores the feedback loop | §2, verbatim, with "This is the iron law." in place of the heading |
| §1 "Grounding, unchanged from the skill this reference replaces" | Removed: history of the file, not a rule |
| §1 Beck: title, Preface and Ch.1, quotation, Part II | Title kept, §2. The quotation is carried by RED, GREEN and REFACTOR; the chapter pointers were citations only |
| §1 Martin: only enough test to fail | §2, RED: "only enough test to fail (Martin 2008, *Clean Code* Ch.9)" |
| §1 Martin: only enough production code to pass | Carried by §3 GREEN, "the simplest code that makes the test pass" |
| §1 和田 edition; tests concretise the specification and supply design feedback | Citation kept, §2; carried by RED ("expresses the next increment of behaviour") and the next row |
| §1 "Together these define TDD as design feedback, not coverage added later." | §2: "TDD is design feedback, not coverage added later" |
| §2 RED | §2, verbatim, with Martin's clause added |
| §2 GREEN | §3: "makes it pass" became "makes the test pass"; "the threshold in `code-design-standard.md` §2" became "the threshold in §2 of that standard", linked in the paragraph above; the rest verbatim |
| §2 REFACTOR | §4, verbatim |
| §2 False-green diagnostic; Narrow exemptions | §2, verbatim |
| §2 Legacy backfill; Code-first backfill | `backfill-rules.md`, byte for byte (checked with `cmp`) |
| (reading those two paragraphs, automatic in the base) | §1 "Code without tests, or older than its tests": read them before changing or judging such code, and before counting a compile or import failure as RED. That covers untested code, code backfilled earlier or in the change under review, and any test-first work whose RED is such a failure |
| §3 Read and follow the fixing standard before any fix | §5, verbatim |
| §3 "§1 and §2 still apply, except where it says not to force a test" | §5, "§1 to §4 still apply, except …": the old §1 and §2 now sit in §1 to §4 (their backfill trigger is in §1). The working rules in those sections had no exception in the base and gain none: the exception names only forcing a test |
| §3 Never fix a failure you cannot reproduce, and what to do instead | §5, verbatim |
| §4 A blocked command | §5, second paragraph, verbatim; the heading is gone |
| §5 "Terse rules the reviewer reads work against" | Carried by the introduction, "the reviewer judges the work against it and each standard it names" |
| §5.1 Think before coding; §5.4 Read before you write; §5.5 Surface conflicts | §1, verbatim |
| §5.2 Simplicity first, with the `code-design` reading obligation | §3, verbatim, except: "the abstraction threshold among them" is carried by GREEN in the same section, and the reviewer clause by the introduction |
| §5.3 Surgical changes | §3, verbatim |
| §5.6 Test rules, read before writing a test; §5.8 Prose-pin tests follow §5 | §2, merged: "Test rules live in `tests-standard.md`, prose-pin rules in its §5." The reading obligation is verbatim; the reviewer clause is carried by the introduction |
| §5.7 Fail loud | §6, verbatim |
| §5.9 Docs and skill text | §1, verbatim, except that the reviewer clause is carried by the introduction, plus "an agent contract", which the docs standard's introduction names: the base read that standard always, so its scope now has to be in the condition |

"Simplicity first" and GREEN both stay in full: the first bounds the whole
solution, the second the step that makes one test pass.

Nothing outside the skill cites a baseline section number; callers use names
("iron law", "false-green diagnostic", "Code-first backfill"), which all remain.
`fixing-standard.md` cites only `tests-standard.md` §6 and is unchanged.

## references/tests-standard.md

| Base text | Now |
|---|---|
| Introduction: implementer reads it before writing a test | "Read before writing a test" |
| Introduction: the `tests` lens judges against it; how the reviewer runs and scores stays in the lens | "the closing-review `tests` lens judges against it"; running and scoring are stated in that lens, `lenses.md` |
| Introduction: each rule here and nowhere else; the baseline and lens point here | Removed: a note for maintainers, held by the tests that fail when a rule is restated elsewhere |
| §1, §2, §3, §5, §6 | Verbatim |
| §4 "A module's entry is what other modules call, never whatever its tests call" | Verbatim, own sentence |
| §4 Task whose plan Files line marks no entry: a finding | Verbatim, own sentence |
| §4 Test calling an internal function: a finding when reachable from the entry, whether or not entry tests cover it | Verbatim, own sentence |
| §4 "and the fix moves the test to the entry, or deletes it when …" | Verbatim, own sentence starting "The fix" |
| §4 A test through the entry is never asked to add internal tests | Verbatim, own sentence |
| §4 "and logic the entry cannot reach that became its own module … is not a finding" | Verbatim, own sentence starting "Logic" |

## references/code-design-standard.md

| Base text | Now |
|---|---|
| Introduction: read before writing code; write-plan reads it when choosing a task's module boundary and entry | "Read before writing code, and when choosing a planned task's module boundary and entry" |
| Introduction: the code lens judges and scores; rules stated here only | "the closing-review code lens judges against it"; the other two as for tests |
| §1, §2, §3, §5, §6, §7 | Verbatim |
| §4 Remove duplication and smells | Verbatim, own sentence |
| §4 Rule of Three: three sites, extracted only when the three change for the same reason | Verbatim, own sentence |
| §4 Default: a non-exported function inside the module | Verbatim, own sentence |
| §4 "and becomes its own module with an entry only when …"; testing it alone is no reason | "It becomes …", otherwise verbatim |
| §4 A shared extraction across modules stays acceptable | Verbatim, own sentence |

## references/docs-standard.md

§1 to §7 are verbatim. The introduction keeps its list of covered texts, the
reading obligation and the two lenses; scoring and "stated here and nowhere
else" go as for tests.

## agents/implementer.md

"including all its dependencies" gained "(`docs` only when the task writes docs,
a SKILL.md, an agent contract, a reference or rule text)", the entry's condition.

## Tests

- Pins follow the split sentences, the merged pointer and the moved files.
  `BASELINE_MD` in `test_prose_pin_rule_text.py` now names `backfill-rules.md`,
  so the two frozen backfill programs run unedited against the moved text.
- One case was added, for the conditional docs dependency, stop on a missing
  reference, read-only assessment and the backfill trigger.
- Two cases and their matchers were removed from `test_tests_standard_text.py`
  (tautology and implementation-coupled bans). The four sentences they matched
  loosely are pinned whole by `RULE_SENTENCES` in that file. Reversing each of
  the four in a copy of the standard made the remaining case fail; the unchanged
  text passed.

## Unmapped clauses

None found, and no moved rule lost a reader who needs it. "A compile or import
failure proves only that an interface is missing" moved with the Code-first
backfill paragraph; the baseline sends an implementer there before counting such
a failure as RED.
