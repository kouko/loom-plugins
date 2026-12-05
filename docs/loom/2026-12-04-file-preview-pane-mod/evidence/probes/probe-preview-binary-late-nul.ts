// concern: a binary file whose first NUL byte lies past byte 8000 is treated as text (Acceptance #7)
// hasNul() only scans the first NUL_WINDOW (8000) bytes, so a binary whose first NUL lands later would be
// drawn as text / code instead of the "cannot preview" notice, leaking raw bytes.
import { test } from 'node:test'
import { strictEqual } from 'node:assert/strict'
import { loadPreview } from '../../../../../file-preview/hooks/preview.ts'

const payload = 'a'.repeat(9000) + '\0' + 'b'.repeat(100)
const read = async () => ({ text: payload })

test('binary with first NUL past byte 8000 is classified binary', async (t) => {
  const p = await loadPreview(read, 'image.png')
  strictEqual(p.kind, 'binary')
})
