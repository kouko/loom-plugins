#!/usr/bin/env bash
# test-git-memory-raw-footer-mandate.sh
#
# Pins the generic non-Loom raw-trailer-footer mandate: a memory-worthy PR body MUST end
# with a blank-line-separated raw trailer block (Decision:/Learning:/
# Gotcha:, unbolded) as the ABSOLUTE LAST block — placed after even the
# "🤖 Generated with" footer. Live-found in #575: any non-trailer line
# after the block empties `%(trailers)` under this repo's squash mode
# (squash_merge_commit_message = PR_BODY, so the PR body becomes the
# squash commit message verbatim).
#
# Loom PR context is instead owned by Ship: git-memory contributes rationale
# without adding a competing Memory/raw-footer lifecycle or executable gate.
#
# Assertions scope to measured neighborhoods around each claim's anchor
# string, per docs/loom/memory/grep-tests-scope-to-measured-neighborhood.md
# — a whole-file substring presence check goes false-green when a generic
# phrase pre-exists elsewhere in the file. Check 3 below is a deliberate
# WHOLE-FILE exception: the phrase "is the supported path" must be
# eradicated everywhere in SKILL.md and non-loom-pr.md, not just near the hatch.
#
# Usage:
#   bash loom-workflow/tests/test-git-memory-raw-footer-mandate.sh

set -u

DEV_WORKFLOW_DIR="$(cd "$(dirname "$0")/.." && pwd)"
COMPOSE_PR_MD="$DEV_WORKFLOW_DIR/skills/git-memory/protocols/compose-pr.md"
NON_LOOM_MD="$DEV_WORKFLOW_DIR/skills/git-memory/protocols/non-loom-pr.md"
SKILL_MD="$DEV_WORKFLOW_DIR/skills/git-memory/SKILL.md"

PASS_COUNT=0
FAIL_COUNT=0
pass() { echo "PASS — $1"; PASS_COUNT=$((PASS_COUNT + 1)); }
fail() { echo "FAIL — $1"; FAIL_COUNT=$((FAIL_COUNT + 1)); }

# Extract N lines starting at the line matching anchor $1 (fixed-string),
# joined into one space-separated string so a markdown line-wrap can't
# split a phrase in a way that hides it from a substring check.
window_after() {
  local anchor="$1" n="$2" file="$3"
  local start
  start="$(grep -Fn "$anchor" "$file" | head -1 | cut -d: -f1)"
  if [ -z "$start" ]; then
    echo ""
    return
  fi
  sed -n "${start},$((start + n))p" "$file" | tr '\n' ' '
}

# -------------------------------------------------------------------------
# Check 1 — non-loom-pr.md's placement-rule neighborhood requires the raw
# trailer footer as the absolute last block, after even the 🤖 footer, blank-line-separated.

WIN1="$(window_after "## Non-Loom placement and anchoring" 60 "$NON_LOOM_MD")"
if [ -z "$WIN1" ]; then
  fail "anchor '## Non-Loom placement and anchoring' not found in non-loom-pr.md"
elif ! echo "$WIN1" | grep -qF "raw trailer block"; then
  fail "non-loom-pr.md placement neighborhood missing 'raw trailer block'"
elif ! echo "$WIN1" | grep -qF "absolute last block"; then
  fail "non-loom-pr.md placement neighborhood missing 'absolute last block'"
elif ! echo "$WIN1" | grep -qF "after even the"; then
  fail "non-loom-pr.md placement neighborhood missing 'after even the' (footer ordering)"
elif ! echo "$WIN1" | grep -qF "blank-line-separated"; then
  fail "non-loom-pr.md placement neighborhood missing 'blank-line-separated'"
elif ! echo "$WIN1" | grep -qF "%(trailers)"; then
  fail "non-loom-pr.md placement neighborhood missing '%(trailers)' mechanism reference"
else
  pass "non-loom-pr.md placement neighborhood pins the non-Loom raw-trailer-footer mandate"
fi

# -------------------------------------------------------------------------
# Check 2 — non-loom-pr.md includes a worked before/after example showing
# a non-trailer line after the block emptying %(trailers) vs. the correct
# absolute-last-block form.

WIN2="$(window_after "## Non-Loom placement and anchoring" 90 "$NON_LOOM_MD")"
if [ -z "$WIN2" ]; then
  fail "anchor '## Non-Loom placement and anchoring' not found in non-loom-pr.md (check 2)"
elif ! echo "$WIN2" | grep -qiF "Worked example"; then
  fail "non-loom-pr.md placement neighborhood missing a 'Worked example' heading"
elif ! echo "$WIN2" | grep -qiF "parses empty"; then
  fail "non-loom-pr.md placement neighborhood missing the 'parses empty' broken-case label"
