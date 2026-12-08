# Protected trunk synchronization — plan
intent: 2026-12-08-main-fast-forward-sync@b4bc9af89
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/loom_checker/command_handlers/push.py::_git_on_main` refuses every merge on main/master without inspecting merge arguments.
- Reverse: `loom-code/tests/test_main_branch_hook.py::_hook` drives the shared public hook through a subprocess.
- Error: `loom-code/scripts/loom_checker/command_handlers/push.py::cmd_push` returns exit 2 and the existing protected-branch refusal.
- Data: `loom-code/scripts/loom_checker/command_handlers/land.py::sync_trunk` uses explicit fast-forward merging from origin trunk.
- Boundary: `loom-code/tests/test_main_branch_hook.py` covers effective directories, branch transitions, protected destinations, opt-out, and unsupported wrappers.

## Task DAG
### Wave 1
**W1-01 Permit corresponding remote-trunk fast-forward synchronization** after: none acceptance: 1, 2, 3, 4, 5
- Files: loom-code/scripts/loom_checker/command_handlers/push.py (entry cmd_push), loom-code/tests/test_main_branch_hook.py, loom-code/tests/test_agy_adapter.py, loom-code/tests/test_opencode_loader.py
- Test: A1 positive: remote-sync; negative: feature-source. A2 positive: protected-mutations; boundary: unsafe-options. A3 positive: preserved-files; negative: divergent-history. A4 positive: effective-checkout-adapters; negative: ambiguous-source. A5 positive: feature-and-optout; boundary: existing-refusals.
- Risk: agent-decided — require explicit ff-only, one unambiguous corresponding remote trunk, and stable metadata context. Reject assignments/redirections and earlier commands beyond cd; W3 removes the interim fetch authorization. Preserve tests and delegate history/worktree obstruction checks to Git.

### Wave 2
**W2-01 Synchronize protection documentation and release metadata** after: W1-01 acceptance: 1, 2, 4, 5
- Files: loom-code/scripts/loom_checker.py, loom-code/README*.md, README.md, loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py, loom-code/hooks/agy_adapter.py (header only), derived manifests
- Test: A1 positive: release-sync; negative: stale-version. A2 positive: protection-contract; negative: overbroad-exception. A4 positive: shared-entry; boundary: adapter-contract. A5 positive: unchanged-optout; boundary: release-pin.
- Risk: agent-decided — retain existing parser and shared host entry; change no land cleanup policy. Bump minor for protection guidance, add CHANGELOG section, update README versions and pin, derive manifests with sync_codex_manifests.py.

### Wave 3
**W3-01 Remove trusted fetch-prefix capability** after: W2-01 acceptance: 1, 2, 4
- Files: loom-code/scripts/loom_checker/command_handlers/push.py (entry cmd_push), loom-code/tests/test_main_branch_hook.py, loom-code/scripts/loom_checker.py, loom-code/README*.md, loom-code/CHANGELOG.md
- Test: A1 positive: standalone-after-fetch; negative: combined-fetch. A2 positive: fetched-shadow-rejection; boundary: qualified-source. A4 positive: cd-C-sync; negative: invalidated-prefix.
- Risk: agent-decided — remove newly introduced fetch-prefix authorization; separate fetch and merge calls expose actual refs before validation. Research 01-post-fetch-reference-identity.md records C2, alternatives, preserved W1 retry count and terminal-digest continuity.

## Simplicity check
- Remove the trusted-fetch helper and perform fetch separately after C2 research — taken

## Questions asked
① — what — 這是否符合你要的範圍？

## Risks
1. agent-decided — origin/main is allowed only when it resolves unambiguously to the corresponding remote tracking ref; tags, revisions, extra sources, and conflicting merge options must not broaden the exception.
2. agent-decided — Git remains responsible for stopping divergent history and obstructing local changes; permit the command without modifying files in the hook.
3. user-decided — kouko confirmed the scope and automatic non-forced push plus Ready PR on 2026-12-08; merge remains separate.
4. agent-decided — retain the dedicated main-pull-block worktree and rename its branch to fix/2026-12-08-main-fast-forward-sync for canonical publication and cleanup identification; it was clean before the intent draft.
5. agent-decided — inherited configuration can override synchronization semantics. Refuse nonempty branch.<trunk>.mergeoptions; require --no-autostash for enabled merge.autostash with tracked/index changes. Clean or untracked-only work retains the original command. Fixes A1-A3 without another options parser or hook mutation.
6. agent-decided — pre-execution context can become stale. Invalidate synchronization after assignments, redirections or prior commands beyond recognized cd. W3 supersedes interim fetch authorization: fetch separately, then validate actual refs. No shell side-effect simulation; feature operations and opt-out remain unchanged.
