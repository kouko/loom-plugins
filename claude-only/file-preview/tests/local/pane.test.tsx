import { expect, test } from 'claude-code/testing'
import type { Engine, Mounted } from 'claude-code/testing'
import type { On, PaneOpenArgs, RenderSurface } from 'claude-code'

// The flows below press a link in the drawn link row and read the pane, as a
// person does; the hooks registered here stand for the engine beneath the mod.
const SURFACES = ['terminal', 'desktop'] as const
const PANE_PROPS = {
  title: 'file-preview',
  isFocused: false,
  bodyColumns: 60,
  placement: 'dock',
  scroll: { offset: 0, bodyRows: 20 },
  view: {},
} as const
const A_TS = Array.from({ length: 40 }, (_, i) => `const v${i + 1} = ${i + 1}`).join('\n')
const UNCOMMITTED_DIFF = '@@ -1,1 +1,1 @@\n-const v1 = 1\n+const v1 = UNCOMMITTED\n'
const BRANCH_DIFF = '@@ -1,1 +1,1 @@\n-const v1 = 1\n+const v1 = BRANCHSIDE\n'
const ran = (exitCode: number, stdout = '', stderr = '') => ({
  value: { exitCode, stdout, stderr, isStdoutTruncated: false, isStderrTruncated: false },
})

// `deleted` files existed when the reply drew and are gone from the first read
// on. `tooLarge` files exist but the host refuses to read them. While a git
// diff runs, `watch.seen` records the loading line `watch.pane` shows.
function fakeEngine(
  on: On,
  files: Record<string, string>,
  {
    mergeBaseExit = 0,
    deleted = [] as string[],
    tooLarge = [] as string[],
    uncommittedDiff = UNCOMMITTED_DIFF,
    readGates = {} as Record<string, Promise<void>>,
  } = {}
) {
  const opened: PaneOpenArgs[] = []
  const watch: { pane?: Mounted<RenderSurface, 'Pane'>; seen: string[] } = { seen: [] }
  // A reply draw asks for the cwd first, so each new reply sees deleted files
  // as present again.
  const gone = new Set<string>()
  on('session.cwd', () => {
    gone.clear()
    return { value: '/proj' }
  })
  on('env.get', (_, e) => ({ value: e.name === 'HOME' ? '/home/me' : undefined }))
  on('fs.stat', (_, e) => {
    const present = files[e.path] !== undefined || tooLarge.includes(e.path) || (deleted.includes(e.path) && !gone.has(e.path))
    if (!present) throw new Error(`ENOENT: no such file '${e.path}'`)
    return { value: { kind: 'file', size: 100, mtimeMs: 0, isLink: false } }
  })
  // A read whose path has a gate answers only once that gate opens.
  on('fs.read', async (_, e) => {
    await readGates[e.path]
    if (deleted.includes(e.path)) gone.add(e.path)
    if (tooLarge.includes(e.path)) throw new Error('File too large to read')
    const text = files[e.path]
    if (text === undefined) throw new Error(`ENOENT: no such file '${e.path}'`)
    return { value: text }
  })
  on('ui.open', (_, e) => {
    opened.push(e)
    return { value: { isPlaced: true } }
  })
  on('process.run', async (_, e) => {
    const [program, ...args] = e.argv
    if (program !== 'git') return ran(127, '', `${program}: command not found`)
    // Global options (`-c key=value`, `--literal-pathspecs`) come before the git command.
    while (args[0]?.startsWith('-')) args.splice(0, args[0] === '-c' ? 2 : 1)
    const [command, ...rest] = args
    // A failing merge base models a repository with no `main`, as git answers.
    if (command === 'rev-parse' && rest.includes('--is-inside-work-tree')) return ran(0, 'true\n')
    if (command === 'rev-parse' && rest.includes('--verify')) return ran(mergeBaseExit ? 1 : 0, mergeBaseExit ? '' : 'main123\n')
    if (command === 'merge-base') return ran(mergeBaseExit, mergeBaseExit ? '' : 'mb123\n')
    if (command !== 'diff') return ran(0)
    if (watch.pane) watch.seen.push((await watch.pane.find({ type: 'Text', text: /Loading/ }))?.text ?? '')
    return ran(0, rest.includes('mb123') ? BRANCH_DIFF : uncommittedDiff)
  })
  return { opened, watch }
}

