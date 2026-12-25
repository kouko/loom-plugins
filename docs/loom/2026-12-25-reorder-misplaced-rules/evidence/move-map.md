# Move map

Line numbers are those of commit 40ebd9a0 (the text before this change).
"Move X before Y" keeps X's wording, conditions and gate markers; only
connecting words ("above", "below", step references) may change. Each moved
rule is stated once. The combined word count of the 19 files may not rise.

## loom-code

| File | Misplaced text | Needed at |
|---|---|---|
| `skills/write-plan/references/confirm-intent.md` | :119-122 question log, :124-129 carried-details list | Before the drafting rules at :12. The question types (:101-117) stay: they already sit after composing and before the answer is handled |
| `skills/write-plan/SKILL.md` | :136-138 exceptions that still need a spec | Inside the `no` branch at :134, before it sends the reader on: the exceptions apply to `no` only. `no` then goes to the intake check instead of step 5 (the one wording exception the intent allows). The intake check (:151-160) stays where it is |
| `skills/build/references/implementation.md` | :18-23 implementer dispatch is mandatory | Before the test-first steps at :10 |
| `skills/build/references/adversarial.md` | :75-84 "Committing a case"; the whole `## Commands` section at :103 | "Committing a case" before "Where a case goes" at :64; `## Commands` whole, before the `## ` section that contains :52-64 |
| `skills/closing-review/SKILL.md` | :122-140 second-vendor selection and its external-dispatch gate | Start of §4, before its episode limits. Not in §2: §1 and `absence-recovery.md` send some runs straight to §3. Not in §3: a run without acceptance testing can pass over it, and at its start the suite may still be running, when no commit is allowed and recording the selection is a commit |
| `skills/closing-review/references/reviewer-dispatch.md` | :27-34 planned input must pass `--check` | Keep the `reviewer-count` failure rule (:7-10) directly after its command, then :27-34, then the dispatch sentence, naming `reviewer-count` in place of "it". A run that skips `--check` still dispatches that floor |
| `skills/closing-review/references/acceptance.md` | :21-27 what to hand the tester, :29-35 suite still running | Before the dispatch at :7 and the commit at :11 |
| `skills/ship/SKILL.md` | :78 close-out row, "before any other row" | Move the whole "Ship procedures" section before §1, with close-out as its first row. "Recovery procedures" stays directly before it. State the trigger once. Both the publication and the existing-PR path name §1, which no longer comes first |
| `skills/ship/references/close-out.md` | :44-50 keep the worktree; :65-71 what to look up before the acceptance question | Before "Then run these steps in order". Keep the step numbers |
| `skills/engineering-research/SKILL.md` | :65-72 read methods and source policy first | At the head of step 3, not before step 2 |
| `agents/acceptance-tester.md` | :72-73 directory outside the repository; :59-65 re-test only affected rows | Before evidence is written (:44) and before every line is walked (:39) |
| `agents/implementer.md` | :103-124 input contract; :84-91 prose sweep (rule 10) | Input contract before the baseline section; rule 10 before rule 5 (commit), renumbering what follows. Other rules keep their order; "One task" stays Role contract 1 |

## loom-workflow

| File | Misplaced text | Needed at |
|---|---|---|
| `skills/loom-visualization/references/fidelity-check.md` | :78-98 "What gates" | Before "Recording the verdict" at :42. The fix cycle and the leakage caveat stay |
| `skills/loom-visualization/references/page-mode.md` | :350-377 the whole section "What this page is not" | Before Step 4. Language and output-path rules stay |
| `skills/loom-visualization/references/ascii-execution.md` | :42-49 width rules | Before the generate and draw instructions. :21-22 and :36-40 stay |
| `skills/skill-on-demand/references/discovery.md` | :31-39 what makes a candidate suitable | Before step 4 stops at the first fit |
| `skills/second-opinion/references/explore.md` | :69 same claim degrades to a single leg | After normalisation, before the two judge runs at :59 |
| `skills/skill-retro/SKILL.md` | :23 preview before consent, runtime-protocol pointer | Before "Dispatch one independent analysis agent" in the same step |

## loom-design

| File | Misplaced text | Needed at |
|---|---|---|
| `skills/prototype/references/concept.md` | :7 time limit and start time | First bullet, before building |

## References that must stay valid

- `implementer.md` cites "Role contract 1"; `test_build_mechanical_checks.py` pins it.
- `acceptance.md` cites the tester's "steps 6-7"; whoever renumbers the tester's steps updates it.
- `land.md`, `close-out.md` and `test_ship_close_out.py` cite close-out step 5.
- `recovery.md` cites integration steps 1 and 2 (that file is not edited).
- `test_review_convergence_contract.py` needs `--check` before "Dispatch nobody".
