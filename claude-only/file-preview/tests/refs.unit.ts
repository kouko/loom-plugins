// concern: a reply's code is rewritten, its links are lost, or its drawing stalls, when the scanner disagrees with Markdown about where code starts and ends
import { test, describe, beforeEach, afterEach } from 'node:test'
import { strictEqual, deepStrictEqual, ok } from 'node:assert/strict'
import { findFileRefs, linkifyText } from '../hooks/refs.ts'
import type { FileRef } from '../hooks/refs.ts'

describe('findFileRefs', () => {
  const cwd = '/home/user/project'

  // Fake stat function - returns true for paths in this set
  const existingFiles = new Set<string>([
    '/home/user/project/README.md',
    '/home/user/project/src/index.ts',
    '/home/user/project/src/utils.ts',
    '/home/user/project/package.json',
    '/home/user/project/docs/guide.md',
    '/absolute/path/file.txt',
    '/home/user/project/筆記.md',
  ])

  const stat = async (path: string): Promise<boolean> => {
    return existingFiles.has(path)
  }

  describe('four forms - absolute and relative (A1 positive)', () => {
    test('markdown link target', async () => {
      const text = 'See [the readme](/home/user/project/README.md) for details.'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/README.md' && r.line === undefined),
        'should find markdown link target')
    })

    test('markdown link target with relative path', async () => {
      const text = 'See [the readme](README.md) for details.'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/README.md' && r.line === undefined),
        'should resolve relative markdown link')
    })

    test('path with line colon syntax', async () => {
      const text = 'Error at src/index.ts:12'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/src/index.ts' && r.line === 12 && r.end === 12),
        'should find path with line')
    })

    test('path with line range colon syntax', async () => {
      const text = 'See src/index.ts:12-20 for the function'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/src/index.ts' && r.line === 12 && r.end === 20),
        'should find path with line range')
    })

    test('path with line hash syntax', async () => {
      const text = 'Check src/index.ts#L12'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/src/index.ts' && r.line === 12 && r.end === 12),
        'should find path with #L syntax')
    })

    test('path with line range hash syntax', async () => {
      const text = 'Check src/index.ts#L12-L20'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/src/index.ts' && r.line === 12 && r.end === 20),
        'should find path with #L range syntax')
    })

    test('backtick-quoted path', async () => {
      const text = 'Run `src/utils.ts` to test'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/src/utils.ts' && r.line === undefined),
        'should find backtick-quoted path')
    })

    test('bare relative path in prose', async () => {
      const text = 'The file src/index.ts has the main entry'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/src/index.ts' && r.line === undefined),
        'should find bare relative path')
    })

    test('bare absolute path in prose', async () => {
      const text = 'The file /absolute/path/file.txt exists'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/absolute/path/file.txt' && r.line === undefined),
        'should find bare absolute path')
    })

    test('all four forms in one reply', async () => {
      const text = `
See [the readme](README.md) for details.
Error at src/index.ts:12
Run \`src/utils.ts\` to test
The file package.json has config
      `
      const refs = await findFileRefs(text, cwd, stat)
      const paths = refs.map(r => r.path).sort()
      deepStrictEqual(paths, [
        '/home/user/project/README.md',
        '/home/user/project/package.json',
        '/home/user/project/src/index.ts',
        '/home/user/project/src/utils.ts',
      ])
    })
  })

  describe('existing file kept / missing path yields no ref (A6)', () => {
    test('existing file is kept', async () => {
      const text = 'See README.md'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/README.md'),
        'existing file should be kept')
    })

    test('missing path yields no ref', async () => {
      const text = 'See missing.txt and README.md'
      const refs = await findFileRefs(text, cwd, stat)
      ok(!refs.some(r => r.path === '/home/user/project/missing.txt'),
        'missing file should not produce a ref')
      ok(refs.some(r => r.path === '/home/user/project/README.md'),
        'existing file should still be kept')
    })
  })

  describe('deduplicate and cap at 20 (boundary)', () => {
    test('same path mentioned twice yields one ref', async () => {
      const text = 'See README.md and also README.md again'
      const refs = await findFileRefs(text, cwd, stat)
      const readmeRefs = refs.filter(r => r.path === '/home/user/project/README.md')
      strictEqual(readmeRefs.length, 1, 'should deduplicate same path')
    })

    test('same path as a markdown link target and in backticks yields one ref', async () => {
      const refs = await findFileRefs('[a](README.md) and `README.md`', cwd, stat)
      strictEqual(refs.length, 1)
    })

    test('same path with different line ranges deduplicates by path+range', async () => {
      const text = 'See src/index.ts:10 and src/index.ts:10-20'
      const refs = await findFileRefs(text, cwd, stat)
      const indexRefs = refs.filter(r => r.path === '/home/user/project/src/index.ts')
      strictEqual(indexRefs.length, 2, 'different line ranges should be separate refs')
    })

    test('25 distinct paths capped at 20', async () => {
      // Create text with 25 distinct existing file references
      const files = Array.from({ length: 25 }, (_, i) => `file${i}.txt`)
      // Add them to existingFiles temporarily
      files.forEach(f => existingFiles.add(`/home/user/project/${f}`))

      const text = files.map(f => `See ${f}`).join(' ')
      const refs = await findFileRefs(text, cwd, stat)

      strictEqual(refs.length, 20, 'should cap at 20 refs')

      // Clean up
      files.forEach(f => existingFiles.delete(`/home/user/project/${f}`))
    })
  })

  describe('edge cases', () => {
    test('markdown link with line in target', async () => {
      const text = 'See [index](src/index.ts:12)'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/src/index.ts' && r.line === 12),
        'should find markdown link with line in target')
    })

    test('windows-style paths are normalized', async () => {
      const text = 'See src\\index.ts:12'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/src/index.ts' && r.line === 12),
        'should normalize backslashes')
    })

    test('trailing punctuation stripped from bare paths', async () => {
      const text = 'See README.md, and also package.json.'
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/README.md'),
        'should strip trailing comma')
      ok(refs.some(r => r.path === '/home/user/project/package.json'),
        'should strip trailing period')
    })

    test('bare paths in CJK prose are isolated at full-width punctuation and brackets', async () => {
      const text = '改好了（README.md）、筆記.md。'
      const refs = await findFileRefs(text, cwd, stat)
      deepStrictEqual(refs.map(r => r.path), [
        '/home/user/project/README.md',
        '/home/user/project/筆記.md',
      ])
    })

    test('ASCII brackets, quotes and emphasis around a path are not part of it', async () => {
      const text = '(see src/index.ts) **README.md** "src/utils.ts" **src/index.ts:12** (src/utils.ts:3)'
      const refs = await findFileRefs(text, cwd, stat)
      deepStrictEqual(refs.map(r => `${r.path}:${r.line ?? ''}`).sort(), [
        '/home/user/project/README.md:',
        '/home/user/project/src/index.ts:',
        '/home/user/project/src/index.ts:12',
        '/home/user/project/src/utils.ts:',
        '/home/user/project/src/utils.ts:3',
      ])
    })

    test('line refs whose path has CJK characters', async () => {
      existingFiles.add('/home/user/project/docs/筆記.md')
      // An ASCII path written straight after CJK text, with no space, still links.
      const refs = await findFileRefs('見 docs/筆記.md:12 與 筆記.md#L3，請看src/index.ts:12', cwd, stat)
      existingFiles.delete('/home/user/project/docs/筆記.md')
      deepStrictEqual(refs.map(r => `${r.path}:${r.line}`), [
        '/home/user/project/docs/筆記.md:12',
        '/home/user/project/src/index.ts:12',
        '/home/user/project/筆記.md:3',
      ])
      // A CJK full stop ends a hash line reference.
      deepStrictEqual((await findFileRefs('see src/index.ts#L5。', cwd, stat)).map(r => r.line), [5])
    })

    test('backtick path followed by CJK punctuation inside the span', async () => {
      const refs = await findFileRefs('請看 `README.md。`', cwd, stat)
      deepStrictEqual(refs.map(r => r.path), ['/home/user/project/README.md'])
    })

    test('known file extensions recognized in bare paths', async () => {
      const text = 'The config is in .eslintrc.json'
      // Add to existingFiles
      existingFiles.add('/home/user/project/.eslintrc.json')
      const refs = await findFileRefs(text, cwd, stat)
      ok(refs.some(r => r.path === '/home/user/project/.eslintrc.json'),
        'should recognize dotfile extension')
      existingFiles.delete('/home/user/project/.eslintrc.json')
    })

    test('URLs are not treated as file paths', async () => {
      const text = 'See https://example.com/file.txt'
      const refs = await findFileRefs(text, cwd, stat)
      ok(!refs.some(r => r.path.includes('https:')),
        'should not treat URLs as file paths')
    })

    test('empty text returns empty array', async () => {
      const refs = await findFileRefs('', cwd, stat)
      deepStrictEqual(refs, [])
    })

    test('text with no paths returns empty array', async () => {
      const refs = await findFileRefs('Hello world, this is just text', cwd, stat)
      deepStrictEqual(refs, [])
    })
  })
})

