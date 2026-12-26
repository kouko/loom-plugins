# No intent yet: the short interview

Loaded by step 1 of `../SKILL.md` when no intent exists and `loom-design`
is not installed. Relative paths here are relative to this file's
directory; step numbers are that SKILL.md's.

1. **Choose the route.** A feature or bug-fix request already describes the
   change: run the short interview, and offer the template path only when the
   user asks for it. For any other request, hand the user the template path,
   `intent.md` in this reference directory, and stop there **unless** the user
   wants to describe the change now; if they do, run the short interview.
2. **Interview.** Here, run step 3's restate-and-confirm as a short interview
   instead: ask what the problem is, who it hurts, and what they will be able
   to do when it is done.
3. **Follow the writing rules.** Apply the intent-writing rules in
   `confirm-intent.md`. Keep the prose short — an engineering intent normally
   needs a few lines, plus the flow and the expected file list, and writing it
   by hand beats interviewing. `## Open questions` must be non-empty — the
   checker requires the section to have content, so with nothing open write
   exactly `- none` under the heading rather than leaving it blank.
4. **Write the file.** Using those rules, write the file yourself from the
   user's answers. The user never hand-writes the file. `<change-id>` is
   `<start-date YYYY-MM-DD>-<title-in-kebab-case>`.
