# Skill standard

Read before writing, changing or judging a `SKILL.md`, or a file in a skill's
folder that the agent is sent to read; with it you can write skill text that
also works in cases nobody listed, and judge a change to such text.

A breach in text the change adds or edits is a finding, and the finding carries
a fix. Old text the change leaves alone is not a finding, even where it breaks
a rule below.

## 1. Say when to use the skill as a principle

In the `description`, an entry rule or routing text, state the skill's purpose
and the situations it fits, so the model decides by meaning. A list of trigger
words or request types misses whatever it does not name.

- Good: `Use for any request to change software`
- Bad: `Use to add a feature or fix a bug`

When a request was missed, correct the stated purpose or situations so that
they cover it. Do not add the missed phrase as one more trigger word: that
mends one phrase and leaves the next one to be missed.

Concrete nouns, such as file types and tool names, may explain the scope. They
do not replace the principle.

Exception, which wins over the rest of this section: a skill that may run only
when the user names it says exactly that, and describes no situations for the
model to judge.

## 2. Principles for judgement, steps for what is fixed

Where the agent has to judge, state the principle and its reason. The reason
lets it decide a case the text never mentions; a long list of fine-grained
conditions in the principle's place does not. When a case was missed, correct
the principle first, rather than adding one more condition.

Exception, which wins where it applies: where the order is fixed or a mistake
is costly, write explicit steps.

Where several ways work, name one default and say when to use another.

## 3. A rule for every run stays in `SKILL.md`

Keep a rule that must be followed on every run in `SKILL.md`, at the step that
carries it out. Do not move it out to shorten the file; this wins over §6. An
agent often does not open a file it is only pointed to, and then the rule is
not followed.

## 4. Try changed when-to-use text

After changing when-to-use text, run it several times each on phrasings it does
not list and on requests that should not trigger the skill, and compare with the
text before the change. A brand-new skill has no earlier text, so it needs only
the runs after the change. Reading the text does not show which requests a
model will act on.

Put the results, or the reason why there are none, in the commit message of the
change. The reviewer may never see the author's reply. Never report
untested text as a pass. The reviewer reads the full commit messages of the
change before recording "neither" below.

| The commit messages give | The review records |
|---|---|
| several runs each of both kinds of request, compared as above | enough, because more samples could always be asked for: a wrong choice the results show is a finding, wanting more samples is not |
| the reason why there are none | "unverified", not passed |
| neither | a finding |

## 5. Write in the order the reader needs it

An agent acts on what it has read so far, so put each thing where it is needed.

- **`SKILL.md`**: first the result to reach and the cases the skill does not
  fit; then the information and conditions needed before starting; then the
  steps in the order they run; last, what counts as done and what comes next.
- **Reference file**: the first sentence says when to read it and what the
  reader can do afterwards. Content follows the order of use; lookup material
  is grouped by item. Past 100 lines, it opens with a table of contents. Every
  reference can be found directly from `SKILL.md`.
- **Both**: a warning comes before the action it is about. What to do comes
  before why. An exception comes right after its general rule and says which
  one wins. The output format sits at the step that produces the output.

## 6. Split files by when they are needed

Keep in `SKILL.md` only what every run needs. Put what only some situations need
in its own reference, and say when to read it at the step that uses it. A
section inside `SKILL.md` is loaded on every run whatever its heading, so
headings do not separate situations: give each situation its own file, and have
the step that picks the situation name the file to read. Rules common to all
situations stay in `SKILL.md` (§3) and are not copied into the references.

Exception, which wins over splitting: content that is always read together
stays in one file.

Write each rule in one file only, because two copies drift apart.

When `SKILL.md` passes 500 lines or a reference passes 100, check whether it
mixes different situations. This is a reminder, not a limit: length alone is
not a finding.
