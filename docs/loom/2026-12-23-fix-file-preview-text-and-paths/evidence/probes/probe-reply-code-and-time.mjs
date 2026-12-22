// concern: a reply's code is rewritten, its links are lost, or its drawing stalls, when the scanner disagrees with Markdown about where code starts and ends
import { test } from 'node:test'
import { ok, strictEqual } from 'node:assert/strict'
import { findFileRefs, linkifyText } from '../../../../../claude-only/file-preview/hooks/refs.ts'

const LINK = '[a.md](file:///p/a.md#L1)'
const linkify = async text => linkifyText(text, await findFileRefs(text, '/p', async p => p === '/p/a.md', Infinity))

// A list or quote that ends also ends its unclosed fence, so the later fence is
// its own block. The version before this change kept these blocks intact.
for (const [state, open] of [['list', '- ```\n  x\n'], ['quote', '> ```\n> x\n']]) {
  test(`test_linkifyText_fenceLeftOpenIn${state}_laterCodeKeptAndProseLinked`, async () => {
    const reply = path => `${open}\nsee ${path}\n\n\`\`\`\ncat a.md\n\`\`\`\n`
    strictEqual(await linkify(reply('a.md')), reply(LINK))
  })
}

// An unclosed link target cannot run into a code block and hide its fence.
test('test_linkifyText_linkTargetLeftOpenBeforeFence_laterCodeKept', async () => {
  const reply = 'call [x](foo\n```\necho $(ls)\n```\n\n```\ncat a.md\n```\n'
  strictEqual(await linkify(reply), reply)
})

// Four-space code needs a blank line before it only after a paragraph.
for (const [state, above] of [['Fence', '```\nx\n```\n'], ['Rule', '***\n'], ['LeadingBlankLine', '\n']]) {
  test(`test_linkifyText_indentedCodeAfter${state}_codeKept`, async () => {
    const code = `${above}    cat a.md\n`
    strictEqual(await linkify(`${code}\nsee a.md`), `${code}\nsee ${LINK}`)
  })
}

// Backticks in two table rows are in separate cells, so they enclose no code.
test('test_linkifyText_strayBackticksInTwoTableRows_bothPathsLinked', async () => {
  const table = path => `| \` ${path} | b |\n|---|---|\n| \` ${path} | c |\n`
  strictEqual(await linkify(table('a.md')), table(LINK))
})

// The scan runs each time a reply is drawn. 32,000 characters took under 10 ms
// for prose, lists, tables and fences, and over 8 seconds for these two.
for (const [state, shape] of [['blankQuoteLines', '>\n'.repeat(16000)], ['escapedBackticksInOpenBracket', '[' + '\\``'.repeat(10600)]]) {
  test(`test_linkifyText_${state}_finishesWithinTwoSeconds`, async () => {
    const start = performance.now()
    await linkify(`a.md\n\n${shape}`)
    const ms = Math.round(performance.now() - start)
    ok(ms < 2000, `took ${ms} ms`)
  })
}
