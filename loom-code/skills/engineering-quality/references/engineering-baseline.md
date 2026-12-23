# Engineering baseline

Advisory reference, not a gate. It is what every `loom-code:implementer`
works under, and what a reviewer reads the work against, in the order the work
happens. Nothing here blocks a push; the checker does that, and it never reads
this file.

## 1. Before starting

**Think before coding.** State assumptions; name what is unclear instead
of guessing; push back when something simpler would do.

**Read before you write.** Read the exports, the immediate callers, and
the shared utilities first. "Looks orthogonal" is where regressions live.

**Surface conflicts, do not average them.** When two patterns contradict,
pick one, say why, flag the other.

**Code without tests, or older than its tests.** Read
[`backfill-rules.md`](backfill-rules.md) before changing or judging such code,
and before counting a compile or import failure as RED: it covers Legacy
backfill, Code-first backfill and what such a failure proves.

**Docs and skill text.** Read [`docs-standard.md`](docs-standard.md)
before writing docs, a SKILL.md, an agent contract, a reference or rule text:
the reviewer judges that prose against it.

## 2. Write the test

> **No production code without a failing test first.**

This is the iron law. One consequence when it is violated: **delete the code,
write the test, start over.** Not "add a test afterwards", not "a test next
round". The deletion restores the feedback loop the violation switched off.
TDD is design feedback, not coverage added later (Beck 2002, *Test-Driven
Development: By Example*; 和田卓人 訳『テスト駆動開発』2017).

**Test rules live in [`tests-standard.md`](tests-standard.md), prose-pin rules
in its §5.** Read it before writing a test: the reviewer judges every test
against it.

**RED** — write the smallest test that expresses the next increment of
behaviour: only enough test to fail (Martin 2008, *Clean Code* Ch.9). Run it.
It **must** fail. A test that passes on its first run either describes
behaviour that already exists (no new test needed) or tests nothing.

**False-green diagnostic.** A test that passed on its first run: comment out
the production change it covers, re-run — it must fail. That failure is
evidence once it meets the mutation rule in
[`tests-standard.md`](tests-standard.md) §1. If it still passes,
the test is not testing what you think; rewrite it until it can fail.
Restore the code, re-run, confirm green.

**Narrow exemptions.** Throwaway code deleted within the same session and
never committed; pure generator output regenerated from a specification;
one-line getters, setters, and pure delegations; configuration files with no
executable behaviour; and an explicit user override that also falls in one
of those categories. Everything else is on the critical path. Do not invent
new exemptions — "I'll clean it up later" and "just this once, it is small"
are the rationalisations the law exists for.

## 3. Write the code

**Simplicity first.** The minimum code that solves the problem. Nothing
speculative. Code-design rules, the abstraction threshold among them,
live in [`code-design-standard.md`](code-design-standard.md); read it
before writing code: the reviewer judges the design against it.

**GREEN** — write the simplest code that makes the test pass. *Simplest* is
not *sloppy*: a new abstraction meets the threshold in §2 of that standard.
Duplication at GREEN is fine; it goes in the next step.

**Surgical changes.** Touch only what the task requires. Clean up only
your own leftovers. Match the surrounding style.

## 4. Refactor

**REFACTOR** — with every test green, improve the internal structure
without changing behaviour. If a test goes red during a refactor, revert
and take a smaller step. Stopping before this step is "tests-first", which
is not TDD (Beck 2002, Preface).

## 5. On a failure

Before any fix for a failed check or a found defect, read and follow
[`fixing-standard.md`](fixing-standard.md). §1 to §4 still apply, except where
it says not to force a test. Never fix a failure you cannot reproduce: record
the conditions, add what will capture it next time, and say so.

A guard or hook that blocks the same command twice means the plan is wrong, not
the guard. Do not try a third time; stop and report the block message verbatim.

## 6. Report

**Fail loud.** "Done" is wrong if anything was skipped silently; "tests
pass" is wrong if you did not run them. A claim resting on belief is
downgraded, never asserted — say "will verify by: `<command>`" instead.
