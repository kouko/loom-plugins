import { Buffer } from 'node:buffer'

export type ReadResult = { text?: string; base64?: string }
export type ReadFn = (path: string) => Promise<ReadResult>

export type Preview =
  | { kind: 'missing' }
  | { kind: 'binary' }
  | { kind: 'markdown'; text: string; truncated?: boolean }
  | { kind: 'code'; text: string; startLine: number; truncated?: boolean }

const MAX_CHARS = 90_000
const MAX_LINE = 2_000
const NUL_WINDOW = 8_000
const MARKDOWN_EXT = new Set(['.md', '.markdown'])

function hasNul(s: string): boolean {
  const stop = Math.min(s.length, NUL_WINDOW)
  for (let i = 0; i < stop; i++) {
    if (s.charCodeAt(i) === 0) return true
  }
  return false
}

function extOf(path: string): string {
  const idx = path.lastIndexOf('.')
  return idx === -1 ? '' : path.slice(idx).toLowerCase()
}

function capLine(line: string): string {
  return line.length > MAX_LINE ? line.slice(0, MAX_LINE) : line
}

// Greedy window around targetIndex whose joined length stays within MAX_CHARS.
// Always includes the target line (each line is hard-capped to MAX_LINE, so a
// single line always fits).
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
    if (!advanced && hi < lines.length) {
      const add = (lines[hi] ?? '').length + 1
      if (total + add <= MAX_CHARS) { hi++; total += add; advanced = true }
    }
    if (!advanced) break
  }
  return { lines: lines.slice(lo, hi), startLine: lo + 1 }
}

export async function loadPreview(read: ReadFn, path: string, line?: number): Promise<Preview> {
  let result: ReadResult
  try {
    result = await read(path)
  } catch {
    return { kind: 'missing' }
  }

  const raw =
    result.text ??
    (result.base64 !== undefined ? Buffer.from(result.base64, 'base64').toString('latin1') : '')

  if (hasNul(raw)) return { kind: 'binary' }

  const isMarkdown = MARKDOWN_EXT.has(extOf(path))

  const lines = raw.split('\n').map(capLine)

  if (raw.length <= MAX_CHARS) {
    if (isMarkdown) return { kind: 'markdown', text: lines.join('\n') }
    return { kind: 'code', text: lines.join('\n'), startLine: 1 }
  }

  const last = Math.max(lines.length - 1, 0)
  const targetIndex = line !== undefined && line >= 1 ? Math.min(line - 1, last) : 0
  const window = windowAround(lines, targetIndex)
  const text = window.lines.join('\n')

  if (isMarkdown) return { kind: 'markdown', text, truncated: true }
  return { kind: 'code', text, startLine: window.startLine, truncated: true }
}
