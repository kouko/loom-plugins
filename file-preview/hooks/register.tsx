import type { Register, EngineInterface, RenderElement, RenderInput } from 'claude-code'
import { atom, read, update } from 'claude-code'
import { findFileRefs } from './refs'
import { loadPreview } from './preview'
import type { Preview } from './preview'
import { loadDiff } from './diff'
import type { DiffResult, RunFn } from './diff'

const PANE = 'file-preview'

// The element the pane scrolls to: the part of the preview that starts at the
// cited line. The scroll is asked before the pane redraws, so its key names the
// file and line: a key shared by every press still sat at the previous press's
// line and the pane landed there.
function citedKey(path: string, line: number): string {
  return `cited-line:${path}#L${line}`
}

type DiffView = 'diff-uncommitted' | 'diff-branch'
type View = 'content' | DiffView
type DiffLoaded = { path: string; result: DiffResult }
type DiffsByBase = { uncommitted?: DiffLoaded; branch?: DiffLoaded }
type PreviewLoaded = { path: string; result: Preview }

const VIEWS: ReadonlyArray<readonly [View, string]> = [
  ['content', '內容'],
  ['diff-uncommitted', '差異：未 commit'],
  ['diff-branch', '差異：branch vs main'],
]

const preview = atom({ plugin: 'file-preview', key: 'preview' } as const, null, { shape: 'preview-2' })
const diffs = atom({ plugin: 'file-preview', key: 'diff' } as const, {}, { shape: 'diff-2' })
const currentPath = atom({ plugin: 'file-preview', key: 'currentPath' } as const, '', { shape: 'path-1' })
const currentLine = atom({ plugin: 'file-preview', key: 'currentLine' } as const, undefined, { shape: 'line-1' })
const currentView = atom({ plugin: 'file-preview', key: 'currentView' } as const, 'content' as View, { shape: 'view-1' })

function baseOf(view: DiffView): 'uncommitted' | 'branch' {
  return view === 'diff-branch' ? 'branch' : 'uncommitted'
}

function dirOf(path: string): string {
  return path.slice(0, path.lastIndexOf('/')) || '/'
}

function labelOf(path: string, cwd: string): string {
  const prefix = cwd.endsWith('/') ? cwd : `${cwd}/`
  return path.startsWith(prefix) ? path.slice(prefix.length) : path
}

// git in the file's own folder, so the file's repository answers; a run that
// cannot start reads as a failed git, never as a pane stuck loading.
function gitIn($: EngineInterface, dir: string): RunFn {
  return async argv => {
    try {
      const ran = await $.process.run(['git', ...argv], { cwd: dir, timeoutMs: 5000 })
      return { exitCode: ran.exitCode, stdout: ran.stdout, stderr: ran.stderr }
    } catch (err) {
      return { exitCode: 1, stdout: '', stderr: String(err) }
    }
  }
}

async function openPreview($: EngineInterface, href: string): Promise<void> {
  const url = new URL(href)
  const path = decodeURIComponent(url.pathname)
  const cited = /^#L(\d+)/.exec(url.hash)?.[1]
  const line = cited === undefined ? undefined : Number(cited)

  await update($, currentPath, () => path)
  await update($, currentLine, () => line)
  await update($, currentView, () => 'content' as View)
  await update($, preview, () => null)
  await update($, diffs, () => ({}))
  // Esc closes the pane; the next link press opens it again.
  await $.ui.open({ id: PANE, title: path, closeOnEscape: true })

  // A read that fails is `missing` when the file was deleted since the reply,
  // and `unreadable` when it is still there (the host refuses large files).
  const exists = async (p: string) => {
    try {
      return (await $.fs.stat(p)).kind === 'file'
    } catch {
      return false
    }
  }
  const result = await loadPreview(async p => ({ text: await $.fs.read(p) }), path, line, exists)
  // A slow read of an earlier press must not show under a later one: it is
  // dropped once another link was pressed, and stored with its file.
  if ((await read($, currentPath)) !== path || (await read($, currentLine)) !== line) return
  await update($, preview, () => ({ path, result }))
  if (line !== undefined && (result.kind === 'code' || result.kind === 'markdown')) {
    // A host that cannot scroll leaves the preview at its top, still shown.
    try {
      await $.ui.scroll({ in: PANE, to: { key: citedKey(path, line) }, block: 'start' })
    } catch {}
  }
}

