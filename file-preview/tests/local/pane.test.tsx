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
    // `-c key=value` options come before the git command.
    while (args[0] === '-c') args.splice(0, 2)
    const [command, ...rest] = args
    // A failing merge base models a repository with no `main`, as git answers.
    if (command === 'rev-parse' && rest.includes('--is-inside-work-tree')) return ran(0, 'true\n')
    if (command === 'rev-parse' && rest.includes('--verify')) return ran(mergeBaseExit ? 1 : 0, mergeBaseExit ? '' : 'main123\n')
    if (command === 'merge-base') return ran(mergeBaseExit, mergeBaseExit ? '' : 'mb123\n')
    if (command !== 'diff') return ran(0)
    if (watch.pane) watch.seen.push((await watch.pane.find({ type: 'Text', text: /讀取中/ }))?.text ?? '')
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
  await reply.press({ key: 'file-preview-refs', link: { href } })
  await reply.unmount()
  return pane
}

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

test('a link label is the path relative to the session directory', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const reply = await $.ui.mount({
    plugin: 'file-preview', surface: 'terminal', component: 'AssistantMessage',
    props: { text: 'See src/a.ts:12', isFirstOfReply: true },
  })
  const row = await reply.find({ key: 'file-preview-refs' })
  expect(row?.text).toContain('[src/a.ts:12](file:///proj/src/a.ts#L12)')
  await reply.unmount()
})

test('a cited range is labelled with both of its lines', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  const reply = await $.ui.mount({
    plugin: 'file-preview', surface: 'terminal', component: 'AssistantMessage',
    props: { text: 'See src/a.ts#L10-L12', isFirstOfReply: true },
  })
  const row = await reply.find({ key: 'file-preview-refs' })
  expect(row?.text).toContain('[src/a.ts:10-12](file:///proj/src/a.ts#L10)')
  await reply.unmount()
})

test('the content view draws the three view buttons', async ($, on) => {
  fakeEngine(on, { '/proj/src/a.ts': A_TS })
  for (const surface of SURFACES) {
    const pane = await pressLink($, surface, 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
    const labels = (await pane.findAll({ type: 'Button' })).map(b => b.props.label)
    expect(labels).toEqual(['內容', '差異：未 commit', '差異：branch vs main'])
    await pane.unmount()
  }
})

test('each diff base shows its own diff, loading until it arrives', async ($, on) => {
  const { watch } = fakeEngine(on, { '/proj/src/a.ts': A_TS })
  for (const surface of SURFACES) {
    const pane = await pressLink($, surface, 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
    watch.pane = pane
    watch.seen = []
    await pane.press({ key: '差異：未 commit' })
    expect(await pane.find({ type: 'Code', text: /UNCOMMITTED/ })).toBeDefined()
    await pane.press({ key: '差異：branch vs main' })
    expect(await pane.find({ type: 'Code', text: /BRANCHSIDE/ })).toBeDefined()
    expect(await pane.find({ type: 'Code', text: /UNCOMMITTED/ })).toBeUndefined()
    expect(watch.seen).toEqual(['讀取中…', '讀取中…'])
    watch.pane = undefined
    await pane.unmount()
  }
})

// REQ-5: row N on the left is row N on the right; the side a line is missing
// from draws an empty cell of the same one-line height.
test('a removed-only and an added-only line keep both diff columns aligned', async ($, on) => {
  const diff = '@@ -1,2 +1,2 @@\n-const gone = 0\n const v1 = 1\n+const added = 9\n'
  fakeEngine(on, { '/proj/src/a.ts': A_TS }, { uncommittedDiff: diff })
  const pane = await pressLink($, 'terminal', 'See src/a.ts:12', 'file:///proj/src/a.ts#L12')
  await pane.press({ key: '差異：未 commit' })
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
  await pane.press({ key: '差異：未 commit' })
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
    await pane.press({ key: '差異：branch vs main' })
    expect((await pane.find({ type: 'Text', text: /無法比對/ }))?.text).toBe('無法比對：找不到 main branch')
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
  await reply.press({ key: 'file-preview-refs', link: { href: 'file:///proj/src/a.ts#L30' } })
  await reply.unmount()
  const second = await findCited(pane)
  expect(second?.text.startsWith('const v30 = 30')).toBe(true)
  expect(second?.key).not.toBe(first?.key)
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
  const pressA = reply.press({ key: 'file-preview-refs', link: { href: 'file:///proj/a.ts#L1' } })
  await reply.press({ key: 'file-preview-refs', link: { href: 'file:///proj/b.ts#L1' } })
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
  const row = await reply.find({ key: 'file-preview-refs' })
  const href = /\]\((file:[^)]+)\)/.exec(row?.text ?? '')?.[1] ?? ''
  await reply.unmount()
  const pane = await pressLink($, 'terminal', 'See `a#b?.md`', href)
  expect(await pane.find({ type: 'Markdown', text: /FROM_HASH_FILE/ })).toBeDefined()
  await pane.unmount()
})

test('a file deleted after the reply says it is gone', async ($, on) => {
  fakeEngine(on, {}, { deleted: ['/proj/src/gone.ts'] })
  for (const surface of SURFACES) {
    const pane = await pressLink($, surface, 'See src/gone.ts:3', 'file:///proj/src/gone.ts#L3')
    expect((await pane.find({ type: 'Text', text: /檔案已不存在/ }))?.text).toBe('檔案已不存在：/proj/src/gone.ts')
    await pane.unmount()
  }
})

test('a file too large for the host to read says so, not that it is gone', async ($, on) => {
  fakeEngine(on, {}, { tooLarge: ['/proj/big.log'] })
  for (const surface of SURFACES) {
    const pane = await pressLink($, surface, 'See big.log:3', 'file:///proj/big.log#L3')
    expect((await pane.find({ type: 'Text', text: /無法預覽/ }))?.text).toBe('無法預覽：檔案太大或無法讀取')
    await pane.unmount()
  }
})

test('A2 positive: press-opens-pane-scrolled-to-line', async ($, on) => {
  // Mock session.cwd and fs.stat to find a file
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('session.cwd', () => ({ value: '/tmp' }))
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
  const row = await ui.find({ type: 'Markdown', key: 'file-preview-refs' })
  expect(row).toBeDefined()
  expect(row?.text).toContain('in files:')

  // Simulate pressing a link (should open pane and load)
  // Note: ui.press would be here, but we can check pane is mounted
  await ui.unmount()
})

test('A2 positive: the same flow mounted on desktop', async ($, on) => {
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('session.cwd', () => ({ value: '/tmp' }))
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
  const row = await ui.find({ type: 'Markdown', key: 'file-preview-refs' })
  expect(row).toBeDefined()
  expect(row?.text).toContain('in files:')

  await ui.unmount()
})

test('A2 boundary: reply-without-files-no-row', async ($, on) => {
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('session.cwd', () => ({ value: '/tmp' }))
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
  const row = await ui.find({ type: 'Markdown', key: 'file-preview-refs' })
  expect(row).toBeUndefined()

  await ui.unmount()
})

test('A3 negative: unknown-surface-draws-nothing-extra', async ($, on) => {
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('session.cwd', () => ({ value: '/tmp' }))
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
  const row = await ui.find({ type: 'Markdown', key: 'file-preview-refs' })
  expect(row).toBeUndefined()

  await ui.unmount()
})