import type { Register, EngineInterface, RenderElement, RenderInput, RenderSurface } from 'claude-code'
import { atom, read, update } from 'claude-code'
import { findFileRefs } from './refs.ts'
import { loadPreview } from './preview.ts'
import type { Preview } from './preview.ts'
import { loadDiff } from './diff.ts'
import type { DiffResult, RunFn } from './diff.ts'

const PANE = 'file-preview'

const preview = atom({ plugin: 'file-preview', key: 'preview' } as const, null, { shape: 'preview-1' })
const diff = atom({ plugin: 'file-preview', key: 'diff' } as const, null, { shape: 'diff-1' })
const currentPath = atom({ plugin: 'file-preview', key: 'currentPath' } as const, '', { shape: 'path-1' })
const currentLine = atom({ plugin: 'file-preview', key: 'currentLine' } as const, undefined, { shape: 'line-1' })
const currentView = atom(
  { plugin: 'file-preview', key: 'currentView' } as const,
  'content' as 'content' | 'diff-uncommitted' | 'diff-branch',
  { shape: 'view-1' },
)

async function onLinkPress(
  $: EngineInterface,
  href: string,
  surface: RenderSurface,
  link: { href: string }
): Promise<void> {
  // Parse file:// URL to get path and line
  const url = new URL(href)
  const path = decodeURIComponent(url.pathname)
  const hash = url.hash // #L12 or #L12-L20
  const line = hash ? parseInt(hash.slice(2).split('-')[0], 10) : undefined

  // Update current path/line
  await update($, currentPath, () => path)
  await update($, currentLine, () => line)
  await update($, currentView, () => 'content')

  // Open pane if not already open
  await $.ui.open({ id: PANE, title: path, focus: false })

  // Load preview asynchronously (kicked from press handler, not render)
  const readFn = async (p: string) => {
    try {
      const result = await $.fs.read(p)
      return { text: result }
    } catch {
      return { text: '' }
    }
  }
  const result = await loadPreview(readFn, path, line)
  await update($, preview, () => result)

  // Load diff for this file (uncommitted) asynchronously
  const runFn: RunFn = async (argv, cwd) => {
    const result = await $.process.run(argv, {
      cwd: cwd ?? (await $.session.cwd()),
      timeoutMs: 5000,
    })
    return { exitCode: result.exitCode, stdout: result.stdout, stderr: result.stderr }
  }
  const diffResult = await loadDiff(runFn, path, 'uncommitted')
  await update($, diff, () => diffResult)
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
      const label = r.line !== undefined ? `${r.path}:${r.line}` : r.path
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
          onLinkPress={(link, p) => void onLinkPress($, link.href, p.surface, link)}
        />
      </Box>
    )
  })

  // Pane render hook
  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text, Button, Markdown, Code } = $.ui.resolve(e)
    const view = await read($, currentView)
    const path = await read($, currentPath)
    const previewResult = await read($, preview)
    const diffResult = await read($, diff)

    if (!path) {
      return <Text dimColor>No file selected</Text>
    }

    // Build header buttons
    const headerButtons = (
      <Box flexDirection="row" gap={2}>
        <Button
          plain
          dimColor={view !== 'content'}
          label="內容"
          onPress={() => void update($, currentView, () => 'content')}
        />
        <Button
          plain
          dimColor={view !== 'diff-uncommitted'}
          label="差異：未 commit"
          onPress={() => void update($, currentView, () => 'diff-uncommitted')}
        />
        <Button
          plain
          dimColor={view !== 'diff-branch'}
          label="差異：branch vs main"
          onPress={() => void update($, currentView, () => 'diff-branch')}
        />
      </Box>
    )

    // Show loading state while diff is being loaded
    if (view !== 'content' && (!diffResult || diffResult.kind === 'unavailable')) {
      return (
        <Box flexDirection="column">
          {headerButtons}
          <Text dimColor>讀取中…</Text>
        </Box>
      )
    }

    // Render based on view
    if (view === 'content') {
      return renderContent($, e, previewResult, path)
    }

    return renderDiff($, e, diffResult, headerButtons)
  })
}

async function renderContent(
  $: EngineInterface,
  e: RenderInput,
  previewResult: Preview | null,
  path: string
): Promise<RenderElement> {
  const { Box, Text, Markdown, Code } = $.ui.resolve(e)

  if (!previewResult) {
    return <Text dimColor>讀取中…</Text>
  }

  switch (previewResult.kind) {
    case 'missing':
      return <Text dimColor>檔案已不存在：{path}</Text>
    case 'binary':
      return <Text dimColor>無法預覽這個檔案類型</Text>
    case 'markdown':
      return (
        <Box flexDirection="column">
          <Markdown text={previewResult.text} />
          {previewResult.truncated && <Text dimColor>檔案已截斷</Text>}
        </Box>
      )
    case 'code':
      return (
        <Box flexDirection="column">
          <Code
            source={previewResult.text}
            path={path}
            startLine={previewResult.startLine}
            wrap="truncate-end"
          />
          {previewResult.truncated && <Text dimColor>檔案已截斷</Text>}
        </Box>
      )
  }
}

async function renderDiff(
  $: EngineInterface,
  e: RenderInput,
  diffResult: DiffResult,
  headerButtons: RenderElement
): Promise<RenderElement> {
  const { Box, Text, Code } = $.ui.resolve(e)

  switch (diffResult.kind) {
    case 'no-changes':
      return (
        <Box flexDirection="column">
          {headerButtons}
          <Text dimColor>沒有改動</Text>
        </Box>
      )
    case 'unavailable':
      return (
        <Box flexDirection="column">
          {headerButtons}
          <Text dimColor>無法比對：{diffResult.reason}</Text>
        </Box>
      )
    case 'ok-rows':
      return (
        <Box flexDirection="column">
          {headerButtons}
          <Box flexDirection="column">
            {(diffResult.rows ?? []).map((row, i) => (
              <Box key={`diff-${i}`} flexDirection="row">
                {row.kind !== 'add' && (
                  <Code
                    source={(row.kind === 'remove' ? `-${row.leftText}` : row.leftText ?? '')}
                    language="diff"
                    startLine={row.leftLine}
                    wrap="truncate-end"
                  />
                )}
                {row.kind !== 'remove' && (
                  <Code
                    source={row.rightText ? (row.kind === 'add' ? `+${row.rightText}` : row.rightText) : ''}
                    language="diff"
                    startLine={row.rightLine}
                    wrap="truncate-end"
                  />
                )}
              </Box>
            ))}
          </Box>
        </Box>
      )
  }
}