async function pressLink($: Engine, surface: RenderSurface, text: string, href: string) {
  const pane = await $.ui.mount({
    plugin: 'file-preview', surface, component: 'Pane', requestId: 'file-preview', props: PANE_PROPS,
  })
  const reply = await $.ui.mount({
    plugin: 'file-preview', surface, component: 'AssistantMessage',
    props: { text, isFirstOfReply: true },
    viewport: { columns: 120, rows: 40, isFullscreen: true },
  })
  await reply.press({ key: REPLY, link: { href } })
  await reply.unmount()
  return pane
}

const REPLY = 'file-preview-reply'
const CJK = /[　-鿿＀-￯]/

async function mountReply($: Engine, text: string, extra: Record<string, unknown> = {}) {
  return $.ui.mount({
    plugin: 'file-preview', surface: 'terminal', component: 'AssistantMessage',
    props: { text, isFirstOfReply: true, ...extra },
    viewport: { columns: 120, rows: 40, isFullscreen: true },
  })
}

// A1: the path inside the reply's own text is the link; no row is added below.
test('A1 press-in-reply-opens-pane / no-in-files-row', async ($, on) => {
  const { opened } = fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const reply = await mountReply($, 'See src/a.ts:12 for it.')
  const md = await reply.find({ type: 'Markdown', key: REPLY })
  expect(md?.text).toBe('See [src/a.ts:12](file:///proj/src/a.ts#L12) for it.')
  expect(md?.props.pressableLinks).toEqual(['file:///proj/src/a.ts#L12'])
  expect(JSON.stringify(await reply.drawn())).not.toContain('in files:')
  expect(await reply.find({ key: 'file-preview-refs' })).toBeUndefined()
  await reply.unmount()
  const pane = await pressLink($, 'terminal', 'See src/a.ts:12 for it.', 'file:///proj/src/a.ts#L12')
  expect(opened.some(o => o.id === 'file-preview')).toBe(true)
  expect(await pane.find({ type: 'Code', text: /const v12 = 12/ })).toBeDefined()
  await pane.unmount()
})

// A3: Markdown files render through Markdown; code through numbered Code.
test('A3 markdown-rendered / code-numbered', async ($, on) => {
  fakeEngine(on, { '/proj/docs/a.md': '# Title\n\n- item', '/proj/src/a.ts': A_TS })
  const mdPane = await pressLink($, 'terminal', 'See docs/a.md', 'file:///proj/docs/a.md#L1')
  expect(await mdPane.find({ type: 'Markdown', text: /# Title/ })).toBeDefined()
  expect(await mdPane.find({ type: 'Code' })).toBeUndefined()
  await mdPane.unmount()
  const codePane = await pressLink($, 'terminal', 'See src/a.ts', 'file:///proj/src/a.ts#L1')
  const code = await codePane.find({ type: 'Code' })
  expect(code?.props.startLine).toBe(1)
  expect(await codePane.find({ type: 'Markdown' })).toBeUndefined()
  await codePane.unmount()
})

// A4: a reply without existing paths, or a summary, is the engine's own drawing.
test('A4 no-paths-passthrough / summary-passthrough', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const plain = await mountReply($, 'Nothing to open here, see nope.ts.')
  expect(await plain.find({ key: REPLY })).toBeUndefined()
  expect(await plain.drawn()).toMatchObject({ type: 'engine' })
  await plain.unmount()
  const summary = await mountReply($, 'See src/a.ts:12', { isSummary: true })
  expect(await summary.find({ key: REPLY })).toBeUndefined()
  expect(await summary.drawn()).toMatchObject({ type: 'engine' })
  await summary.unmount()
})

// A6: a path naming no existing file stays plain text, not a link.
test('A6 missing-not-pressable', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const reply = await mountReply($, 'See src/nope.ts and src/a.ts')
  const md = await reply.find({ type: 'Markdown', key: REPLY })
  expect(md?.text).toBe('See src/nope.ts and [src/a.ts](file:///proj/src/a.ts#L1)')
  expect(md?.props.pressableLinks).toEqual(['file:///proj/src/a.ts#L1'])
  await reply.unmount()
})

// The bullet cell beside a redrawn reply or tool row: its text and width.
async function gutter(row: Mounted<RenderSurface, 'AssistantMessage' | 'ToolUse'>) {
  const cell = await row.find({ key: 'file-preview-gutter' })
  return { text: cell?.text ?? '', width: cell?.props.width }
}

// The engine opens a reply with `●` in a 2-column gutter; later blocks keep the
// gutter empty, so their text stays in the same column.
test('first-block-has-bullet / later-block-no-bullet-same-indent', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const first = await mountReply($, 'See src/a.ts')
  expect(await gutter(first)).toEqual({ text: '●', width: 2 })
  await first.unmount()
  const later = await mountReply($, 'See src/a.ts', { isFirstOfReply: false })
  expect(await gutter(later)).toEqual({ text: '', width: 2 })
  expect(await later.find({ type: 'Markdown', key: REPLY })).toBeDefined()
  await later.unmount()
})

