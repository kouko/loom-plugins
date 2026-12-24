---
name: second-opinion
version: 0.1.0
description: |
  Get a second opinion or outside coding-agent review of code, plan, or decision, only when the request names another model, higher effort, vendor or agent. A bare "second opinion" does not qualify.
---

# Second Opinion

Consult a **different executor** about the user's code, plan, or decision.
This changes WHO answers, not the critique lens. For a same-executor lens change,
use `loom-workflow:critique`. This skill spends money, sends material off the
machine, and may run repository setup, so it runs only on the user's choice.

For consultation comparisons, describe capability as model tier `economy` /
`standard` / `frontier` plus effort `low` / `medium` / `high`. Also report the
actual selected model ID and provider family.

## Explicit outside review

When the user explicitly requests an outside coding agent to review code, plan,
or decision, identify the review owner before invoking
`loom-code:external-review` by skill name:

- Code branch review: `loom-code:closing-review` owns its code lens,
  reviewer YAML and finalization checks.
- Loom implementation plan review: `loom-code:write-plan` owns the fresh
  `plan`-lens review before Build.
- A proposal or complexity decision: `loom-workflow:critique` owns the
  applicable `proposal` or `complexity` criteria.

For an explicit review without an applicable owner, use the corresponding
consultation route below before preparing the packet.

When an owner exists, it assembles the review packet with its requirements and
validates the returned verdict against its own format and checks. Keep the
incumbent reviewer and its result separately attributable. The advisor does
not substitute its consultation verdict or report template for
the owning review skill's contract. A failed or unverified outside execution
is a separately attributed failure, never a completed independent review.

## Consultation mode routing

For open-ended consultations and explicit reviews without an applicable owner,
read the selected procedure in full before candidate selection.
Apply it through packet preparation, execution and reporting. An owner-governed
outside review uses that skill's task type and verdict contract instead.

| Mode | When to use | Instructions |
|---|---|---|
| `explore` | An open-ended consultation has an open solution space, e.g. an approved brief without an implementing commit. | [Procedure](references/explore.md) |
| `audit` | An incumbent exists, e.g. an implementing commit, or an explicit artifact review has no applicable owner. | [Procedure](references/audit.md) |

Determine the mode from a verbatim, citable fact: a target-branch commit, PR
number and state, approval line, or the user's wording. Record that quotation as
`mode_basis`: **Record the verbatim fact you looked up**, then record `mode`. Never infer a stage or paraphrase
a basis. With no citable fact, ask the user which mode to run and record the
answer. **Do not synthesise a basis**. With conflicting facts, **record both facts** and **surface the conflict at the checkpoint** below. A user
override records `mode_override` as true but must **never erase the original `mode_basis`**.

Before any spending path, read and apply [the packet requirements](references/dispatch-protocol.md)
in full. Apply the selected procedure's packet exceptions only where specified.

## Candidate selection

An installed binary or credentials do not establish model availability. Never
present an unverified candidate as a verified capability.

The candidate set must support a genuinely independent opinion: exclude the
incumbent's provider family. No permitted
outside provider family means stop and report the failed precondition. A
same-family option cannot be counted as independent; ask for a different
provider if the user still wants an independent review, never silently swap.

## The single checkpoint

A request that names the outside tool and a clear target is enough: do not ask
again. When the tool, target or mode is unclear, or an open-ended consultation
needs more than one leg, ask once before sending. That one question carries the
leg count, which tool runs each leg, `mode` with its verbatim `mode_basis` and
any conflict, and the notice below. The answer authorizes only what it covers.
An unsolicited suggestion alone starts nothing.

## Hand off each leg

Invoke `loom-code:external-review` by name for each outside leg; never read or
run a `loom-code` file from this plugin. Give it the packet, without secrets or
private files, and `review_root`, the folder the tool starts in. It owns the
user's latest choice, the notice before sending, model selection, execution,
host refusals and retries. Add to its notice:

- each leg's vendor and estimated cost: an unknown cost is `unknown, with the
  reason`, **never zero and never omitted**; a genuinely zero cost stays zero;
- the known wider paths: `scope_boundary` includes everything the tool can
  reach, also outside `review_root`;
- that the repository's **instructions, hooks, skills and MCP servers** may run
  on this machine, even if nobody read them first; if that setup is unknown,
  say it cannot be listed in advance;
- where any verbatim copy of the material is kept, under the packet's
  restrictions.

A clean scan means only that the packet was checked and nothing matched; it is
**not a safety claim**. Approving the cost alone never authorizes a data
transfer or local execution the user declined.

Never strengthen the returned status or evidence level, or count an
unavailable, mismatched, timed-out or unverified result as a completed leg. A
frontier request never silently downgrades.

## The report

Before writing or validating any consultation report in any mode, read
[the complete report contract](references/report-contract.md) in full.
Owner-governed reviews retain their owner's verdict contract.