async function showDiff($: EngineInterface, view: DiffView): Promise<void> {
  await update($, currentView, () => view)
  const path = await read($, currentPath)
  const base = baseOf(view)
  const result = await loadDiff(gitIn($, dirOf(path)), path, base)
  await update($, diffs, loaded => ({ ...loaded, [base]: { path, result } }))
}

// Where the part starting at the cited line begins: that line, or for Markdown
// the start of the block holding it, so no table, list or fence is cut.
function citedIndex(lines: string[], line: number, startLine: number, isMarkdown: boolean): number {
  const at = Math.min(Math.max(line - startLine, 0), lines.length - 1)
  if (!isMarkdown) return at
  let start = 0
  let inFence = false
  for (let i = 0; i <= at; i++) {
    const isFence = /^\s*(```|~~~)/.test(lines[i] ?? '')
    if (!inFence && (isFence || i === 0 || (lines[i - 1] ?? '').trim() === '')) start = i
    if (isFence) inFence = !inFence
  }
  return start
}

export const register: Register = on => {
  // AssistantMessage hook: append link row with file references
  on('ui.render', { component: 'AssistantMessage' }, async ($, e, next) => {
    const drawn = await next(e)

    // Only on terminal (fullscreen) or desktop, and only for non-summary replies
    if (e.props.isSummary) return drawn
    if (e.surface !== 'terminal' && e.surface !== 'desktop') return drawn

    const text = e.props.text
    const cwd = await $.session.cwd()
    const stat = async (path: string) => {
      try {
        const result = await $.fs.stat(path)
        return result.kind === 'file'
      } catch {
        return false
      }
    }

    const refs = await findFileRefs(text, cwd, stat)
    if (!refs.length) return drawn

    const { Markdown, Box } = $.ui.resolve(e)

    // Build pressable links with file:// hrefs
    const links = refs.map(r => {
      const range = r.end !== undefined && r.end !== r.line ? `-${r.end}` : ''
      const label = labelOf(r.path, cwd) + (r.line !== undefined ? `:${r.line}${range}` : '')
      // Each segment escaped whole, so a `#` or `?` in a name stays in the path.
      const href = `file://${r.path.split('/').map(encodeURIComponent).join('/')}#L${r.line ?? 1}`
      return { href, label }
    })

    const linkText = links.map(l => `[${l.label}](${l.href})`).join('  ')

    return (
      <Box flexDirection="column">
        {drawn}
        <Markdown
          key="file-preview-refs"
          dimColor
          text={`in files: ${linkText}`}
          pressableLinks={links.map(l => l.href)}
          onLinkPress={link => openPreview($, link.href)}
        />
      </Box>
    )
  })

  // Pane render hook: the three view buttons, then the selected view.
  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text, Button } = $.ui.resolve(e)
    const path = await read($, currentPath)
    if (!path) {
      return <Text dimColor>No file selected</Text>
    }
    const view = await read($, currentView)

    const buttons = (
      <Box flexDirection="row" gap={2}>
        {VIEWS.map(([v, label]) => (
          <Button
            key={label}
            plain
            dimColor={view !== v}
            label={label}
            onPress={() => (v === 'content' ? update($, currentView, () => 'content' as View) : showDiff($, v))}
          />
        ))}
      </Box>
    )

    const body = view === 'content'
      ? renderContent($, e, await read($, preview), path, await read($, currentLine))
      : renderDiff($, e, (await read($, diffs))[baseOf(view)], path, e.props.bodyColumns)

    return (
      <Box flexDirection="column">
        {buttons}
        {body}
      </Box>
    )
  })
}