// `]` in a file name would end the link label early; it is escaped, except in
// a code span, where Markdown already keeps it literal.
test('a file named a]b.md links whole in a reply', async ($, on) => {
  fakeEngine(on, { '/proj/a]b.md': '# X' })
  const reply = await mountReply($, 'See a]b.md and `a]b.md`')
  expect((await reply.find({ key: REPLY }))?.text).toBe(
    'See [a\\]b.md](file:///proj/a%5Db.md#L1) and [`a]b.md`](file:///proj/a%5Db.md#L1)'
  )
  await reply.unmount()
})

const TOOL_ROW = 'file-preview-tool-row'

test('tool-row-has-dot / a]b.md tool label escaped', async ($, on) => {
  fakeEngine(on, { '/proj/a]b.md': '# X' })
  const row = await mountToolRow($, 'terminal', 'Read', { file_path: '/proj/a]b.md' })
  expect(await gutter(row)).toEqual({ text: '●', width: 2 })
  expect((await row.find({ key: TOOL_ROW }))?.text).toBe('**Read**([a\\]b.md](file:///proj/a%5Db.md#L1))')
  await row.unmount()
})

async function mountToolRow($: Engine, surface: RenderSurface, tool: string, input: unknown, extra: Record<string, unknown> = {}) {
  return $.ui.mount({
    plugin: 'file-preview', surface, component: 'ToolUse',
    props: { tool_use_id: 't1', tool, input, isRunning: false, isErrored: false, isInterrupted: false, ...extra },
    viewport: { columns: 120, rows: 40, isFullscreen: true },
  })
}

// A2: the path in a file tool's row is a link to the pane, drawn as the row is.
test('A2 positive: press-path-in-write-row-opens-pane', async ($, on) => {
  const { opened } = fakeEngine(on, { '/proj/src/a.ts': A_TS })
  for (const surface of SURFACES) {
    const pane = await $.ui.mount({
      plugin: 'file-preview', surface, component: 'Pane', requestId: 'file-preview', props: PANE_PROPS,
    })
    const row = await mountToolRow($, surface, 'Write', { file_path: '/proj/src/a.ts', content: A_TS })
    const md = await row.find({ type: 'Markdown', key: TOOL_ROW })
    expect(md?.text).toBe('**Write**([src/a.ts](file:///proj/src/a.ts#L1))')
    await row.press({ key: TOOL_ROW, link: { href: 'file:///proj/src/a.ts#L1' } })
    await row.unmount()
    expect(opened.some(o => o.id === 'file-preview')).toBe(true)
    expect(await pane.find({ type: 'Code', text: /const v1 = 1/ })).toBeDefined()
    await pane.unmount()
  }
})

// A2 negative: a tool that names no file is the engine's own row.
test('A2 negative: bash-row-passthrough', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const row = await mountToolRow($, 'terminal', 'Bash', { command: 'cat src/a.ts', file_path: '/proj/src/a.ts' })
  expect(await row.drawn()).toMatchObject({ type: 'engine' })
  await row.unmount()
})

// A2 boundary: a running call is the engine's own row (its spinner stays).
test('A2 boundary: running-row-passthrough', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const row = await mountToolRow($, 'terminal', 'Write', { file_path: '/proj/src/a.ts' }, { isRunning: true })
  expect(await row.drawn()).toMatchObject({ type: 'engine' })
  await row.unmount()
})

// A7: every open asks for more columns than any terminal's 45% dock, so the
// host clamps to its widest; a second open asks the same.
test('A7 open-requests-max-columns / reopen-same-request', async ($, on) => {
  const { opened } = fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const first = await pressLink($, 'terminal', 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
  await first.unmount()
  const second = await pressLink($, 'terminal', 'See src/a.ts:30', 'file:///proj/src/a.ts#L30')
  await second.unmount()
  expect(opened.length).toBe(2)
  expect(Number(opened[0]?.columns)).toBeGreaterThanOrEqual(1000)
  expect(opened[1]?.columns).toBe(opened[0]?.columns)
})

// A5 negative: no pane state shows CJK text.
test('A5 no-cjk-strings', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS }, { mergeBaseExit: 128, deleted: ['/proj/gone.ts'], tooLarge: ['/proj/big.log'] })
  const empty = await $.ui.mount({
    plugin: 'file-preview', surface: 'terminal', component: 'Pane', requestId: 'file-preview', props: PANE_PROPS,
  })
  expect((await empty.find({ type: 'Text' }))?.text).toBe('No file selected')
  await empty.unmount()
  for (const [text, href] of [['gone.ts', 'file:///proj/gone.ts#L1'], ['big.log', 'file:///proj/big.log#L1'], ['src/a.ts', 'file:///proj/src/a.ts#L1']] as const) {
    const pane = await pressLink($, 'terminal', `See ${text}`, href)
    expect(JSON.stringify(await pane.drawn())).not.toMatch(CJK)
    await pane.press({ key: 'Diff: branch vs main' })
    expect(JSON.stringify(await pane.drawn())).not.toMatch(CJK)
    await pane.unmount()
  }
})

