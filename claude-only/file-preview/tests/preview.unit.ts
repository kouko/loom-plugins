import { test, describe, assert } from 'node:test'
import { strict as assertStrict } from 'node:assert/strict'
import { loadPreview } from '../hooks/preview.ts'

type ReadResult = { text?: string; base64?: string }
type ReadFn = (path: string) => Promise<ReadResult>

function memRead(files: Record<string, ReadResult>): ReadFn {
  return async (path) => {
    const result = files[path]
    if (result === undefined) throw new Error(`ENOENT: no such file '${path}'`)
    return result
  }
}

describe('loadPreview', () => {
  test('markdown-classified-markdown (.md file -> kind markdown, text as-is)', async () => {
    const read = memRead({ 'a.md': { text: '# Title\n\nbody text' } })
    const preview = await loadPreview(read, 'a.md')
    assertStrict.equal((preview as { kind: string }).kind, 'markdown')
    assertStrict.equal((preview as { text: string }).text, '# Title\n\nbody text')
  })

  test('code-classified-code (.ts file -> kind code, startLine 1)', async () => {
    const read = memRead({ 'a.ts': { text: 'const x = 1\n' } })
    const preview = await loadPreview(read, 'a.ts')
    assertStrict.equal((preview as { kind: string }).kind, 'code')
    assertStrict.equal((preview as { startLine: number }).startLine, 1)
    assertStrict.equal((preview as { text: string }).text, 'const x = 1\n')
  })

  test('nul-bytes-classified-binary (NUL in first 8000 chars -> kind binary)', async () => {
    const read = memRead({ 'image.png': { text: 'abc\0def' } })
    const preview = await loadPreview(read, 'image.png')
    assertStrict.equal((preview as { kind: string }).kind, 'binary')
  })

  test('markdown with a NUL renders as markdown with NULs removed', async () => {
    const read = memRead({ 'a.md': { text: '# Title\n\nab\0c' } })
    const preview = await loadPreview(read, 'a.md')
    assertStrict.deepEqual(preview, { kind: 'markdown', text: '# Title\n\nabc' })
  })

  test('non-markdown with its first NUL past 8000 chars is binary', async () => {
    const read = memRead({ 'image.png': { text: 'a'.repeat(9000) + '\0' } })
    const preview = await loadPreview(read, 'image.png')
    assertStrict.equal((preview as { kind: string }).kind, 'binary')
  })

  test('line-length-cap hard-cuts lines longer than 2000 chars', async () => {
    const long = 'y'.repeat(3000) + '\n'
    const read = memRead({ 'a.ts': { text: long } })
    const preview = await loadPreview(read, 'a.ts')
    assertStrict.equal((preview as { kind: string }).kind, 'code')
    const resultLines = (preview as { text: string }).text.split('\n')
    assertStrict.ok(resultLines.every(l => l.length <= 2000), 'each line <= 2000')
    assertStrict.ok(resultLines[0].endsWith('y'))
  })

  test('over-cap-truncated-around-line (200k file, line 5000 -> truncated window containing that line)', async () => {
    const lines: string[] = []
    for (let i = 1; i <= 6000; i++) {
      lines.push(i === 5000 ? 'MARKER line 5000' : 'x'.repeat(30))
    }
    const read = memRead({ 'big.ts': { text: lines.join('\n') } })
    const preview = await loadPreview(read, 'big.ts', 5000)
    assertStrict.equal((preview as { kind: string }).kind, 'code')
    assertStrict.ok((preview as { truncated: boolean }).truncated === true)
    assertStrict.ok((preview as { startLine: number }).startLine! <= 5000)
    assertStrict.ok((preview as { text: string }).text.includes('MARKER line 5000'))
  })

  // Spec UI flow "Very large file": the part around the cited line.
  test('over-cap window has as many lines after the cited line as before it', async () => {
    const lines = Array.from({ length: 6000 }, () => 'x'.repeat(30))
    const read = memRead({ 'big.ts': { text: lines.join('\n') } })
    const preview = (await loadPreview(read, 'big.ts', 3000)) as { text: string; startLine: number }
    const before = 3000 - preview.startLine
    const after = preview.startLine + preview.text.split('\n').length - 1 - 3000
    assertStrict.ok(before > 1000, `window holds ${before} lines before the cited line`)
    assertStrict.ok(Math.abs(before - after) <= 1, `${before} lines before, ${after} after`)
  })

  test('over-cap markdown window names the file line it starts at', async () => {
    const lines = Array.from({ length: 6000 }, (_, i) => (i === 4999 ? 'MARKER line 5000' : 'x'.repeat(30)))
    const read = memRead({ 'big.md': { text: lines.join('\n') } })
    const preview = (await loadPreview(read, 'big.md', 5000)) as { kind: string; text: string; startLine?: number }
    assertStrict.equal(preview.kind, 'markdown')
    assertStrict.equal(preview.text.split('\n')[5000 - (preview.startLine ?? NaN)], 'MARKER line 5000')
  })

  test('an existing file the host refuses to read is unreadable, not missing', async () => {
    const refuse: ReadFn = async () => { throw new Error('File too large to read (4.2 MiB > 4 MiB)') }
    const preview = await loadPreview(refuse, 'huge.log', 1, async () => true)
    assertStrict.deepEqual(preview, { kind: 'unreadable' })
  })

  test('a failed read of a file that no longer exists is missing', async () => {
    const preview = await loadPreview(memRead({}), 'gone.ts', 1, async () => false)
    assertStrict.deepEqual(preview, { kind: 'missing' })
  })
})
