# Handle a failed check or a found defect

Decide by these, then act.

## Levels of a fix
Guide to the Software Engineering Body of Knowledge (SWEBOK Guide) v4.0a, highest first, with this project's boundary between 2 and 3
1. Requirements: what the software must do to solve the real-world problem.
2. High-level design: which of the product's own components exist, each one's role and interfaces, and how they interact with one another and the environment. A fix here changes which component is responsible or how components interact.
3. Detailed design and construction: the inside of one component, its algorithms, data and code, including the use of an off-the-shelf library. The responsible component stays the same.

## Find the cause
Debugging: The 9 Indispensable Rules (David J. Agans)
1. Understand the system.
2. Make it fail. Run one command showing the failure before forming a theory.
3. Quit thinking and look.
4. Divide and conquer.
5. Change one thing at a time.
6. Keep an audit trail.
7. Check the plug: test the basic assumptions.
8. Get a fresh view.
9. If you didn't fix it, it ain't fixed: rerun the same command.

## Decide whether to fix
Bug triage: fix, defer or won't fix, with a written reason.
- Fix what lets a wrong result pass, leaks or damages data, or blocks normal use.
- Find and fix the same cause elsewhere in the change.
- Rare, low-harm defects may stay, recorded as known limits.

## Fix
Preparatory Refactoring (Martin Fowler)
- Make the change easy, then make the easy change. Commit each separately; fix one thing at a time.

Four Rules of Simple Design (Kent Beck), in priority order
1. Passes all the tests.
2. Has no duplicated logic.
3. States every important intention.
4. Has the fewest elements.

Eliminate Special Cases (John Ousterhout, A Philosophy of Software Design, 6.8)
- Design the normal case to cover edge cases without extra code.
- Keep an unavoidable special case apart from general code; say why.

## Test
Strive for Unchanging Tests (Software Engineering at Google, ch. 12), with this project's limits
- A bug means a case was missing: add it per [`tests-standard.md`](tests-standard.md) §6, unless the finding had one.
- Existing tests change only when behaviour changes. One that fails otherwise is tied to wording or implementation: rewrite or delete it.
- Never weaken a test to make it pass.
- Where no place suits a test, never force one: report the design problem.
- Delete a test when the behaviour it checks goes.

## This project's rules
- A decision is the question the code answers, whichever line or file changes. A guidance file counts as a component.
- Second or later fix of the same decision: an agent that did not diagnose, decide or write any earlier fix finds the cause and names the previous fix's level.
- Second fix: the cause decides the level, as for a first fix; to keep the previous level, say why the cause lies there.
- Third or later fix: at least one level above the previous one, up to Requirements. No fix has to go up more than one level. Removing the code or feature stays possible.
- Guidance, code and tests together should not grow; when they must, say why.
- Fixing what plainly contradicts confirmed Requirements needs no question; tell the user afterwards. Always ask before spending money (outside an existing flat-rate subscription), irreversible actions on their data, changing Requirements or other behaviour they see, leaving their reported bug, or rolling back.
