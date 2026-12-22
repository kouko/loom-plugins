# Protocol: Recalling past decisions

Recall is **pull, not push**: fetch the few decisions relevant to the task at
hand from commit messages, so that a settled decision is not silently
re-litigated.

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

# ② — file or folder
git log --date=short --format='%h %ad %s' -n 20 -- <path>
```

Then read the full message of each commit whose subject looks relevant:

```bash
git show -s --format=%B <sha>
```

Decisions sit under a `## Decisions` heading or in `Decision:`-style trailers.

## How to use the result

- **A decision covers the question** → cite it (`PR #N` / subject), don't
  re-derive it. If you intend to go **against** it, say so explicitly to the
  user and treat it as a candidate for a new `Supersedes:` trailer.
- **Decisions on the same point disagree** → the newer one is current. Say
  what changed and why rather than reviving the old approach.
- **Nothing relevant**, or an empty list → say that no record was found, not
  that nothing was decided, and proceed.

## Surfacing to the user

Report recalled decisions in the user's language, **point-first** —
"當初選 X 而非 Y，因為 …（PR #N）". Translate and condense; do not paste raw
commit text.
