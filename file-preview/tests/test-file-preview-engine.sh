#!/usr/bin/env bash
# test-file-preview-engine.sh
#
# Runs file-preview's pane engine tests with `claude plugin test`.
#
# Usage:
#   bash file-preview/tests/test-file-preview-engine.sh

set -euo pipefail

TESTS_DIR="$(cd "$(dirname "$0")" && pwd)"

# `claude plugin test file-preview` runs every *.test.ts/.test.tsx under the
# plugin folder. Timeout is bounded so a hung run cannot block CI.
timeout 120s claude plugin test "$TESTS_DIR/.."
