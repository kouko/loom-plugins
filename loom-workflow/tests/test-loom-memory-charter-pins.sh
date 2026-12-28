#!/usr/bin/env bash
# test-loom-memory-charter-pins.sh
#
# Pins the O4b carrier-hierarchy doctrine in docs/loom/memory/README.md
# (the loom memory charter): anchored at the jurisdiction table, the charter
# must carry the same pinned hierarchy sentence as git-memory SKILL.md
# (loom-workflow/tests/test-git-memory-carrier-doctrine.sh) — the committed
# file store is the authoritative durable carrier; commit trailers
# ("Decision bound to a commit -> git-memory trailers" row) are commit-bound
# capture, best-effort/secondary, never the retrieval path a durable lesson
# depends on. Without this, the charter's jurisdiction row reads as if
# trailers were a durable home, contradicting git-memory's own doctrine.
#
# Assertions scope to the section that holds each pinned sentence, per
# docs/loom/memory/grep-tests-scope-to-measured-neighborhood.md — a
# whole-file substring presence check goes false-green when a generic
# phrase pre-exists elsewhere in the file (e.g. this README's intro already
# says "this folder is the durable truth").
#
# Usage:
#   bash loom-workflow/tests/test-loom-memory-charter-pins.sh

set -u

REPO_ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
README="${REPO_ROOT}/docs/loom/memory/README.md"

PASS_COUNT=0
FAIL_COUNT=0
pass() { echo "PASS — $1"; PASS_COUNT=$((PASS_COUNT + 1)); }
fail() { echo "FAIL — $1"; FAIL_COUNT=$((FAIL_COUNT + 1)); }

source "$(dirname "$0")/section_after.sh" \
  || { echo "FAIL — cannot load section_after.sh"; exit 1; }

# -------------------------------------------------------------------------
# Check 1 — pinned carrier-hierarchy sentence present in the neighborhood
# of the jurisdiction table (transcribed VERBATIM per the plan's ## Notes
# pinned wording — same pin git-memory SKILL.md carries).

WIN1="$(section_after "## Charter — jurisdiction" "$README")"
if [ -z "$WIN1" ]; then
  fail "anchor '## Charter — jurisdiction' not found in README.md"
elif echo "$WIN1" | grep -qF "the authoritative carrier" \
  && echo "$WIN1" | grep -qF "commit-bound capture: best-effort, secondary" \
  && echo "$WIN1" | grep -qF "never the retrieval path"; then
  pass "pinned carrier-hierarchy sentence present near jurisdiction table"
else
  fail "pinned carrier-hierarchy sentence missing near jurisdiction table"
fi

# -------------------------------------------------------------------------
# Check 2 — pinned contradiction-check sentence present in the neighborhood
# of the "## When to record" section (transcribed VERBATIM per the plan's
# ## Notes pinned wording — same pin loom-memory SKILL.md record step 2
# carries).

WIN2="$(section_after "## When to record" "$README")"
if [ -z "$WIN2" ]; then
  fail "anchor '## When to record' not found in README.md"
elif echo "$WIN2" | grep -qF "grep the store for entries the new fact contradicts" \
  && echo "$WIN2" | grep -qF "update or replace that entry" \
  && echo "$WIN2" | grep -qF "never add a contradicting sibling"; then
  pass "pinned contradiction-check sentence present near When-to-record section"
else
  fail "pinned contradiction-check sentence missing near When-to-record section"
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
