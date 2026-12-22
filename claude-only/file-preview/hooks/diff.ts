/**
 * Side-by-side diff builder for the file-preview pane.
 * Pure module: never runs a process, never imports claude-code.
 */

export type RunFn = (argv: string[], cwd?: string) => Promise<{ exitCode: number; stdout: string; stderr: string }>

export type DiffRow = {
  kind: 'same' | 'add' | 'remove' | 'replace'
  leftLine?: number
  leftText?: string
  rightLine?: number
  rightText?: string
}

export type DiffResult =
  | { kind: 'ok-rows'; rows: DiffRow[]; truncated?: boolean }
  | { kind: 'no-changes' }
  | { kind: 'unavailable'; reason: string }

export async function loadDiff(
  run: RunFn,
  file: string,
  base: 'uncommitted' | 'branch'
): Promise<DiffResult> {
  let mergeBase: string | undefined

  // Establish repository state first: later git failures are ambiguous outside a repo.
  const inside = await run(['rev-parse', '--is-inside-work-tree'])
  if (inside.exitCode !== 0) {
    return { kind: 'unavailable', reason: 'not a git repository' }
  }

  if (base === 'branch') {
    const main = await run(['rev-parse', '--verify', '--quiet', 'main'])
    if (main.exitCode !== 0) {
      return { kind: 'unavailable', reason: 'no main branch found' }
    }
    const mb = await run(['merge-base', 'main', 'HEAD'])
    if (mb.exitCode !== 0) {
      return { kind: 'unavailable', reason: 'no common ancestor of main and HEAD' }
    }
    mergeBase = mb.stdout.trim()
  }

  // A repository's own config must not run commands or hide hunks: no external
  // diff driver, no textconv filter, no fsmonitor hook.
  // A name like `[id].ts` is a path, not a pattern.
  const git = ['-c', 'core.fsmonitor=false', '--literal-pathspecs']
  const diff = [...git, 'diff', '--no-color', '--no-ext-diff', '--no-textconv', '-U3']
  const diffRun = await run([...diff, base === 'branch' ? mergeBase! : 'HEAD', '--', file])
  let stdout = diffRun.stdout

  if (!stdout.trim()) {
    // git diff says nothing about a file git does not track; ls-files tags it `?`.
    const listed = await run([...git, 'ls-files', '-t', '--cached', '--others', '--error-unmatch', '--', file])
    if (listed.exitCode === 0 && listed.stdout.startsWith('?')) {
      const added = await run([...diff, '--no-index', '--', '/dev/null', file])
      // Exit 1 means "differs"; a run that failed prints no diff.
      if (added.exitCode > 1 || !added.stdout.trim()) {
        return { kind: 'unavailable', reason: 'git diff failed' }
      }
      stdout = added.stdout
    } else if (/not a git repository/i.test(diffRun.stderr)) {
      return { kind: 'unavailable', reason: 'not a git repository' }
    } else if (/bad revision 'HEAD'|unknown revision/i.test(diffRun.stderr)) {
      return { kind: 'unavailable', reason: 'no commit to compare yet' }
    } else if (diffRun.exitCode !== 0 || listed.exitCode !== 0) {
      return { kind: 'unavailable', reason: 'git diff failed' }
    } else {
      return { kind: 'no-changes' }
    }
  }

  if (/^Binary files .* differ$/m.test(stdout)) {
    return { kind: 'unavailable', reason: 'binary file' }
  }

  const rows = parseHunks(stdout).flatMap(alignHunk)

  if (rows.length === 0) {
    return { kind: 'no-changes' }
  }

  return { kind: 'ok-rows', rows }
}

// What the pane can draw. The host refuses a tree of over 20,000 nodes, at 11 a
// row, and draws 99,999 characters, counting each element's key as well.
const MAX_ROWS = 1_500
const MAX_CHARS = 90_000
const MAX_LINE = 2_000
const KEY_CHARS = 38
const LINE_NUMBER_CHARS = 10
// The floor assumed for each side's text columns. In a narrower pane long lines
// wrap more often, and the host may stop before the last rows without a notice.
const MIN_TEXT_COLUMNS = 10

// The characters a side takes at that floor: its line number, its mark and text
// with each tab as four spaces, and the line breaks where it wraps. Any
// character past ASCII counts as two columns wide.
function sideChars(text: string | undefined): number {
  if (text === undefined) return 0
  const chars = 1 + text.replaceAll('\t', '    ').length
  const columns = chars + (text.match(/[^\x00-\x7f]/gu)?.length ?? 0)
  return LINE_NUMBER_CHARS + chars + Math.ceil(columns / MIN_TEXT_COLUMNS)
}

