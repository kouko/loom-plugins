// concern: a Markdown file containing a NUL byte is classified binary instead of rendered markdown (Acceptance #4)
// hasNul() short-circuits any file with a NUL byte in its first 8000 chars to `binary`, so a valid .md file
// with an embedded NUL never renders formatted — it would show as an unpreviewable file instead.
import { test } from 'node:test'
import { strictEqual } from 'node:assert/strict'
import { loadPreview } from '../../../../../file-preview/hooks/preview.ts'

const read = async () => ({ text: '# Title\n\nbody \0 embedded null\n\n- list item\n' })

test('markdown file with embedded NUL renders as markdown', async (t) => {
  const p = await loadPreview(read, 'notes.md')
  strictEqual(p.kind, 'markdown')
})
