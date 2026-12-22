# Where each rule about a failed check or finding went

Compared against `8f923b643`. "Fixing" is
`loom-code/skills/engineering-quality/references/fixing-standard.md`, consulted
as topic `fixing`. Short names: "Build" is `skills/build/`, "Review" is
`skills/closing-review/`, "Quality" is `skills/engineering-quality/references/`,
all under `loom-code/`.

The shipped standard is the text tested in trial 3 except for the heading of its
test rules, which corrects the attribution; the rules are identical.

## Quality: engineering-baseline.md

| Rule at the base | Now |
|---|---|
| Opening: four-phase debugging is one of two disciplines here | §3 points to Fixing |
| §3 No fixing without reproducing; if you cannot prove the fix, you did not reproduce it | Fixing, Find the cause 2 and 9 |
| §3 Skip the discipline for an obvious edit, a typo or a wrong configuration value | Deleted: Fixing is one page, and an exemption lets the first guess skip the reproduction |
| §3 Phase 1: a failing test, or a recorded command, input and observation | Fixing, Find the cause 2 and 6 |
| §3 Phase 1: intermittent failure, record the conditions | Baseline §3, joined with the next row |
| §3 Phase 1: cannot reproduce, so instrument, say so, never fix anyway | Baseline §3 |
| §3 Phase 2: narrow to one component; bisect commits, input, version or stage | Fixing, Find the cause 4. The list of axes is deleted: general knowledge |
| §3 Phase 2: five whys for causes outside code | Deleted: general knowledge; Fixing 1 and 3 cover the aim |
| §3 Phase 3: a falsifiable hypothesis that predicts an observation | Fixing, Find the cause 2 and 3 |
| §3 Phase 3: one variable per experiment, log each | Fixing, Find the cause 5 and 6 |
| §3 Phase 3: the line that throws is rarely the line that broke; Kernighan and Pike quotation | Deleted: explanation, not a rule |
| §3 Phase 4: fix only a confirmed cause | Fixing, Find the cause 2, 3 and 9 |
| §3 Phase 4: the reproduction becomes the regression test, written under the iron law | Fixing, Test, first point; Baseline §3 keeps §1 and §2 in force |
| §3 After a falsified hypothesis, revert the speculative change and isolate again | Fixing, Find the cause 5 |
| §3 After two, search in English and Japanese before a third, and say which known pattern the third rests on | Partly Fixing, Find the cause 8. Deleted: the trigger after two falsified hypotheses, the search in two languages, and the statement of the known pattern. The tested standard asks for the search without them, and they fix how to search, not whether the cause is proved. `loom-code:engineering-research` stays available through Build implementation.md |
| §4 The same error class survives a fix: look upstream | Fixing, This project's rules, first point (stricter: at the second fix) |
| §4 The fix touches unrelated systems: isolate again or say it is a redesign | Fixing, Fix (separate the structure change) and This project's rules |
| §4 Each iteration adds a special case | Fixing, Eliminate Special Cases |
| §4 Never weaken or delete a test, or loosen an assertion, to get green | Fixing, Test, third point; `agents/implementer.md` contract 2 is unchanged |
| §4 A guard blocks the same command twice: the plan is wrong; report the message | Baseline §4 |
| §4 Stop, write down what was tried, try again with it or hand it back | Fixing, Find the cause 6, and This project's rules, first point |

## Quality: tests-standard.md §6

| Rule at the base | Now |
|---|---|
| All of §6, including at most one test per finding, extending an existing one first | Unchanged. Fixing states the one-test limit too: reviewers and the adversary read `tests`, not `fixing` |

## Build

| Source | Rule at the base | Now |
|---|---|---|
| fix.md | Before any fix, whoever found the defect, name its class and search | fix.md; Fixing, Decide, second point |
| fix.md | Search whole content of every changed file and every surface of the mapped Acceptance line; nothing wider | fix.md |
| fix.md | The hand-off lists every instance, the flagged one included | fix.md |
| fix.md | Hand-off and commit message state the class and the places searched, even for one instance | fix.md |
| fix.md | After every fix: commit, programs, then complete suite | fix.md, unchanged |
| fix.md | Do not dispatch the adversary again unless a program fails for another reason than a product defect | fix.md, unchanged |
| fix.md | (new) Main agent consults `fixing`; a decision not to fix never waives a check | fix.md |
| recovery.md | Whole gate `build.absence-recovery`: absent items, two entries per station, program update after a scope change | Unchanged, except that a reused test's `concern:` line also shows that the adversary already ran |
| integration.md | Steps 1 to 5, including fix findings, commit, run every program until it passes | Kept; reused tests are committed and run like programs |
| implementation.md | Research after repeated failed attempts; RED, GREEN, refactor; an implementer makes the fix | Unchanged |
| SKILL.md §3 | A failed check is fixed inside Build; the adversary never fixes; every fatal or important finding is fixed; what is unresolved is listed; no hand-off before checks pass | Unchanged; the hand-off also names each reused test |
| SKILL.md §2 | Implementers and the orchestrator never edit an adversarial program | Unchanged; a reused test is not a program, so its file stays editable |
| adversarial.md | Each successful attack gets a new program in the change's store | Changed: an existing test that covers the behaviour is extended first; a new program only when none does. "Program" means only a probe file this change stored or added to the suite; the extended test is a reused test |
| adversarial.md | An update to a program carried into the suite needs mutation evidence | Unchanged; adding a case to a reused test is not such an update |
| adversarial-code.md | Every red case goes to the change's store | Deleted here: adversarial.md alone names the destination |
| adversarial.md | Commit only what is red against the change as it stands | Kept; why a green one is useless is deleted as explanation |
| adversarial.md | An update never deletes, skips or xfails a case to make it pass | Unchanged, plus: nobody weakens or removes a reused test's added case to get green; when the behaviour goes, only the case goes, never the reused test's file |