// The rows from the start of a diff that the pane can draw, with a line past
// 2,000 characters cut; `truncated` says that something was left out.
export function capRows(rows: DiffRow[]): { rows: DiffRow[]; truncated: boolean } {
  const kept: DiffRow[] = []
  let truncated = false
  let chars = 0
  for (const row of rows) {
    const capped = { ...row }
    for (const side of ['leftText', 'rightText'] as const) {
      const text = row[side]
      if (text === undefined || text.length <= MAX_LINE) continue
      capped[side] = text.slice(0, MAX_LINE)
      truncated = true
    }
    chars += KEY_CHARS + sideChars(capped.leftText) + sideChars(capped.rightText)
    if (kept.length === MAX_ROWS || chars > MAX_CHARS) return { rows: kept, truncated: true }
    kept.push(capped)
  }
  return { rows: kept, truncated }
}

// --- internal helpers ---

type Hunk = {
  oldStart: number
  newStart: number
  lines: string[]
}

function parseHunks(stdout: string): Hunk[] {
  const lines = stdout.split('\n')
  const hunks: Hunk[] = []
  let i = 0

  while (i < lines.length) {
    const header = lines[i] ?? ''
    const match = /^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@/.exec(header)
    if (match) {
      const oldStart = parseInt(match[1] ?? '0', 10)
      const newStart = parseInt(match[2] ?? '0', 10)
      const hunkLines: string[] = []
      i++
      while (i < lines.length && !(lines[i] ?? '').startsWith('@@ ')) {
        const line = lines[i] ?? ''
        if (line === '\\ No newline at end of file') {
          i++
          continue
        }
        if (line === '' && i + 1 === lines.length) {
          i++
          continue
        }
        hunkLines.push(line)
        i++
      }
      hunks.push({ oldStart, newStart, lines: hunkLines })
    } else {
      i++
    }
  }

  return hunks
}

function alignHunk(hunk: Hunk): DiffRow[] {
  const rows: DiffRow[] = []
  let oldLine = hunk.oldStart
  let newLine = hunk.newStart
  let i = 0

  while (i < hunk.lines.length) {
    const line = hunk.lines[i] ?? ''

    if (line.startsWith(' ')) {
      // context line
      rows.push({
        kind: 'same',
        leftLine: oldLine,
        leftText: line.slice(1),
        rightLine: newLine,
        rightText: line.slice(1),
      })
      oldLine++
      newLine++
      i++
    } else if (line.startsWith('-')) {
      // collect consecutive removals
      const removes: string[] = []
      while (i < hunk.lines.length && (hunk.lines[i] ?? '').startsWith('-')) {
        removes.push((hunk.lines[i] ?? '').slice(1))
        i++
      }
      // collect consecutive additions
      const adds: string[] = []
      while (i < hunk.lines.length && (hunk.lines[i] ?? '').startsWith('+')) {
        adds.push((hunk.lines[i] ?? '').slice(1))
        i++
      }
      // pair removals with additions
      const pairs = Math.min(removes.length, adds.length)
      for (let p = 0; p < pairs; p++) {
        rows.push({
          kind: 'replace',
          leftLine: oldLine,
          leftText: removes[p] ?? '',
          rightLine: newLine,
          rightText: adds[p] ?? '',
        })
        oldLine++
        newLine++
      }
      // remaining removals
      for (let r = pairs; r < removes.length; r++) {
        rows.push({
          kind: 'remove',
          leftLine: oldLine,
          leftText: removes[r] ?? '',
        })
        oldLine++
      }
      // remaining additions
      for (let a = pairs; a < adds.length; a++) {
        rows.push({
          kind: 'add',
          rightLine: newLine,
          rightText: adds[a] ?? '',
        })
        newLine++
      }
    } else if (line.startsWith('+')) {
      // lone addition (no preceding removals)
      const adds: string[] = []
      while (i < hunk.lines.length && (hunk.lines[i] ?? '').startsWith('+')) {
        adds.push((hunk.lines[i] ?? '').slice(1))
        i++
      }
      for (const text of adds) {
        rows.push({
          kind: 'add',
          rightLine: newLine,
          rightText: text,
        })
        newLine++
      }
    } else {
      // skip unexpected lines (e.g. --- / +++ markers)
      i++
    }
  }

  return rows
}