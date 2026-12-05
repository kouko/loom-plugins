import type { Register, EngineInterface, RenderElement, RenderInput } from 'claude-code'
import { atom, read, update } from 'claude-code'
import { findFileRefs } from './refs'
import { loadPreview } from './preview'
import type { Preview } from './preview'
import { loadDiff } from './diff'
import type { DiffResult, RunFn } from './diff'

const PANE = 'file-preview'
// The element the pane scrolls to: the part of the preview that starts at the
// cited line.
const CITED_KEY = 'cited-line'

type DiffView = 'diff-uncommitted' | 'diff-branch'
type View = 'content' | DiffView
type DiffLoaded = { path: string; result: DiffResult }
type DiffsByBase = { uncommitted?: DiffLoaded; branch?: DiffLoaded }

const VIEWS: ReadonlyArray<readonly [View, string]> = [
  ['content', '內容'],
  ['diff-uncommitted', '差異：未 commit'],
  ['diff-branch', '差異：branch vs main'],
]

const preview = atom({ plugin: 'file-preview', key: 'preview' } as const, null, { shape: 'preview-1' })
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

  // A read that fails (the file was deleted since the reply) is `missing`.
  const result = await loadPreview(async p => ({ text: await $.fs.read(p) }), path, line)
  await update($, preview, () => result)
  if (line !== undefined && (result.kind === 'code' || result.kind === 'markdown')) {
    // A host that cannot scroll leaves the preview at its top, still shown.
    try {
      await $.ui.scroll({ in: PANE, to: { key: CITED_KEY }, block: 'start' })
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
      const label = labelOf(r.path, cwd) + (r.line !== undefined ? `:${r.line}` : '')
      const href = `file://${encodeURI(r.path)}#L${r.line ?? 1}`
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
      : renderDiff($, e, (await read($, diffs))[baseOf(view)], path)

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
  previewResult: Preview | null,
  path: string,
  line: number | undefined
): RenderElement {
  const { Box, Text, Markdown, Code } = $.ui.resolve(e)

  if (!previewResult) {
    return <Text dimColor>讀取中…</Text>
  }
  if (previewResult.kind === 'missing') {
    return <Text dimColor>檔案已不存在：{path}</Text>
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
        <Box key={CITED_KEY} flexDirection="column">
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

function renderDiff(
  $: EngineInterface,
  e: RenderInput,
  loaded: DiffLoaded | undefined,
  path: string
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
      // Every row fills both halves, one line high, so row N on the left is
      // row N on the right; the side a line is missing from stays empty.
      const cell = (key: string, source: string | undefined, startLine: number | undefined) => (
        <Box key={key} width="50%" height={1}>
          {source !== undefined && (
            <Code source={source} language="diff" startLine={startLine} wrap="truncate-end" />
          )}
        </Box>
      )
      return (
        <Box flexDirection="column">
          {diffResult.rows.map((row, i) => (
            <Box key={`diff-${i}`} flexDirection="row">
              {cell(
                `diff-${i}-left`,
                row.kind === 'add' ? undefined : row.kind === 'remove' ? `-${row.leftText ?? ''}` : row.leftText ?? '',
                row.leftLine
              )}
              {cell(
                `diff-${i}-right`,
                row.kind === 'remove' ? undefined : row.kind === 'add' ? `+${row.rightText ?? ''}` : row.rightText ?? '',
                row.rightLine
              )}
            </Box>
          ))}
        </Box>
      )
    }
  }
}
