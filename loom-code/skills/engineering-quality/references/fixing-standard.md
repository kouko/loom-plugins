# Handle a failed check or a found defect

Decide what to do by these, then act.

## Levels of a fix
Guide to the Software Engineering Body of Knowledge (SWEBOK Guide) v4.0a, highest first
1. Requirements: what the software must do to solve the real-world problem.
2. High-level design: which components exist, each one's role and interfaces, and how they interact with one another and the environment.
3. Detailed design and construction: the inside of one component, its algorithms, data and code.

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
- Make the change easy, then make the easy change. Commit the two separately.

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
- A decision is the question the code answers, whichever line or file changes. A guidance file counts as a component.
- Second fix of the same decision: an agent that wrote no earlier fix finds the cause and names the earlier fix's level. The cause decides this fix's level; to stay at the same one, say why the cause lies there.
- Third fix: go at least one level above the second. No fix has to go up more than one level. Removing the code or feature stays possible.
- Guidance, code and tests together should not grow; when they must, say why.
- Ask the user before changing Requirements or behaviour they see, leaving a bug they reported, or rolling back.
