# Protocol: Recalling past decisions

Recall is **pull, not push**: fetch the few decisions relevant to the task at
hand from commit messages. A past decision is evidence, not a constraint: keep
or replace it by its premises, and never reverse it silently.

## When to recall (triggers)

**① The user asks.** "Why did we…", "為什麼", "what was the reasoning", or a
reference to an old branch / PR / decision. Search the topic.

**② Before non-trivial work in an area.** Before you change a file or module,
search its path once for prior decisions that touched it.

**③ When weighing an alternative.** While brainstorming or planning, before
you propose an approach, search the topic to check whether it was already
decided or rejected.

**Never dump recent memory into context at session start.** Recall is always
tied to a concrete question or area.

## How to recall

List candidates, newest first; if the list is full, raise `-n` or narrow the search:

```bash
# ① / ③ — topic: alternative keywords joined with |, words with . (coding.style)
git log -i -E --grep='<a|b>' --date=short --format='%h %ad %s' -n 20

# ② — one file: --follow also finds commits from before a rename
git log --follow --date=short --format='%h %ad %s' -n 20 -- <file>

# ② — folder (--follow takes one file only)
git log --date=short --format='%h %ad %s' -n 20 -- <path>
```

Then read the full message of each commit whose subject looks relevant:

```bash
git show -s --format=%B <sha>
```

Decisions sit under a `## Decisions` heading or in `Decision:`-style trailers.

## How to use the result

- **A decision covers the question** → cite it (`PR #N` / subject), and before
  acting on it check that its premises still hold. User and agent decisions get
  the same check; a small change needs nothing deeper.
  - **They hold** → keep it and say what you checked. Preferring another approach
    is not a reason to replace it.
  - **One changed, or there is new evidence** → re-evaluate it, and record what
    changed and the new basis.
  - **No reason was recorded** → say so, and keep it unless there is new evidence
    against it.
- **You would replace it** → treat it as a candidate for a new `Supersedes:`
  trailer.
  - **Only internals change**, such as swapping a safeguard for an equal or
    stronger one → replace it, then tell the user, with the old reason and what
    changed.
  - **It changes the user's outcome, visible behavior or a confirmed requirement,
    weakens a safeguard (validation, a backup, a limit, a release check), or
    spends money, sends data outside, cannot be undone or loosens
    authorization** → ask first, even though a premise changed, within the
    requirement confirmation if that is still ahead. A recorded condition for
    reconsidering that is now met is a reason to ask, not permission.
- **Decisions on the same point disagree** → the newer one is current; check its
  premises too. Say what changed and why rather than reviving the old approach.
- **Nothing relevant**, or an empty list → say that no record was found, not
  that nothing was decided, and proceed.

## Surfacing to the user

Report recalled decisions in the user's language, **point-first** —
"當初選 X 而非 Y，因為 …（PR #N）". Translate and condense; do not paste raw
commit text.