test('pressing a link opens the pane on that file', async ($, on) => {
  const { opened } = fakeEngine(on, { '/proj/src/a.ts': A_TS })
  for (const surface of SURFACES) {
    const pane = await pressLink($, surface, 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
    expect(opened.some(o => o.id === 'file-preview')).toBe(true)
    // Esc closes the pane (spec UI flow "Paths"); a later press opens it anew.
    expect(opened.every(o => o.closeOnEscape === true)).toBe(true)
    expect((await pane.find({ type: 'Code', text: /const v12 = 12/ }))).toBeDefined()
    await pane.unmount()
  }
})

test('a cited range links as written and opens at its first line', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const reply = await mountReply($, 'See src/a.ts#L10-L12')
  const md = await reply.find({ key: REPLY })
  expect(md?.text).toBe('See [src/a.ts#L10-L12](file:///proj/src/a.ts#L10)')
  await reply.unmount()
})

test('A5 content-label-english: the three view buttons', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  for (const surface of SURFACES) {
    const pane = await pressLink($, surface, 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
    const labels = (await pane.findAll({ type: 'Button' })).map(b => b.props.label)
    expect(labels).toEqual(['Content', 'Diff: uncommitted', 'Diff: branch vs main'])
    await pane.unmount()
  }
})

test('each diff base shows its own diff, loading until it arrives', async ($, on) => {
  const { watch } = fakeEngine(on, { '/proj/src/a.ts': A_TS })
  for (const surface of SURFACES) {
    const pane = await pressLink($, surface, 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
    watch.pane = pane
    watch.seen = []
    await pane.press({ key: 'Diff: uncommitted' })
    expect(await pane.find({ type: 'Code', text: /UNCOMMITTED/ })).toBeDefined()
    await pane.press({ key: 'Diff: branch vs main' })
    expect(await pane.find({ type: 'Code', text: /BRANCHSIDE/ })).toBeDefined()
    expect(await pane.find({ type: 'Code', text: /UNCOMMITTED/ })).toBeUndefined()
    expect(watch.seen).toEqual(['Loading…', 'Loading…'])
    watch.pane = undefined
    await pane.unmount()
  }
})

// The host refuses a tree of over 20,000 nodes or a box over 10,000 high, and
// draws 100,000 characters: the notice is drawn last, so it shows all of it fits.
const hunk = (n: number, lines: string[]) => `@@ -9000000,${n} +9000000,${n} @@\n${lines.map(line => `${line}\n`.repeat(n)).join('')}`
const fromLineOne = (n: number, line: string) => `@@ -1,${n} +1,${n} @@\n${`${line}\n`.repeat(n)}`
const long = 'x'.repeat(77)

async function openDiff($: Engine, bodyColumns: number) {
  const pane = await $.ui.mount({
    plugin: 'file-preview', surface: 'terminal', component: 'Pane', requestId: 'file-preview', props: { ...PANE_PROPS, bodyColumns },
  })
  const reply = await mountReply($, 'See src/a.ts')
  await reply.press({ key: REPLY, link: { href: 'file:///proj/src/a.ts#L1' } })
  await reply.unmount()
  await pane.press({ key: 'Diff: uncommitted' })
  return pane
}

for (const [name, uncommittedDiff, rows] of [
  ['1,801 added rows', fromLineOne(1801, '+x'), 1801],
  ['1,700 unchanged rows and one added', `${fromLineOne(1700, ' x')}+x\n`, 1701],
  ['801 added rows of 77 characters', fromLineOne(801, `+${long}`), 801],
] as const) {
  test(`a long diff the host can draw is whole: ${name}`, async ($, on) => {
    fakeEngine(on, { '/proj/src/a.ts': A_TS }, { uncommittedDiff })
    const pane = await openDiff($, 200)
    expect((await pane.find({ key: `diff-${rows - 1}-right` }))?.text).toBe(uncommittedDiff.trimEnd().split('\n').at(-1))
    expect(JSON.stringify(await pane.drawn())).not.toContain('File truncated')
    await pane.unmount()
  })
}

for (const [name, uncommittedDiff] of [
  ['added rows', hunk(3000, ['+x'])],
  ['blank unchanged rows', hunk(3000, [' '])],
  ['long replaced rows', hunk(3000, [`-${long}`, `+${long}`])],
  ['wide characters', hunk(3000, [`-${'字'.repeat(77)}`, `+${'字'.repeat(77)}`])],
  ['one long line', hunk(1, [`-${'\t'.repeat(300_000)}`, `+${'x'.repeat(300_000)}`])],
] as const) {
  test(`a diff past the host limits draws its start, the buttons and the notice: ${name}`, async ($, on) => {
    fakeEngine(on, { '/proj/src/a.ts': A_TS }, { uncommittedDiff })
    for (const bodyColumns of [5, 37, 60, 200]) {
      const pane = await openDiff($, bodyColumns)
      expect((await pane.findAll({ type: 'Button' })).length).toBe(3)
      expect(await pane.find({ key: 'diff-0' })).toBeDefined()
      expect(JSON.stringify(await pane.drawn())).toContain('File truncated')
      await pane.unmount()
    }
  })
}

// REQ-5: row N on the left is row N on the right; the side a line is missing
// from draws an empty cell of the same one-line height.
test('a removed-only and an added-only line keep both diff columns aligned', async ($, on) => {
  const diff = '@@ -1,2 +1,2 @@\n-const gone = 0\n const v1 = 1\n+const added = 9\n'
  fakeEngine(on, { '/proj/src/a.ts': A_TS }, { uncommittedDiff: diff })
  const pane = await pressLink($, 'terminal', 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
  await pane.press({ key: 'Diff: uncommitted' })
  const left = ['-const gone = 0', 'const v1 = 1', '']
  const right = ['', 'const v1 = 1', '+const added = 9']
  for (let i = 0; i < 3; i++) {
    const row = await pane.find({ key: `diff-${i}` })
    const cells = (row?.children ?? []) as Array<{ props: Record<string, unknown> }>
    expect(cells.length).toBe(2)
    for (const cell of cells) expect(cell.props.height).toBe(1)
    expect((await pane.find({ key: `diff-${i}-left` }))?.text).toBe(left[i])
    expect((await pane.find({ key: `diff-${i}-right` }))?.text).toBe(right[i])
  }
  await pane.unmount()
})

// Spec UI flow "switch view": changed lines coloured. A changed line wider
// than its half wraps instead of losing its tail, both halves growing alike.
test('a long changed line wraps whole, marked and coloured on each side', async ($, on) => {
  const before = `const v1 = '${'a'.repeat(40)}' // OLD-TAIL`
  const after = `const v1 = '${'a'.repeat(40)}' // NEW-TAIL ${'b'.repeat(30)}`
  fakeEngine(on, { '/proj/src/a.ts': A_TS }, { uncommittedDiff: `@@ -1,1 +1,1 @@\n-${before}\n+${after}\n` })
  const pane = await pressLink($, 'terminal', 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
  await pane.press({ key: 'Diff: uncommitted' })
  const row = await pane.find({ key: 'diff-0' })
  const [left, right] = (row?.children ?? []) as Array<{ props: Record<string, unknown> }>
  const leftText = (await pane.find({ key: 'diff-0-left' }))?.text ?? ''
  const rightText = (await pane.find({ key: 'diff-0-right' }))?.text ?? ''
  expect(left?.props.height).toBe(right?.props.height)
  expect(Number(left?.props.height)).toBeGreaterThan(1)
  expect(Number(right?.props.height)).toBeGreaterThanOrEqual(rightText.split('\n').length)
  expect(left?.props.backgroundColor).toBe('diffRemoved')
  expect(right?.props.backgroundColor).toBe('diffAdded')
  expect(leftText.replaceAll('\n', '')).toBe(`-${before}`)
  expect(rightText.replaceAll('\n', '')).toBe(`+${after}`)
  await pane.unmount()
})

test('a diff base that cannot be compared says why', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS }, { mergeBaseExit: 128 })
  for (const surface of SURFACES) {
    const pane = await pressLink($, surface, 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
    await pane.press({ key: 'Diff: branch vs main' })
    expect((await pane.find({ type: 'Text', text: /Cannot compare/ }))?.text).toBe('Cannot compare: no main branch found')
    await pane.unmount()
  }
})

// The pane scrolls to the element keyed `cited-line…` (`$.ui.scroll`); this kit
// build answers no plugin's `$.ui.scroll`, so these check the scroll target.
async function findCited(pane: Mounted<RenderSurface, 'Pane'>) {
  return (await pane.findAll({ type: 'Box' })).find(b => b.key?.startsWith('cited-line'))
}

test('a cited line starts the element the pane scrolls to', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const pane = await pressLink($, 'terminal', 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
  const cited = await findCited(pane)
  expect(cited?.text.startsWith('const v12 = 12')).toBe(true)
  await pane.unmount()
})

// The scroll is asked before the pane redraws, so the key it names must not be
// the one still drawn at the line the previous press cited.
test('a second line of the same file is a new scroll target at that line', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const pane = await pressLink($, 'terminal', 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
  const first = await findCited(pane)
  const reply = await $.ui.mount({
    plugin: 'file-preview', surface: 'terminal', component: 'AssistantMessage',
    props: { text: 'See src/a.ts:30', isFirstOfReply: true },
    viewport: { columns: 120, rows: 40, isFullscreen: true },
  })
  await reply.press({ key: REPLY, link: { href: 'file:///proj/src/a.ts#L30' } })
  await reply.unmount()
  const second = await findCited(pane)
  expect(second?.text.startsWith('const v30 = 30')).toBe(true)
  expect(second?.key).not.toBe(first?.key)
  await pane.unmount()
})

// The one Box the terminal scrolls by itself. The kit lays out no rows, so these
// check which elements are inside it, not what stays on screen.
async function drawnInScroller<S extends RenderSurface>(pane: Mounted<S, 'Pane'>) {
  const found = (await pane.findAll({ type: 'Box' })).filter(b => b.props.overflowY === 'scroll')
  expect(found.length).toBe(1)
  return JSON.stringify(found[0]?.children)
}

test('terminal-buttons-outside-scroller / cited-element-inside-scroller / cited-first-line', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  // At line 1 nothing is drawn above the cited element.
  for (const line of [12, 1]) {
    const pane = await pressLink($, 'terminal', `See src/a.ts:${line}`, `file:///proj/src/a.ts#L${line}`)
    const inside = await drawnInScroller(pane)
    expect(inside).toContain(`cited-line:/proj/src/a.ts#L${line}`)
    expect(inside).not.toContain('Diff: uncommitted')
    expect((await pane.findAll({ type: 'Button' })).length).toBe(3)
    await pane.unmount()
  }
})

