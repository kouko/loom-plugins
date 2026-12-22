#!/usr/bin/env bash
#
# memory-grep.sh — check whether a commit message carries git-memory.
#
# Needs only git and grep. Run with --help for the modes and exit codes.

set -euo pipefail

REPO='.'
VERIFY_MODE=0
VERIFY_REF=''
VERIFY_MERGED_MODE=0
VERIFY_MERGED_REF=''
VERIFY_STRICT_MODE=0
VERIFY_STRICT_REF=''

# Related: and Supersedes: are links, not memory, so they do not count.
VERIFY_KEYS_REGEX='^(Decision|Learning|Gotcha):'
MEMORY_HEADING_REGEX='^## Memory[[:space:]]*$'

usage() {
  cat <<'EOF'
memory-grep.sh — check whether a commit message carries git-memory

Usage:
  memory-grep.sh --verify <ref> [--repo=<path>]
  memory-grep.sh --verify-merged <ref> [--repo=<path>]
  memory-grep.sh --verify-strict <ref> [--repo=<path>]

Options:
  --repo=<path>      working tree path (default: current dir)
  --verify <ref>     a Decision:/Learning:/Gotcha: line exists anywhere in
                     the message (text match, so it survives a squash)
  --verify-merged <ref>
                     post-merge check: fails when a title-only commit ends
                     in "(#N)" (the PR body was dropped), or when a
                     `## Memory` heading has no memory key in the message.
                     Passes when there is no `## Memory` heading.
  --verify-strict <ref>
                     diagnostic: a memory key must survive
                     `git interpret-trailers --parse --unfold`, that is,
                     sit in the message's true trailing footer

Exit codes:
  0  check passed
  1  usage error
  2  not a git repo, or <ref> does not resolve
  4  check failed
EOF
}

# ─── argument parsing ──────────────────────────────────────────────

# Each verify option takes the FOLLOWING token as its ref.
expect=''
for arg in "$@"; do
  case "$expect" in
    verify) VERIFY_REF="$arg"; expect=''; continue ;;
    merged) VERIFY_MERGED_REF="$arg"; expect=''; continue ;;
    strict) VERIFY_STRICT_REF="$arg"; expect=''; continue ;;
  esac
  case "$arg" in
    --repo=*)    REPO="${arg#*=}" ;;
    --verify)    VERIFY_MODE=1; expect=verify ;;
    --verify-merged) VERIFY_MERGED_MODE=1; expect=merged ;;
    --verify-strict) VERIFY_STRICT_MODE=1; expect=strict ;;
    -h|--help)   usage; exit 0 ;;
    *) echo "Unknown argument: $arg" >&2; usage; exit 1 ;;
  esac
done

#   $1 — the ref string to resolve (may be empty)
#   $2 — the flag name, for the usage-error message (e.g. "--verify")
resolve_ref_or_die() {
  local ref="$1" flag="$2"
  if [ -z "$ref" ]; then
    echo "$flag requires a <ref>" >&2
    usage
    exit 1
  fi
  if ! git -C "$REPO" rev-parse --git-dir >/dev/null 2>&1; then
    echo "Not a git repository: $REPO" >&2
    exit 2
  fi
  if ! git -C "$REPO" rev-parse --verify --quiet "${ref}^{commit}" >/dev/null 2>&1; then
    echo "Unresolvable ref: $ref" >&2
    exit 2
  fi
}

# ─── --verify ──────────────────────────────────────────────────────

if [ "$VERIFY_MODE" = 1 ]; then
  resolve_ref_or_die "$VERIFY_REF" "--verify"
  if git -C "$REPO" log -1 --format='%B' "$VERIFY_REF" \
       | grep -qE "$VERIFY_KEYS_REGEX"; then
    exit 0
  else
    echo "No memory trailer found in $VERIFY_REF" >&2
    exit 4
  fi
fi

# ─── --verify-merged ───────────────────────────────────────────────

if [ "$VERIFY_MERGED_MODE" = 1 ]; then
  resolve_ref_or_die "$VERIFY_MERGED_REF" "--verify-merged"
  merged_body=$(git -C "$REPO" log -1 --format='%B' "$VERIFY_MERGED_REF")

  # Runs before the heading check: a dropped PR body has no heading either,
  # so it would otherwise pass as "not memory-worthy". A title-only commit
  # without "(#N)" is a routine direct commit.
  merged_body_nonempty_lines=$(printf '%s\n' "$merged_body" | grep -c '[^[:space:]]')
  merged_body_title=$(printf '%s\n' "$merged_body" | grep -m1 .)
  if [ "$merged_body_nonempty_lines" -eq 1 ] \
       && printf '%s' "$merged_body_title" | grep -qE '\(#[0-9]+\)$'; then
    echo "suspicious: squash-shaped commit (#N) with title-only body — the PR body did not reach the squash message" >&2
    exit 4
  fi

  if ! printf '%s\n' "$merged_body" | grep -qE "$MEMORY_HEADING_REGEX"; then
    exit 0
  fi
  if printf '%s\n' "$merged_body" | grep -qE "$VERIFY_KEYS_REGEX"; then
    exit 0
  else
    echo "## Memory heading present but no memory key found in $VERIFY_MERGED_REF" >&2
    exit 4
  fi
fi

# ─── --verify-strict ───────────────────────────────────────────────

if [ "$VERIFY_STRICT_MODE" = 1 ]; then
  resolve_ref_or_die "$VERIFY_STRICT_REF" "--verify-strict"
  if git -C "$REPO" log -1 --format='%B' "$VERIFY_STRICT_REF" \
       | git interpret-trailers --parse --unfold 2>/dev/null \
       | grep -qE "$VERIFY_KEYS_REGEX"; then
    exit 0
  else
    echo "No memory trailer survives strict parse in $VERIFY_STRICT_REF" >&2
    exit 4
  fi
fi

echo "One of --verify, --verify-merged or --verify-strict is required" >&2
usage
exit 1
