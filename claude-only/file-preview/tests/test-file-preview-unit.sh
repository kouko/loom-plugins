#!/usr/bin/env bash
# test-file-preview-unit.sh
# concern: replies whose code is altered or slow to read, and a very long new file that breaks the diff
#
# Runs file-preview's pure-function unit tests (tests/*.unit.ts) with Node's
# built-in test runner. Passes when no unit file exists yet.
#
# Usage:
#   bash claude-only/file-preview/tests/test-file-preview-unit.sh

set -euo pipefail

TESTS_DIR="$(cd "$(dirname "$0")" && pwd)"

shopt -s nullglob
units=("$TESTS_DIR"/*.unit.ts)
if [ ${#units[@]} -eq 0 ]; then
  echo "file-preview: no unit tests yet"
  exit 0
fi

node --test "${units[@]}"