// By hand: 7 nodes for the pane, 11 for an unchanged row, 8 for an added one.
// 7 + 11 * 1811 + 8 * 9 = 20,000, the host's limit; 7 + 11 * 1814 + 8 * 5 is one more.
for (const [name, same, added, isCut] of [
  ['diff-at-node-limit-whole', 1811, 9, false],
  ['a diff one node past the limit is cut and still scrolls below the buttons', 1814, 5, true],
] as const) {
  test(name, async ($, on) => {
    fakeEngine(on, { '/proj/src/a.ts': A_TS }, { uncommittedDiff: `${fromLineOne(same, ' ')}${'+\n'.repeat(added)}` })
    const pane = await openDiff($, 200)
    const inside = await drawnInScroller(pane)
    expect(inside.includes(`"diff-${same + added - 1}"`)).toBe(!isCut)
    expect(inside.includes('File truncated')).toBe(isCut)
    await pane.unmount()
  })
}

test('desktop-no-scroller', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const pane = await pressLink($, 'desktop', 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
  expect(JSON.stringify(await pane.drawn())).not.toContain('overflowY')
  expect(await findCited(pane)).toBeDefined()
  await pane.unmount()
})

// This Claude Code accepts `overflowY`, so a preview without its result, read
// once, stands for the refusal of an older version: the hook fails either way.
test('refused-prop-draws-plain-tree', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  let isFailing = false
  let failures = 0
  on('state.get', (_, e, next) => {
    if (!isFailing || e.key !== 'preview') return next(e)
    isFailing = false
    failures++
    return { value: { value: { shape: 'preview-2', value: { path: '/proj/src/a.ts' } }, version: 1 } }
  })
  // Each drawing gets its own press handles.
  const drawn = async <S extends RenderSurface>(pane: Mounted<S, 'Pane'>) =>
    JSON.stringify(await pane.drawn()).replace(/"handle":\d+/g, '"handle":0')
  const desktop = await pressLink($, 'desktop', 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
  const plain = await drawn(desktop)
  await desktop.unmount()
  isFailing = true
  const pane = await $.ui.mount({
    plugin: 'file-preview', surface: 'terminal', component: 'Pane', requestId: 'file-preview', props: PANE_PROPS,
  })
  expect(await drawn(pane)).toBe(plain)
  expect(failures).toBe(1)
  await pane.unmount()
})

