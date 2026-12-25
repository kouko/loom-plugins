# Protocol: Recalling past decisions

Recall is **pull, not push**: fetch the few decisions relevant to the task from
commit messages. A past decision is evidence, not a constraint: check it against
the present need, and never reverse it silently.

## When to recall

**① The user asks.** "Why did we…", "為什麼", "what was the reasoning", or a
reference to an old branch, PR or decision. Search the topic.

**② Before changing something an earlier decision may cover.** Search its path
once before non-trivial work.

**③ When weighing an alternative.** Before you propose an approach, search
whether it was already decided or rejected.

**④ At once, when obeying an earlier decision would need a detour, a special
case or a duplicate.** Stop and judge it before building around it. The
awkwardness is the signal, even if you noticed no changed premise.

**Never dump recent memory into context at session start.**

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

Then read the full message of each commit that looks relevant:

```bash
git show -s --format=%B <sha>
```

Decisions sit under a `## Decisions` heading or in `Decision:`-style trailers.

## How to use the result

1. **Cite the decision** (`PR #N` / subject). If decisions on one point disagree,
   the newer is current; say what changed and why rather than reviving the old
   approach. **Nothing relevant** → say that no record was found, not that nothing
   was decided, and proceed.
2. **Judge it**, whether the user or an agent made it: does the recorded reason
   still hold? If we designed this today, knowing the present need, would that
   reason still lead to this choice? A small change needs nothing deeper.
3. **Follow the winner.** Preferring another approach is not a no.
   - **Either answer is no, or new evidence defeats the reason** → the present
     need wins. Move every caller and existing data over, then remove the old way;
     never keep both. Record what changed and the new basis, with a candidate
     `Supersedes:` trailer.
   - **Both are yes** → the decision wins. Keep it, extending it a little if
     needed, and say what you checked.
   - **No recorded reason** → say so, and keep it unless there is new evidence
     against it.
4. **Before replacing, ask the user first** if it would:
   - change the outcome they want, visible behavior, anything used outside this
     repository, a confirmed requirement or a ratified rule;
   - weaken a safeguard (validation, backup, limit, release check); or
   - spend money, send data outside, be irreversible or loosen authorization.

   Ask even when the present need wins: a met condition for reconsidering is a
   reason to ask, not permission. Use the requirement confirmation if it is still
   ahead. Otherwise replace, then tell the user the old reason and what changed.

## Surfacing to the user

Report recalled decisions in the user's language, **point-first** —
"當初選 X 而非 Y，因為 …（PR #N）". Translate and condense; do not paste raw
commit text.
