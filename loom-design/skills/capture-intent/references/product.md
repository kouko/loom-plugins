# Product rules

Read only for `kind: product`. Steps are those of `SKILL.md`; paths use the
skill's directory.

## Product question bank

Step 1; every question is type `what`.

1. Who is this for? Describe one of them.
2. What are they trying to get done, and how do they do it today — including
   the workarounds?
3. What is the worst part of doing it that way?
4. When this is finished, what will they be able to do? One sentence each, in
   their words.
5. How would you know it worked, without asking me?
6. What must it never do?
7. Is anything already decided that cannot change — platform, language, a
   paid service, a data format?
8. What happens if we get it wrong — who is hurt, and how badly?
9. What is out of scope for this change?
10. Is there anything you already know users will ask for next, that we are
    deliberately not doing now?

Bad: "Do you want the due date stored as an ISO string or a timestamp?" —
storage is invisible to the user; nothing in their answer would be evidence.
Good: "When this is finished, what will you be able to do with a due date?" —
the answer is an Acceptance line, provable by someone running the change for the
first time.

## Value case question bank

1. Why now rather than later or never? What changes if you wait?
2. Why build it rather than use something that already exists, or do nothing?
3. What concretely loses this time — what will you not do instead? If nothing
   is displaced, the appetite is hollow.

Bad: "Is this valuable?" — no answer to that is falsifiable.
Good: "What will you not do this month if you do this instead?" — names a real
competing commitment, or reveals there is none.

Value case holds the beneficiary, urgency, existing alternative, displaced work,
and GO/NO-GO. Count each missing answer separately; confirmation of other fields
is not evidence.

End with GO or NO-GO and one reason. One weak answer alongside two concrete ones
can still be a GO — name the weak one. Two or more weak answers are a NO-GO for
now, never a hopeful GO. Write a NO-GO into the intent as
`status: withdrawn — <reason>` and stop; the reasoning is preserved so nobody
re-argues it blind.

## Product principles

Step 3: read `PRINCIPLES.md` at the repo root. It is ratified when it carries a
`ratified-by: <name> <date>` line and a `## Non-negotiables` section with at
least three items. When it is missing or not ratified, run the interview in
`templates/PRINCIPLES-interview.md` — not as a separate stop and not as a
question about whether to do it. Open with the template's opening line,
translated into the user's language. Ask until the answers are clear, and write
`PRINCIPLES.md` with its `ratified-by:` line left pending.

After that interview, restate the principles in Step 4's one message, confirmed
by the same yes. On that yes, Step 5 also writes `ratified-by: <name> <date>` into `PRINCIPLES.md`.

## One-way doors and carried details

When a spec will be written, decision point ② handles the change's one-way doors,
class (e) actions included, and shows its carried details. When no spec will be
written, Step 4's message discloses the doors' consequences and asks only for an
unresolved outcome or authorization; a spec written later does not ask a settled
question again at ②.
