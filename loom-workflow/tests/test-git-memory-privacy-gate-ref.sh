#!/usr/bin/env bash
# test-git-memory-privacy-gate-ref.sh
#
# Pins that git-memory SKILL.md's "Secrets or sensitive context" bullet
# points at the operational privacy gate (backed by scripts/privacy-scan.py + the
# privacy-judge-spec.md fresh-context judge, fail-closed) rather than
# making a bare declarative "the skill refuses to embed secrets" claim
# with no named enforcement mechanism.
#
# Assertion scopes to the text from the bullet's anchor string to the next
# heading, per
# docs/loom/memory/grep-tests-scope-to-measured-neighborhood.md — a
# whole-file substring check would go false-green if these terms
# happened to exist elsewhere in the file with no connection to this
# bullet.
#
# Usage:
#   bash loom-workflow/tests/test-git-memory-privacy-gate-ref.sh

set -u

DEV_WORKFLOW_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SKILL_MD="$DEV_WORKFLOW_DIR/skills/git-memory/SKILL.md"

PASS_COUNT=0
FAIL_COUNT=0
pass() { echo "PASS — $1"; PASS_COUNT=$((PASS_COUNT + 1)); }
fail() { echo "FAIL — $1"; FAIL_COUNT=$((FAIL_COUNT + 1)); }

source "$(dirname "$0")/section_after.sh" \
  || { echo "FAIL — cannot load section_after.sh"; exit 1; }

# -------------------------------------------------------------------------
# Check 1 — the "Secrets or sensitive context" bullet neighborhood names
# the operational privacy gate: the privacy-scan.py deterministic layer,
# the privacy-judge-spec.md judge, and fail-closed semantics — not just a
# bare "the skill refuses" assertion.

# The anchor opens a paragraph, so this reads that paragraph and the procedure
# table below it, and stops before "## Privacy gate", which repeats the terms.
WIN1="$(section_after "Secrets or sensitive context" "$SKILL_MD")"
if [ -z "$WIN1" ]; then
  fail "anchor 'Secrets or sensitive context' not found in SKILL.md"
elif ! echo "$WIN1" | grep -qiF "privacy gate"; then
  fail "SKILL.md secrets bullet neighborhood missing 'privacy gate' reference"
elif ! echo "$WIN1" | grep -qF "privacy-scan.py"; then
  fail "SKILL.md secrets bullet neighborhood missing 'privacy-scan.py' mechanism reference"
elif ! echo "$WIN1" | grep -qF "privacy-judge-spec.md"; then
  fail "SKILL.md secrets bullet neighborhood missing 'privacy-judge-spec.md' judge reference"
elif ! echo "$WIN1" | grep -qiF "fail-closed"; then
  fail "SKILL.md secrets bullet neighborhood missing 'fail-closed' semantics"
else
  pass "SKILL.md secrets bullet neighborhood references the operational privacy gate"
fi

# -------------------------------------------------------------------------
# Check 2 — the bullet must not rest on the bare declarative claim alone;
# it must point at a real carrier in the adjacent procedure table.

route='\| [^|]+ \| [^|]+ \| \[[^]]+\]\((protocols/[a-zA-Z0-9_-]+\.md)\) \|'
if [[ "$WIN1" =~ $route ]] &&
   [[ -f "$DEV_WORKFLOW_DIR/skills/git-memory/${BASH_REMATCH[1]}" ]]; then
  pass "SKILL.md secrets bullet neighborhood points at the compose-protocol privacy gate carrier"
else
  fail "SKILL.md secrets bullet neighborhood lacks a live procedure link"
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
