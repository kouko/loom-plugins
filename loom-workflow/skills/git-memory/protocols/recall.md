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

# ② — file or folder
git log --date=short --format='%h %ad %s' -n 20 -- <path>
```

Then read the full message of each commit whose subject looks relevant:

```bash
git show -s --format=%B <sha>
```

Decisions sit under a `## Decisions` heading or in `Decision:`-style trailers.

## How to use the result

- **A decision covers the question** → cite it (`PR #N` / subject). Before
  acting on it, check that its premises still hold; user and agent decisions get
  the same check. Match the depth to the impact: a small change needs only that
  check, not research or a trial.
  - **Premises hold** → keep it and state what you checked. Preferring another
    approach is not a reason to replace it.
  - **A premise changed, or new evidence bears on it** → re-evaluate it, and
    record what changed and the new basis for keeping or replacing it.
  - **No reason was recorded** → say the reason is unknown. That alone does not
    mean a premise changed; keep it unless there is new evidence against it.
- **Re-evaluation favors replacing it** → follow the first row that matches, and
  treat the replacement as a candidate for a new `Supersedes:` trailer.

  | The replacement | Do |
  |---|---|
  | Spends money, sends data outside, cannot be undone, or loosens authorization | Always ask the user first, even though a premise changed |
  | Changes the outcome the user wants, visible behavior, or a confirmed requirement | Ask the user first |
  | Affects only internals | Replace it, then tell the user when done |

  Ask within the requirement confirmation if that is still ahead.
- **Decisions on the same point disagree** → the newer one is current; check
  its premises as above. Say what changed and why rather than silently reviving
  the old approach.
- **Nothing relevant**, or an empty list → say that no record was found, not
  that nothing was decided, and proceed.

## Surfacing to the user

Report recalled decisions in the user's language, **point-first** —
"當初選 X 而非 Y，因為 …（PR #N）". Translate and condense; do not paste raw
commit text.
