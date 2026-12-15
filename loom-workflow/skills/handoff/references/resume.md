## Resume mode

**Before interpreting any HANDOFF artifact, read `references/handoff-schema.md` fully.**
This read happens before judging, verifying, summarizing, or acting on the
artifact. Do not rely on memory of a prior schema version. A roadmap never
bypasses verification or the user confirmation below.

If the schema read is unavailable, fail closed: do not interpret or execute the
artifact. Still report any self-evident missing evidence in the supplied input,
such as a verification command with missing expected output, and request the
schema plus a corrected HANDOFF rather than treating read access as the only
blocker.

1. Find the latest file:
   ```
   ls -t .claude/handoffs/ | head -1
   ```

2. Read that HANDOFF fully. Adopt its `conversation_language` for every
   user-facing reply instead of defaulting to English. Keep subagent and tool
   output in its source language internally, but localize it before surfacing it
   to the user. Do not skim or begin pending work while reading.

3. **run every command** in Block 9, even for a recent HANDOFF. Never
   skip or sample commands. Report verbatim output next to expected
   output; do not collapse several results into a summary:
   ```
   Command: git log --oneline -5
   Expected: abc123 at top
   Actual: abc123 feat(loom-workflow): ...  ← MATCH
   ```

4. Apply the schema's Block 9 mismatch policy command by command.
   - For **[T1]**, **REFUSE TO CONTINUE** on mismatch. Quote command,
     expected and actual output, explain the drift and ask how to proceed.
     > Load-bearing verification mismatch on `<command>`: expected `<X>`, got
     > `<Y>`. State has changed since the handoff was written. How do you want
     > to proceed?
   - For **[T2]**, state the cause of any drift alongside the verbatim
     comparison. Ask the user if the recorded benign cause does not match.
     > Advisory mismatch on `git status --short`: expected 3 untracked lines,
     > got 4 — the extra line is `.claude/handoffs/` itself (the known benign
     > drift). Proceeding.

5. Only after full verification passes, give a 3–5 bullet **Synthesis-check**
   covering situation, pending work, and next step, then ask the user to confirm
   or redirect. **Do not act until the user responds.**
