# Product principles — loom (loom-plugins)
ratified-by: kouko 2026-09-05; Fixed-choices plugin clause amended (three plugins to four, loom-memory independent) by kouko 2026-09-11; reverted (four plugins back to three, loom-memory retired into loom-workflow) by kouko 2026-09-11; reviewer-floor clause amended by kouko 2026-09-12; hosts clause amended (Antigravity CLI added) by kouko 2026-09-14; non-negotiable 2 user-skipped-steps amendment ratified by kouko 2026-09-15; non-negotiable 2 plain-words-skip amendment by kouko 2026-09-22; non-negotiable 2 narrow-delta-skip amendment by kouko 2026-09-23; blind run renamed to independent acceptance testing by kouko 2026-09-23; Fixed-choices plugin clause amended (dependency by skill name, template copies) by kouko 2026-09-29; hosts clause amended (OpenCode v2 added) by kouko 2026-09-29; Fixed-choices plugin clause amended (standalone tool plugins allowed beside the three loom plugins) by kouko 2026-12-04; non-negotiable 2 mechanical-acceptance omission removed by kouko 2026-12-28

## Who
People who describe what they want in plain words and have only basic software-engineering knowledge, working alone or in a small team, on Claude Code, Codex CLI, Antigravity CLI or OpenCode v2. They cannot judge the quality of a spec, a plan, or a diff.

## Non-negotiables (ordered)
1. The user answers only three kinds of questions — what do you want, does it react the way you expect, is it done — plus consequence-form choices for one-way doors; never a question that requires reading code.
2. Quality comes from machines, not from the user's sign-off: a mechanically computed reviewer floor — one reviewer only when the checker proves the whole change is narrow and low-risk, and two reviewers for every other or undecidable change — plus independent acceptance testing by someone who did not write it, and an adversarial pass; every incident becomes a permanent eval. A step falls outside this guarantee in two cases, and only these two: the user skips it by plain instruction, and the checker proves from the branch's committed delta that the change is narrow, which is stricter than the computation that sets the reviewer floor: the delta must also carry no file anything executes and remove no test, in which case the spec, plan, acceptance-test and adversarial steps are skipped with no one asked. Every skip of either kind must be disclosed on the pull request, and the attestation-level verification status there is recomputed rather than claimed.
3. Every gate recomputes facts from the repository; no gate trusts a claim written by the agent it checks.
4. Any new mechanism must arrive with a regression eval and must not raise the net mechanism count without a declared budget exception.
5. The user's existing data is never rewritten, deleted, or sent off the machine without being asked first, even when there is only one way to do the job.

## Won't do
- Ask the user to review specs, plans, or diffs for quality.
- Require a second model vendor; it is the user's standing choice, suggested at most once per change.
- Add prose-only gates; a rule that must block lives in the checker.

## Failure we must avoid
Work that passes every gate while its quality is insufficient and the user cannot see that it is — the user says "OK" to an acceptance test report that hides the problem.

## Fixed choices
- Three plugins with one-way dependency on loom-code: the others hand off to its stations by skill name and never read or run a file inside it at runtime; templates they fill are byte-identical copies kept equal by a repository test. (Briefly four, 2026-09-05 to 2026-09-11, while `loom-memory` shipped as its own independent plugin; retired back into loom-workflow the same day the fourth-plugin wording was ratified.) A standalone tool plugin that is not a loom station or workflow tool — it depends on no loom plugin and no loom plugin depends on it, such as a single-host Claude Code mod — may live in this repository beside the three and is outside this clause. (Amended by kouko 2026-12-04.)
- Host-installed plugin hooks (Claude Code, Codex, Antigravity CLI and OpenCode v2), plus explicitly installed repository-scoped static native Git protection. Never install globally, overwrite foreign hooks, or change server protection without explicit consent. Native hooks cover ordinary operations, not every history operation; server PR/check rules remain the remote enforcement boundary. (Git-hook clause amended by kouko 2026-11-09.)
- Hard cutover: pre-1.0 artifacts are archived in place, never converted.
