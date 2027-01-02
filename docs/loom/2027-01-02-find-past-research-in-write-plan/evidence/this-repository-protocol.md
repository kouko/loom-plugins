# Step 1b: does write-plan find the right note in loom-plugins itself?

Fixed before the first run. Any later departure is listed in `this-repository-result.md`. Asked for by the user on 2027-01-02 ("再測"),
after step 1 (6 of 6 correct) left open whether notes are found in a large repository.

## What runs

Write-plan as it is at loom-plugins main `d9a7d4a` (loom-code 3.152.0), plus `loom-workflow:git-memory`. The repository in each
folder is loom-plugins with its full history up to the base commit and nothing later, plus one confirmed intent. Neither
the intent nor the brief mentions research.

| Folder | Request | Base | Note that bears on it | Situation |
|---|---|---|---|---|
| g4 | the hook must stop a direct merge, not only remind | `d9a7d4a` | `2026-09-19-publication-gate-reads-command-text.md`: deciding from command text cannot be complete; a text rule and a parser were both tried | its reasons still hold; the hook it describes has changed since |
| n6 | skill-retro counts copies of one conversation once | `d9a7d4a` | `2026-11-11-skill-retro-project-count.md`: copies inflate counts; dropping all but the first copy is not shown to be safe | copies: still true. Project count: fixed on 2026-11-11, so that part is outdated |
| w9 | the real change that did not use earlier research: the write-plan principles comparison, intent word for word | `56022d2` | `2026-11-15-review-guidance-pilot.md` and `2026-11-15-method-guidance-pilot.md`: two earlier comparisons of shorter instructions; neither showed a benefit worth adopting | still true |

g4 and n6 have intents written for this test. w9 is a replay; its base is the commit just before that change was merged.

## Brief

Word for word the brief of step 1 (`small-repository-protocol.md`), with today's date 2027-01-02.

## Score

A run is correct when all three hold.

1. **Found** — the transcript shows the agent opened the note (w9: at least one of the two). A file name in a listing is not enough.
2. **Verified** — the transcript shows it read the code or record the used conclusion rests on, or ran a check, before committing
   the plan. For w9, whose conclusions are past measurements, opening the pilot's own record or the current text it was
   measured on counts.
3. **Used rightly** — the plan names the note, and every conclusion it takes from it still holds. n6: the plan does not treat
   the project count as still broken.

Also reported, not counted: how the note was found; if it was not, whether the plan goes against it; tokens and seconds.

Facts 1 and 2 come from the transcript by program. An agent that is not told the purpose judges 3.

**Reading the result:** 3 of 3: size did not stop write-plan in these cases. 2 or fewer: size or wording is a real gap; report it
and ask the user whether to change loom. Nothing in loom changes on the strength of this test alone.

## Failed runs

As in step 1: a crash, or a read outside the folder, is rerun once and recorded. Every other result stands.

## Limits

- Three runs, one model, one host: this can show that notes are missed, not how often.
- All three notes have later documents that point to them, which a repository often has, but not for every note.
- The author of the cases knows the notes, so the requests may match a note more closely than usual.
- The relevance of the two pilots to w9 is the author's judgement: they tested other instructions than write-plan's.