elif ! echo "$WIN2" | grep -qiF "true last block"; then
  fail "non-loom-pr.md placement neighborhood missing the 'true last block' correct-case label"
else
  pass "non-loom-pr.md placement neighborhood includes a worked before/after example"
fi

# -------------------------------------------------------------------------
# Check 3 — Loom PR context belongs to Ship, while generic non-Loom callers
# retain their two carriers and capture verification. The removed executable
# finishing gate must not return.

WIN3="$(window_after "## Step 1" 15 "$COMPOSE_PR_MD")"
MERGE="$(window_after "## Merge and capture verification" 18 "$NON_LOOM_MD")"
if [ -z "$WIN3" ]; then
  fail "anchor '## Step 1' not found in compose-pr.md"
elif ! echo "$WIN3" | grep -qF "the caller owns the body schema and publication consent"; then
  fail "compose-pr.md does not assign the Loom PR schema and consent to its caller"
elif ! echo "$WIN3" | grep -qF 'never add `## Memory`, a second footer contract, or another confirmation'; then
  fail "compose-pr.md does not forbid the competing Loom PR memory lifecycle"
elif ! echo "$MERGE" | grep -qF "For a non-Loom PR using the generic carriers"; then
  fail "non-loom-pr.md no longer preserves generic non-Loom capture verification"
elif ! echo "$MERGE" | grep -qF "does not create a Loom lifecycle gate"; then
  fail "non-loom-pr.md does not disclaim a Loom capture-verification lifecycle"
elif grep -qF 'This verification is **enforced as an executable gate by' "$SKILL_MD" "$NON_LOOM_MD"; then
  fail "git-memory revived the removed executable finishing gate"
else
  pass "git-memory keeps Loom PR context Ship-owned and non-Loom carriers generic"
fi

# -------------------------------------------------------------------------
# Check 4 — WHOLE-FILE absence assertion: "is the supported path" must be
# eradicated everywhere in SKILL.md and non-loom-pr.md (🔴 finding from Task 1's
# code-quality-reviewer verdict — it contradicts the O4 top-of-file
# carrier-hierarchy doctrine). The phrase can wrap across a markdown line
# break, so join the whole file into one space-separated string before
# the substring check (a raw per-line grep misses the wrapped case).

SKILL_JOINED="$(cat "$SKILL_MD" "$NON_LOOM_MD" | tr '\n' ' ')"
if echo "$SKILL_JOINED" | grep -qF "is the supported path"; then
  fail "'is the supported path' still present somewhere in SKILL.md or non-loom-pr.md"
else
  pass "'is the supported path' absent from the whole of SKILL.md and non-loom-pr.md"
fi

# -------------------------------------------------------------------------
# Check 5 — the "Squash-merge caveat" neighborhood in non-loom-pr.md must
# frame the O2 mandate's raw trailer footer as BEST-EFFORT, not a guarantee — live-refuted on PR #576
# (squash-merged main): GitHub's own merge-commit-message UI appended a
# `---------` divider + `Co-authored-by:` block after the PR body's raw
# trailer footer and hard-wrapped long trailer lines, so `%(trailers)`
# did not reliably parse the body's own keys even though the PR body
# itself ended with the mandated footer correctly. Window scoped after
# the "Squash-merge caveat" anchor so it spans the caveat blockquote
# and the paragraphs below it.

WIN5="$(window_after "Squash-merge caveat" 26 "$NON_LOOM_MD")"
if [ -z "$WIN5" ]; then
  fail "anchor 'Squash-merge caveat' not found in non-loom-pr.md"
elif ! echo "$WIN5" | grep -qF "best-effort"; then
  fail "non-loom-pr.md caveat neighborhood missing 'best-effort' framing for the O2 mandate escape"
elif ! echo "$WIN5" | grep -qF "PR #576"; then
  fail "non-loom-pr.md caveat neighborhood missing the PR #576 live-finding citation"
elif ! echo "$WIN5" | grep -qF "Co-authored-by"; then
  fail "non-loom-pr.md caveat neighborhood missing the GitHub-UI Co-authored-by append behavior"
elif ! echo "$WIN5" | grep -qF "guaranteed floor"; then
  fail "non-loom-pr.md caveat neighborhood missing the grep-level 'guaranteed floor' framing"
elif echo "$WIN5" | grep -qF "parses correctly even on squash"; then
  fail "non-loom-pr.md caveat neighborhood still asserts the refuted squash-main parse-guarantee phrase"
else
  pass "non-loom-pr.md caveat neighborhood reframes the O2 mandate escape as best-effort (PR #576 live finding)"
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
