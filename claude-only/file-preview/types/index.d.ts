// State contract for file-preview mod
// This file must be self-contained (no imports)

declare module 'claude-code' {
  // Forward declarations of types from hooks
  interface PreviewMissing { kind: 'missing' }
  interface PreviewUnreadable { kind: 'unreadable' }
  interface PreviewBinary { kind: 'binary' }
  interface PreviewMarkdown { kind: 'markdown'; text: string; startLine?: number; truncated?: boolean }
  interface PreviewCode { kind: 'code'; text: string; startLine: number; truncated?: boolean }
  type Preview = PreviewMissing | PreviewUnreadable | PreviewBinary | PreviewMarkdown | PreviewCode
  // The last preview read, with the file it was read for.
  interface PreviewLoaded { path: string; result: Preview }

  // Same shape as DiffRow in hooks/diff.ts, the source; change both together.
  interface DiffRow {
    kind: 'same' | 'add' | 'remove' | 'replace'
    leftLine?: number
    leftText?: string
    rightLine?: number
    rightText?: string
  }

  interface DiffOkRows { kind: 'ok-rows'; rows: DiffRow[]; truncated?: boolean }
  interface DiffNoChanges { kind: 'no-changes' }
  interface DiffUnavailable { kind: 'unavailable'; reason: string }
  type DiffResult = DiffOkRows | DiffNoChanges | DiffUnavailable
  // Each base's last diff, with the file it was run for.
  interface DiffLoaded { path: string; result: DiffResult }
  interface DiffsByBase { uncommitted?: DiffLoaded; branch?: DiffLoaded }

  interface PluginState {
    'file-preview': {
      preview: Shaped<PreviewLoaded | null>
      diff: Shaped<DiffsByBase>
      currentPath: Shaped<string>
      currentLine: Shaped<number | undefined>
      currentView: Shaped<'content' | 'diff-uncommitted' | 'diff-branch'>
    }
  }
}