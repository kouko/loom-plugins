#!/usr/bin/env bash
# test-file-preview-engine.sh
#
# Runs file-preview's pane engine tests with `claude plugin test`.
#
# Local-only (needs the `claude` CLI, which CI runners do not install): lives
# in tests/local/ so the package suite and CI skip it.
#
# Usage:
#   bash claude-only/file-preview/tests/local/test-file-preview-engine.sh

set -euo pipefail

# This script sits in <plugin>/tests/local/, so the plugin folder is two up.
PLUGIN_DIR="$(cd "$(dirname "$0")/../.." && pwd)"

# `claude plugin test file-preview` runs every *.test.ts/.test.tsx under the
# plugin folder. Timeout is bounded so a hung run cannot block the local session.
timeout 120s claude plugin test "$PLUGIN_DIR"
