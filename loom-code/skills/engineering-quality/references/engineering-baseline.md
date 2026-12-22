# Engineering baseline

Advisory reference, not a gate. It is what every `loom-code:implementer`
works under, and what a reviewer reads the work against. Nothing here blocks a
push; the checker does that, and it never reads this file.

## 1. The iron law

> **No production code without a failing test first.**

One consequence when it is violated: **delete the code, write the test,
start over.** Not "add a test afterwards", not "a test next round". The
deletion restores the feedback loop the violation switched off.

Grounding, unchanged from the skill this reference replaces:

- Beck (2002), *Test-Driven Development: By Example*, Preface and Ch.1 —
  "Write the test you wish you had. Make it fail. Make it pass. Make it
  clean." Part II supplies the ordered patterns.
- Martin (2008), *Clean Code* Ch.9 — write only enough test to fail, then
  only enough production code to pass.
- 和田卓人 訳『テスト駆動開発』(2017) — the Japanese primary reference:
  tests concretise the specification and supply design feedback.

Together these define TDD as design feedback, not coverage added later.

## 2. Red → green → refactor

- **RED** — write the smallest test that expresses the next increment of
  behaviour. Run it. It **must** fail. A test that passes on its first run
  either describes behaviour that already exists (no new test needed) or
  tests nothing.
- **GREEN** — write the simplest code that makes it pass. *Simplest* is not
  *sloppy*: a new abstraction meets the threshold in
  [`code-design-standard.md`](code-design-standard.md) §2. Duplication
  at GREEN is fine; it goes in the next step.
- **REFACTOR** — with every test green, improve the internal structure
  without changing behaviour. If a test goes red during a refactor, revert
  and take a smaller step. Stopping before this step is "tests-first", which
  is not TDD (Beck 2002, Preface).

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

**Legacy backfill is not a violation** (Feathers 2004, *Working Effectively
with Legacy Code*): code inherited without tests is characterised first —
pin its current behaviour, bugs included — and new behaviour then follows
the iron law. The deciding question is whether the test-first opportunity
existed when the code was written. If it did and was skipped, it is a
violation whatever the code's age, unless the user instructed the skip
(Code-first backfill, below).

**Code-first backfill.** When the user instructs a `tdd` skip in plain words
for code written before the flow began (`skipped-by-instruction: tdd <date>`),
the backfill characterises that code first — pin its current behaviour, bugs
included — before changing it, and the plan records which code predates the
flow in its `## Risks`, beside the skip line, or the intent's `## Constraints`
does when plan is absent or skipped. An uninstructed skip remains a violation.
Code written after the flow
began follows the iron law. A compile or import failure proves only that an
interface is missing; break the covered behaviour and watch the test fail
(false-green diagnostic) to show it catches a defect. The mutation rule in
[`tests-standard.md`](tests-standard.md) §1 decides when that failure counts.

## 3. Handling a failure

Before any fix for a failed check or a found defect, read
[`fixing-standard.md`](fixing-standard.md) and follow it. §1 and §2 still
apply to the fix, except where that standard says not to force a test.

Never fix a failure you cannot reproduce: record the conditions, add what will
capture it next time, and say so.

## 4. A blocked command

A guard or hook that blocks the same command twice means the plan is wrong,
not the guard. Do not try a third time; stop and report the block message
verbatim.

## 5. Working discipline

Terse rules the reviewer reads work against:

1. **Think before coding.** State assumptions; name what is unclear instead
   of guessing; push back when something simpler would do.
2. **Simplicity first.** The minimum code that solves the problem. Nothing
   speculative. Code-design rules, the abstraction threshold among them,
   live in [`code-design-standard.md`](code-design-standard.md); read it
   before writing code: the reviewer judges the design against it.
3. **Surgical changes.** Touch only what the task requires. Clean up only
   your own leftovers. Match the surrounding style.
4. **Read before you write.** Read the exports, the immediate callers, and
   the shared utilities first. "Looks orthogonal" is where regressions live.
5. **Surface conflicts, do not average them.** When two patterns contradict,
   pick one, say why, flag the other.
6. **Test rules live in [`tests-standard.md`](tests-standard.md).** Read it
   before writing a test: the reviewer judges every test against it.
7. **Fail loud.** "Done" is wrong if anything was skipped silently; "tests
   pass" is wrong if you did not run them. A claim resting on belief is
   downgraded, never asserted — say "will verify by: `<command>`" instead.
8. **Prose-pin tests** follow [`tests-standard.md`](tests-standard.md) §5.
9. **Docs and skill text.** Read [`docs-standard.md`](docs-standard.md)
   before writing docs, a SKILL.md, a reference or rule text: the reviewer
   judges that prose against it.
