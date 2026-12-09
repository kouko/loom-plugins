---
title: "Preserving remote-trunk identity after fetch"
type: loom-research
status: concluded
created: 2026-12-08
updated: 2026-12-08
change: 2026-12-08-main-fast-forward-sync
tags:
  - loom/research
---

# Preserving remote-trunk identity after fetch

## Question and scope

Round 2 finding C2 asks whether the newly introduced trusted-fetch prefix can
preserve the identity of a later remote-trunk merge source. Required evidence:
reproduce a newly fetched shadow tag and compare short versus qualified sources;
choose a smaller policy that retains agent-driven synchronization and A1–A5.

## Method and rationale

Inspect the current walker and Git's official fetch/ref-resolution contracts,
then use two disposable local clones under identical configuration. This small
comparison directly tests the missing transition; no broad survey is needed.
No user repository, installed plugin, network service or existing Git config is changed.

## Findings

At b68beca5, both fetch-plus-merge spellings passed preflight. A later fetch
introduced tag `origin/main` pointing to a feature descendant. The short source
then advanced main to feature history; the fully qualified source retained main.
This confirms C2 and withdraws the prior assumption that standard branch mapping
alone makes a preceding fetch safe for short-name resolution.

## Evidence

- Source inspected: `loom-code/scripts/loom_checker/command_handlers/push.py`,
  `_protect_main`, `_standard_fetch` and `_remote_trunk_sync` at b68beca5.
- [Git fetch DESCRIPTION](https://git-scm.com/docs/git-fetch): default fetching
  follows tags pointing into fetched histories; branch mapping does not disable it.
- [Git revision names](https://git-scm.com/docs/git-rev-parse): exact references
  precede expanded candidates, and tags precede remote-tracking short names.
- Command: `python3 /private/tmp/main-sync-fetch-relook.py`, Git 2.54.0
  (Apple Git-157), global/system configuration disabled in disposable fixtures.
  Both clients cloned main before the remote added feature and tag `origin/main`.
  Both preflight exits were 0. After real fetch and merge, short source had
  `head_is_feature=true`, `head_is_main=false`, and ambiguity warnings; qualified
  source had `head_is_feature=false`, `head_is_main=true`, with no warning.
  Both had `shadow_tag_fetched=true`. The experiment exited 0.

## Decision impact

Agent-decided: remove the trusted-fetch prefix capability. Fetch and merge run
in separate tool calls, so the merge's existing ambiguity check sees fetched
refs. The standalone original short merge remains supported when unambiguous;
qualified source remains available when a short name is shadowed.

Alternatives: retaining pre-fetch validation of short names fails A2; requiring
qualified sources after fetch adds state and retains a special prefix mechanism;
remote tag preflight or command rewriting adds network work or host-specific
execution. Removing the fetch prefix is smaller and preserves automatic local
synchronization at the cost of a separate fetch call. No new command or setting
is introduced, and neither hooks nor user configuration are bypassed.

## Task continuity and limits

W1's two completed fix redispatches remain exhausted; they are not reset.
W3 removes the separate `_standard_fetch` capability introduced by the C1 fix,
because C2 establishes its new transition obligation: pre-fetch metadata cannot
authorize post-fetch name resolution. This is not another attempt to recognize
assignment or arbitrary-command mutations. The Review episode stays at two
digests; the resulting removal is its third and terminal digest.

The experiment proves only these local Git conditions, not a security boundary
against arbitrary scripts, aliases, concurrent metadata writers or Git hooks.
Those remain outside the existing guard's scope. Permanent regression and clean
acceptance execution remain Build and Closing Review responsibilities.
