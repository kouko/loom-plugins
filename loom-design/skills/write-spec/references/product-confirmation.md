# Product confirmation — decision point ②

Read only for `kind: product`, from Step 3 of `SKILL.md`.

## Compose the message

Compose **one** message.

<!-- gate: write-spec.no-design-decision-shown-to-user -->
**Nothing from `## Design decision` down is ever shown to the user.**
Requirements and UI flows only. Alternatives, evidence and the mechanism
of the change are not theirs to judge, and putting them in the message
turns a behaviour confirmation into a quality review the user cannot do.
<!-- /gate -->

1. **The behaviour, one sentence per operation, led by a table or text
   diagram when a flow has parallel cases or branches**, from the UI flows:

   > 你下 ___ 會看到 ___；___ 的情況會 ___。對嗎？
   >
   > (You type ___ and you see ___; when ___ happens it will ___. Is that
   > right?)

   The table or text (ASCII) diagram comes first, then the per-case sentences.
   Never put Mermaid in this message: a terminal shows it as raw code. A short
   flow gets the sentences only.

   Then the Requirements in the same plain register — what they will be
   able to do, not what the code will contain.

   There is no limit on how many sentences; there is a limit on what they
   may be about.

2. **The one-way doors of this change**, in consequence form, in this same
   message. One already
   asked when the intent was confirmed is not asked again. A one-way door is
   a choice that is expensive or impossible to undo. The classes are the same
   ones `loom-code:write-plan` uses:
   **(a)** hard to swap later — framework, language, database,
   authentication, hosting, package manager; **(b)** creates money or a
   standing obligation — paid services, third-party APIs needing an
   account, infrastructure to maintain; **(c)** limits what the user can do
   in future — data formats, export, platform lock-in; **(d)** sets the
   ceiling on output quality — model, algorithm or data source, when candidates
   differ on an axis the user feels (accuracy, speed, cost per run,
   coverage, privacy); **(e)** an irreversible action on the user's
   existing state — rewriting or deleting their data in place, changing a
   file format with no backup, sending their data off their machine. These
   classes flag consequences to disclose, not automatic user questions.
   Hard to swap later alone does not require a user question. Three or more
   trade-offs alone do not require a user question. Rewriting, deleting, or
   sending the user's existing data off their machine requires explicit consent
   even when there is no fork at all. Class (e) still yields to
   the **check** gate below: when the intent's Constraints or
   `PRINCIPLES.md` already pin how that existing data is handled and authorize
   the action, do **not**
   ask — restate the handling in consequence form inside this same message
   ("this will rewrite your ___, I am doing it the way you said: ___").
   A one-way door, class (e)
   included, already answered at decision point ①, because no spec was going to
   be written then, is not asked again at ②.

   Four gates, in order: **check** the intent's Acceptance and Constraints
   and `PRINCIPLES.md` first — if the choice is already pinned there, do not ask again;
   you pick what complies and say which line pinned it; **measure** first
   when the candidates can be compared quickly on the user's own samples,
   then make the technical choice `agent-decided` and record the reason; **threshold** — for
   class (d), any axis differing by at least 20%, or the presence versus
   absence of money, privacy or coverage flags a consequence, not a question;
   **merge** — only an unresolved user outcome or missing authorization is asked at ②:
   ask when alternatives materially change the user's outcome and the user's
   preference remains unresolved after checking, or when an action requires
   authorization. Fold that question into this message.
   Never open an extra stop.

   For an unresolved user choice, the shape carries no mechanism vocabulary:

   > Option A: from then on it only runs on ___, it costs ___ per month,
   > and swapping it out means rewriting ___. Option B: ___. I suggest A,
   > because ___.

   With no fork — class (e) — the same shape states the consequence and the
   safeguard: "this will rewrite your
   ___ into a new format and the old program will not read it; I will keep
   a backup at ___ first. Is that OK?"

**Every question in this message must be one of three types, or the
consequence form for an unresolved user outcome or authorization**: what do
you want, what will you see (this station's own type), did it work. A
question fitting none of them is a question the user cannot answer —
"should the state live in the store or the component?" is not a behaviour
question however it is phrased. Closing-review returns NEEDS_REVISION
for one, as `user-judgment-leak`.

<!-- gate: write-spec.product-visible-behaviour-confirmed-before-review -->
For an `Open question:` mark, ask only what the evidence leaves open, in the
decision point ② message.
<!-- /gate -->

Ask in this order, in one turn:

1. Write this whole message as reply text: the question tool shows only its
   question.
2. Ask for the yes and any choice with the host's question tool when it is
   available; otherwise end the message with that question. The question itself
   states what is being decided, naming each operation with what the user will
   see, its error cases included, and what yes leads to. Open-ended questions
   stay plain text.

## Handle the answer

<!-- gate: write-spec.product-visible-behaviour-confirmed-before-review -->
Replace every mark with its answer before hashing. Writing in the user's
answer is not a correction and is not presented again.

On "yes", remove any earlier `confirmed-behavior:` line, then write

```
confirmed-behavior: <date> @<spec sha7>
```

into the spec frontmatter, where `<spec sha7>` is the first seven
characters of `git hash-object docs/loom/<change-id>/spec.md` **run after
the spec's last edit and before writing this line** — it pins which text
the user actually said yes to, so a later edit is visibly a different
spec. On a correction, rewrite the spec, present it again, and recompute
the hash — there is no limit on rounds, and you never write that line on
the user's behalf.
<!-- /gate -->

## Later technical choices

A technical choice that surfaces **after** this message: check existing
decisions, project evidence, tests, and applicable external sources; decide
from evidence, record the reason as `agent-decided`, and disclose material
consequences in the acceptance test report at decision point ③. Ask for an
unresolved user outcome or missing authorization when needed; continue
independent work while awaiting the answer. For classes (b), (c) and (e),
when authorization is missing, take a zero-obligation, reversible option that
touches no existing data if it meets the user's outcome. Record
`agent-decided — not authorised, took the conservative option`. If none
does, ask for the missing preference or authorization. A committing option
needs prior authorization.
