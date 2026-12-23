# Second Opinion

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-workflow](../../README.md) / second-opinion

**English** | [日本語](README.ja.md) | [繁體中文](README.zh-TW.md)

> Get a second opinion on the current plan or decision from a **different
> executor** — a stronger model, a higher effort level, or another vendor.
> What changes is who answers, not which critique lens is applied.

---

## Overview — what this skill does

`loom-workflow:second-opinion` consults an executor other than the one
you are talking to. Executor capability is written as a tier pair: model tier
`economy` / `standard` / `frontier` crossed with effort `low` / `medium` /
`high`. Those six words are the whole vocabulary — a record never substitutes
a vendor's marketing name for a tier.

Two modes:

- **`explore`** — the solution space is still open. An independent proposal is
  generated, both proposals are normalised to one template, anonymised, and
  judged blind under **both card orders**, so a position bias in the judge
  shows up instead of hiding inside a single verdict.
- **`audit`** — the work already exists. A single leg runs with full context
  and attacks the incumbent. No blind proposal leg is dispatched in this mode.

The mode is chosen from a fact you can quote — a commit identifier, a PR and
its state, an approval line, the user's own wording — recorded verbatim next
to the mode. When nothing is quotable, the skill asks you rather than guessing.

---

## When to use vs the sibling critique skills

| Situation | Skill |
|---|---|
| You want a different **executor** to answer — stronger model, higher effort, another vendor | `loom-workflow:second-opinion` |
| You want a different **critique lens** on a proposal, same executor | `loom-workflow:critique` (`mode: proposal`) |
| You suspect over-engineering specifically | `loom-workflow:critique` (`mode: complexity`) |

The distinction is the whole point: the sibling skills change the lens, this
one changes the executor. Because it spends money and sends material off this
machine, it is the wrong tool when a lens change is what you actually want.

---

## Example invocation phrases

- "second opinion from another model"
- "ask a stronger model"
- "get an independent read on this plan from an outside agent"
- "have another vendor's model check this"
- "run this by a higher effort level"

Japanese and Traditional Chinese phrasings fire the skill too — see the
sibling READMEs.

---

## Outside coding-agent reviews

An explicit request for an outside coding agent to review code, a plan, or a
decision routes through `loom-code:external-review`. The original reviewer
remains and its review rules still decide whether the outside verdict is valid.
The outside result or failure is shown separately. A direct request naming the
outside agent and an unambiguous active target authorizes one review: the
advisor shows cost, possible receiving vendors, data sent, the CLI starting
directory and local execution before discovery, with no second confirmation.
The record quotes that request as its authorization source; it does not claim
you separately acknowledged each disclosure. The starting directory does not
limit file reads, and startup, plugins or caches may write. A missing provider
or target, a broader scope or a changed executor requires a new choice. An
ordinary second-vendor suggestion does not start a review.
After disclosure, the clear named request continues in the same active turn
through execution and result validation using its existing authorization. The
advisor does not wait for another answer; a host refusal is reported as
incomplete and is never bypassed.
The consent record does not grant host execution approval. Any required host
request includes the original request, target, receiving vendor and minimized
packet scope; requiring a second user answer fails uninterrupted execution.
For an explicit artifact review without an owning skill, one audit leg reviews
the inspected target even when prior rejected-options history was not supplied.
The packet marks that history unavailable and the report discloses the limit;
open-ended consultations still require their complete decision context.

---

## Honest framing — what this does NOT give you

Read these before you rely on a result:

- **Privacy scope.** The privacy guarantee covers the **dispatch packet** —
  what is deliberately assembled and sent. It does not cover everything the
  external executor can read once it is running. Assume anything reachable
  from its environment is in scope for it.
- **Blindness is a claim about the packet, not the leg.** The challenger is
  not shown your proposal — it is kept out of the dispatch packet. But the
  challenger may still read files inside the range it was authorised to open,
  and those files can describe your proposal. So the report qualifies the
  independence claim rather than asserting it.
- **Agreement is weak evidence.** When two legs read the same material and
  reach the same conclusion, that agreement measures the material, not the
  world. It is not a strong signal, and a report must not present it as one.
- **No coverage claim.** The findings are a sample of what one other executor
  noticed under one dispatch. Nothing here surveys the whole risk space, and
  the skill never describes its output as covering everything.

---

## Further reading

- [Executor selection](references/executor-detection.md)
- [Dispatch protocol](references/dispatch-protocol.md)
- [Report contract](references/report-contract.md)
- [README checks](../../tests/second-opinion/test_second_opinion_readmes.py)

## Related skills

- [loom-workflow:critique](../critique/README.md)
- [loom-code:external-review](https://github.com/kouko/loom-plugins/blob/main/loom-code/skills/external-review/README.md)

Runtime instructions: [SKILL.md](SKILL.md).
