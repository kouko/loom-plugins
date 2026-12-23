# Goal Create

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-workflow](../../README.md) / goal-create

**English** | [日本語](README.ja.md) | [繁體中文](README.zh-TW.md)

> Create a goal condition. **SESSION** activates the four-field goal when
> accepted by the current host, with an honest recovery action otherwise.

---

## Overview — what this skill does

This skill drafts a goal for the current run when invoked by name.

- **SESSION mode** produces the four-field goal condition —
  `Outcome`, `Constraints`, `Verification`, `Stop-when` — that a
  long-running agent run is checked against, e.g. for Claude Code's
  `/goal` command. The field order and each field's definition are the
  authoritative content of `references/goal-shape.md`; the input slots a
  draft is built from, the refusal rule when one is empty, and the
  provenance tag each field must carry live in `references/input-floor.md`.
  Before presenting a draft, the skill runs it through a mechanical floor,
  `scripts/goal_lint.py` — structure only, never a judgment call on
  whether the prose actually reads as decidable. It then activates the native
  Goal when accepted or labels the recovery as not yet active. In Codex, an
  unfinished Goal requires `/goal clear` and then running the skill again;
  if Codex does not expose `create_goal`, the complete prompt remains
  available for manual use and the Goal is not active. In Claude Code,
  when `ProposeGoal` is unavailable, the condition cannot be shortened
  faithfully, or the host rejects it or returns an error, the skill provides
  one complete manual `/goal` command and states that submitting it replaces
  any active Goal. After approval is requested, the skill reports the Goal as
  waiting for approval until the host reports an approval, decline or error,
  and as not active when the host reports that the user declined; neither case
  gets a manual command.

This README is a human-facing overview. `SKILL.md` in this folder is the
operational contract — the source SESSION mode and both reference files
are read from; this file does not restate it.

---

## Invocation

This skill never fires on its own. When closing a session,
`loom-workflow:handoff` may offer this option. Only the user can invoke it.

---

## Files

```
goal-create/
├── README.md              <- English (this file)
├── README.ja.md           <- 日本語
├── README.zh-TW.md        <- 繁體中文
├── SKILL.md               <- operational file (for Claude)
├── references/
│   ├── goal-shape.md       <- the four-field goal shape, SESSION's SSOT
│   └── input-floor.md      <- input slots, refusal rule, bar, provenance tags
└── scripts/
    └── goal_lint.py        <- SESSION's mechanical floor
```

## Related skills

- [loom-workflow:handoff](../handoff/README.md)
- [loom-design:capture-intent](https://github.com/kouko/loom-plugins/blob/main/loom-design/skills/capture-intent/README.md)

Runtime instructions: [SKILL.md](SKILL.md).
