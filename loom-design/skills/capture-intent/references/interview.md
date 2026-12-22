# Interview

Ask one question at a time and let the answer choose the next one. Reject
an aspiration offered as an answer: when the reply stays abstract, ask for
an example rather than accepting confidence as evidence. As you ask, keep the
two lists Step 4 describes.

A question bank fills gaps; it is not a checklist or a quota. Existing
conversation and evidence may already be sufficient.

## Domain terminology

When a project-specific term has multiple meanings that would change the
requested outcome, consult relevant existing glossary or definitions and current
code or documentation. Explain the concrete behavioral difference and ask only
the unresolved user-owned meaning; do not ask the user to investigate facts.
Record the confirmed meaning in the intent where it affects Acceptance. Do not
invent a glossary or update one before its meaning is settled.

## New idea

A new idea is a product or capability whose worth is still in question, such
as a new app, or a feature the user calls an idea or wants to try. A requested
feature added to an existing product with a known wanted outcome is not a new
idea; it, a change to existing behaviour and a bug fix get no offer.

For a new idea, offer one `what` question before drafting, even when every
required field is already present: try it out quickly first
(`loom-design:prototype`, concept prototype), or build it properly. Say plainly
that the concept prototype only judges whether the idea is worth pursuing and
that its source code is not kept; a proper build starts fresh. Choosing the
concept prototype pauses intake with nothing written; the offer is an interview
turn, not a decision point. The offer is the one exception to asking only for
missing required fields: ask it before that check. A request that brings a
concept prototype brief or result skips only the offer; the normal interview
still asks any required question the brief leaves unanswered.

## Engineering question bank

For `kind: engineering` only.

1. What goes wrong today, and who notices it?
2. What do you or the team do instead right now, each time it happens?
3. When this is finished, what will you be able to do that you cannot do
   today? Give me one sentence per thing.
4. What must not change while we do it — anything that would break for
   someone else?
5. Is anything already fixed: language, platform, a service we pay for, a
   data format we cannot move?
6. What is explicitly out of scope this time?

Bad: "Should the six scripts share a helper module or a base class?" — the
user would have to read the scripts to answer; decide that design fork yourself.
Good: "What goes wrong today when one of those scripts changes?" — they
can answer from their own experience, and the answer becomes Problem.
