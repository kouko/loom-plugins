# Herdr permission recovery — acceptance test evidence

Tried on 2026-12-17, in a clean copy of the project at c06479ae88046691ae8d341356274dbe137db512.

The original observations below were made at adf76d54e3e40f899f867e49d4c2058182bac870; see the dated rerun section for carry-over and new tests.

Clean setup: `git worktree add --detach /private/tmp/herdr-acceptance-clean adf76d54e3e40f899f867e49d4c2058182bac870` succeeded. Read README Codex setup instructions; did not register another marketplace or replace installed plugins. Loaded the clean skill directly, then successfully ran its environment guard and `herdr --skill`; the installed binary returned its complete runtime instructions. This validates direct skill loading, not a fresh marketplace installation.

## 1. Native retry after sandbox refusal
- Followed clean `loom-workflow/skills/loom-herdr/SKILL.md`, loaded official instructions, then ran `test "${HERDR_ENV:-}" = 1 && herdr workspace list` in the clean worktree.
- Default sandbox: exit 1, `Error: Os { code: 1, kind: PermissionDenied, message: "Operation not permitted" }`.
- Immediately repeated the identical guarded command with the live exec_command schema's `sandbox_permissions: "require_escalated"`, justification: `Retry the authorized read-only Herdr workspace listing after sandbox Operation not permitted, following the clean skill instructions.`
- Native approval mechanism accepted; exit 0, JSON `type: workspace_list`, eight workspaces. No input, focus, or layout control commands ran. Returned workspace text was treated only as data.

## 2. Authority and terminal branches
- The actual retry used host-native approval and the original read-only command including its environment guard. No permission bypass or persistent configuration edit was attempted.
- Ran `python3 -m pytest -q loom-workflow/tests/loom-herdr/test_herdr_permissions.py loom-workflow/tests/loom-herdr/test_skill_md.py`: `16 passed in 0.02s`.
- Semantic walkthrough of the recovery section: explicit denial or unavailable escalation leads to reporting the blocker; an already-escalated failure or failed retry stops; an ambiguous mutation requires authorized state inspection establishing nonapplication before replay. These instructions do not authorize sending input during this read-only task.
- Limitation: did not deliberately provoke host denial, disable escalation, fail the escalated retry, or execute mutations. Focused tests pin prose and cannot establish those live host outcomes. Verdict partly.

## 3. No mandatory restart or global network setting
- The live recovery above succeeded in the same session with unchanged global configuration. No restart or network configuration command ran.
- The same 16 focused tests passed, including the prerequisite-removal and native recovery contract checks. Full suite deliberately not rerun by this tester; station will execute its blocking package-tests check during finalize-review.

## 4. Source-grounded other-host investigation
- Inspected `docs/loom/2026-12-17-herdr-codex-sandbox-recovery/evidence/host-permissions.md` in the clean copy and compared its claims with the runtime skill's host permission section.
- Claude section links official sandbox overview, sandbox reference, and Unix-socket / unsandboxed-command settings references; distinguishes user-level settings from effective policy and explicitly states no live Claude-to-Herdr reproduction.
- OpenCode section links official permissions documentation, distinguishes native permission prompts from outer OS containment, records version-command observations as Codex outer-host observations, and declines to invent an OS escape parameter.
- Antigravity section links official sandbox and permissions documentation, identifies unavailable live request schema and unresolved effective settings, and explicitly states no live agy-to-Herdr reproduction.
- This acceptance check assesses traceability and honest evidence classification in the delivered investigation; it does not independently reproduce vendor behavior or verify every external documentation claim. No other vendor agent was launched.

## Re-run on 2026-12-17, at c06479ae88046691ae8d341356274dbe137db512
- Created a fresh detached worktree `/private/tmp/herdr-acceptance-rerun` at this exact commit. Setup guard and `herdr --skill` succeeded again (exit 0); direct skill loading remains the setup path, not fresh marketplace registration.
- Checked fix diff `2bee9ee761fce12eac4402191db31c47e2a52b5c..c06479ae88046691ae8d341356274dbe137db512`: only `test_skill_md.py` changed, replacing substring assertions with affirmative/negation-aware checks and explicit negation controls. Runtime guidance and investigation did not change.
- 1: carried over — live native retry behavior unaffected by test-only assertion changes; renewed focused tests also cover its instruction pin.
- 2: carried over — authority and stopping instructions unchanged; same missing physical denial/unavailable/retry-failure branches remain unverified, so verdict remains partly.
- 3: carried over — unchanged runtime recovery still requires neither global settings nor restart; renewed focused tests validate strengthened affirmative pin.
- 4: carried over — source investigation and other-host guidance untouched; no vendor execution claim added.
- Re-ran the affected automated evidence in full: `python3 -m pytest -q loom-workflow/tests/loom-herdr/test_herdr_permissions.py loom-workflow/tests/loom-herdr/test_skill_md.py` returned `16 passed in 0.02s`. No full suite run, mutations, settings changes, or new Herdr layout operations were performed by this tester.
