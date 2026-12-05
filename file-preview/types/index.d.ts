// State contract for file-preview mod
// This file must be self-contained (no imports)

declare module 'claude-code' {
  // Forward declarations of types from hooks
  interface PreviewMissing { kind: 'missing' }
  interface PreviewBinary { kind: 'binary' }
  interface PreviewMarkdown { kind: 'markdown'; text: string; startLine?: number; truncated?: boolean }
  interface PreviewCode { kind: 'code'; text: string; startLine: number; truncated?: boolean }
  type Preview = PreviewMissing | PreviewBinary | PreviewMarkdown | PreviewCode

  interface DiffRowSame { kind: 'same'; leftLine?: number; leftText?: string; rightLine?: number; rightText?: string }
  interface DiffRowAdd { kind: 'add'; rightLine?: number; rightText?: string }
  interface DiffRowRemove { kind: 'remove'; leftLine?: number; leftText?: string }
  interface DiffRowReplace { kind: 'replace'; leftLine?: number; leftText?: string; rightLine?: number; rightText?: string }
  type DiffRow = DiffRowSame | DiffRowAdd | DiffRowRemove | DiffRowReplace

  interface DiffOkRows { kind: 'ok-rows'; rows: DiffRow[] }
  interface DiffNoChanges { kind: 'no-changes' }
  interface DiffUnavailable { kind: 'unavailable'; reason: string }
  type DiffResult = DiffOkRows | DiffNoChanges | DiffUnavailable
  // Each base's last diff, with the file it was run for.
  interface DiffLoaded { path: string; result: DiffResult }
  interface DiffsByBase { uncommitted?: DiffLoaded; branch?: DiffLoaded }

  interface PluginState {
    'file-preview': {
      preview: Shaped<Preview | null>
      diff: Shaped<DiffsByBase>
      currentPath: Shaped<string>
      currentLine: Shaped<number | undefined>
      currentView: Shaped<'content' | 'diff-uncommitted' | 'diff-branch'>
    }
  }
}