describe('linkifyText', () => {
  const cwd = '/home/user/project'
  const existing = new Set(['/home/user/project/README.md', '/home/user/project/src/index.ts', '/home/user/project/package.json',
    '/home/user/project/my docs/a b.md', '/home/user/project/a (1).md', '/home/user/project/100%.md', '/home/user/project/a%20b.md',
    '/home/user/notes/a.md'])
  const stat = async (p: string) => existing.has(p)
  const linkify = async (text: string) => linkifyText(text, await findFileRefs(text, cwd, stat, undefined, '/home/user'))
  const readme = 'file:///home/user/project/README.md#L1'

  test('four-forms-linked-label-unchanged', async () => {
    const text = 'a src/index.ts:12 b src/index.ts#L3 c `package.json` d README.md'
    strictEqual(await linkify(text),
      'a [src/index.ts:12](file:///home/user/project/src/index.ts#L12) b [src/index.ts#L3](file:///home/user/project/src/index.ts#L3)' +
      ` c [\`package.json\`](file:///home/user/project/package.json#L1) d [README.md](${readme})`)
  })

  test('path-inside-link-not-double-linked', async () => {
    strictEqual(await linkify('See [the readme](README.md) now'), `See [the readme](${readme}) now`)
  })

  test('no-refs-text-identical', async () => {
    const text = 'Hello [x](https://e.com) world'
    strictEqual(await linkify(text), text)
  })

  test('code-fence-untouched', async () => {
    const text = 'README.md\n```\ncat README.md\n```'
    strictEqual(await linkify(text), `[README.md](${readme})\n\`\`\`\ncat README.md\n\`\`\``)
    strictEqual(await linkify('~~~\ncat README.md\n~~~'), '~~~\ncat README.md\n~~~')
  })

  test('same-file-two-forms-both-linked', async () => {
    strictEqual(await linkify('`README.md` and README.md'), `[\`README.md\`](${readme}) and [README.md](${readme})`)
  })

  test('occurrences-past-the-cap-linked', async () => {
    const text = Array.from({ length: 25 }, (_, i) => `f${i}.ts`).join(' ')
    const refs = await findFileRefs(text, cwd, async () => true, Infinity)
    ok(!linkifyText(text, refs).split(' ').some(w => !w.startsWith('[')), 'every path linked')
  })

  test('detected-ref-linked-at-detection-boundaries', async () => {
    const idx = 'file:///home/user/project/src/index.ts'
    strictEqual(await linkify('請看src/index.ts:12'), `請看[src/index.ts:12](${idx}#L12)`)
    strictEqual(await linkify('src/index.ts:12請看'), `[src/index.ts:12](${idx}#L12)請看`)
    strictEqual(await linkify('x`README.md`'), `x[\`README.md\`](${readme})`)
    strictEqual(await linkify('_README.md_'), `_[README.md](${readme})_`)
  })

  test('line-below-one-ignored', async () => {
    deepStrictEqual(await findFileRefs('src/index.ts:0 src/index.ts#L0', cwd, stat), [])
  })

  test('existing-path-linked', async () => {
    strictEqual(await linkify('open src/index.ts.'), 'open [src/index.ts](file:///home/user/project/src/index.ts#L1).')
  })

  test('missing-path-left-plain', async () => {
    strictEqual(await linkify('open src/gone.ts and README.md'), `open src/gone.ts and [README.md](${readme})`)
  })

  const shortLink = '[a.md](file:///p/a.md#L1)'
  const linkifyShort = async (text: string) => linkifyText(text, await findFileRefs(text, '/p', async p => p === '/p/a.md', Infinity))

  // The scan runs each time a reply is drawn. 32,000 characters took under 10 ms
  // for prose, lists, tables and fences, and once over 8 seconds for these two.
  for (const [state, shape] of [['blank-quote-lines', '>\n'.repeat(16000)], ['escaped-backticks-in-open-bracket', '[' + '\\``'.repeat(10600)]] as const) {
    test(`${state}-within-two-seconds`, async () => {
      const start = performance.now()
      await linkifyShort(`a.md\n\n${shape}`)
      const ms = Math.round(performance.now() - start)
      ok(ms < 2000, `took ${ms} ms`)
    })
  }

  // Each text also names the file in prose, so its path is a known reference.
  const unchanged = async (code: string) => strictEqual(await linkify(`README.md\n\n${code}`), `[README.md](${readme})\n\n${code}`)

  test('command-span-identical', async () => {
    for (const code of ['`git diff README.md HEAD`', '``cat README.md:3 `x` ``', '`cat\nREADME.md`', '`[x](README.md)`', '[0, 5) `a[i](README.md)`']) {
      await unchanged(code)
    }
  })

  test('indented-long-open-fences-identical', async t => {
    // A list or quote that ends also ends its unclosed fence, so the later fence is its own block.
    for (const [state, open] of [['list', '- ```\n  x\n'], ['quote', '> ```\n> x\n']] as const) {
      await t.test(`fence-left-open-in-${state}`, async () => {
        const reply = (path: string) => `${open}\nsee ${path}\n\n\`\`\`\ncat a.md\n\`\`\`\n`
        strictEqual(await linkifyShort(reply('a.md')), reply(shortLink))
      })
    }
    await t.test('link-target-left-open-before-fence', async () => {
      const reply = 'call [x](foo\n```\necho $(ls)\n```\n\n```\ncat a.md\n```\n'
      strictEqual(await linkifyShort(reply), reply)
    })
    for (const code of [
      '- item\n  ```sh\n  cat README.md\n  ```', '1. ```\n   cat README.md\n   ```', '> ```\n> cat README.md\n> ```',
      '````md\n```\ncat README.md\n```\ncat README.md\n````', '```\n    ```\ncat README.md\n```',
      '```sh\ncat README.md', '~~~\n```\ncat README.md\n',
    ]) await unchanged(code)
  })

  test('indented-code-identical', async t => {
    // Four-space code needs a blank line before it only after a paragraph.
    for (const [state, above] of [['fence', '```\nx\n```\n'], ['rule', '***\n'], ['leading-blank-line', '\n']] as const) {
      await t.test(`indented-code-after-${state}`, async () => {
        const code = `${above}    cat a.md\n`
        strictEqual(await linkifyShort(`${code}\nsee a.md`), `${code}\nsee ${shortLink}`)
      })
    }
    for (const code of [
      '    cat README.md\n\n    cat README.md', '\tcat README.md', '- item\n\n      cat README.md', '1. item\n\n       cat README.md',
      '| a |\n|---|\n    cat README.md', '> ## Run\n>     cat README.md', '-     cat README.md', '- item\n\n  Run:\n\n      cat README.md',
      'Run:\r\n\r\n    cat README.md\r\n', '```sh\r\ncat README.md\r\n```\r\n', '-\n\n    cat README.md', 'Title\n--\n    cat README.md',
      '| a | b |\n|---|---|\n| ` x | `cat README.md` |\n',
    ]) await unchanged(code)
    strictEqual(await linkify('```\r\nx\r\n```\r\nREADME.md\r\n'), `\`\`\`\r\nx\r\n\`\`\`\r\n[README.md](${readme})\r\n`)
    strictEqual(await linkify('- item\n\n    README.md'), `- item\n\n    [README.md](${readme})`)
    strictEqual(await linkify('    cat README.md\n\nREADME.md'), `    cat README.md\n\n[README.md](${readme})`)
  })

  test('comment-and-pre-blocks-identical', async () => {
    for (const code of [
      '<!-- note -->\n    cat README.md', '<!--\nREADME.md\n\nREADME.md\n-->', '<pre>\ncat README.md\n\ncat README.md\n</pre>',
      '- item\n  <script>\n  README.md\n  </script>', '<PRE class="x">README.md</PRE>', '<style>\nREADME.md',
    ]) await unchanged(code)
    const linked = `[README.md](${readme})`
    for (const before of ['<!-- note -->\n', '<pre>\nx\n</pre>\n', '- <pre>\n  x\n\n', '<details>\n', '<div>\n', '<prefix> ', 'text <!-- note --> ']) {
      strictEqual(await linkify(`${before}README.md`), before + linked)
    }
  })

  test('span-path-line-linked', async () => {
    const at12 = 'file:///home/user/project/src/index.ts#L12'
    strictEqual(await linkify('`src/index.ts:12` ``src/index.ts#L12-L14``'), `[\`src/index.ts:12\`](${at12}) [\`\`src/index.ts#L12-L14\`\`](${at12})`)
  })

  test('span-path-after-fence-linked', async t => {
    // Backticks in two table rows are in separate cells, so they enclose no code.
    await t.test('stray-backticks-in-two-table-rows', async () => {
      const table = (path: string) => `| \` ${path} | b |\n|---|---|\n| \` ${path} | c |\n`
      strictEqual(await linkifyShort(table('a.md')), table(shortLink))
    })
    for (const before of ['```\ncat `x\n```\n', 'a stray ` here\n\n', '- a stray ` here\n- ', 'an escaped \\` here ']) {
      strictEqual(await linkify(`${before}\`README.md\``), `${before}[\`README.md\`](${readme})`)
    }
  })

  test('home-path-linked', async () => {
    const note = 'file:///home/user/notes/a.md'
    strictEqual(await linkify('~/notes/a.md `~/notes/a.md:3` [n](~/notes/a.md)'),
      `[~/notes/a.md](${note}#L1) [\`~/notes/a.md:3\`](${note}#L3) [n](${note}#L1)`)
  })

  test('missing-home-path-plain', async () => {
    strictEqual(await linkify('~/notes/gone.md'), '~/notes/gone.md')
    deepStrictEqual(await findFileRefs('~/notes/a.md', cwd, async () => true), [])
  })

  test('space-encoded-file-url-linked', async () => {
    const spaced = 'file:///home/user/project/my%20docs/a%20b.md'
    for (const target of ['<my docs/a b.md:7>', 'my%20docs/a%20b.md#L7', `${spaced}#L7`]) {
      strictEqual(await linkify(`[x](${target})`), `[x](${spaced}#L7)`)
    }
    strictEqual(await linkify('[x](<a (1).md>)'), '[x](file:///home/user/project/a%20%281%29.md#L1)')
  })

  test('code-label-link-kept', async () => {
    const index = 'file:///home/user/project/src/index.ts'
    strictEqual(await linkify('[`src/index.ts`](src/index.ts) [the `a` file](src/index.ts:3)'), `[\`src/index.ts\`](${index}#L1) [the \`a\` file](${index}#L3)`)
    strictEqual(await linkify('[`README.md`](https://e.com) README.md'), `[\`README.md\`](https://e.com) [README.md](${readme})`)
  })

  test('literal-percent-target-kept', async () => {
    strictEqual(await linkify('[x](100%.md) [y](a%20b.md) [z](gone%.md)'),
      '[x](file:///home/user/project/100%25.md#L1) [y](file:///home/user/project/a%2520b.md#L1) [z](gone%.md)')
  })
})
