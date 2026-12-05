// concern: bare file paths written directly in CJK prose are not detected as links (Acceptance #1)
// Chinese-writing users end sentences with 。 and wrap parentheticals in （）, which stripTrailingPunctuation
// does not handle and the whitespace tokeniser splits around, so existing files mentioned that way get no link.
import { test } from 'node:test'
import { deepStrictEqual } from 'node:assert/strict'
import { findFileRefs } from '../../../../../file-preview/hooks/refs.ts'

const cwd = '/home/user/project'
const existing = new Set<string>([
  '/home/user/project/README.md',
  '/home/user/project/src/a.ts',
])
const stat = async (path: string): Promise<boolean> => existing.has(path)

test('bare path with CJK trailing period is detected', async (t) => {
  const refs = await findFileRefs('請看 README.md。', cwd, stat)
  deepStrictEqual(refs.map((r) => r.path), [`${cwd}/README.md`])
})

test('bare path inside full-width parens is detected', async (t) => {
  const refs = await findFileRefs('改好了（README.md）', cwd, stat)
  deepStrictEqual(refs.map((r) => r.path), [`${cwd}/README.md`])
})

test('line hash ref with CJK trailing period is detected', async (t) => {
  const refs = await findFileRefs('see src/a.ts#L5。', cwd, stat)
  deepStrictEqual(refs.map((r) => `${r.path}:${r.line}`), [`${cwd}/src/a.ts:5`])
})
