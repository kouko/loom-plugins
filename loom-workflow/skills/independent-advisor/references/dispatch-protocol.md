# Dispatch protocol

For an owner-governed code, plan, or decision review, the owning review skill
assembles the packet and checks the verdict. Pass the resulting packet to
`loom-code:external-review` by skill name. Never substitute a consultation
template for the owner's criteria.

## The dispatch packet

Prepare all four consultation sections in this order. Apply only the
exceptions stated by the selected procedure before checking completeness
and building each leg's packet.

1. `decision statement` — what is being decided, in one sentence.
2. `rejected options` — the options already ruled out, each with the reason it
   was rejected.
3. `evidence paths` — the file paths supplied for the task; this list does
   not restrict which other files the CLI can open.
4. `incumbent proposal` — the current answer being challenged.

### A missing section holds the request

While any required section is absent, **hold the request**, and
**name each missing section** to the user, and dispatch nothing. Write
**no empty placeholder** in its place, and do not infer its content from the
surrounding material.

### An empty section is written, not left blank

Mark every genuinely empty section explicitly. When a decision has no rejected
options, the `rejected options` section is still present and **explicitly
marked empty** — for example, `none:
no option has been ruled out yet`. A blank section reads as a section that was
forgotten, and cannot be told apart from one.

### An evidence path the executor cannot read

Check every listed path against the executor that will run the leg. A path that
executor cannot open is **treated as missing** — the section is incomplete, the
request is held, and that path is named. Never drop it from the list silently
and dispatch the rest.

### A packet that cannot be completed

When the material to complete a required section does not exist, state the gap to the
user. The run then **ends without entering any spending path** — no probe, no
dispatch — and **the partial packet is retained** so the user can complete it
later rather than starting over.
