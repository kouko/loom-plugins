export type ReadResult = { text?: string; base64?: string }
export type ReadFn = (path: string) => Promise<ReadResult>
export type ExistsFn = (path: string) => Promise<boolean>

export type Preview =
  | { kind: 'missing' }
  | { kind: 'unreadable' }
  | { kind: 'binary' }
  | { kind: 'markdown'; text: string; startLine?: number; truncated?: boolean }
  | { kind: 'code'; text: string; startLine: number; truncated?: boolean }

const MAX_CHARS = 90_000
const MAX_LINE = 2_000
const MARKDOWN_EXT = new Set(['.md', '.markdown'])

function extOf(path: string): string {
  const idx = path.lastIndexOf('.')
  return idx === -1 ? '' : path.slice(idx).toLowerCase()
}

function capLine(line: string): string {
  return line.length > MAX_LINE ? line.slice(0, MAX_LINE) : line
}

// Window centred on targetIndex whose joined length stays within MAX_CHARS:
// it grows a line before and a line after in turn, the other side taking the
// room once one side is spent. Always includes the target line (each line is
// hard-capped to MAX_LINE, so a single line always fits).
function windowAround(lines: string[], targetIndex: number): { lines: string[]; startLine: number } {
  let lo = targetIndex
  let hi = targetIndex + 1
  let total = (lines[lo] ?? '').length + 1
  while (lo > 0 || hi < lines.length) {
    let advanced = false
    if (lo > 0) {
      const add = (lines[lo - 1] ?? '').length + 1
      if (total + add <= MAX_CHARS) { lo--; total += add; advanced = true }
    }
    if (hi < lines.length) {
      const add = (lines[hi] ?? '').length + 1
      if (total + add <= MAX_CHARS) { hi++; total += add; advanced = true }
    }
    if (!advanced) break
  }
  return { lines: lines.slice(lo, hi), startLine: lo + 1 }
}

// Ceilings: the whole file is read before windowing, and a line past 2,000
// chars is cut with no truncated notice; upgrade path: a ranged read and a
// per-line notice when a host read API takes an offset and length.
export async function loadPreview(
  read: ReadFn,
  path: string,
  line?: number,
  exists: ExistsFn = async () => false
): Promise<Preview> {
  let result: ReadResult
  try {
    result = await read(path)
  } catch {
    // A failed read of a file that is still there (the host refuses files
    // over its read size limit) is not a deleted file.
    return (await exists(path)) ? { kind: 'unreadable' } : { kind: 'missing' }
  }

  const isMarkdown = MARKDOWN_EXT.has(extOf(path))
  const content = result.text ?? ''

  // Markdown is text by its type: stray NULs are dropped. Any other file with
  // a NUL anywhere is not text.
  if (!isMarkdown && content.includes('\0')) return { kind: 'binary' }
  const raw = isMarkdown ? content.replaceAll('\0', '') : content

  const lines = raw.split('\n').map(capLine)

  if (raw.length <= MAX_CHARS) {
    if (isMarkdown) return { kind: 'markdown', text: lines.join('\n') }
    return { kind: 'code', text: lines.join('\n'), startLine: 1 }
  }

  const last = Math.max(lines.length - 1, 0)
  const targetIndex = line !== undefined && line >= 1 ? Math.min(line - 1, last) : 0
  const window = windowAround(lines, targetIndex)
  const text = window.lines.join('\n')

  if (isMarkdown) return { kind: 'markdown', text, startLine: window.startLine, truncated: true }
  return { kind: 'code', text, startLine: window.startLine, truncated: true }
}
