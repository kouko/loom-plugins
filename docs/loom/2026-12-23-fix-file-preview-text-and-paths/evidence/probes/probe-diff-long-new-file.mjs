// concern: a very long new file makes the diff loader throw, so the pane never leaves "Loading…"
import { test } from 'node:test'
import { strictEqual } from 'node:assert/strict'
import { loadDiff } from '../../../../../claude-only/file-preview/hooks/diff.ts'

// One hunk holds every line of a new file; spreading it into one call overflows
// the stack (from about 130,000 lines in Node, under 1,000,000 in Claude Code).
test('test_loadDiff_newFileOfAMillionLines_everyLineAdded', async () => {
  const lines = 1_000_000
  const run = async argv => {
    if (argv.includes('ls-files')) return { exitCode: 0, stdout: '? big.log\n', stderr: '' }
    if (argv.includes('--no-index')) return { exitCode: 1, stdout: `@@ -0,0 +1,${lines} @@\n${'+a\n'.repeat(lines)}`, stderr: '' }
    return { exitCode: 0, stdout: '', stderr: '' }
  }
  const result = await loadDiff(run, 'big.log', 'uncommitted')
  strictEqual(result.kind, 'ok-rows')
  strictEqual(result.rows.length, lines)
})
