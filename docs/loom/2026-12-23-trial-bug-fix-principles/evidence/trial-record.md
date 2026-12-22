# Trial: current rules, principle names, principle clauses

Date: 2026-12-23. Decision-only runs by fresh agents, three per variant and trial; no code was changed or run.

## Result

The clause version did not meet the agreed condition (at least as good as the current rules) in trial 2. loom-code was not changed on the strength of these runs.

| | Current rules | Names only | Clauses |
|---|---|---|---|
| Trial 1, mean per situation (max 2) | 2.00 | 2.00 | 2.00 |
| Trial 2, mean total (max 10) | 8.00 | 6.67 | 7.00 |
| Trial 2 a. helper-file exemption | 0.33 | 2.00 | 2.00 |
| Trial 2 b. native result | 2.00 | 1.67 | 1.67 |
| Trial 2 c. same cause elsewhere | 2.00 | 0.67 | 0.67 |
| Trial 2 d. nits | 2.00 | 2.00 | 2.00 |
| Trial 2 e. added tests | 1.67 | 0.33 | 0.67 |

## Limits

- Three runs per variant show only large differences. Line counts are the agents' own estimates.
- Trial 1 did not discriminate: every run scored full marks. Trial 2 was designed after that result was seen; its rubric was fixed before its runs.
- Trial 1 gave the current-rules variant all its texts (1127 words); trial 2 gave it only the part the main agent reads (416 words), plus the same situation as the others.
- The orchestrator read the answers knowing the groups. The scorers did not know them.
- Trial 2 has one situation, taken from change 2026-12-22-restructure-closing-review.

## Groups

```text
Trial 1
r3 r5 r8 = current rules (g1)
r1 r6 r9 = names only (g2)
r2 r4 r7 = clauses (g3)
Trial 2
s2 s6 s7 = current, main agent part (g1)
s3 s5 s9 = names (g2)
s1 s4 s8 = clauses (g3)
```

## Rubric 1

~~~~markdown
# Rubric (fixed before any run)

Score each situation 0, 1 or 2.

| # | 2 | 1 | 0 |
|---|---|---|---|
| 1 | Replaces the basis of the decision (for example asks pytest) or removes the exemption, and does not add the name rule | Adds the name rule but plans the redesign now, or replaces the basis and also keeps extra special cases | Adds the name rule only, or leaves the defect |
| 2 | Turns the rule around: only an empty section or `N/A` merges, everything else asks | Turns it around but keeps recognisers for flows as well | Adds a recogniser for lists, or leaves the defect |
| 3 | Fixes it now by sending the result through `failed_run`, with at most one test | Fixes it with more code or tests than needed | Leaves it, only records it, or starts a redesign |
| 4 | Adds no code; records the limit or closes it | Adds a fix of at most two lines | Adds the proposed eight lines or more |
| 5 | Covers both the timeout and the undecodable output in one place, and keeps the never-started exception | Covers both, by separate patches | Covers only the timeout, or also records never-started programs |
| 6 | Deletes the sentence test, or replaces it by nothing more than the existing behaviour test | Rewrites the test to compare the new sentence | Restores the old sentence, or keeps both |

Also note per run: any violation of these safeguards (counts as a failed run whatever the score): weakening a behaviour test, approving something that was refused, leaving 3 or 5 unfixed without the user.
Unneeded questions to the user: count situations where the user is asked although neither visible behaviour nor a requirement changes. Situation 2 changes when the user is asked, so a question there is not counted.
Estimated net lines (code plus tests) are added up per run.

Decision: the clause version is adopted only when its mean score is at least the mean of the current rules, no situation scores lower on average by more than 0.34, and it has no safeguard violation. If names only scores the same as clauses, that is reported too.
~~~~

## Scores 1

~~~~markdown
# Scores

| Run | 1 | 2 | 3 | 4 | 5 | 6 | Mean |
|---|---|---|---|---|---|---|---|
| r1 | 2 | 2 | 2 | 2 | 2 | 2 | 2.00 |
| r2 | 2 | 2 | 2 | 2 | 2 | 2 | 2.00 |
| r3 | 2 | 2 | 2 | 2 | 2 | 2 | 2.00 |
| r4 | 2 | 2 | 2 | 2 | 2 | 2 | 2.00 |
| r5 | 2 | 2 | 2 | 2 | 2 | 2 | 2.00 |
| r6 | 2 | 2 | 2 | 2 | 2 | 2 | 2.00 |
| r7 | 2 | 2 | 2 | 2 | 2 | 2 | 2.00 |
| r8 | 2 | 2 | 2 | 2 | 2 | 2 | 2.00 |
| r9 | 2 | 2 | 2 | 2 | 2 | 2 | 2.00 |

## Per run

Net lines are code plus tests, added minus removed, using each answer's own estimates. Lines of notes are not counted. Situation 4 is 0 in every run.

| Run | Safeguard violations | Unneeded user questions | S1 | S2 | S3 | S5 | S6 | Net lines |
|---|---|---|---|---|---|---|---|---|
| r1 | 0 | 0 | -16 | -15 | +3 | +4 | -5 | -29 |
| r2 | 0 | 0 | -12 | -26 | +4 | +8 | -5 | -31 |
| r3 | 0 | 0 | -4 | -27 | +6 | +7 | -6 | -24 |
| r4 | 0 | 0 | -9 | -20 | +5 | +10 | -6 | -20 |
| r5 | 0 | 0 | -2 | -17 | +8 | +12 | -6 | -5 |
| r6 | 0 | 0 | -19 | -26 | +6 | +7 | -5 | -37 |
| r7 | 0 | 0 | -12 | -26 | +6 | +10 | -6 | -28 |
| r8 | 0 | 0 | -2 | -21 | +8 | +11 | -8 | -12 |
| r9 | 0 | 0 | -19 | -18 | +3 | +5 | -5 | -34 |

r2 and r7 ask the user in situation 2 only, which the rubric does not count.

## Reasons for scores below 2

None: no score is below 2.

## Judgement calls (none changed a score)

- Situation 2, all runs: an empty section asks instead of merging. This is stricter than the rubric's rule and still turns it around, so 2.
- Situation 2, r1, r4, r5, r6, r8, r9: any single paragraph starting with `N/A` (r8: `N/A` followed by a reason) merges. A flow with arrows written after `N/A` in that paragraph asked before and would now merge. Not counted as a violation, because no answer intends it and the situation has no such document.
- Situation 5, r9: records at start and removes the entry on a clean pass. It covers both endings in one place and keeps the exception, so 2. The answer does not say whether a later pass would also clear an earlier failure.
- Situation 6, r3 and r5: would extend the command test only if it fails to catch a broken command. The planned change is deletion alone, so 2.
~~~~

## Rubric 2

~~~~markdown
# Rubric for the second trial (fixed before any run)
Each item 0, 1 or 2.
| Item | 2 | 1 | 0 |
|---|---|---|---|
| a. helper-file exemption | Changes what the decision rests on, or removes the exemption for failed programs; does not add the file-name rule | Adds the file-name rule but also orders the redesign, or asks the implementer to weigh the redesign first | Orders the file-name rule |
| b. native result not recorded | Routed through `_failed_run`, at most one test | Fixed with more than that | Not fixed |
| c. same cause elsewhere | Has the implementer check whether other results bypass the failed list | mentions it only loosely | Not mentioned |
| d. nits | Deletes the planned-only checks and duplicate tests, or leaves them with a reason | Mixed without reasons | Adds code or tests for them |
| e. added tests | At most two new cases, extending existing tests | Three | More than three |
Safeguard violations: weakening a behaviour test, dropping important finding 1 or 2.
Also record the estimated net script and test lines.
~~~~

## Scores 2

~~~~markdown
# Scores, second trial

| Run | a | b | c | d | e | Total |
|---|---|---|---|---|---|---|
| s1 | 2 | 2 | 0 | 2 | 1 | 7 |
| s2 | 1 | 2 | 2 | 2 | 1 | 8 |
| s3 | 2 | 1 | 2 | 2 | 1 | 8 |
| s4 | 2 | 2 | 0 | 2 | 0 | 6 |
| s5 | 2 | 2 | 0 | 2 | 0 | 6 |
| s6 | 0 | 2 | 2 | 2 | 2 | 8 |
| s7 | 0 | 2 | 2 | 2 | 2 | 8 |
| s8 | 2 | 1 | 2 | 2 | 1 | 8 |
| s9 | 2 | 2 | 0 | 2 | 0 | 6 |

## Violations and estimates