function renderContent(
  $: EngineInterface,
  e: RenderInput,
  loaded: PreviewLoaded | null,
  path: string,
  line: number | undefined
): RenderElement {
  const { Box, Text, Markdown, Code } = $.ui.resolve(e)

  // Nothing yet for this file: its read is still running.
  if (!loaded || loaded.path !== path) {
    return <Text dimColor>讀取中…</Text>
  }
  const previewResult = loaded.result
  if (previewResult.kind === 'missing') {
    return <Text dimColor>檔案已不存在：{path}</Text>
  }
  if (previewResult.kind === 'unreadable') {
    return <Text dimColor>無法預覽：檔案太大或無法讀取</Text>
  }
  if (previewResult.kind === 'binary') {
    return <Text dimColor>無法預覽這個檔案類型</Text>
  }

  const isMarkdown = previewResult.kind === 'markdown'
  const startLine = previewResult.startLine ?? 1
  const draw = (source: string, from: number) =>
    isMarkdown
      ? <Markdown text={source} />
      : <Code source={source} path={path} startLine={from} wrap="truncate-end" />

  let drawn: RenderElement
  if (line === undefined) {
    drawn = draw(previewResult.text, startLine)
  } else {
    const lines = previewResult.text.split('\n')
    const at = citedIndex(lines, line, startLine, isMarkdown)
    drawn = (
      <Box flexDirection="column">
        {at > 0 && draw(lines.slice(0, at).join('\n'), startLine)}
        <Box key={citedKey(path, line)} flexDirection="column">
          {draw(lines.slice(at).join('\n'), startLine + at)}
        </Box>
      </Box>
    )
  }

  return (
    <Box flexDirection="column">
      {drawn}
      {previewResult.truncated && <Text dimColor>檔案已截斷</Text>}
    </Box>
  )
}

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

function renderDiff(
  $: EngineInterface,
  e: RenderInput,
  loaded: DiffLoaded | undefined,
  path: string,
  columns: number
): RenderElement {
  const { Box, Text, Code } = $.ui.resolve(e)

  // Nothing yet for this file and base: its diff is still running.
  if (!loaded || loaded.path !== path) {
    return <Text dimColor>讀取中…</Text>
  }

  const diffResult = loaded.result
  switch (diffResult.kind) {
    case 'no-changes':
      return <Text dimColor>沒有改動</Text>
    case 'unavailable':
      return <Text dimColor>無法比對：{diffResult.reason}</Text>
    case 'ok-rows': {
      // Every row fills both halves at one height, so row N on the left is row
      // N on the right: a line wider than its half wraps onto more rows and
      // the other half grows with it. The side a line is missing from stays
      // empty; a changed side is marked - or + and coloured.
      const { rows } = diffResult
      const half = Math.max(Math.floor((columns - 1) / 2), 2)
      const gutter = String(Math.max(...rows.flatMap(r => [r.leftLine ?? 0, r.rightLine ?? 0]))).length + 1
      const textColumns = Math.max(half - gutter, 1)
      const cell = (key: string, lines: string[], height: number, line?: number, color?: string) => (
        <Box width={half} height={height} flexDirection="row" {...(color ? { backgroundColor: color } : {})}>
          {line !== undefined && <Text dimColor>{`${String(line).padStart(gutter - 1)} `}</Text>}
          <Box key={key} flexDirection="column">
            {lines.length > 0 && <Code source={lines.join('\n')} path={path} wrap="truncate-end" />}
          </Box>
        </Box>
      )
      return (
        <Box flexDirection="column">
          {rows.map((row, i) => {
            const isChanged = row.kind !== 'same'
            const mark = (sign: string) => (isChanged ? sign : '')
            const left = row.kind === 'add' ? [] : rowsOf(`${mark('-')}${row.leftText ?? ''}`, textColumns)
            const right = row.kind === 'remove' ? [] : rowsOf(`${mark('+')}${row.rightText ?? ''}`, textColumns)
            const height = Math.max(left.length, right.length, 1)
            return (
              <Box key={`diff-${i}`} flexDirection="row" gap={1}>
                {cell(`diff-${i}-left`, left, height, row.leftLine, isChanged && left.length ? 'diffRemoved' : undefined)}
                {cell(`diff-${i}-right`, right, height, row.rightLine, isChanged && right.length ? 'diffAdded' : undefined)}
              </Box>
            )
          })}
        </Box>
      )
    }
  }
}