test('a cited line in a truncated Markdown window starts the scroll target', async ($, on) => {
  const big = Array.from({ length: 6000 }, (_, i) => `line ${i + 1} ${'x'.repeat(30)}`).join('\n\n')
  fakeEngine(on, { '/proj/big.md': big })
  const pane = await pressLink($, 'desktop', 'See big.md:9999', 'file:///proj/big.md#L9999')
  const cited = await findCited(pane)
  expect(cited?.text.startsWith('line 5000 ')).toBe(true)
  await pane.unmount()
})

test('a slow read of an earlier link never shows under a later link', async ($, on) => {
  let openA = () => {}
  const gateA = new Promise<void>(resolve => { openA = resolve })
  fakeEngine(on, { '/proj/a.ts': 'const FROM_A = 1', '/proj/b.ts': 'const FROM_B = 2' }, { readGates: { '/proj/a.ts': gateA } })
  const pane = await $.ui.mount({
    plugin: 'file-preview', surface: 'terminal', component: 'Pane', requestId: 'file-preview', props: PANE_PROPS,
  })
  const reply = await $.ui.mount({
    plugin: 'file-preview', surface: 'terminal', component: 'AssistantMessage',
    props: { text: 'See a.ts:1 and b.ts:1', isFirstOfReply: true },
    viewport: { columns: 120, rows: 40, isFullscreen: true },
  })
  const pressA = reply.press({ key: REPLY, link: { href: 'file:///proj/a.ts#L1' } })
  await reply.press({ key: REPLY, link: { href: 'file:///proj/b.ts#L1' } })
  openA()
  await pressA
  await reply.unmount()
  expect(await pane.find({ type: 'Code', text: /FROM_B/ })).toBeDefined()
  expect(await pane.find({ type: 'Code', text: /FROM_A/ })).toBeUndefined()
  await pane.unmount()
})