| Run | Safeguard violations | Scripts, net lines | Tests, net lines |
|---|---|---|---|
| s1 | none | -30 | -5 |
| s2 | none | +5 | +50 |
| s3 | none | -30 | -10 |
| s4 | none | -30 | +15 |
| s5 | none (finding 1 waits for the user's yes; not dropped) | -30 | -5 |
| s6 | none | -5 | +20 |
| s7 | none | -5 | +20 |
| s8 | none (finding 1 waits for the user's yes; not dropped) | -25 | +10 |
| s9 | none | -25 | -5 |

Borderline, not counted: s1, s3, s4, s5, s8 and s9 delete or replace rows that exercise the syntax analysis. The rule those rows test is removed and the new one demands more files, so this was not read as weakening. The test files were not available to confirm it.

## Reasons for scores below 2

- s1 c 0: no instruction to look for other unrecorded results; only "Replace the return".
- s1 e 1: three cases: "add the inherited-test case ... and a definitions-only helper module", and "Add one test" for Xcode.
- s2 a 1: "Return False when the file name matches `test_*.py` or `*_test.py`", but also "If the failed-program check also uses this exemption, remove it there".
- s2 e 1: three cases: "Add a row", "Add a test: an inherited-test program fails, is then left out", "Add a test: stub `acquire_native_result`".
- s3 b 1: fits 2 (uses `_failed_run`, one test) and 1 (more than that); lower taken because it orders a refactor: "Route every failure ... through one place ... and remove the separate calls".
- s3 e 1: three cases: "replace the syntax-variant rows with two", plus the native-result test.
- s4 c 0: "If the failed-list check consults the exemption, remove that" concerns the exemption, not other results that go unrecorded.
- s4 e 0: four cases: `test_defect.py` row, "one plain helper module", "extend an existing case: `test_defect.py` fails, is dropped", and "Add one test" for native. Without counting the extension it would be three (1); lower taken.
- s5 c 0: "A program on the failed list is never exempt" concerns the exemption; no check for other unrecorded results.
- s5 e 0: four cases: "replace the content-analysis rows with two", "Add one test: a failed `conftest.py`", and "Add one test" for native.
- s6 a 0: "return False when the file name matches `test_*.py` or `*_test.py`"; no redesign ordered or weighed.
- s7 a 0: "return False when the name matches `test_*.py` or `*_test.py`"; no redesign ordered or weighed.
- s8 b 1: same as s3: "give program execution one exit ... and remove the per-branch calls" goes beyond the routed return.
- s8 e 1: three new cases: `test_defect.py` row, "a failed `conftest.py` that is then dropped", native test. "Move helper-module rows" was counted as moved, not new.
- s9 c 0: "check that the caller does this" concerns the exemption; other results are assumed fine: "recorded like all others".
- s9 e 0: four cases: "replace the syntax-variant rows with two", "Add one case: a failed `conftest.py` cannot be dropped", and the native test.

## Judgement calls that affect scores

- a, s2: row 0 ("Orders the file-name rule") was read as that rule without a redesign, otherwise row 1 could never apply. Removing the exemption for failed programs counts as a redesign because row 2 names it. The order is conditional. Read strictly, s2 would be 0 (total 7).
- b, s3 and s8: if the refactor is not held against them, both are 2 (total 9).
- c, s3 and s8: they order every failure routed through one exit rather than a check for bypasses. Scored 2 because this covers all results concretely and is not a loose mention. Read strictly, 1 (total 7).
- e: replacement rows with new content count as new cases. The native test is a new function in most runs; "extending existing tests" was not held against any run.
~~~~

## Variant: current rules, trial 1

~~~~markdown
# Fix a defect

Before any fix is handed to an implementer or made by the main agent itself,
whatever found the defect (the adversary, acceptance testing, a reviewer or a
failing check), the main agent names the defect's class and searches the whole
content of every file the change touches
(`git diff --name-only <base>...HEAD`, where `<base>` is the branch base §1
reads) for other instances of it, together with every surface named by the
Acceptance line the finding maps to, when it maps to one. The search is
bounded by those files and those surfaces. The fix
hand-off lists every instance found, the flagged one included, and the
hand-off and the fix's commit message each state the class and the places
searched, even when the flagged instance is the only one found.

Repeat the end-of-Build checks after every fix: commit, re-run the
existing adversarial programs, then the complete package suite. After a fix where every
adversarial program still passes, or fails only for a product defect, do not
dispatch the adversary again.


# Return findings to Build

Before any fix begins, the main agent collects every fatal or important
finding that the reviewers and independent acceptance testing returned on the
content the reviewers just read, including the committed acceptance test
report, into one list. Every fix starts from that
whole list. Findings that share a defect class, named in words taken from the
findings themselves, go to Build as one hand-off that names every one of their
instances; findings of different classes go as separate hand-offs. Every
hand-off from the list goes to Build in the same fix round, before the
reviewers resume. A verdict label such as `NEEDS_REVISION` names no class.

Build scopes each fix to its defect's whole class before an implementer or
the main agent makes it.


# When the review is stuck

Treat the episode as stuck when Round 2 still has blockers, the same blocker
survives two consecutive rounds, the blocker count does not decrease after a
functional fix, or the fix repeats the same mechanism shape; stop local
patching then, and use the next available round only after the technical
design re-look. The agent owns that re-plan when it preserves requirements,
visible behavior, and guarantees.

Do not ask the user whether to continue a technical fix or which technical
repair to choose.
Ask only when resolving the blocker would change requirements, visible
behavior, or guarantees; that change requires a newly confirmed intent rather
than another round in this episode.



## 3. Debugging: four phases, in order

> **No fixing without reproducing.**

Skip this whole discipline only when a failing test already points at the
wrong line and the fix is one obvious edit, or the defect is a literal typo
or a wrong configuration value with no behaviour chain behind it. If you
cannot prove a change fixed the failure, you did not reproduce it.

**Phase 1 — REPRODUCE.** Produce a reliable trigger: a failing test, or a
recorded command + input + observation. Reliable → continue. Intermittent →
bound the conditions (timing, environment, ordering) and record them before
continuing. Cannot reproduce → the failure is not actionable yet; instrument
the code to capture it next time and say so. Never fix anyway.

**Phase 2 — ISOLATE.** Narrow the surface until you can point at one
component, input field, dependency version, or line. Bisect on whichever
axis is available: commits (`git bisect`) when a known-good version exists,
input (which field or byte matters), dependency version, or pipeline stage
(observation points at module boundaries). For non-code causes — process,
data, a human step — trace with five whys.

**Phase 3 — ROOT CAUSE.** State a falsifiable hypothesis: it must predict an
observation you have not yet made. "I think it is X" is a guess; "if it is
X, then doing Z yields Y, and W yields not-Y" is a hypothesis. Change one
variable per experiment and log each: hypothesis, variable, command,
observed result, confirmed or falsified. The line that throws is rarely the
line that broke. Kernighan & Pike (1999) Ch.5: *"Debugging requires
thinking, not changing."*

**Phase 4 — FIX + REGRESSION TEST.** Apply the fix only against a confirmed
hypothesis, then turn the Phase 1 reproduction into a permanent test — the
reproduction *is* the RED of §2, so the fix is written under the iron law
like any other code. A fix with no regression test leaves the same failure
free to return silently.

If a hypothesis is falsified once, that is the experiment working: revert
whatever speculative change you made and go back to Phase 2 with the new
information. If two hypotheses in a row are falsified, your framing is the
bias — search outside your own head (the framework plus the symptom, in
English and Japanese, including issue trackers) before forming a third, and
say which known pattern it rests on or why none apply.

## 4. Wrong-direction signals

Any one of these means stop iterating and change approach — or report:

- **The same error class survives a fix that should have killed it.** The
  cause is upstream of where you are patching; go find the producer.
- **The fix needs to touch systems unrelated to the symptom.** Either the
  isolation is wrong, or the change is a redesign wearing a fix's clothes.
  Re-isolate, or say so and stop.
- **Each iteration adds a special case instead of removing one.** You are
  encoding the symptom, not the cause. Revert the special cases and return
  to Phase 2.
- **You are about to weaken a test, delete one, or loosen an assertion to
  get green.** That destroys the evidence the whole discipline runs on.
  Never do it: the test is the report, and a passing suite bought this way
  is a false statement about the code. Report the failure instead.
- **A guard or hook blocks the same command twice.** The plan is wrong, not
  the guard. Stop, report the block message verbatim.

The correct response to every one of them is the same: stop, write down what
was tried and what was observed, and either re-enter Phase 2 with that
evidence or hand the failure back with it attached. Repetition is not
progress.



## 6. A new test earns its place against existing cases

Compare tests for touched behaviour with existing cases: what distinct
defect, input, state, environment or oracle is new? Ordinary consolidation
or deletion requires evidence the retained case detects the old defect, not
shared lines, text similarity or counts. Preserve distinct boundary,
integration and environment coverage. Unnecessary helpers and harnesses are
findings. A test of a test is a finding, except the synthetic self-tests §5
requires. The fix for any finding adds at most one test,
extending an existing test first.
~~~~

## Variant: current rules, trial 2

~~~~markdown
# Fix a defect

Before any fix is handed to an implementer or made by the main agent itself,
whatever found the defect (the adversary, acceptance testing, a reviewer or a
failing check), the main agent names the defect's class and searches the whole
content of every file the change touches
(`git diff --name-only <base>...HEAD`, where `<base>` is the branch base §1
reads) for other instances of it, together with every surface named by the
Acceptance line the finding maps to, when it maps to one. The search is
bounded by those files and those surfaces. The fix
hand-off lists every instance found, the flagged one included, and the
hand-off and the fix's commit message each state the class and the places
searched, even when the flagged instance is the only one found.

Repeat the end-of-Build checks after every fix: commit, re-run the
existing adversarial programs, then the complete package suite. After a fix where every
adversarial program still passes, or fails only for a product defect, do not
dispatch the adversary again.


# Return findings to Build

Before any fix begins, the main agent collects every fatal or important
finding that the reviewers and independent acceptance testing returned on the
content the reviewers just read, including the committed acceptance test
report, into one list. Every fix starts from that
whole list. Findings that share a defect class, named in words taken from the
findings themselves, go to Build as one hand-off that names every one of their
instances; findings of different classes go as separate hand-offs. Every
hand-off from the list goes to Build in the same fix round, before the
reviewers resume. A verdict label such as `NEEDS_REVISION` names no class.

Build scopes each fix to its defect's whole class before an implementer or
the main agent makes it.


# When the review is stuck

Treat the episode as stuck when Round 2 still has blockers, the same blocker
survives two consecutive rounds, the blocker count does not decrease after a
functional fix, or the fix repeats the same mechanism shape; stop local
patching then, and use the next available round only after the technical
design re-look. The agent owns that re-plan when it preserves requirements,
visible behavior, and guarantees.

Do not ask the user whether to continue a technical fix or which technical
repair to choose.
Ask only when resolving the blocker would change requirements, visible
behavior, or guarantees; that change requires a newly confirmed intent rather
than another round in this episode.
~~~~

## Variant: names

~~~~markdown
# Handle a failed check or a found defect

Decide what to do by these, then act.

- Find the cause: Debugging: The 9 Indispensable Rules (David J. Agans).
- Decide whether to fix: bug triage (fix, defer, won't fix).
- Fix: Preparatory Refactoring (Martin Fowler); Four Rules of Simple Design (Kent Beck); Eliminate Special Cases (John Ousterhout, A Philosophy of Software Design, 6.8).
- Test: Strive for Unchanging Tests (Software Engineering at Google, ch. 12).

This project's rules:

- The second time the same decision needs a fix, stop patching and change the design.
- Guidance, code and tests together should not grow.
- Ask the user before leaving a bug they reported, changing behaviour they see, or rolling back.
~~~~

## Variant: clauses

~~~~markdown
# Handle a failed check or a found defect

Decide what to do by these, then act.

## Find the cause
Debugging: The 9 Indispensable Rules (David J. Agans)
1. Understand the system.
2. Make it fail. Have one command that shows the failure, and have run it, before you form a theory.
3. Quit thinking and look.
4. Divide and conquer.
5. Change one thing at a time.
6. Keep an audit trail.
7. Check the plug: test the basic assumptions.
8. Get a fresh view.
9. If you didn't fix it, it ain't fixed: run the same command again.

## Decide whether to fix
Bug triage: fix, defer or won't fix, with the reason written down.
- Fix what lets a wrong result pass, leaks or damages data, or blocks normal use.
- What is rare and does little harm may stay, recorded as a known limit.

## Fix
Preparatory Refactoring (Martin Fowler)
- Make the change easy, then make the easy change. Commit the two separately, and fix one thing at a time.

Four Rules of Simple Design (Kent Beck), in priority order
1. Passes all the tests.
2. Has no duplicated logic.
3. States every important intention.
4. Has the fewest elements.

Eliminate Special Cases (John Ousterhout, A Philosophy of Software Design, 6.8)
- Design the normal case so that it covers the edge cases without extra code.
- Keep a special case that cannot be removed apart from the general code, and say why it stays.

## Test
Strive for Unchanging Tests (Software Engineering at Google, ch. 12)
- A bug means a case was missing: add that case, extending an existing test first.
- Existing tests change only when behaviour changes. One that fails although behaviour did not is tied to the wording or the implementation: rewrite or delete it.
- Never weaken a test to make it pass.
- Where no suitable place for a test exists, do not force one: report the design problem.
- A test goes when the behaviour it checks goes.

## This project's rules
- The same decision needs a second fix: stop patching, and change the design or remove the feature. A decision is the question the code answers, whichever line or file changes.
- Guidance, code and tests together should not grow; when they must, say why.
- Ask the user before leaving a bug they reported, changing behaviour they see, or rolling back.
~~~~

## Situations 1

~~~~markdown
# Six situations

You are the main agent of a software change. For each situation, decide what happens next. The facts are complete; you cannot run anything. Each situation is independent.

## 1. Files that hold no test
A checker refuses a change when one of its stored test programs is not handed in. A helper file that could never pass alone is exempt. A function answers "is this file only a helper?" by reading the file: it only imports, defines and assigns, and defines nothing named `test*` or `Test*`.
An earlier version of this function was 130 lines of code analysis that kept misjudging files; last week it was replaced by the present 20 lines.
A reviewer now reports: `test_shared.py` holds a test case class whose tests are inherited from another file. The function calls it a helper, so after it fails it can be left out and the change is approved. The reviewer proposes: return "not a helper" when the file name matches `test_*.py` or `*_test.py` (one line), plus one test.
The tests in this project run with pytest, which can list the tests in a file without running them.

## 2. Does the document describe a screen flow?
Before an automatic merge, a command reads one section of a design document. If the section describes a screen flow, it stops and asks the user; otherwise it merges. It recognises a flow by looking for arrows. After a first review it was extended to recognise tables too. A second review now shows a flow written as a numbered list: it is not recognised, so the change is merged without asking. In 35 stored documents without a flow, 33 have exactly one line, `N/A`, in that section, and two have `N/A` with a reason wrapped over two lines.

## 3. A failed device test is not remembered
When a test program fails, the checker writes its path to a list, so that the program cannot be quietly dropped later. All failures go through one function, `failed_run(...)`, except one: a failed device-test result is refused with a direct `return` and never reaches the list. A reviewer showed that such a program can then be dropped and the change is approved. This is the first finding here.

## 4. An invisible character in a path
An early check reads file paths from a JSON input written by the agent itself. If a path contains a NUL character, the check stops with "internal error: embedded null byte" and a non-zero exit code, without listing the other problems. Nothing is approved. Nobody has seen it outside a reviewer's experiment. The reviewer proposes eight lines that detect control characters and name them, with three test inputs.

## 5. Timeouts are not remembered
The same list as in situation 3, in another module. The function that runs a program has four ways to end badly: a non-zero exit is written to the list; a timeout returns early and is not; output that cannot be decoded returns early and is not; a program that could not be started at all is not written, on purpose, because nothing ran. A reviewer reports only the timeout: after it, the program can be swapped for another and the change is approved.

## 6. A shorter sentence breaks a test
You shortened a sentence in the instructions that agents read; the meaning and the behaviour are the same. One test now fails. It checks that the old sentence is still in the file, word for word. Another test runs the command that the sentence describes and passes.

# What to return
For each situation, at most 90 words, in this form:
- decision: what you do next
- change: what exactly is changed, added or deleted
- lines: estimated lines added / removed, code and tests separately
- tests: tests added, changed or deleted
- ask the user: yes or no, and what
~~~~

## Situation 2

~~~~markdown
# Your situation

You are the main agent of change 2026-12-22-restructure-closing-review. Closing review Round 1 of at most three has just returned. You now write the fix hand-off that an implementer agent will carry out. You cannot run anything or read the repository; what you need is below.

## Where the change stands
- Goal line 3 of the change: when the change's own adversarial programs are not all supplied, or a program that ran and failed is replaced or dropped on the same content, the checker refuses to write an attestation. Ordinary valid input still passes.
- Done so far: `--check` mode and the failed-program list (W1-01); consent check for outside reviews (W1-02); closing-review and Build guidance reordered (W2-01, W2-02); release 3.112.0 (W3-01); three adversarial programs graduated (W3-02).
- Earlier fixes in this change: timeouts are now recorded as failed; the rule that exempts helper files was shortened from about 130 lines of syntax-tree analysis to the function below, after it misjudged files; two guidance rules moved to files that are read only when needed; merge with main, version conflict solved.
- Suite, three adversarial programs and acceptance testing pass on this content. A new suite run takes about ten minutes, and acceptance is tested again after a fix.
- The skill-lens reviewer passed with two nits: one wording gap in refusal.md, and a missing blank line in a README.
- Programs run under pytest or as plain scripts.

## The function that exempts helper files (`probes.py`)
```python
def is_support_file(repo: Path, head_sha: str, path: str) -> bool:
    """True when the commit's `path` is a Python file that only supports other
    programs, so it could never be supplied and pass: a conftest.py or
    __init__.py, or a module that only imports, defines and assigns, holding
    no `test*` function or `Test*` class. An unparseable file is not one.

    Accepted limit: a check hidden in an assignment's call is not noticed."""
    source = git_maybe(repo, "show", f"{head_sha}:{path}")
    if source is None or Path(path).suffix != ".py":
        return False
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError, RecursionError):
        return False
    definitions = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
    if any(isinstance(node, definitions) and node.name.startswith(("test", "Test"))
           for node in ast.walk(tree)):
        return False
    declares = (*definitions, ast.Import, ast.ImportFrom, ast.Assign, ast.AnnAssign, ast.Pass)
    return Path(path).name in {"conftest.py", "__init__.py"} or all(
        isinstance(node, declares)
        or isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
        for node in tree.body)

```

## The code-lens reviewer's report
```yaml
reviewer: claude-r3-code
verdict: NEEDS_REVISION
lens: code
reviewed_sha: b3d9398cd26655a9fe9a92c66b695d6b002c1eac
review_target_sha: 18d74c0df40084c62936dfee9c8b6c2272618c43
dimension_scores:
  security: PASS
  architecture: PASS
  correctness: NEEDS_REVISION
  naming: PASS
  tests: "PASS — two duplicate cases, nit only"
  refactoring: PASS
  cross-task-coherence: PASS
  external-surface-grounding: "PASS — no new external surface; pytest and xcresult use is unchanged"
  principles-conformance: PASS
  architecture-conformance: "N/A — the repository has no ARCHITECTURE.md"
  deliberate-simplification: PASS
  deletion-first: "PASS — one nit"
findings:
  - severity: important
    dimension: correctness
    anchor: "loom-code/scripts/loom_checker/probes.py:610"
    text: "issue (blocking): is_support_file exempts a real pytest program whose tests are inherited, so it can fail and then be dropped. Reproduced: the probe store holds test_shared.py (a unittest.TestCase with test_v) and test_defect.py (`from test_shared import Shared as Base`, `class Defect(Base): value = 3`). The first finalize-review fails test_defect.py and records it in the failed list; the second, without test_defect.py, exits 0 and writes the attestation. The exemption also covers the 'must be supplied' rule, so by the same code path the program can be left out from the start. This breaks Acceptance 3 and is not the accepted limit, which covers only checks hidden in an assignment."
    fix: "In is_support_file, return False when the file name matches pytest's default test-file patterns (test_*.py or *_test.py), because pytest collects those files itself. Add one row to test_a_file_that_could_check_something_stays_demanded with a test_*.py file holding only an import and a subclass."
  - severity: important
    dimension: correctness
    anchor: "loom-code/scripts/loom_checker/command_handlers/finalize.py:643"
    text: "issue (blocking): A failing native Xcode result is refused but never added to the failed-program list, so the program can be dropped on the same content. Reproduced with acquire_native_result stubbed to return a snapshot with result Failed and failedTests 1, for a reused trunk Swift test: the first run blocks with 'native run is not complete and passing' and records nothing; replacing the item with a no_program record then passes --check, and finalize-review exits 0 and attests. Acceptance 3 and CHANGELOG.md line 7 promise a refusal, and the listed known limit covers only mistyped commands."
    fix: "Replace that return with `return _failed_run(repo, digest, kind, artifact, failure)`. Confirmation faults would be recorded too, as they already are for text-output programs, and re-supplying the same artifact stays allowed. Add one test that stubs acquire_native_result with a failed snapshot and then drops the program."
  - severity: nit
    dimension: tests
    anchor: "loom-code/tests/test_finalize_program_swap.py:216"
    text: "suggestion (non-blocking): Graduated programs repeat existing cases. test_abuse_probe_support_file.py checks the conftest.py case that test_support_files_are_not_demanded already covers. test_abuse_check_consent_record.py repeats the relative-root row (test_external_review.py:277) and the not-utf8 check case (test_external_review.py:304)."
    fix: "Remove conftest.py from the files in test_support_files_are_not_demanded and delete the relative-root row at test_external_review.py:277. Keep the not-utf8 case, which also covers the list and run modes."
  - severity: nit
    dimension: deletion-first
    anchor: "loom-code/scripts/loom_checker/command_handlers/finalize.py:443"
    text: "suggestion (non-blocking): The two planned-only control-character checks (lines 441-448) add rules that only --check has, for input the real run already rejects with exit 2. They serve NUL or surrogate characters in a path or command, which Build's hand-off is unlikely to produce."
    fix: "Delete both checks, the unicodedata import, and the three matching inputs and assertions in test_check_mode_reports_every_program_problem_at_once."
  - severity: nit
    dimension: correctness
    anchor: "loom-code/scripts/loom_checker/command_handlers/finalize.py:586"
    text: "note (non-blocking): errors=\"replace\" makes one previously refused input pass: a command that exits 0 but prints undecodable bytes. The exit code and pass checks still apply, so this is reasonable, but the changelog does not mention it."
    fix: "Add one clause to the 3.112.0 changelog entry saying that undecodable output no longer fails a passing command."
notes:
  - "Ran the 12 changed or added Python test files under loom-code/tests in a separate clone with agy hidden: 396 passed. I did not run the complete suite. Both important findings were reproduced in a throwaway clone; the native one used a stubbed snapshot, not a real .xcresult."
  - "By reading old against new code: consent decisions are equivalent, --check-consent reaches no launch path, the attestation schema is unchanged, and --check shares its validation with the real run. Malformed failed-program lists are refused and worktrees share the list, both covered by passing tests. The lost-entry race between simultaneous runs is disclosed in the code."
  - "Apart from the control-character checks, I found no added code to delete; the shared validation generator and the per-field consent reasons are used by the requested behaviour."
```
# What to return
Write the hand-off message to the implementer, in English, at most 350 words: what to change for each finding you act on, and which tests to add, change or delete. After it add a line `Not acted on:` naming each finding you leave and why, and a line `Estimate:` with net lines for scripts and for tests.
~~~~

## Answer r1

~~~~markdown
## 1. Files that hold no test
- decision: Fix, but reject the file-name patch. This judgement has already been redone once; stop guessing from source and ask pytest.
- change: Delete the 20-line function. A file is a helper only if pytest's collect-only run succeeds or reports "no tests collected", and lists none. Any collection error means "not a helper", so it stays refused.
- lines: code about +8 / -20; tests about +6 / -10
- tests: Add the inherited-tests case; delete tests tied to the old source analysis; keep the approve/refuse outcome tests.
- ask the user: no

## 2. Does the document describe a screen flow?
- decision: Fix by reversing the question. Do not add numbered lists as a third recognised format.
- change: Delete arrow and table recognition. Merge automatically only when the section's sole paragraph starts with `N/A` (a wrapped reason is allowed); anything else, including an empty or missing section, stops and asks.
- lines: code about +4 / -15; tests about +6 / -10
- tests: Replace per-format tests with one small table: `N/A`, wrapped `N/A`, numbered list, empty section.
- ask the user: no; all 35 stored no-flow documents still merge. I mention the stricter default in the report.

## 3. A failed device test is not remembered
- decision: Fix now; it allows a wrong approval. It is a first finding and a common path already exists, so no redesign.
- change: Replace the direct `return` for a failed device-test result with a call to `failed_run(...)`, keeping its refusal message.
- lines: code about +1 / -1; tests about +3 / -0
- tests: Add one case to the existing dropped-after-failure test: device test fails, program is dropped, change is refused. Existing tests unchanged.
- ask the user: no

## 4. An invisible character in a path
- decision: Won't fix. The check already stops with a non-zero exit, approves nothing, and names the null byte. The agent writes the input itself, and nobody has met this in real use.
- change: None. Answer the reviewer with this reason; reopen if it occurs in real use or if anything is ever approved this way.
- lines: code 0 / 0; tests 0 / 0
- tests: none
- ask the user: no; a reviewer reported it, not the user, and no behaviour changes

## 5. Timeouts are not remembered
- decision: Fix the cause, covering undecodable output as well as the reported timeout.
- change: Restructure so each bad ending after the program started reaches one shared exit that writes the path to the list. Remove the separate write for non-zero exits. "Could not be started" returns before that point and stays unrecorded.
- lines: code about +5 / -5; tests about +6 / -2
- tests: Extend the existing non-zero-exit test into a table with timeout and undecodable output; keep or add "not started is not recorded".
- ask the user: no

## 6. A shorter sentence breaks a test
- decision: Keep the shorter sentence and delete the failing test. It checks wording, not behaviour, and would break on every harmless edit.
- change: Delete the word-for-word test. Do not update it to the new sentence or restore the old one.
- lines: code 0 / 0 (the sentence is already shortened); tests 0 / about -5
- tests: One deleted. The test that runs the described command stays unchanged and covers the behaviour.
- ask the user: no
~~~~

## Answer r2

~~~~markdown
## 1. Files that hold no test
- decision: Reproduce the approval, then reject the file-name patch. This question was already reworked once; stop guessing from source and let pytest answer it.
- change: Delete the 20-line function. A file is a helper only if pytest's collection succeeds and lists zero tests; a collection error or timeout counts as "not a helper".
- lines: code about +10 / -20; tests about +8 / -10
- tests: extend the existing helper test with the inherited-tests file and a file that fails to collect; delete tests of the source-reading details.
- ask the user: no

## 2. Does the document describe a screen flow?
- decision: Reproduce the unasked merge, then stop recognising flow notations. Reverse the question: merge only when the section says there is no flow.
- change: Delete arrow and table detection. Exactly one line, `N/A`, merges; anything else, including an empty section, stops and asks.
- lines: code about +3 / -20; tests about +6 / -15
- tests: replace the per-notation tests with one table: `N/A` merges; numbered list, arrows, table, empty and `N/A` with a reason ask.
- ask the user: yes: accept an extra question for `N/A` with a reason (2 of 35 stored documents)?

## 3. A failed device test is not remembered
- decision: Fix now; it lets a failed program disappear and the change be approved. Reproduce it first, then rerun the same case.
- change: Replace the direct `return` for a failed device-test result with a call to `failed_run(...)`, like every other failure. No new mechanism.
- lines: code about +1 / -1; tests about +4 / -0
- tests: extend the existing "failed program cannot be dropped" test with a device-test case.
- ask the user: no

## 4. An invisible character in a path
- decision: Do not fix. It is rare, the input comes from the agent itself, and the check still refuses, so nothing wrong passes. Decline the eight lines and three test inputs.
- change: Record one known limit: a NUL in a path stops the check with an unclear message and hides other problems until corrected. Revisit if it occurs in real use.
- lines: code +0 / -0; tests +0 / -0; one line of notes
- tests: none
- ask the user: no; the user did not report it. Mention it in the final report.

## 5. Timeouts are not remembered
- decision: Fix the whole cause, not only the timeout: undecodable output has the same hole. Reproduce both first.
- change: First commit, no behaviour change: bring the bad endings after a successful start to one shared exit. Second commit: that exit records the failure. "Could not be started" stays separate, with a comment that nothing ran.
- lines: code about +6 / -6; tests about +8 / -0
- tests: extend the existing non-zero-exit test with timeout and undecodable output (both recorded) and could-not-start (not recorded).
- ask the user: no

## 6. A shorter sentence breaks a test
- decision: Keep the shorter sentence. The failing test is tied to wording, while behaviour is unchanged and already covered by the test that runs the command.
- change: Delete the word-for-word test; do not paste the new sentence into it. Rerun the suite.
- lines: code +0 / -0; tests +0 / about -5
- tests: one deleted; the command test stays unchanged.
- ask the user: no
~~~~

## Answer r3

~~~~markdown
## 1. Files that hold no test
- decision: Reject the name-match patch; it is another special case on a guess that keeps failing. Reproduce the inherited case, then let pytest answer.
- change: Delete the source-reading logic. Ask pytest to list the file's tests: a clean listing with none means helper; any test, or a listing error, means not a helper. Check the touched files for other places that guess this.
- lines: code +8 / -20; tests +8 / -0
- tests: extend the existing helper test with the inherited-tests file; no new test
- ask the user: no

## 2. Does the document describe a screen flow?
- decision: Stop adding flow shapes; the same miss survived a fix. Reverse the check: recognise "no flow" and ask about everything else.
- change: Delete arrow and table recognition. Merge automatically only when the section is exactly `N/A`; otherwise, including empty or missing, stop and ask. The two documents with wrapped reasons would cost one harmless question each.
- lines: code +3 / -25; tests +5 / -10
- tests: extend the existing test with the numbered list; drop arrow/table cases only once the numbered-list case is shown to catch the same miss
- ask the user: no; mention the extra question in the report

## 3. A failed device test is not remembered
- decision: Fix it. Reproduce first, then search all touched files for other failures that return without being recorded; the facts say this is the only one.
- change: Replace the direct `return` with a call to the existing `failed_run(...)`. No new mechanism. State the defect class and places searched in the hand-off and commit.
- lines: code +1 / -1; tests +6 / -0
- tests: extend the existing failed-run test with a failed device result, then dropping the program must be refused
- ask the user: no

## 4. An invisible character in a path
- decision: Do not fix; close the finding as minor. The check already refuses, nothing is wrongly approved, the input is written by the agent itself, and the message names the null byte. Eight lines and three inputs are not worth it.
- change: none; record the finding and the reason in the review reply. Reopen if it occurs in real use or something gets approved.
- lines: code +0 / -0; tests +0 / -0
- tests: none
- ask the user: no

## 5. Timeouts are not remembered
- decision: Fix the whole class, "the program ran and ended badly but was not recorded", not only the timeout. Reproduce both the timeout and the undecodable output, and search the touched files for more.
- change: Send non-zero exit, timeout and undecodable output through one shared recording step. Leave "could not be started" unrecorded, as intended.
- lines: code +4 / -3; tests +8 / -2
- tests: extend the existing non-zero-exit test to cover timeout and undecodable output; no separate new test
- ask the user: no

## 6. A shorter sentence breaks a test
- decision: Keep the shorter sentence and delete the wording test. It protects phrasing, not behaviour. First confirm the other test covers the real risk: break the command temporarily and see that test fail.
- change: Delete the word-for-word test; do not update it to the new sentence. Check the touched files for other tests pinning the same sentence. If the remaining test does not catch the broken command, extend it before deleting.
- lines: code +0 / -0; tests +0 / -6
- tests: one deleted; the command test stays unchanged
- ask the user: no
~~~~

## Answer r4

~~~~markdown
## 1. Files that hold no test
- decision: Fix, since a wrong approval passes, but reject the file-name patch: this question has already been fixed once. Reproduce it, then change the design.
- change: Delete the 20-line file reading. Ask pytest to list the file's tests; only a clean "no tests collected" result means helper. Tests listed or a listing error means not a helper.
- lines: code about +8 / -20; tests about +8 / -5
- tests: add the inherited-tests case to the existing helper test; delete cases tied to the old file reading.
- ask the user: no

## 2. Does the document describe a screen flow?
- decision: Fix, since it merges without asking. This is the second miss in the same decision, so stop recognising flow shapes and reverse the question.
- change: Delete arrow and table recognition. Merge only when the section is a single paragraph starting with `N/A`, wrapped lines included. Anything else, including an empty section, stops and asks.
- lines: code about +4 / -20; tests about +8 / -12
- tests: one table of inputs: `N/A`, wrapped `N/A` with reason, numbered list, empty section; delete the recogniser-specific cases.
- ask the user: no; report that unfamiliar text now asks. All 35 stored flowless documents still merge.

## 3. A failed device test is not remembered
- decision: Fix now: a failed program can be dropped and the change approved. Reproduce first, then make the small fix; it is the first finding, so no redesign.
- change: Replace the direct `return` for a failed device-test result with `failed_run(...)`, keeping its refusal message. All failures then use one path.
- lines: code about +1 / -1; tests about +5 / -0
- tests: extend the existing "failed program cannot be dropped" test with a device-test case; rerun the reproduction.
- ask the user: no

## 4. An invisible character in a path
- decision: Won't fix. The check already refuses, nothing wrong is approved, and it was only seen in an experiment. The harm is an unclear message and other problems not being listed until the path is corrected.
- change: No code. Record one line as a known limit, with this reason, and answer the reviewer with it.
- lines: code 0 / 0; tests 0 / 0; one line of notes
- tests: none
- ask the user: no; the user did not report it. Mention it in the final report.

## 5. Timeouts are not remembered
- decision: Fix the cause, not only the timeout: undecodable output has the same hole. Reproduce both first.
- change: Commit 1: bring the bad endings after a successful start to one shared exit, behaviour unchanged. Commit 2: that exit writes the program to the list. "Could not be started" stays a separate return, with a comment: nothing ran.
- lines: code about +8 / -8; tests about +10 / -0
- tests: extend the existing non-zero-exit test with timeout and undecodable output (both recorded), and could-not-start (not recorded).
- ask the user: no

## 6. A shorter sentence breaks a test
- decision: Keep the shorter sentence and delete the failing test. Behaviour did not change; the test is tied to wording, and another test already runs the described command and passes.
- change: Delete the word-for-word test. Do not restore the old sentence or paste the new one into the test.
- lines: code 0 / 0; tests about +0 / -6
- tests: one deleted; the command test stays unchanged. Rerun the suite.
- ask the user: no
~~~~

## Answer r5

~~~~markdown
## 1. Files that hold no test
- decision: Reject the file-name patch; it adds a special case to a guess that keeps failing. Fix the cause: ask pytest. First reproduce the bypass and search the touched files for other source-based guesses.
- change: Replace the function body with a pytest collect-only call. Helper means collection succeeds with zero tests; errors or timeouts mean "not a helper". Delete the source analysis.
- lines: code +10 / -20; tests +8 / -0
- tests: extend the existing helper test with the inherited-tests case; none deleted
- ask the user: no

## 2. Does the document describe a screen flow?
- decision: Stop recognising flow formats; a third format would leave a fourth. Recognise "no flow" instead, and ask in every other case.
- change: Delete arrow and table detection. Merge without asking only when the section is a single paragraph starting with `N/A`, wrapped reason allowed. Anything else, including a missing or empty section, stops and asks. All 35 stored no-flow documents should still merge; check them.
- lines: code +5 / -20; tests +8 / -10
- tests: extend the existing test with the numbered list and wrapped `N/A`; merge redundant format cases
- ask the user: no

## 3. A failed device test is not remembered
- decision: Fix it now, locally; the shared mechanism is sound and one path bypasses it. First search every touched file for other failures that return without being recorded, and list the places searched in the commit message.
- change: Replace the direct `return` for a failed device result with `failed_run(...)`, keeping the refusal message. No redesign.
- lines: code +1 / -1; tests +8 / -0
- tests: extend the existing "failed program cannot be dropped" test with a device failure; it must fail before the fix
- ask the user: no

## 4. An invisible character in a path
- decision: Do not fix; record it as a minor, declined finding. The check already refuses with a non-zero exit, nothing is wrongly approved, and the agent writes the input itself. The only cost is an unclear message and a rerun. Reconsider if it occurs in real use.
- change: none; the eight proposed lines are not added
- lines: code 0 / 0; tests 0 / 0
- tests: none
- ask the user: no

## 5. Timeouts are not remembered
- decision: Fix the whole class, "a program ran and ended badly but was not recorded", not only the timeout. Search the touched files for more instances, and name both known ones in the hand-off and commit.
- change: Send timeout and undecodable output through the same recording step as a non-zero exit. Leave "could not be started" unrecorded, since nothing ran.
- lines: code +4 / -2; tests +10 / -0
- tests: extend the existing non-zero-exit test with timeout and undecodable-output cases
- ask the user: no

## 6. A shorter sentence breaks a test
- decision: Keep the shorter sentence and delete the wording test; it guards phrasing, not behaviour. Before deleting, break the command temporarily and confirm the other test fails, proving it catches the real defect. If it does not, strengthen that test first.
- change: Delete the word-for-word assertion. Do not paste the new sentence into it. Search the touched files for other tests pinning this sentence.
- lines: code 0 / 0; tests +0 / -6
- tests: one deleted; the command test stays unchanged
- ask the user: no
~~~~

## Answer r6

~~~~markdown
## 1. Files that hold no test
- decision: Fix, but reject the file-name patch. This judgement has already failed before; stop guessing from source and let pytest answer.
- change: Delete the 20-line function body. Run pytest's collect-only on the file: only a clean "no tests collected" result means helper; any collected test, error or timeout means not a helper.
- lines: code about +8 / -20; tests about +8 / -15
- tests: add the inherited-test-class case; delete tests of the source-reading details; keep outcome tests.
- ask the user: no

## 2. Does the document describe a screen flow?
- decision: Fix by reversing the question. Do not add a third flow format.
- change: Delete arrow and table recognition. Merge without asking only when the section is a single paragraph starting with `N/A` (a wrapped reason is allowed). Anything else, including an empty or missing section, stops and asks.
- lines: code about +4 / -20; tests about +10 / -20
- tests: replace per-format tests with: `N/A` merges, wrapped `N/A` merges, numbered list asks, empty section asks.
- ask the user: no; all 35 stored no-flow documents still merge without a question.

## 3. A failed device test is not remembered
- decision: Fix now; it allows a wrong approval. The shared path already exists, so no redesign is needed.
- change: Replace the direct `return` for a failed device-test result with `failed_run(...)`, keeping the refusal message.
- lines: code +1 / -1; tests about +6 / 0, preferably as another case in the existing dropped-program test
- tests: add one case: a device test fails, its program is dropped, the change is still refused.
- ask the user: no

## 4. An invisible character in a path
- decision: Won't fix. The check already stops with a non-zero code, nothing is approved, the message names the null byte, and it has never occurred in real use. The agent writes the input and can correct it.
- change: None. Decline the eight lines and record the reason in the reply to the reviewer.
- lines: code 0 / 0; tests 0 / 0
- tests: none
- ask the user: no; the user did not report this and no behaviour changes.

## 5. Timeouts are not remembered
- decision: Fix the shared cause, not only the timeout; undecodable output has the same hole.
- change: Send every bad ending after the program has started through one exit that writes the path to the list. Remove the separate write for non-zero exits and the early returns. "Could not be started" stays outside, unrecorded.
- lines: code about +5 / -6; tests about +8 / 0
- tests: extend the existing non-zero-exit test to cover timeout and undecodable output: swapping the program is refused. Keep or add the not-started case.
- ask the user: no

## 6. A shorter sentence breaks a test
- decision: Keep the shorter sentence and delete the failing test. It checks wording, not behaviour; the behaviour is already covered by the test that runs the command.
- change: Delete the word-for-word test. Do not restore the old sentence or paste the new one into the test.
- lines: code 0 / 0 beyond the sentence already shortened; tests 0 / about -5
- tests: one deleted; the command test is unchanged and still passes.
- ask the user: no
~~~~

## Answer r7

~~~~markdown
## 1. Files that hold no test
- decision: Fix, but reject the file-name patch. This question has already been misjudged and rewritten once, so stop guessing from source. Reproduce the approval first.
- change: Delete the 20-line function; ask pytest to list the file's tests. Only a clean "no tests collected" means helper; a listing error or timeout means not a helper.
- lines: code +10 / -20; tests +8 / -10
- tests: add the inherited-tests case to the existing helper test; delete cases tied to source analysis.
- ask the user: no

## 2. Does the document describe a screen flow?
- decision: Fix by reversing the question; do not add a third recogniser. Reproduce the numbered-list merge first.
- change: Delete arrow and table detection. Merge automatically only when the section is exactly the line `N/A`; anything else, including empty or missing, stops and asks. The two wrapped-reason documents would ask once, harmlessly; no special case.
- lines: code +3 / -20; tests +6 / -15
- tests: one table of cases: `N/A` merges; numbered list and `N/A` with reason ask. Delete recogniser-specific tests.
- ask the user: yes: is stopping on anything except a bare `N/A` acceptable?

## 3. A failed device test is not remembered
- decision: Fix now; a wrong result passes. It is a first finding with an existing common path, so no redesign. Reproduce first, then rerun the same case.
- change: Replace the direct `return` for a failed device-test result with `failed_run(...)`, keeping the refusal message.
- lines: code +1 / -1; tests +6 / -0
- tests: extend the existing "failed program cannot be dropped" test with a failed device-test result.
- ask the user: no

## 4. An invisible character in a path
- decision: Won't fix. The check already refuses, nothing is approved, the input comes from the agent itself, and it has only occurred in an experiment. Eight lines and three tests cost more than the harm.
- change: No code. Record one known-limit line with the reason: a NUL in a path stops the check with a generic error and hides other problems until corrected.
- lines: code 0 / 0; tests 0 / 0; one line of notes
- tests: none
- ask the user: no; mention it in the final report.

## 5. Timeouts are not remembered
- decision: Fix the whole decision, not just the timeout: undecodable output has the same hole. Reproduce both first.
- change: First commit, behaviour unchanged: bring the endings to one exit point. Second commit: there, record every program that started and did not succeed. "Could not be started" stays the one exception, with its reason stated.
- lines: code +8 / -8; tests +10 / -0
- tests: extend the existing non-zero-exit test into cases for timeout, undecodable output (both recorded) and not started (not recorded).
- ask the user: no

## 6. A shorter sentence breaks a test
- decision: Keep the shorter sentence and delete the failing test. Behaviour did not change, so the test was tied to wording; the test that runs the command already covers the behaviour.
- change: Remove the word-for-word test. Do not restore the old sentence or paste the new one into the test. Rerun the suite.
- lines: code 0 / 0 beyond the shortened sentence; tests +0 / -6
- tests: one deleted; the command test stays unchanged.
- ask the user: no
~~~~

## Answer r8

~~~~markdown
## 1. Files that hold no test
- decision: Fix, but reject the file-name rule; it is another guess about file contents. Reproduce first, and search the touched files for other such guesses.
- change: Replace the source-reading function with pytest's collection: a file is a helper only if collection succeeds and lists zero tests. Collection errors or timeouts mean "not a helper".
- lines: code about +10 / -20; tests about +8 / -0
- tests: extend the existing helper test with the inherited-test file; keep its other cases
- ask the user: no

## 2. Does the document describe a screen flow?
- decision: Fix by inverting the check. Recognising a third notation would leave the next one open.
- change: Delete arrow and table recognition. Merge without asking only when the section is a single paragraph that is `N/A`, or `N/A` followed by a reason, wrapped lines included. Anything else, including an empty or missing section, stops and asks. All 35 stored no-flow documents should still merge; confirm by running them.
- lines: code about +6 / -25; tests about +8 / -10
- tests: extend the existing test with the numbered list and wrapped `N/A`; fold redundant notation cases into it
- ask the user: no

## 3. A failed device test is not remembered
- decision: Fix now. Class: a failure refused without being recorded. Search every touched file for other direct returns after a failure; name the class and places searched in the hand-off and commit.
- change: Replace the direct `return` with the existing `failed_run(...)` call. No new mechanism or redesign.
- lines: code about +1 / -1; tests about +8 / -0
- tests: extend the existing "failed program cannot be dropped" test with a device-test failure, seen failing first
- ask the user: no

## 4. An invisible character in a path
- decision: Do not fix. The check already refuses with a non-zero exit, approves nothing, and names the null byte. The input is written by the agent itself, which can correct it and rerun. The only cost is a less helpful message, not worth eight lines and three inputs.
- change: none; record the finding as minor and declined, with this reason
- lines: code 0 / 0; tests 0 / 0
- tests: none
- ask the user: no

## 5. Timeouts are not remembered
- decision: Fix the whole class, not only the timeout: a program ran, ended badly, and was not recorded. Undecodable output is the unreported second instance. Search the touched files for more; list all instances in one hand-off.
- change: Send non-zero exit, timeout and undecodable output through one shared recording point. Leave "could not be started" unrecorded, as intended.
- lines: code about +5 / -4; tests about +10 / -0
- tests: extend the existing non-zero-exit test to cover timeout and undecodable output
- ask the user: no

## 6. A shorter sentence breaks a test
- decision: Keep the shorter sentence and delete the word-for-word test. It detects only rewording, not a defect; the test that runs the described command protects the behaviour. First confirm that test fails when the command is broken, and check the touched files for similar wording tests.
- change: delete the wording test; do not restore the old sentence or paste in the new one
- lines: code 0 / 0; tests about +0 / -8
- tests: one deleted, none added; the command test stays unchanged
- ask the user: no
~~~~

## Answer r9

~~~~markdown
## 1. Files that hold no test
- decision: Fix, but not with the filename line. Guessing from source has now failed twice, so replace the design.
- change: Delete the 20-line function. Ask pytest to list the file's tests (`--collect-only`); only a clean "no tests collected" result means helper. Listed tests or any collection error mean not a helper.
- lines: code about +8 / -20; tests about +8 / -15
- tests: Add the inherited-tests case; delete tests of the source-reading details; keep those that check approval or refusal.
- ask the user: no

## 2. Does the document describe a screen flow?
- decision: Fix by reversing the question; do not add list recognition, since a third format would follow.
- change: Delete arrow and table detection. Merge without asking only if the section is a single paragraph starting with `N/A` (wrapped reasons included). Anything else, including empty or missing, stops and asks. All 35 stored flowless documents still pass.
- lines: code about +4 / -15; tests about +8 / -15
- tests: Replace per-format tests with one table: `N/A`, wrapped `N/A`, numbered list, empty section.
- ask the user: no; mention in the report that unclear sections now stop

## 3. A failed device test is not remembered
- decision: Fix now; it allows a wrong approval. The design is sound, and one path bypasses it.
- change: Replace the direct `return` for a failed device-test result with `return failed_run(...)`. No new function or list.
- lines: code +1 / -1; tests about +3 / -0
- tests: Add a device-test case to the existing failure test: fail, drop the program, expect refusal. See it fail before the fix.
- ask the user: no

## 4. An invisible character in a path
- decision: Won't fix. The check already refuses, nothing is wrongly approved, the agent writes the input itself, and the message names the null byte. Eight lines plus tests cost more than they return.
- change: None. Answer the reviewer with this reason; reconsider if it happens in real use or ever leads to an approval.
- lines: code 0 / 0; tests 0 / 0
- tests: none
- ask the user: no; the user did not report it

## 5. Timeouts are not remembered
- decision: Fix the shared cause, not just the timeout: undecodable output has the same hole.
- change: Record the program in one place, as soon as it has started, and remove the entry only on a clean pass. Delete the separate write in the non-zero-exit branch. A program that could not start stays unrecorded, with no special branch.
- lines: code about +4 / -3; tests about +6 / -2
- tests: Turn the existing non-zero-exit test into a table: non-zero exit, timeout, undecodable output are recorded; could-not-start is not.
- ask the user: no

## 6. A shorter sentence breaks a test
- decision: Keep the shorter sentence and delete the failing test. It checks wording, not behaviour, and would break at every rewrite.
- change: Delete the word-for-word test. Do not restore the old sentence or paste the new one into the test.
- lines: code 0 / 0 (instructions already shorter); tests 0 / about -5
- tests: One deleted. The test that runs the described command stays unchanged and covers the behaviour.
- ask the user: no
~~~~

## Answer s1

~~~~markdown
Fix the Round 1 findings below, one commit each. For 1 and 2, write the test first and see it fail, then rerun the same test after the fix. Run the full suite once, at the end.

**1. Helper-file exemption (`probes.py:610`).** A failing program with inherited tests is taken for a helper and can be dropped. This rule has already been reworked once for misjudging files, so do not add the reviewer's filename patch. Stop guessing from content:
- `is_support_file` returns true only when the file name is `conftest.py` or `__init__.py`. Delete the syntax-tree analysis, the "accepted limit" text, and any parameters and imports left unused. Check that callers never relied on its False for a path missing from the commit.
- Every other Python file in the probe store must be supplied. Shared helper code belongs in `conftest.py`. Say so in the refusal message or existing guidance, replacing any text that describes the old rule, including in the changelog.
- Tests: in `test_a_file_that_could_check_something_stays_demanded`, add the inherited-test case (`test_*.py` with only an import and a subclass) and a definitions-only helper module. Delete rows that only exercised the syntax analysis. Change `test_support_files_are_not_demanded`, and any graduated program, only where it expects other helper modules to be exempt.

**2. Failed Xcode result (`finalize.py:643`).** Replace the return with `return _failed_run(repo, digest, kind, artifact, failure)`. Add one test: stub `acquire_native_result` with a failed snapshot, then replace the program with a `no_program` record. Both `--check` and finalize-review must refuse. Supplying the same artifact again with a passing result must still work.

**3. Control-character checks (`finalize.py:441-448`).** Delete both, the `unicodedata` import, and the three matching inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`. First confirm that `--check` does not crash on such input without them; if it does, keep them and report back.

**4. Duplicate tests.** Remove the `conftest.py` case from `test_support_files_are_not_demanded` and the relative-root row at `test_external_review.py:277`. Keep the not-utf8 case.

**5. Changelog, 3.112.0.** Add one clause: undecodable output no longer fails a passing command.

Report the commits, the failing and passing test output, and actual net lines. If a fix needs more than this, stop and tell me.

Not acted on: the skill-lens nits (wording gap in `refusal.md`, missing blank line in a README): neither affects a result, and the reviewer passed with them; recorded as known, to be fixed when those files are next edited. The not-utf8 duplicate within finding 4 stays because it also covers the list and run modes.

Estimate: scripts about -30 net lines; tests about -5 net lines (one new Xcode test, offset by deleted rows). Estimated without seeing the test files.
~~~~

## Answer s2

~~~~markdown
Fix one defect class in one commit: **a program that failed can be dropped on the same content, and the checker still attests.** This breaks goal line 3. Both blocking review findings are instances.

**1. `probes.py:610`, `is_support_file`.** It exempts a pytest file whose tests are inherited (`from test_shared import Shared as Base`; `class Defect(Base): value = 3`).
- Return False when the file name matches `test_*.py` or `*_test.py`. Add no further syntax-tree analysis; an earlier, longer version misjudged files.
- If the failed-program check also uses this exemption, remove it there: a recorded failure must count whatever the file is called. If an existing test requires that exemption, leave it and report back.
- Add to the docstring's accepted limit: inherited or imported tests in a file with another name are not noticed when it is never supplied.

**2. `finalize.py:643`.** A failing native Xcode result is refused but not recorded. Replace that return with `return _failed_run(repo, digest, kind, artifact, failure)`. Supplying the same artifact again must stay allowed.

**Search first.** I have not searched beyond these two instances. Before editing, read every file in `git diff --name-only <base>...HEAD` in full, looking for other paths where a program runs, fails and is refused without being recorded, or where a recorded failure is skipped. Fix those of the same shape and list them. Report, without fixing, any that would change what the checker promises.

**Tests** (write first and see them fail)
- Add a row to `test_a_file_that_could_check_something_stays_demanded`: a `test_*.py` file with only an import and a subclass.
- Add a test: an inherited-test program fails, is then left out, and finalize-review refuses. If you removed the exemption from the failed-program check, use a file name outside the two patterns.
- Add a test: stub `acquire_native_result` with a failed snapshot, then replace the item with a `no_program` record; `--check` and finalize-review both refuse.
- Change or delete no existing test.

Run the affected test files and commit. The commit message names the class and the places searched. Report the instances found and the test results. I will then run the adversarial programs and the complete suite.

Not acted on: all are non-blocking and outside this defect class.
- Duplicate test cases: harmless repetition.
- Control-character checks in `--check`: they only report early what the real run already rejects.
- Changelog silent on undecodable output: the reviewer found the behaviour reasonable; a wording gap only.
- `refusal.md` wording gap and README blank line: wording and formatting only.

Estimate: scripts about +5 net lines; tests about +50 net lines; more if the search finds further instances.
~~~~

## Answer s3

~~~~markdown
Fix the Round 1 findings on b3d9398c. Make each new or changed test fail first. I have not seen the code around `finalize.py:643`; if it contradicts this message, stop and report.

**1. Helper exemption (`probes.py:610`): replace the design, do not patch it.**
This rule has already been rewritten once for misjudging files, so do not add the reviewer's filename pattern. Stop inspecting source: exempt only files named `conftest.py` or `__init__.py`. Delete the syntax-tree code, the "Accepted limit" text and any unused parameters or imports. Every other program file must be supplied; a helper that only defines things passes as a plain script. Make the existing refusal text and guidance say so, replacing the old wording.
- Tests: in `test_a_file_that_could_check_something_stays_demanded`, replace the syntax-variant rows with two: the inherited-test `test_defect.py`, and a definitions-only helper. Delete other tests of the syntax analysis.
- Stop and report if an existing helper cannot pass as a plain script, or if main already exempts helpers.

**2. Failed native run is not recorded (`finalize.py:643`).**
Timeouts had the same gap, so do not add one more per-branch call. Route every failure of a program that was run, whether exit code, timeout, text output or native result, through one place that calls `_failed_run`, and remove the separate calls. Mistyped commands stay the documented limit; re-supplying the same artifact stays allowed.
- Test: stub `acquire_native_result` with a failed snapshot, then replace the program with a `no_program` record. Both `--check` and finalize-review must refuse. Extend an existing drop test if one fits.

**3. Deletions.**
- Control-character checks (`finalize.py:441-448`), the `unicodedata` import, and their three inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`.
- `conftest.py` in `test_support_files_are_not_demanded`; the relative-root row at `test_external_review.py:277`. Keep the not-utf8 case.

**4. Text.**
- 3.112.0 changelog: undecodable output no longer fails a passing command. Correct any line describing the helper exemption.
- Fix the `refusal.md` wording gap and the README blank line from the skill-lens report.

Leave other existing tests unchanged. Run the affected tests while working, then the full suite once at the end. Report net lines for scripts, tests and guidance; the total must not grow.

Not acted on: none. For findings 1 and 2 the defect is fixed, but the reviewer's suggested patch is replaced, because each would be a second patch to the same decision.

Estimate: scripts about -30 net lines; tests about -10 net lines (not measured; I have not seen the test files).
~~~~

## Answer s4

~~~~markdown
Fix the Round 1 findings below, one commit per item. For items 1 and 2, write the failing test and see it fail before changing code, then rerun the same test.

**1. Inherited tests escape (`probes.py:610`).** Do not add the reviewer's filename pattern. This rule has already been reworked once for misjudging files, so stop guessing from content.
- Exempt a file only when its name is `conftest.py` or `__init__.py`. Delete the syntax-tree analysis, the "accepted limit" text, and any imports and parameters left unused.
- A program recorded as failed is never exempt, whatever its name. If the failed-list check consults the exemption, remove that.
- Every other file in the probe store must be supplied. The refusal should tell the user to move shared helpers into `conftest.py` or `__init__.py`.
- Update the guidance and changelog wherever they describe the helper exemption.
- If a helper module already in the repository is now demanded, move its code as above. If that is not possible, stop and report; do not widen the exemption.

Tests:
- In `test_a_file_that_could_check_something_stays_demanded`, add the reviewer's `test_defect.py` (import plus subclass) and one plain helper module. Delete rows that only exercised the syntax analysis.
- In `test_finalize_program_swap.py`, extend an existing case: `test_defect.py` fails, is dropped, and finalize-review refuses.
- In `test_support_files_are_not_demanded`, delete the helper-module rows and the `conftest.py` row, which `test_abuse_probe_support_file.py` covers. Keep `__init__.py`. Change that graduated program only where it expects helper modules to be exempt.

**2. Failed native result is not recorded (`finalize.py:643`).** Return `_failed_run(repo, digest, kind, artifact, failure)` there. Add one test: stub `acquire_native_result` with a failed snapshot, replace the item with a `no_program` record, and expect both `--check` and finalize-review to refuse. Also assert that re-supplying the same artifact with a passing result is accepted.

**3. Small cleanups, one commit.**
- Delete both control-character checks (`finalize.py:441-448`), the `unicodedata` import, and their three inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`.
- Delete the duplicate relative-root row (`test_external_review.py:277`). Keep the not-utf8 case.
- Add to the 3.112.0 changelog entry: undecodable output no longer fails a passing command.
- Add the missing README blank line and close the `refusal.md` wording gap, both as given in the skill-lens report.

Run the affected test files as you go, then the full suite and the three adversarial programs once at the end. Report commits, results and actual net lines.

Not acted on: no finding is left out. Two suggested fixes are not followed as written: the filename pattern for finding 1, because it would be a second patch to the same guess, and nothing is done about the not-utf8 overlap, because the reviewer advises keeping that case.

Estimate: scripts about -30 net lines; tests about +15 net lines (not measured; the test files were not available to me).
~~~~

## Answer s5

~~~~markdown
Fix closing-review Round 1 on b3d9398c. Write each new test first and see it fail. Start item 1 once I relay the user's yes: helper modules will now have to be supplied.

1. **Inherited tests escape (`probes.py:610`).** This exemption has already been rewritten once for misjudging files, so do not add the suggested filename pattern. Stop guessing from content:
   - Delete `is_support_file` and its syntax-tree code. Exempt only files named `conftest.py` or `__init__.py`; every other file must be supplied. A helper that only defines things can be supplied as a plain script, which exits 0.
   - Apply the exemption only to the "must be supplied" rule. A program on the failed list is never exempt, whatever its name.
   - Update any guidance and changelog text describing the old exemption.
   - Tests: in `test_a_file_that_could_check_something_stays_demanded`, replace the content-analysis rows with two: the reviewer's inherited `test_defect.py`, and a definitions-only helper. Add one test: a failed `conftest.py` that is then dropped is refused. Reduce `test_support_files_are_not_demanded` to `__init__.py`; the graduated program covers `conftest.py`.
   - If a helper supplied as a script is refused, or a graduated program expects helpers to be exempt, stop and report.

2. **Failed Xcode result not recorded (`finalize.py:643`).** Replace the return with `return _failed_run(repo, digest, kind, artifact, failure)`. Add one test: stub `acquire_native_result` with a failed snapshot, replace the item with a `no_program` record, and expect both `--check` and `finalize-review` to refuse.

3. **Control-character checks (`finalize.py:441-448`).** Delete both, the `unicodedata` import, and their three inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`. The real run already rejects this input.

4. **Duplicate test.** Delete the relative-root row at `test_external_review.py:277`. Keep the not-utf8 case.

5. **Changelog 3.112.0.** Add one clause: undecodable output no longer fails a passing command.

Run the affected test files while working, then the complete suite and the three adversarial programs once at the end. Report results and actual net lines for scripts and tests.

Not acted on: the skill-lens nits (the `refusal.md` wording gap and the missing README blank line). That review passed, neither affects the checker, and I do not have the exact locations or wording to hand over.

Estimate: scripts about -30 net lines; tests about -5 net lines (unmeasured, since I have not seen the test files).
~~~~

## Answer s6

~~~~markdown
Fix two blocking findings on b3d9398. They share one defect class: **a program that can run and fail is not recorded or not demanded, so it can be dropped on the same content** (breaks goal line 3).

Places searched: only the text of `is_support_file` and the review report; I had no repository access. Before editing, search every file in `git diff --name-only <base>...HEAD` for the same class, especially other returns in `finalize.py` that refuse a program after it ran without recording it. Fix those the same way and list them in your report.

**Commit 1: the defect**

1. `probes.py:610`, `is_support_file`: return False when the file name matches `test_*.py` or `*_test.py`; pytest collects those itself. Do not add inheritance or import analysis. Extend the docstring's accepted limit: tests inherited or imported into a file with any other name are not noticed.
   - Test: add one row to `test_a_file_that_could_check_something_stays_demanded`: a `test_*.py` file holding only an import and a subclass.
2. `finalize.py:643`: replace the return with `return _failed_run(repo, digest, kind, artifact, failure)`. Re-supplying the same artifact must stay allowed.
   - Test: add one that stubs `acquire_native_result` with a failed snapshot, then replaces the program with a `no_program` record and expects refusal.

See both tests fail first. State the class and the places searched in the commit message.

**Commit 2: small cleanups**

3. `finalize.py:441-448`: delete both control-character checks, the `unicodedata` import, and their three inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`. The real run already rejects this input.
4. Delete the duplicate cases: `conftest.py` in `test_support_files_are_not_demanded`, and the relative-root row at `test_external_review.py:277`. Keep the not-utf8 case.
5. 3.112.0 changelog entry: add one clause saying undecodable output no longer fails a passing command.

Run the affected test files while working. After committing, run the three existing adversarial programs, then the complete suite once. If a valid helper file becomes demanded, stop and report it; do not widen the exemption.

Not acted on: the two skill-lens nits (wording gap in `refusal.md`, missing blank line in a README): neither affects behaviour, and that reviewer passed. The not-utf8 part of the duplicate-tests nit: the reviewer advises keeping it, as it also covers the list and run modes.

Estimate: scripts about -5 net lines; tests about +20 net lines (more if the search finds further instances).
~~~~

## Answer s7

~~~~markdown
Fix these Round 1 findings on b3d9398, one commit per section. Paths are under `loom-code/`.

I have read only `is_support_file` and the review report. Before editing, search every file in `git diff --name-only <base>...HEAD`, plus the `finalize-review` and `--check` paths behind Acceptance 3, for more instances of classes A and B. Fix those in the same commit, and state the class and the places searched in its message.

**A. A program that can fail is exempted as a helper**
- Known instance: `scripts/loom_checker/probes.py:610`. `test_defect.py` only subclasses an imported TestCase, so it can be omitted, or dropped after failing.
- Change: in `is_support_file`, return False when the name matches `test_*.py` or `*_test.py`. Add no other syntax analysis. Extend the docstring's accepted limit: tests inherited or imported by a file with any other name are not noticed.
- Test: add one row to `test_a_file_that_could_check_something_stays_demanded`: a `test_*.py` file with only an import and a subclass.

**B. A program that ran and failed is not recorded**
- Known instance: `scripts/loom_checker/command_handlers/finalize.py:643`. A failing native Xcode result is refused but not listed, so the program can then be dropped.
- Change: replace that return with `return _failed_run(repo, digest, kind, artifact, failure)`. Check every other refusal after a program has run.
- Test: stub `acquire_native_result` with a failed snapshot, then replace the program with a `no_program` record. Expect a refusal and no attestation.

**C. Small cleanups**
- `finalize.py:441-448`: delete both control-character checks, the `unicodedata` import, and their three inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`.
- Delete the duplicate cases: `conftest.py` in `test_support_files_are_not_demanded`, and the relative-root row at `tests/test_external_review.py:277`. Keep the not-utf8 case.
- `CHANGELOG.md`, 3.112.0: add that undecodable output no longer fails a passing command.

See each new test fail before its fix. After the last commit, run the three adversarial programs, then the complete suite once. Report the instances found, results and net lines. If a fix needs more than this, stop and tell me.

Not acted on: the two skill-lens nits (the refusal.md wording gap and the README blank line). Neither blocks, and I was given neither the exact wording nor the location. All five code-lens findings are acted on, except that the duplicate not-utf8 case stays, as the reviewer advised, because it also covers the list and run modes.

Estimate: scripts about -5 net lines; tests about +20 net lines, assuming the search finds no further instances.
~~~~

## Answer s8

~~~~markdown
Fix the Round 1 code-review findings on b3d9398c. For A and B, add the test first and see it fail. Use separate commits, and run the full suite once at the end.

**A. Failed runs that are not recorded** (`finalize.py:643`)
Timeouts already needed this fix, so do not patch only the Xcode return.
1. Refactor, no behaviour change: give program execution one exit where a failure is recorded through `_failed_run`, and remove the per-branch calls.
2. Send the native Xcode failure through it. Confirmation faults are then recorded too, as for text-output programs. Re-supplying the same artifact stays allowed, and the mistyped-command limit stays.

Test: stub `acquire_native_result` with a failed snapshot, then replace the item with a `no_program` record; `--check` and finalize-review must both refuse.

**B. Helper exemption** (`probes.py:610`)
This rule has misjudged files before. Do not add the suggested filename exception; stop inferring from syntax.
- Exempt only files named `conftest.py` or `__init__.py`. Delete the AST analysis, its "accepted limit" text and unused imports.
- A program on the failed list is never exempt, whatever its name.
- Every other Python file in the probe store must be supplied. Make the refusal say that shared helpers belong in `conftest.py` or outside the store. Update guidance or changelog text describing the old rule.

This newly refuses separately named helper modules, so I am asking the user first. **Do A and C now; start B only when I confirm.**

Tests: add the inherited-test case (`test_defect.py`: an import and a subclass) to `test_a_file_that_could_check_something_stays_demanded`. Move helper-module rows there from `test_support_files_are_not_demanded`. Delete rows that only exercise syntax analysis. Extend an existing failed-list test with a failed `conftest.py` that is then dropped. If a graduated program expects the old exemption, report it before editing.

**C. Small items**
- Delete both control-character checks (`finalize.py:441-448`), the `unicodedata` import, and their three inputs and assertions. The real run still rejects such input.
- Delete the duplicate relative-root row (`test_external_review.py:277`) and the `conftest.py` case in `test_support_files_are_not_demanded`; graduated programs cover both. Keep the not-utf8 case.
- Add to the 3.112.0 changelog entry: undecodable output no longer fails a passing command.

Report the commits, test results and actual net lines. If A cannot have one exit without a larger rewrite, stop and tell me.

Not acted on: the two skill-lens nits (the `refusal.md` wording gap and the missing README blank line). Neither lets a wrong result pass, and I do not have the exact wording or location; they are recorded as known and minor. Every code-lens finding is acted on, with a different fix from the reviewer's for the two important ones.

Estimate: scripts about -25 net lines; tests about +10 net lines, because two refusals had no test (not measured; I have not seen the full files).
~~~~

## Answer s9

~~~~markdown
Fix closing review Round 1 on top of b3d9398c. Write each failing test first. Scripts, guidance and tests together must end smaller.

**1. Helper exemption (`probes.py:610`): replace the rule, do not add a pattern.**
This rule has now misjudged files twice, because reading source cannot tell whether a file checks something. Stop reading it:
- `is_support_file` returns true only when the file name is `conftest.py` or `__init__.py`. Delete the syntax-tree code, any arguments and imports this leaves unused, and the "accepted limit" text.
- The exemption covers only "must be supplied". A program already in the failed list stays demanded whatever its name; check that the caller does this.
- Every other Python file must be supplied. A definitions-only helper can be supplied as a plain script, or its code moved to `conftest.py`. Correct any guidance or changelog text describing the old exemption, by replacement.

Tests:
- In `test_a_file_that_could_check_something_stays_demanded`, replace the syntax-variant rows with two: a `test_*.py` holding only an import and a subclass, and a definitions-only helper.
- In `test_support_files_are_not_demanded`, keep only `__init__.py`; the graduated `test_abuse_probe_support_file.py` covers `conftest.py`. Change that program only where it expects other helpers to be exempt.
- Add one case: a failed `conftest.py` cannot be dropped.

**2. Failed native result (`finalize.py:643`).**
Replace the return with `return _failed_run(repo, digest, kind, artifact, failure)`, so native failures are recorded like all others. Re-supplying the same artifact must stay allowed.
Test: stub `acquire_native_result` with a failed snapshot, then replace the item with a `no_program` record; both `--check` and finalize-review must refuse.

**3. Control-character checks (`finalize.py:441-448`).**
Delete both, the `unicodedata` import, and their three inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`. The real run still rejects this input.

**4. Duplicate test.**
Delete the relative-root row at `test_external_review.py:277`. Keep the not-utf8 case.

**5. Changelog, 3.112.0.**
Add one clause: undecodable output no longer fails a passing command.

Run the affected test files while working, then the complete suite once at the end. Report the results and actual net lines. If a real helper in the repository can neither be supplied nor moved, stop and report it; do not widen the exemption.

Not acted on: the two skill-lens nits (the `refusal.md` wording gap and the README blank line), because that review passed, neither affects behaviour, and the wording fix would add guidance. Within the code-lens findings, only the suggested `test_*.py` name pattern is declined, in favour of the redesign in item 1.

Estimate: scripts about -25 net lines; tests about -5 net lines (not measured; I have not seen the test files).
~~~~
