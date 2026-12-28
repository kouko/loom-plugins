// concern: a very long new file makes the diff loader throw, so the pane never leaves "Loading…"
import { test, describe } from 'node:test'
import { deepStrictEqual, strictEqual, ok } from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { capRows, layoutDiff, loadDiff, type DiffResult, type DiffRow, type RunFn } from '../hooks/diff.ts'

// Ignore the caller's git environment and config: an inherited GIT_DIR would
// send the real-git test's writes into the caller's repository.
for (const name of Object.keys(process.env)) if (name.startsWith('GIT_')) delete process.env[name]
Object.assign(process.env, { GIT_CONFIG_GLOBAL: '/dev/null', GIT_CONFIG_NOSYSTEM: '1' })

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

  // Captured from real git: `ls-files -t` tags an untracked file `?`; `diff --no-index`
  // against /dev/null exits 1 when the two differ.
  const newFileHeader = 'diff --git a/r/new.txt b/r/new.txt\nnew file mode 100644\nindex 0000000..45b983b\n'
  const untrackedRun = (noIndex: { exitCode: number; stdout: string; stderr: string }): RunFn => async (argv) => {
    if (argv.includes('--no-index')) return noIndex
    if (argv.includes('ls-files')) return { exitCode: 0, stdout: '? new.txt\n', stderr: '' }
    return { exitCode: 0, stdout: argv.includes('merge-base') ? 'mb1\n' : '', stderr: '' }
  }

  test('untracked-all-added-both-bases: every line is an added row, with the config-safe flags', async t => {
    // One hunk holds every line of a new file; spreading it into one call overflows
    // the stack (from about 130,000 lines in Node, under 1,000,000 in Claude Code).
    await t.test('a-million-lines', async () => {
      const lines = 1_000_000
      const stdout = `@@ -0,0 +1,${lines} @@\n${'+a\n'.repeat(lines)}`
      const result = await loadDiff(untrackedRun({ exitCode: 1, stdout, stderr: '' }), 'big.log', 'uncommitted')
      ok(result.kind === 'ok-rows')
      strictEqual(result.rows.length, lines)
    })
    for (const base of ['uncommitted', 'branch'] as const) {
      const calls: string[][] = []
      const git = untrackedRun({
        exitCode: 1,
        stdout: `${newFileHeader}--- /dev/null\n+++ b/r/new.txt\n@@ -0,0 +1,2 @@\n+one\n+two\n`,
        stderr: '',
      })
      const result = await loadDiff(async (argv) => { calls.push(argv); return git(argv) }, '/r/new.txt', base)

      deepStrictEqual(result, {
        kind: 'ok-rows',
        rows: [
          { kind: 'add', rightLine: 1, rightText: 'one' },
          { kind: 'add', rightLine: 2, rightText: 'two' },
        ],
      }, base)
      const noIndex = calls.find(a => a.includes('--no-index')) ?? []
      for (const flag of ['core.fsmonitor=false', '--no-ext-diff', '--no-textconv']) ok(noIndex.includes(flag), flag)
    }
  })

  test('untracked-without-rows: empty, binary and failed runs are told apart', async () => {
    const cases: [number, string, DiffResult][] = [
      [1, newFileHeader, { kind: 'no-changes' }],
      [1, `${newFileHeader}Binary files /dev/null and b/r/new.txt differ\n`, { kind: 'unavailable', reason: 'binary file' }],
      [1, '', { kind: 'unavailable', reason: 'git diff failed' }],
      [128, newFileHeader, { kind: 'unavailable', reason: 'git diff failed' }],
    ]
    for (const [exitCode, stdout, expected] of cases) {
      const result = await loadDiff(untrackedRun({ exitCode, stdout, stderr: '' }), '/r/new.txt', 'uncommitted')
      deepStrictEqual(result, expected)
    }
  })

  // A host timeout reaches loadDiff as exit 1 with no output.
  test('tracked-check-failed-unavailable: a failed ls-files is neither a new file nor no-changes', async () => {
    const run: RunFn = async (argv) => ({ exitCode: argv.includes('ls-files') ? 1 : 0, stdout: '', stderr: '' })
    const result = await loadDiff(run, '/r/a.txt', 'uncommitted')
    deepStrictEqual(result, { kind: 'unavailable', reason: 'git diff failed' })
  })

  // `[n].txt` is also a glob matching the changed, tracked `n.txt`.
  test('untracked-real-git: new files show as added without touching git status', async () => {
    const dir = mkdtempSync(join(tmpdir(), 'fp-diff-'))
    const git: RunFn = async (argv) => {
      const ran = spawnSync('git', argv, { cwd: dir, encoding: 'utf8' })
      return { exitCode: ran.status ?? 1, stdout: ran.stdout, stderr: ran.stderr }
    }
    const must = async (...argv: string[]) => {
      const ran = await git(argv)
      strictEqual(ran.exitCode, 0, ran.stderr)
      return ran.stdout
    }
    const added: DiffResult = { kind: 'ok-rows', rows: [{ kind: 'add', rightLine: 1, rightText: 'new' }] }
    try {
      await must('init', '-q', '-b', 'main')
      const file = join(dir, '[n].txt')
      writeFileSync(file, 'new\n')
      writeFileSync(join(dir, 'n.txt'), 'old\n')
      deepStrictEqual(await loadDiff(git, file, 'uncommitted'), added, 'no commits, untracked')
      await must('add', 'n.txt')
      deepStrictEqual(
        await loadDiff(git, join(dir, 'n.txt'), 'uncommitted'),
        { kind: 'unavailable', reason: 'no commit to compare yet' },
      )

      await must('-c', 'user.name=t', '-c', 'user.email=t@example.com', '-c', 'commit.gpgsign=false', 'commit', '-qm', 'x')
      writeFileSync(join(dir, 'n.txt'), 'changed\n')
      const before = await must('status', '--porcelain')
      for (const base of ['uncommitted', 'branch'] as const) {
        deepStrictEqual(await loadDiff(git, file, base), added, base)
        deepStrictEqual(await loadDiff(git, join(dir, 'n.txt'), base), {
          kind: 'ok-rows',
          rows: [{ kind: 'replace', leftLine: 1, leftText: 'old', rightLine: 1, rightText: 'changed' }],
        }, `tracked ${base}`)
      }
      strictEqual(await must('status', '--porcelain'), before)
    } finally {
      rmSync(dir, { recursive: true, force: true })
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

describe('long diffs', () => {
  const added = (n: number, text: string): DiffRow[] => Array.from({ length: n }, (_, i) => ({ kind: 'add', rightLine: i + 1, rightText: text }))
  const both = (kind: 'same' | 'replace', n: number, text: string, first = 1): DiffRow[] =>
    Array.from({ length: n }, (_, i) => ({ kind, leftLine: first + i, leftText: text, rightLine: first + i, rightText: text }))

  test('capRows: keeps 2,500 rows and the row that passes 100,000 characters', () => {
    deepStrictEqual(capRows(added(2500, 'x')), { rows: added(2500, 'x'), truncated: false })
    deepStrictEqual(capRows(added(2501, 'x')), { rows: added(2500, 'x'), truncated: true })
    deepStrictEqual(capRows(both('replace', 12, 'x'.repeat(5000))), { rows: both('replace', 11, 'x'.repeat(5000)), truncated: true })
    deepStrictEqual(capRows(added(1, 'x'.repeat(300_000))), { rows: added(1, 'x'.repeat(100_000)), truncated: true })
  })

  // By hand, for the most rows drawn whole. The pane itself takes 7 nodes and 44
  // characters, the notice 14; a row's three keys take 38 characters from row 1,000 on.
  test('layoutDiff: a diff at the host limits is whole, one row more is cut', () => {
    const cases: [string, (n: number) => DiffRow[], number, number, number][] = [
      // 45 a row, less 3,330 for the shorter keys: 45 * 2295 - 3286 = 99,989; with the notice only 2294 fit.
      ['added', n => added(n, 'x'), 200, 2295, 2294],
      // 11 nodes a row: 7 + 11 * 1817 = 19,994, and 2 for the notice.
      ['unchanged', n => both('same', n, ''), 200, 1817, 1817],
      // Two sides of 4 + 78 and keys of 35, less 330: 199 * 503 - 286 = 99,811.
      ['replaced', n => both('replace', n, 'x'.repeat(77)), 200, 503, 503],
      // Ten columns hold five wide characters: 16 lines, so sides of 8 + 78 + 15: 237 * 423 - 286 = 99,965.
      ['wide', n => both('replace', n, '字'.repeat(77), 9_000_000), 37, 423, 423],
    ]
    for (const [name, rows, columns, most, kept] of cases) {
      const whole = layoutDiff(rows(most), columns)
      deepStrictEqual([whole.rows.length, whole.truncated], [most, false], name)
      const cut = layoutDiff(rows(most + 1), columns)
      deepStrictEqual([cut.rows.length, cut.truncated], [kept, true], name)
    }
  })

  // By hand, 8 nodes for an added row: 7 + 11 * 1811 + 8 * 9 = 20,000, and
  // 7 + 11 * 1814 + 8 * 5 = 20,001.
  test('layoutDiff: the last node the host draws is used, the next is not', () => {
    deepStrictEqual(layoutDiff([...both('same', 1811, ''), ...added(9, '')], 200).truncated, false)
    deepStrictEqual(layoutDiff([...both('same', 1814, ''), ...added(5, '')], 200).truncated, true)
  })

  // By hand, five columns: 40 lines of 2 make a removed row 4 + 78 + 77 breaks + keys.
  // Only the empty right cell's key passes the limit, so no text is lost.
  test('layoutDiff: a last row whose text fits is whole', () => {
    const removed = (n: number): DiffRow[] => Array.from({ length: n }, (_, i) => ({ kind: 'remove', leftLine: i + 1, leftText: 'x'.repeat(77) }))
    deepStrictEqual(layoutDiff(removed(517), 5).truncated, false)
    deepStrictEqual(layoutDiff(removed(518), 5).truncated, true)
  })

  test('layoutDiff: a first line past the limits shows its start', () => {
    // One text column: a line of 10,000 rows is the highest box the host takes.
    deepStrictEqual(layoutDiff(added(1, 'x'.repeat(9_999)), 5).truncated, false)
    const high = layoutDiff(added(1, 'x'.repeat(10_000)), 5)
    deepStrictEqual([high.rows[0]?.right.length, high.rows[0]?.height, high.truncated], [10_000, 10_000, true])
    // 98,906 with its mark and 1,019 line breaks, 44, 29 for keys and 2 for the number: exactly 100,000.
    deepStrictEqual(layoutDiff(added(1, 'x'.repeat(98_905)), 200).truncated, false)
    deepStrictEqual(layoutDiff(added(1, 'x'.repeat(98_906)), 200).truncated, true)
    // Less 14 for the notice that leaves 99,911: 1,019 lines of 97 and their line breaks.
    const long = layoutDiff(added(1, 'x'.repeat(100_000)), 200)
    deepStrictEqual([long.rows[0]?.right.length, long.truncated], [1_019, true])
    // 98,896 with its mark and 1,019 line breaks: 99,915 fits alone, but not with the notice.
    const first = added(1, 'x'.repeat(98_895))
    deepStrictEqual(layoutDiff(first, 200).truncated, false)
    const two = layoutDiff([...first, ...added(1, 'x')], 200)
    deepStrictEqual([two.rows.length, two.rows[0]?.right.length, two.truncated], [1, 1_019, true])
  })
})