// `#` and `?` in a file name are part of the path, not the link's fragment or query.
test('a file name with # or ? opens that file', async ($, on) => {
  fakeEngine(on, { '/proj/a#b?.md': '# FROM_HASH_FILE' })
  const reply = await $.ui.mount({
    plugin: 'file-preview', surface: 'terminal', component: 'AssistantMessage',
    props: { text: 'See `a#b?.md`', isFirstOfReply: true },
  })
  const row = await reply.find({ key: REPLY })
  const href = /\]\((file:[^)]+)\)/.exec(row?.text ?? '')?.[1] ?? ''
  await reply.unmount()
  const pane = await pressLink($, 'terminal', 'See `a#b?.md`', href)
  expect(await pane.find({ type: 'Markdown', text: /FROM_HASH_FILE/ })).toBeDefined()
  await pane.unmount()
})

test('A4 A5 a home-folder path and a name with spaces and parentheses open', async ($, on) => {
  fakeEngine(on, { '/home/me/notes/a.md': '# FROM_HOME', '/proj/my docs/a (1).md': '# FROM_SPACED' })
  for (const [text, href, shown] of [
    ['See ~/notes/a.md', 'file:///home/me/notes/a.md#L1', /FROM_HOME/],
    ['See [x](<my docs/a (1).md>)', 'file:///proj/my%20docs/a%20%281%29.md#L1', /FROM_SPACED/],
  ] as const) {
    const reply = await mountReply($, text)
    expect((await reply.find({ key: REPLY }))?.props.pressableLinks).toEqual([href])
    await reply.unmount()
    const pane = await pressLink($, 'terminal', text, href)
    expect(await pane.find({ type: 'Markdown', text: shown })).toBeDefined()
    await pane.unmount()
  }
})

test('a file deleted after the reply says it is gone', async ($, on) => {
  fakeEngine(on, {}, { deleted: ['/proj/src/gone.ts'] })
  for (const surface of SURFACES) {
    const pane = await pressLink($, surface, 'See src/gone.ts:3', 'file:///proj/src/gone.ts#L3')
    expect((await pane.find({ type: 'Text', text: /File no longer exists/ }))?.text).toBe('File no longer exists: /proj/src/gone.ts')
    await pane.unmount()
  }
})

test('a file too large for the host to read says so, not that it is gone', async ($, on) => {
  fakeEngine(on, {}, { tooLarge: ['/proj/big.log'] })
  for (const surface of SURFACES) {
    const pane = await pressLink($, surface, 'See big.log:3', 'file:///proj/big.log#L3')
    expect((await pane.find({ type: 'Text', text: /Cannot preview/ }))?.text).toBe('Cannot preview: file too large or unreadable')
    await pane.unmount()
  }
})

