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

// More than any pane can draw: a row takes at least 8 of the host's 20,000 nodes.
const STORED_ROWS = 2_500
const STORED_CHARS = 100_000

// The start of a diff, small enough to store and still more than a pane can
// draw. The row that passes the character limit is kept, so a very long first
// line has a start to show.
export function capRows(rows: DiffRow[]): { rows: DiffRow[]; truncated: boolean } {
  const kept: DiffRow[] = []
  let truncated = false
  let chars = 0
  for (const row of rows) {
    if (kept.length === STORED_ROWS || chars > STORED_CHARS) return { rows: kept, truncated: true }
    const stored = { ...row }
    for (const side of ['leftText', 'rightText'] as const) {
      const text = row[side] ?? ''
      chars += text.length
      if (text.length <= STORED_CHARS) continue
      stored[side] = text.slice(0, STORED_CHARS)
      truncated = true
    }
    kept.push(stored)
  }
  return { rows: kept, truncated }
}

// The host's limits for one pane: past the nodes or the height it draws nothing,
// past the characters it stops without a notice. It counts a Box's key as text.
const MAX_NODES = 20_000
const MAX_CHARS = 100_000
const MAX_HEIGHT = 10_000
// What the pane draws besides the rows (its boxes, the terminal's
// scrolling one among them, and three buttons), and the notice.
const PANE = { nodes: 7, chars: 'ContentDiff: uncommittedDiff: branch vs main'.length }
const NOTICE = { nodes: 2, chars: 'File truncated'.length }

// A character's cells in the terminal: two for East Asian wide and full-width
// characters and the common emoji, one for the rest.
const WIDE = /[\u{1100}-\u{115f}\u{2e80}-\u{303e}\u{3041}-\u{33ff}\u{3400}-\u{4dbf}\u{4e00}-\u{9fff}\u{a000}-\u{a4cf}\u{ac00}-\u{d7a3}\u{f900}-\u{faff}\u{fe30}-\u{fe4f}\u{ff00}-\u{ff60}\u{ffe0}-\u{ffe6}\u{1f300}-\u{1f64f}\u{1f900}-\u{1f9ff}\u{20000}-\u{3fffd}]/u

// A line cut into rows of at most `columns` cells, so the pane knows how tall
// the line is drawn; a tab counts as the four spaces it is drawn as.
function rowsOf(text: string, columns: number): string[] {
  const rows: string[] = []
  let row = ''
  let used = 0
  for (const ch of text.replaceAll('\t', '    ')) {
    const cells = WIDE.test(ch) ? 2 : 1
    if (used + cells > columns && row) {
      rows.push(row)
      row = ''
      used = 0
    }
    row += ch
    used += cells
  }
  rows.push(row)
  return rows
}

export type DrawnRow = { row: DiffRow; left: string[]; right: string[]; height: number }

// Each row's wrapped lines for a pane this wide, up to the last row the host can
// draw. The counts follow the tree renderDiff builds; change both together.
export function layoutDiff(
  rows: DiffRow[],
  columns: number
): { half: number; gutter: number; rows: DrawnRow[]; truncated: boolean } {
  const half = Math.max(Math.floor((columns - 1) / 2), 2)
  const gutter = String(rows.reduce((max, r) => Math.max(max, r.leftLine ?? 0, r.rightLine ?? 0), 0)).length + 1
  const textColumns = Math.max(half - gutter, 1)
  const drawn: DrawnRow[] = []
  let { nodes, chars } = PANE
  // The rows that still leave room for the notice.
  let kept = 0
  let firstRoom = 0
  for (const [i, row] of rows.entries()) {
    const mark = (sign: string) => (row.kind === 'same' ? '' : sign)
    const left = row.kind === 'add' ? [] : rowsOf(`${mark('-')}${row.leftText ?? ''}`, textColumns)
    const right = row.kind === 'remove' ? [] : rowsOf(`${mark('+')}${row.rightText ?? ''}`, textColumns)
    const height = Math.max(left.length, right.length, 1)
    const sides = [left, right].filter(lines => lines.length)
    // Five boxes, three of them with a key; a number, its text and the code on each side.
    nodes += 5 + 3 * sides.length
    chars += 3 * `diff-${i}`.length + '-left-right'.length + gutter * sides.length
    if (!i) firstRoom = MAX_CHARS - NOTICE.chars - chars
    for (const lines of sides) chars += lines.join('\n').length
    drawn.push({ row, left, right, height })
    // The key of an empty right side comes after all the row's text, so losing it loses nothing.
    const unseen = right.join('') ? 0 : `diff-${i}-right`.length
    if (nodes > MAX_NODES || chars - unseen > MAX_CHARS || height > MAX_HEIGHT) {
      // A first row that does not fit shows as many of its lines as do.
      const start = kept ? drawn.slice(0, kept) : drawn.slice(0, 1).map(first => startOf(first, firstRoom))
      return { half, gutter, rows: start, truncated: true }
    }
    if (nodes + NOTICE.nodes <= MAX_NODES && chars + NOTICE.chars <= MAX_CHARS) kept = drawn.length
  }
  return { half, gutter, rows: drawn, truncated: false }
}

// The first lines of one row, as many as fit in `room` characters and the highest box.
function startOf({ row, left, right }: DrawnRow, room: number): DrawnRow {
  let height = 0
  // A side's first line has no line break before it.
  let used = -[left, right].filter(lines => lines.length).length
  for (; height < MAX_HEIGHT; height++) {
    for (const lines of [left, right]) if (height < lines.length) used += (lines[height] ?? '').length + 1
    if (used > room) break
  }
  return { row, left: left.slice(0, height), right: right.slice(0, height), height }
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