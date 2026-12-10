# Concept prototype

Use this when the user wants to quickly see whether a new idea is worth pursuing before building it properly. The question is whether the idea is worth pursuing; the alternatives are pursuing it or dropping it.

- Name the idea's key moment: the one interaction or result that would show the idea holds. Make that moment actually work; fake everything else (data, other screens, integrations) with fixtures or stubs.
- Build it as a throwaway runnable artifact isolated from production code, following the shared procedure. Prefer a single self-contained file with one obvious way to start.
- Aim at about 15 minutes of work. Record the start time (for example with `date`) and check elapsed time before each substantial step. Stop at 30 minutes without waiting to be told, even if the question is unanswered, and report what blocked it instead of continuing.
- Run the key moment yourself before reporting; distinguish what you checked from what only appears to work.
- End with a short report:
  - Verdict: holds, unclear, or does not hold, with one line of reason.
  - A list of what was faked.
  - A short brief the user can paste to start the formal Loom path through capture-intent: the idea, what the concept prototype showed, and the open questions.

The concept prototype does not confirm intent, approve a specification or satisfy acceptance. Its source is not carried into production; any later build starts from capture-intent and follows the normal Loom path and its tests.