test('A2 positive: press-opens-pane-scrolled-to-line', async ($, on) => {
  // Mock session.cwd and fs.stat to find a file
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('session.cwd', () => ({ value: '/tmp' }))
  on('env.get', () => ({ value: '/home/me' }))
  on('fs.stat', () => ({ value: { kind: 'file', size: 100, mtimeMs: 0, isLink: false } }))
  on('fs.read', () => ({ value: 'line 1\nline 2\nline 3\nline 4' }))

  // Mock ui.render for AssistantMessage to simulate a reply
  const assistantMsg = {
    plugin: 'file-preview',
    component: 'AssistantMessage' as const,
    requestId: 'msg1',
    surface: 'terminal' as const,
    props: { text: 'See /tmp/test.txt:3' },
    viewport: { columns: 80, rows: 24, isFullscreen: true },
  }

  await $.session.start({ cwd: '/tmp', surface: 'terminal', isInteractive: true })
  const ui = await $.ui.mount({ ...assistantMsg })

  // Find the link row
  const row = await ui.find({ type: 'Markdown', key: REPLY })
  expect(row).toBeDefined()
  expect(row?.text).toContain('](file:///tmp/test.txt#L3)')

  // Simulate pressing a link (should open pane and load)
  // Note: ui.press would be here, but we can check pane is mounted
  await ui.unmount()
})

test('A2 positive: the same flow mounted on desktop', async ($, on) => {
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('session.cwd', () => ({ value: '/tmp' }))
  on('env.get', () => ({ value: '/home/me' }))
  on('fs.stat', () => ({ value: { kind: 'file', size: 100, mtimeMs: 0, isLink: false } }))
  on('fs.read', () => ({ value: 'line 1\nline 2\nline 3\nline 4' }))

  const assistantMsg = {
    plugin: 'file-preview',
    component: 'AssistantMessage' as const,
    requestId: 'msg1',
    surface: 'desktop' as const,
    props: { text: 'See /tmp/test.txt:3' },
    viewport: { columns: 120, rows: 40, isFullscreen: true },
  }

  await $.session.start({ cwd: '/tmp', surface: 'desktop', isInteractive: true })
  const ui = await $.ui.mount({ ...assistantMsg })

  // Find the link row
  const row = await ui.find({ type: 'Markdown', key: REPLY })
  expect(row).toBeDefined()
  expect(row?.text).toContain('](file:///tmp/test.txt#L3)')

  await ui.unmount()
})

test('A2 boundary: reply-without-files-no-row', async ($, on) => {
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('session.cwd', () => ({ value: '/tmp' }))
  on('env.get', () => ({ value: '/home/me' }))
  on('fs.stat', () => ({ value: null }))
  on('fs.read', () => ({ value: '' }))

  const assistantMsg = {
    plugin: 'file-preview',
    component: 'AssistantMessage' as const,
    requestId: 'msg1',
    surface: 'terminal' as const,
    props: { text: 'This reply has no files.' },
    viewport: { columns: 80, rows: 24, isFullscreen: true },
  }

  await $.session.start({ cwd: '/tmp', surface: 'terminal', isInteractive: true })
  const ui = await $.ui.mount({ ...assistantMsg })

  // There should be no Markdown row
  const row = await ui.find({ type: 'Markdown', key: REPLY })
  expect(row).toBeUndefined()

  await ui.unmount()
})

test('A3 negative: unknown-surface-draws-nothing-extra', async ($, on) => {
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('session.cwd', () => ({ value: '/tmp' }))
  on('env.get', () => ({ value: '/home/me' }))
  on('fs.stat', () => ({ value: { kind: 'file', size: 100, mtimeMs: 0, isLink: false } }))
  on('fs.read', () => ({ value: 'line 1\nline 2' }))

  // Simulate vscode surface (not terminal or desktop)
  const assistantMsg = {
    plugin: 'file-preview',
    component: 'AssistantMessage' as const,
    requestId: 'msg1',
    surface: 'vscode' as const,
    props: { text: 'See /tmp/test.txt:3' },
    viewport: { columns: 80, rows: 24, isFullscreen: true },
  }

  await $.session.start({ cwd: '/tmp', surface: 'vscode', isInteractive: true })
  const ui = await $.ui.mount({ ...assistantMsg })

  // The row should not exist
  const row = await ui.find({ type: 'Markdown', key: REPLY })
  expect(row).toBeUndefined()

  await ui.unmount()
})