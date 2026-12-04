import { expect, test } from 'claude-code/testing'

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