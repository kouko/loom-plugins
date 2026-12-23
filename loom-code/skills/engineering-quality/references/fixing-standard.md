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
- Look for the same cause elsewhere in the change, and fix those places with it.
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
Strive for Unchanging Tests (Software Engineering at Google, ch. 12), with this project's limits
- A bug means a case was missing: add that case as [`tests-standard.md`](tests-standard.md) §6 says, unless the finding came with one.
- Existing tests change only when behaviour changes. One that fails although behaviour did not is tied to the wording or the implementation: rewrite or delete it.
- Never weaken a test to make it pass.
- Where no suitable place for a test exists, do not force one: report the design problem.
- A test goes when the behaviour it checks goes.

## This project's rules
- The same decision needs a second fix: stop patching, and change the design or remove the feature. A decision is the question the code answers, whichever line or file changes.
- Guidance, code and tests together should not grow; when they must, say why.
- Ask the user before leaving a bug they reported, changing behaviour they see, or rolling back.
