# One-way doors

A one-way door is a choice that is expensive or impossible to undo later.
Its class flags a consequence to explain, not an automatic user question.

## Principles

1. **Decide technical choices from evidence.** Check existing decisions, project
   evidence, tests, and external sources, measure on the user's sample when feasible,
   then decide the technical choice as `agent-decided — <reason>`. Three or more trade-offs
alone do not require a user question.
2. **For every major choice, disclose the consequence** the user will experience, even
   when no answer is needed.
3. **Ask only for what evidence cannot settle**: alternatives that materially change the
   outcome while the user's preference stays unresolved, or a missing authorization. When
   a user decision, the intent or `PRINCIPLES.md` pins the choice, do not ask again unless
   new facts defeat a user decision's reason. Record an answer as `user-decided`.

## The five classes

- **(a) Hard to swap later** — framework, language, database,
  authentication method, hosting platform, package manager.
- **(b) Creates money or a standing obligation** — paid services,
  third-party APIs that need an account, infrastructure someone must
  maintain.
- **(c) Limits what the user can do in future** — data formats, export
  ability, platform lock-in.
- **(d) Sets the ceiling on output quality** — model, algorithm or data
  source, when candidates differ by ≥ 20% on something the user feels
  (accuracy, speed, cost, coverage), or one brings in money or privacy.
- **(e) An irreversible action on the user's existing state** — rewriting,
  deleting, or sending the user's existing data off the machine, or changing
  its format with no backup. It requires explicit consent even when there is
  only one way to do it.

## How to ask

**Merge.** Ask at an existing decision point: ② for a product with a spec, otherwise ①. A
spec written later does not ask the same question again at ②.

> Option A: it only runs on ___, costs ___ per month, and leaving it means rewriting ___.
> Option B: ___. I suggest A, because ___.

> This will rewrite your ___; the old program will not read it. I will keep a backup at
> ___ first. Is that OK?

## After the decision point has closed

List later `agent-decided` choices in the acceptance test report's "I decided for you"
section.
