#!/usr/bin/env bash
# test-git-memory-carrier-doctrine.sh
#
# Pins the O4 carrier-hierarchy doctrine in loom-workflow/skills/git-memory/
# SKILL.md: the repo's committed memory store (docs/loom/memory/) is the
# authoritative durable carrier; commit trailers are commit-bound capture —
# best-effort, secondary, never the retrieval path a durable lesson depends
# on (PR #574 incident: pre-push --verify passed, squash landed the trailer
# un-retrievable; CommitDistill arXiv:2605.18284 measured git log --grep
# retrieval at 0.083 vs a distilled file layer at 0.750). Guards against
# regressing to the old framing that treated git artifacts themselves as
# the durable carrier, and "git log --grep is the supported [durable]
# path".
#
# The presence assertion scopes to the section that holds the claim, per
# docs/loom/memory/grep-tests-scope-to-measured-neighborhood.md
# — a whole-file substring presence check goes false-green when a generic
# phrase pre-exists elsewhere in the file. Absence assertions read the whole
# file, so moving a retired phrase to another section cannot hide it.
#
# Usage:
#   bash loom-workflow/tests/test-git-memory-carrier-doctrine.sh

set -u

SKILL_MD="$(cd "$(dirname "$0")/.." && pwd)/skills/git-memory/SKILL.md"
NON_LOOM_MD="$(dirname "$SKILL_MD")/protocols/non-loom-pr.md"
DEV_WORKFLOW_DIR="$(cd "$(dirname "$0")/.." && pwd)"

PASS_COUNT=0
FAIL_COUNT=0
pass() { echo "PASS — $1"; PASS_COUNT=$((PASS_COUNT + 1)); }
fail() { echo "FAIL — $1"; FAIL_COUNT=$((FAIL_COUNT + 1)); }

source "$(dirname "$0")/section_after.sh" \
  || { echo "FAIL — cannot load section_after.sh"; exit 1; }

# -------------------------------------------------------------------------
# Check 1 — pinned carrier-hierarchy sentence present near the top of the
# file, before its first "## " section (transcribed VERBATIM per the plan's
# ## Notes pinned wording).

TOP="$(sed '/^## /,$d' "$SKILL_MD" | tr '\n' ' ')"
if echo "$TOP" | grep -qF "the authoritative carrier" \
  && echo "$TOP" | grep -qF "commit-bound capture: best-effort, secondary" \
  && echo "$TOP" | grep -qF "never the retrieval path"; then
  pass "pinned carrier-hierarchy sentence present near top of SKILL.md"
else
  fail "pinned carrier-hierarchy sentence missing near top of SKILL.md"
fi

# -------------------------------------------------------------------------
# Check 2 — "durable substrate" fully eradicated from SKILL.md

if grep -qi "durable substrate" "$SKILL_MD"; then
  fail "'durable substrate' still present in SKILL.md"
else
  pass "'durable substrate' absent from SKILL.md"
fi

# -------------------------------------------------------------------------
# Check 3 — "durable substrate" fully eradicated plugin-wide (the
# plugin-wide sweep acceptance from the plan). Excludes this test file
# itself, which legitimately carries the phrase as the string it asserts
# the absence of — that's the test, not a contradicting doctrine claim.

if grep -ril "durable substrate" "$DEV_WORKFLOW_DIR" 2>/dev/null \
  | grep -v "/tests/test-git-memory-carrier-doctrine.sh$" | grep -q .; then
  fail "'durable substrate' still present somewhere in loom-workflow/"
else
  pass "'durable substrate' absent from the whole loom-workflow plugin (excl. this test)"
fi

# -------------------------------------------------------------------------
# Check 4 — non-loom-pr.md still has its squash caveat and nowhere frames
# git log --grep / trailers as the reliable or durable retrieval path

NON_LOOM_JOINED="$(tr '\n' ' ' < "$NON_LOOM_MD")"
if [ -z "$(section_after "## Squash-merge caveat" "$NON_LOOM_MD")" ]; then
  fail "anchor '## Squash-merge caveat' not found in non-loom-pr.md"
elif echo "$NON_LOOM_JOINED" | grep -qF "Reliable retrieval"; then
  fail "non-loom-pr.md still labels a path 'Reliable retrieval' (durable framing survives)"
elif echo "$NON_LOOM_JOINED" | grep -qF "durable carrier"; then
  fail "non-loom-pr.md still calls commit-bound capture 'a durable carrier'"
else
  pass "non-loom-pr.md no longer frames grep/trailers as durable"
fi

# -------------------------------------------------------------------------
# Check 5 — SKILL.md still has its last-checkpoint note and nowhere calls the
# two squash capture locations "durable carriers"

if [ -z "$(section_after "last checkpoint before the" "$SKILL_MD")" ]; then
  fail "anchor 'last checkpoint before the' not found in SKILL.md"
elif tr '\n' ' ' < "$SKILL_MD" | grep -qF "durable carriers"; then
  fail "SKILL.md still calls squash capture locations 'durable carriers'"
else
  pass "SKILL.md no longer claims 'durable carriers'"
fi

# -------------------------------------------------------------------------
# Summary

echo ""
echo "================================================================"
echo "Summary: ${PASS_COUNT} PASS / ${FAIL_COUNT} FAIL"
echo "================================================================"

if [ "${FAIL_COUNT}" -gt 0 ]; then
  exit 1
fi
exit 0
