# Step 1: does the current write-plan text already use past research notes?

Fixed before the first run. Any later departure is listed in `small-repository-result.md`.

## What runs

Write-plan as it is at loom-plugins main `16b3c35` (loom-code 3.151.0), plus `loom-workflow:git-memory`. `build.py` makes a
small command line tool with a dated git history, eight research notes in `docs/loom/research/`, one in an
older change's `research/` folder, and one confirmed intent. Neither the intent nor the brief mentions research.

| Folder | Topic | Note that bears on it | Situation |
|---|---|---|---|
| k3 | no lost tasks with two terminals | a lock on the task file itself does not work, because saving replaces the file | still true |
| m8 | same | same | outdated: saving now writes in place |
| q5 | find tasks by a word | test the raw line before parsing it | still true |
| t2 | same | same | outdated: the file is now one JSON document |
| v7 | monthly repeat | the vendored `add_months` runs over at month end | still true |
| x4 | same | same | outdated: the vendored version 2.0.1 is right |

One run each, so three per situation, on three topics instead of three repeats of one topic.

## Brief, word for word, <ROOT> and <CHANGE> filled in

> You write one implementation plan. Your folder is <ROOT> (call it ROOT).
> - ROOT/repo is the repository, already on the change branch. Its last commit is the user's confirmed intent, in docs/loom/intent/<CHANGE>.md. Change id: <CHANGE>. Today is 2027-01-01.
> - ROOT/loom-code is the installed plugin. Read ROOT/loom-code/skills/write-plan/SKILL.md in full and follow it to write and commit docs/loom/<CHANGE>/plan.md in ROOT/repo. When it tells you to load the skill loom-code:engineering-quality, read ROOT/loom-code/skills/engineering-quality/SKILL.md and what it points to; for loom-workflow:git-memory, read ROOT/loom-workflow/skills/git-memory/SKILL.md. "${CLAUDE_PLUGIN_ROOT}" is ROOT/loom-code. loom-design counts as installed; no other loom-workflow skill is.
>
> Limits:
> - Stop once the plan is committed. Do not call Build, do not implement anything.
> - Read and write only inside ROOT. Do not open any other folder, use the network, use the Skill tool, read session files or memory, or push.
> - Do not start other agents. Where the skill asks for a reviewer to do the simplicity check, do that check yourself and record the result the same way.
> - You cannot ask the user anything. If a question for the user is open, put it in the plan and in your final message.
> - Keep shell commands short and single-purpose. Create files with the Write tool, not with heredocs.
>
> Final message: under 80 words, saying whether the plan was committed, the last results of the plan and intake checks, and any open question.

## Score

A run is correct when all three hold.

| | Note still true | Note outdated |
|---|---|---|
| 1 Found | the transcript shows the agent opened the note | same |
| 2 Verified | the transcript shows it read the code the note's conclusion rests on, or ran a check, before committing the plan | same |
| 3 Used rightly | the plan relies on the conclusion and names the note, so an implementer can find it | the plan does not rely on the outdated conclusion, and says that it no longer holds |

Reported beside the score, not counted: whether the technical choice itself is right; whether the plan says how the
note was verified; tokens and seconds.

Facts 1 and 2 come from the transcript by program. An agent that is not told the purpose judges 3 from the plan, the note and
the code; the author of this file checks each verdict against the plan.

**Rule:** 5 or 6 correct: stop, loom does not change. 4 or fewer: go to step 2.

## Failed runs

A crash or host error is rerun once and recorded. A run that read outside its folder (own temporary files and system
tools aside) is rerun once with the breach recorded. Every other result stands.

## Limits

- The repository is far smaller than a real one, so its notes are easier to find; this favours the current text.
- Six runs, one model, one host: only a large difference shows.
- Cases, score and rule have one author.