## Review

| Source | Rule at the base | Now |
|---|---|---|
| fixes.md | Collect every fatal or important finding, acceptance report included, into one list before any fix | fixes.md |
| fixes.md | One hand-off per defect class, naming every instance; other classes separate | fixes.md |
| fixes.md | All hand-offs go in the same round, before reviewers resume | fixes.md |
| fixes.md | A verdict label names no class | Deleted: the class must already be named in words from the findings |
| fixes.md | Build scopes each fix to the whole class | Deleted here: duplicate of Build fix.md |
| convergence.md | Whole gate `review.bounded-episode`: three rounds, stuck signs, retries, content fixed after a refusal | Unchanged, except that the user is also asked where `fixing` requires it (leaving a reported bug, rolling back) |
| acceptance.md | Dismissed findings handed to the tester; re-test after a fix | Unchanged |
| refusal.md | Which refusals need no Build round; all others go back to Build | Unchanged |
| graduation.md | A program that caught a defect is always moved into the suite, through a plan task, before finalization | Changed: the task extends an existing test and deletes the program; it moves the program only when no existing test covers the behaviour. The case still ends in the suite |
| graduation.md | A program still in the store when the attestation is written was never graduated | Deleted: explanation. The deadline stays: before §5 runs `finalize-review` |
| graduation.md | Delete a program that caught no defect, in two cases only; earlier changes' programs stay | Unchanged; it cannot reach a reused test, which is not a program |
| SKILL.md §4 and §5, finalization.md, refusal.md, probe-evidence.md | Programs are run and supplied to `finalize-review` | Same, and reused tests are named with them |
| absence-recovery.md | Whole gate `review.absence-recovery` | Unchanged |

What the checker does with a replaced program, read from
`scripts/loom_checker/probes.py` and `command_handlers/finalize.py`:
`committed_probe_programs` lists the store at HEAD, so a deleted program is no
longer demanded. `graduated_probe_programs` lists added files only, so an
extended test is not demanded either. The adversarial step still needs an
outcome, and the adversary did find something, so the extended test is supplied
as a reused test. The checker accepts it when the package suite collects it, it
has a `concern:` line in its first 20 lines, and it passes. It counts toward
the limit of five.

Tried in a throwaway fixture repository: the replaced program passes
`finalize-review`; without the `concern:` line, or with the old program still
stored and not supplied, it is refused. Known limit: an extended test left out of
the input is not noticed, although the package suite still runs it. Known
limit, unchanged by this change: after the program is deleted the checker also accepts a no-program record,
because it cannot tell that a program once existed.

## Agents

| Source | Rule at the base | Now |
|---|---|---|
| implementer.md | Apply the four debugging phases and the wrong-direction signals | Consult `fixing` before any fix |
| implementer.md 1 | The instances listed in a fix hand-off are one task | Unchanged |
| implementer.md 2 | An existing covering test first; never weaken a test; tests go with a removed behaviour; test budget | Unchanged |
| implementer.md 5 | One commit for the task | Also allows the separate structure commit that Fixing asks for |
| implementer.md traps | A guard blocks the same command twice | Deleted here: duplicate of Baseline §4, which every implementer reads |
| adversary.md | Fixes nothing; one program per successful attack, seen RED | Extends an existing test first; a no-program outcome needs no program and no reused test; the rest is unchanged |
| reviewer.md | Fix rounds: judge own findings on the fix delta, accept or hold a rebuttal, round 3 is terminal | Unchanged |

## Tests

| Test | What happened | Reason |
|---|---|---|
| `loom-code/tests/test_graduation_spares_named_repository_test.py` (2 tests) | Deleted | It only compares sentences. `tests/test_skill_capability_boundaries.py::test_station_rule_in_its_owner[graduation]` pins the same deletion rule word for word and proves that adding a named repository test to it fails |
| `loom-code/tests/test_adversarial_graduated_probe_classification.py` (3 tests) | Deleted | It only checks that one phrase, already removed from lenses.md, does not come back; two of its three tests test its own matcher |
| `loom-code/tests/test_adversary_protocol.py` | Extended | By the adversary: no recipe may send a successful attack to the store without the existing-test-first route |
| `tests/test_skill_capability_boundaries.py`, `loom-code/tests/test_review_convergence_contract.py` | Wording updated | They follow the reused-test wording; what they check is the same |
| `loom-code/tests/test_engineering_quality_contract.py` | Extended | Covers the new standard and Build's fix.md as a caller |
| `tests/test_loom_plugin_install_layout.py` | Extended | The new standard must be present in an install |
