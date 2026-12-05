import { test, describe } from 'node:test'
import { strictEqual, ok } from 'node:assert/strict'
import { loadDiff, type DiffResult, type RunFn } from '../hooks/diff.ts'

describe('loadDiff', () => {
  // A5 positive: hunk with context, -2 lines, +3 lines → rows include 'replace' pairs and 'add'-only row
  test('hunks-aligned-left-right: parses diff with context, removals, additions', async () => {
    const fakeRun: RunFn = async () => ({
      exitCode: 0,
      stdout: `diff --git a/test.ts b/test.ts
index abc123..def456 100644
--- a/test.ts
+++ b/test.ts
@@ -10,7 +10,8 @@
 const a = 1
-const b = 2
-const c = 3
+const b = 20
+const c = 30
+const d = 40
 const e = 5
`,
      stderr: '',
    })

    const result = await loadDiff(fakeRun, 'test.ts', 'uncommitted')

    ok(result.kind === 'ok-rows')
    // 5 context lines + 2 removed + 3 added = 10 rows
    // Context lines: a=1, e=5 (2)
    // -b, -c paired with +b, +c = 2 'replace' rows
    // +d = 1 'add' row
    // Total: 2 + 2 + 1 = 5 rows
    strictEqual(result.rows.length, 5)

    // First row: context
    strictEqual(result.rows[0].kind, 'same')
    strictEqual(result.rows[0].leftLine, 10)
    strictEqual(result.rows[0].rightLine, 10)
    strictEqual(result.rows[0].leftText, 'const a = 1')
    strictEqual(result.rows[0].rightText, 'const a = 1')

    // Second row: replace (b=2 -> b=20)
    strictEqual(result.rows[1].kind, 'replace')
    strictEqual(result.rows[1].leftLine, 11)
    strictEqual(result.rows[1].rightLine, 11)
    strictEqual(result.rows[1].leftText, 'const b = 2')
    strictEqual(result.rows[1].rightText, 'const b = 20')

    // Third row: replace (c=3 -> c=30)
    strictEqual(result.rows[2].kind, 'replace')
    strictEqual(result.rows[2].leftLine, 12)
    strictEqual(result.rows[2].rightLine, 12)
    strictEqual(result.rows[2].leftText, 'const c = 3')
    strictEqual(result.rows[2].rightText, 'const c = 30')

    // Fourth row: add-only (d=40)
    strictEqual(result.rows[3].kind, 'add')
    strictEqual(result.rows[3].leftLine, undefined)
    strictEqual(result.rows[3].rightLine, 13)
    strictEqual(result.rows[3].rightText, 'const d = 40')

    // Fifth row: context
    strictEqual(result.rows[4].kind, 'same')
    strictEqual(result.rows[4].leftLine, 13)
    strictEqual(result.rows[4].rightLine, 14)
    strictEqual(result.rows[4].leftText, 'const e = 5')
    strictEqual(result.rows[4].rightText, 'const e = 5')
  })

  // Negative: empty diff stdout → no-changes
  test('empty-diff-no-changes: empty stdout returns no-changes', async () => {
    const fakeRun: RunFn = async () => ({
      exitCode: 0,
      stdout: '',
      stderr: '',
    })

    const result = await loadDiff(fakeRun, 'test.ts', 'uncommitted')

    ok(result.kind === 'no-changes')
  })

  // Boundary: merge-base exits non-zero → unavailable
  test('no-main-branch-unavailable: merge-base fails returns unavailable', async () => {
    const fakeRun: RunFn = async (argv) => {
      if (argv.includes('--verify')) {
        return { exitCode: 1, stdout: '', stderr: '' }
      }
      if (argv[0] === 'merge-base') {
        return { exitCode: 128, stdout: '', stderr: 'fatal: Not a valid object name main' }
      }
      return { exitCode: 0, stdout: '', stderr: '' }
    }

    const result = await loadDiff(fakeRun, 'test.ts', 'branch')

    ok(result.kind === 'unavailable')
    ok(result.reason.includes('no main branch found'))
  })

  // Boundary: stderr "not a git repository" → unavailable
  test('not-a-repo-unavailable: git diff stderr not a git repository returns unavailable', async () => {
    const fakeRun: RunFn = async () => ({
      exitCode: 128,
      stdout: '',
      stderr: 'fatal: not a git repository (or any of the parent directories): .git',
    })

    const result = await loadDiff(fakeRun, 'test.ts', 'uncommitted')

    ok(result.kind === 'unavailable')
    ok(result.reason.includes('not a git repository'))
  })

  // Real git 2.54 outside a repo: capitalised warning + usage text, exit 129
  test('not-a-repo-capitalised-warning-unavailable: Not a git repository warning (exit 129) returns unavailable', async () => {
    const fakeRun: RunFn = async () => ({
      exitCode: 129,
      stdout: '',
      stderr: 'warning: Not a git repository. Use --no-index to compare two paths outside a working tree\nusage: git diff --no-index [<options>] <path> <path> [<pathspec>...]\n',
    })

    const result = await loadDiff(fakeRun, 'test.ts', 'uncommitted')

    ok(result.kind === 'unavailable')
    ok(result.reason.includes('not a git repository'))
  })

  // Real git outside a repo with HEAD: no-index mode, exit 1, empty stdout
  test('nonzero-exit-no-hunks-unavailable: unknown failure is unavailable with a reason, not no-changes', async () => {
    const fakeRun: RunFn = async () => ({
      exitCode: 1,
      stdout: '',
      stderr: "error: Could not access 'HEAD'\n",
    })

    const result = await loadDiff(fakeRun, 'test.ts', 'uncommitted')

    ok(result.kind === 'unavailable')
    ok(result.reason.length > 0)
  })

  // Real git outside a repo (captured under /private/tmp): every rev-parse and merge-base is
  // "fatal: not a git repository ..." exit 128; `diff HEAD` is "error: Could not access 'HEAD'" exit 1.
  const outsideRepoRun: RunFn = async (argv) => {
    if (argv[0] === 'diff') {
      return { exitCode: 1, stdout: '', stderr: "error: Could not access 'HEAD'\n" }
    }
    return {
      exitCode: 128,
      stdout: '',
      stderr: 'fatal: not a git repository (or any of the parent directories): .git\n',
    }
  }

  test('outside-repo-uncommitted: reports not a git repository, not a generic diff failure', async () => {
    const result = await loadDiff(outsideRepoRun, 'a.txt', 'uncommitted')

    ok(result.kind === 'unavailable')
    strictEqual(result.reason, 'not a git repository')
  })

  test('outside-repo-branch: reports not a git repository, not a missing main', async () => {
    const result = await loadDiff(outsideRepoRun, 'a.txt', 'branch')

    ok(result.kind === 'unavailable')
    strictEqual(result.reason, 'not a git repository')
  })

  // Real git in a repo without main: `rev-parse --verify --quiet main` exits 1, no output
  test('main-missing-in-repo: branch base says main branch not found', async () => {
    const run: RunFn = async (argv) => {
      if (argv[0] === 'rev-parse' && argv.includes('--is-inside-work-tree')) {
        return { exitCode: 0, stdout: 'true\n', stderr: '' }
      }
      return { exitCode: 1, stdout: '', stderr: '' }
    }

    const result = await loadDiff(run, 'a.txt', 'branch')

    ok(result.kind === 'unavailable')
    strictEqual(result.reason, 'no main branch found')
  })

  // main exists but merge-base fails (e.g. unrelated histories): must not claim main is missing
  test('merge-base-fails-with-main-present: reason does not blame a missing main', async () => {
    const run: RunFn = async (argv) => {
      if (argv[0] === 'rev-parse') {
        return { exitCode: 0, stdout: 'true\n', stderr: '' }
      }
      return { exitCode: 1, stdout: '', stderr: '' }
    }

    const result = await loadDiff(run, 'a.txt', 'branch')

    ok(result.kind === 'unavailable')
    ok(result.reason.length > 0)
    ok(!result.reason.includes('no main branch found'))
    ok(!result.reason.includes('not a git repository'))
  })

  // Staged-only change: visible only when compared against HEAD
  test('staged-change-visible: uncommitted compares against HEAD so staged changes show', async () => {
    const fakeRun: RunFn = async (argv) => {
      if (argv.includes('HEAD')) {
        return { exitCode: 0, stdout: '@@ -1 +1 @@\n-one\n+two\n', stderr: '' }
      }
      return { exitCode: 0, stdout: '', stderr: '' }
    }

    const result = await loadDiff(fakeRun, 'a.txt', 'uncommitted')

    ok(result.kind === 'ok-rows')
    strictEqual(result.rows[0]?.kind, 'replace')
  })

  // Repo with no commits: real git says "fatal: bad revision 'HEAD'", exit 128
  // Captured from a fresh `git init`: inside a work tree, main absent, HEAD unborn.
  const noCommitsRun: RunFn = async (argv) => {
    if (argv.includes('--is-inside-work-tree')) {
      return { exitCode: 0, stdout: 'true\n', stderr: '' }
    }
    if (argv.includes('--verify')) {
      return { exitCode: 1, stdout: '', stderr: '' }
    }
    return { exitCode: 128, stdout: '', stderr: "fatal: bad revision 'HEAD'\n" }
  }

  test('no-commits-unavailable: bad revision HEAD returns the no-commits reason', async () => {
    const result = await loadDiff(noCommitsRun, 'a.txt', 'uncommitted')

    ok(result.kind === 'unavailable')
    strictEqual(result.reason, 'no commit to compare yet')
  })

  test('no-commits-branch-unavailable: a repo with no commits has no main to compare against', async () => {
    const result = await loadDiff(noCommitsRun, 'a.txt', 'branch')

    ok(result.kind === 'unavailable')
    strictEqual(result.reason, 'no main branch found')
  })

  // A repo's diff.external / textconv / fsmonitor config must neither hide hunks nor run commands.
  test('diff-ignores-repo-command-config: both bases pass the no-ext-diff, no-textconv and fsmonitor-off flags', async () => {
    for (const base of ['uncommitted', 'branch'] as const) {
      const calls: string[][] = []
      const run: RunFn = async (argv) => {
        calls.push(argv)
        return { exitCode: 0, stdout: argv.includes('merge-base') ? 'mb1\n' : '', stderr: '' }
      }
      await loadDiff(run, '/r/a.txt', base)
      const diff = calls.find(a => a.includes('diff'))
      ok(diff, base)
      for (const flag of ['--no-ext-diff', '--no-textconv']) ok(diff.includes(flag), `${base} ${flag}`)
      for (const call of calls.filter(a => a.includes('diff') || a.includes('ls-files'))) {
        strictEqual(call.slice(0, 2).join(' '), '-c core.fsmonitor=false', `${base} ${call.join(' ')}`)
      }
    }
  })

  // Real git: `git diff HEAD -- <untracked>` prints nothing and exits 0;
  // `git ls-files --error-unmatch -- <untracked>` exits 1.
  test('untracked-file-unavailable: an empty diff of an untracked file is not no-changes', async () => {
    for (const base of ['uncommitted', 'branch'] as const) {
      const run: RunFn = async (argv) => {
        if (argv.includes('ls-files')) {
          return { exitCode: 1, stdout: '', stderr: "error: pathspec '/r/new.txt' did not match any file(s) known to git\n" }
        }
        return { exitCode: 0, stdout: argv.includes('merge-base') ? 'mb1\n' : '', stderr: '' }
      }
      const result = await loadDiff(run, '/r/new.txt', base)
      ok(result.kind === 'unavailable', base)
      strictEqual(result.reason, 'file is not tracked by git')
    }
  })

  // Real git for a changed binary file prints a header and this one line, no hunks.
  test('binary-change-unavailable: a Binary files differ line is not no-changes', async () => {
    const run: RunFn = async (argv) => ({
      exitCode: 0,
      stdout: argv.includes('diff')
        ? 'diff --git a/img.png b/img.png\nindex 1..2 100644\nBinary files a/img.png and b/img.png differ\n'
        : '',
      stderr: '',
    })
    const result = await loadDiff(run, '/r/img.png', 'uncommitted')
    ok(result.kind === 'unavailable')
    strictEqual(result.reason, 'binary file')
  })
})
