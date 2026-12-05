// concern: a reference the finder reports is left unclickable in the reply because the linker's boundary rejects a CJK letter written straight before it.
import { test } from 'node:test'
import { strictEqual } from 'node:assert/strict'
import { findFileRefs, linkifyText } from '../../../../../file-preview/hooks/refs.ts'

test('test_linkifyText_pathAfterCjkWithoutSpace_isLinked', async () => {
  // A path written straight after CJK prose, which findFileRefs already finds, becomes a link.
  const stat = async (p: string): Promise<boolean> => p === '/p/src/a.ts'
  const text = '請看src/a.ts:12'
  const refs = await findFileRefs(text, '/p', stat)
  strictEqual(refs.length, 1)
  strictEqual(linkifyText(text, refs), '請看[src/a.ts:12](file:///p/src/a.ts#L12)')
})
