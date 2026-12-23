export interface FileRef {
  path: string
  line?: number
  end?: number
  /** The reference's text exactly as written in the reply. */
  source?: string
  /** Every way this reference is written in the reply, first one first. */
  sources?: string[]
}

type Block = { isCode: boolean; text: string }

const RULE = /^ {0,3}([-*_])(?: *\1){2,}$/
const HEADING = /^ {0,3}(?:#{1,6}(?: |$)|(?:=+|-+)$)/
// The line under a table's header, such as `|---|---|`.
const TABLE_RULE = /^ {0,3}(?=.*-)(?=.*\|)[|:-][ |:-]*$/
const LIST_MARK = /^( {0,3}(?:[-+*]|\d{1,9}[.)]))( +|$)/
// Inside a paragraph only a bullet or a `1.` with text after it starts a list.
const LIST_MARK_AFTER_TEXT = /^ {0,3}(?:[-+*]|1[.)]) +\S/

// HTML whose content counts as code, by how it opens and what closes it. Any other
// raw HTML, such as <details>, is read as Markdown, so a path in it can still be linked.
const RAW_HTML = [
  [/^ {0,3}<!--/, /-->/],
  [/^ {0,3}<(?:pre|script|style|textarea)(?:[\s>]|$)/i, /<\/(?:pre|script|style|textarea)>/i],
] as const

// What ends the code block a line opens: a fence at least as long, or the close
// of an HTML block. Undefined for a line that opens none.
function codeEnd(rest: string): RegExp | undefined {
  const fence = /^ {0,3}(`{3,}(?!.*`)|~{3,})/.exec(rest)?.[1]
  if (fence) return new RegExp(`^ {0,3}${fence[0]}{${fence.length},}$`)
  return RAW_HTML.find(([open]) => open.test(rest))?.[1]
}

// Tabs as the spaces they stand for, up to the next column that is a multiple of four.
function expandTabs(line: string): string {
  const cells = line.split('\t')
  const last = cells.pop() ?? ''
  return cells.map(cell => cell.padEnd((Math.floor(cell.length / 4) + 1) * 4)).join('') + last
}

// Cuts a reply, line by line, into code blocks and the paragraphs, headings and
// table cells between them; joined, the blocks are the reply. It follows
// Markdown's block rules, and calls a line code when in doubt.
function splitBlocks(text: string): Block[] {
  const blocks: Block[] = []
  // The open quotes (0) and list items (the columns their text is indented by).
  let containers: number[] = []
  // What ends the open fence or HTML block, while one is open.
  let end: RegExp | undefined
  let isParagraph = false
  let isTable = false
  let isEmptyItem = false
  let previous = ''

  for (const line of text.match(/[^\n]*\n|[^\n]+$/g) ?? []) {
    const add = (isCode: boolean, joins = false) => {
      const last = blocks.at(-1)
      if (joins && last) last.text += line
      else blocks.push({ isCode, text: line })
    }
    // A table row is one block a cell: a stray backtick pairs only inside its cell.
    const addRow = (row: string) => {
      for (const cell of row.split(/(?<!\\)(?=\|)/)) blocks.push({ isCode: false, text: cell })
    }
    let rest = expandTabs(line.trimEnd())
    let depth = 0
    for (const width of containers) {
      const quote = width ? null : /^ {0,3}> ?/.exec(rest)
      if (width ? rest && !rest.startsWith(' '.repeat(width)) : !quote) break
      rest = rest.slice(width || quote?.[0].length)
      depth++
    }
    const isInside = depth === containers.length

    if (end && isInside) {
      add(true, true)
      if (end.test(rest)) end = undefined
      continue
    }
    // Either also ends with the quote or list item it is in.
    end = undefined

    let continues = isParagraph
    // A blank line right after a bare list marker ends that item.
    const open = containers.slice(0, isEmptyItem && !rest ? -1 : depth)
    for (;;) {
      const quote = /^ {0,3}> ?/.exec(rest)
      const mark = RULE.test(rest) ? null : LIST_MARK.exec(rest)
      if (!quote && (!mark || (continues && isInside && !LIST_MARK_AFTER_TEXT.test(rest)))) break
      const [, marker = '', gap = ''] = mark ?? []
      // Five or more spaces after a marker: one belongs to it, the rest indent code.
      const width = marker.length + (gap.length > 4 ? 1 : gap.length || 1)
      open.push(quote ? 0 : width)
      rest = rest.slice(quote ? quote[0].length : width)
      continues = false
    }
    isEmptyItem = !rest && open.length > depth && open.at(-1) !== 0
    isTable &&= isInside && open.length === depth

    const opened = codeEnd(rest)
    const isBlock = !rest || opened || RULE.test(rest) || HEADING.test(rest)
    // A paragraph's next line may leave out its quote marks and list indentation.
    if (isBlock || !continues) containers = open
    if (isBlock) {
      // An HTML block may close on the line that opens it.
      end = opened?.test(rest) && !/^ {0,3}[`~]/.test(rest) ? undefined : opened
      add(!!opened)
      isParagraph = isTable = false
    } else if (!continues && rest.startsWith('    ')) {
      add(true)
      isTable = false
    } else if (continues && TABLE_RULE.test(rest) && previous.includes('|')) {
      // A table's second line: the line above is its header, not a paragraph's.
      const last = blocks.at(-1)
      if (last) last.text = last.text.slice(0, -previous.length)
      addRow(previous)
      addRow(line)
      isTable = true
      isParagraph = false
    } else if (isTable) {
      addRow(line)
    } else {
      add(false, continues)
      isParagraph = true
    }
    previous = line
  }
  return blocks
}

type Piece = { kind: 'code' | 'prose' | 'span' | 'link'; text: string; label?: string; target?: string }

// The code spans of one paragraph, as [start, end]: backticks up to the next run
// of the same length. An escaped backtick opens none.
function findSpans(text: string): Array<[number, number]> {
  const spans: Array<[number, number]> = []
  const lastRun = new Map<number, number>()
  for (const run of text.matchAll(/`+/g)) lastRun.set(run[0].length, run.index)
  const opener = /\\[\\`]|`+/g
  const closer = /`+/g
  for (let open = opener.exec(text); open; open = opener.exec(text)) {
    const size = open[0].length
    if (open[0].startsWith('\\') || (lastRun.get(size) ?? 0) <= open.index) continue
    closer.lastIndex = opener.lastIndex
    while (closer.exec(text)?.[0].length !== size);
    spans.push([open.index, closer.lastIndex])
    opener.lastIndex = closer.lastIndex
  }
  return spans
}

const LINK_REGEX = /\[((?:[^[\]\\]|\\[\s\S])+)\]\((<[^<>\n`]+>|(?:(?!\]\()[^)\n`])+)\)/g

// Cuts one paragraph into whole links, code spans and the prose between them.
function splitInline(text: string): Piece[] {
  const spans = findSpans(text)
  // Links are looked for with each span blanked out, so its brackets are not theirs.
  let blanked = ''
  for (const [start, end] of spans) blanked += text.slice(blanked.length, start) + '`'.repeat(end - start)
  blanked += text.slice(blanked.length)
  const links = [...blanked.matchAll(LINK_REGEX)].map(({ 0: { length }, 1: label = '', 2: target, index }) => ({
    kind: 'link' as const, start: index, end: index + length, label: text.slice(index + 1, index + 1 + label.length), target,
  }))
  const found = [...links, ...spans.map(([start, end]) => ({ kind: 'span' as const, start, end }))].sort((a, b) => a.start - b.start)

  const pieces: Piece[] = []
  let at = 0
  for (const { start, end, ...piece } of found) {
    // A span in a link's label is part of the link.
    if (start < at) continue
    pieces.push({ kind: 'prose', text: text.slice(at, start) }, { ...piece, text: text.slice(start, end) })
    at = end
  }
  pieces.push({ kind: 'prose', text: text.slice(at) })
  return pieces
}

function splitReply(text: string): Piece[] {
  return splitBlocks(text).flatMap(block => (block.isCode ? [{ kind: 'code', text: block.text }] : splitInline(block.text)))
}

// A path's characters are letters and digits of any script, so a CJK file name is whole.
const PATH_LINE_COLON_REGEX = /(?<![\p{L}\p{N}_.@~+/\\:\])\-])([A-Za-z]:[\\/]|~?[\\/]?|(?:\.[\\/])?)(?:[\p{L}\p{N}_.@~+/\\\-]+)(?::(\d+)(?:-(\d+))?)(?![\w])/gu
const PATH_LINE_HASH_REGEX = /(?<![\p{L}\p{N}_.@~+/\\:\])\-])([A-Za-z]:[\\/]|~?[\\/]?|(?:\.[\\/])?)(?:[\p{L}\p{N}_.@~+/\\\-]+)#L(\d+)(?:-L?(\d+))?(?![\w])/gu
// Full-width punctuation and brackets that end or enclose a path in CJK prose.
const CJK_PUNCT = '。，、；：！？（）【】「」『』《》〈〉'
const PROSE_SEPARATOR_REGEX = new RegExp(`[\\s${CJK_PUNCT}]+`)
const CJK_EDGE_REGEX = new RegExp(`^[${CJK_PUNCT}]+|[${CJK_PUNCT}]+$`, 'g')

const KNOWN_EXTENSIONS = new Set([
  'js', 'ts', 'tsx', 'jsx', 'mjs', 'cjs', 'json', 'md', 'mdx',
  'py', 'rs', 'go', 'java', 'kt', 'scala', 'cpp', 'cc', 'cxx', 'hpp', 'h',
  'cs', 'rb', 'php', 'swift', 'm', 'mm', 'pl', 'pm', 'lua', 'r', 'jl',
  'sh', 'bash', 'zsh', 'fish', 'ps1', 'bat', 'cmd', 'toml', 'yaml', 'yml',
  'ini', 'cfg', 'conf', 'config', 'env', 'lock', 'sum', 'mod',
  'html', 'htm', 'css', 'scss', 'sass', 'less', 'vue', 'svelte',
  'sql', 'graphql', 'gql', 'proto', 'thrift', 'avsc',
  'txt', 'text', 'log', 'csv', 'tsv', 'xml', 'xsd', 'xsl', 'wsdl',
  'dockerfile', 'makefile', 'cmake', 'gradle', 'bazel', 'ninja',
  'gitignore', 'gitattributes', 'gitmodules', 'editorconfig', 'prettierrc',
  'eslintrc', 'stylelintrc', 'babelrc', 'tslint', 'jslint', 'jshintrc',
  'npmrc', 'yarnrc', 'pnp', 'nvmrc', 'rvmrc', 'tool-versions',
])

const LIMIT = 20

function posixJoin(base: string, rel: string): string {
  return base.replace(/\\/g, '/') + '/' + rel.replace(/^\.\//, '')
}

function isAbsolutePath(p: string): boolean {
  return p.startsWith('/') || /^[A-Za-z]:/.test(p)
}

function isKnownExtension(path: string): boolean {
  const ext = path.split('.').pop()?.toLowerCase()
  return ext ? KNOWN_EXTENSIONS.has(ext) : false
}

function normalizePath(path: string): string {
  return path.replace(/\\/g, '/')
}

// ASCII brackets and quotes around a prose token, sentence punctuation after it,
// and Markdown emphasis only as a matching pair, so `.eslintrc`, `./a` and
// `__init__.py` keep their leading characters.
function stripWrappers(token: string): string {
  let t = token
  for (let prev = ''; prev !== t; ) {
    prev = t
    t = t.replace(/^[()[\]{}<>"']+/, '').replace(/[()[\]{}<>"'.,;:]+$/, '')
    const emphasis = /^([*_]+)([^*_](?:.*[^*_])?)([*_]+)$/.exec(t)
    if (emphasis && emphasis[1] === emphasis[3]) t = emphasis[2] ?? ''
  }
  return t
}

function isLikelyFilePath(token: string): boolean {
  if (token.includes('/')) return true
  if (isKnownExtension(token)) return true
  if (/^[A-Za-z]:[\\/]/.test(token)) return true
  if (token.startsWith('./') || token.startsWith('../')) return true
  return false
}

type Resolve = (candidate: string) => Promise<FileRef | null>

async function resolveAndCheck(
  candidate: string,
  cwd: string,
  stat: (path: string) => Promise<boolean>,
  home: string | undefined
): Promise<FileRef | null> {
  const inHome = candidate.startsWith('~/')
  if (inHome && !home) return null
  const path = inHome ? home + candidate.slice(1) : candidate
  const absolutePath = isAbsolutePath(path) ? path : posixJoin(cwd, path)
  const normalized = normalizePath(absolutePath)
  const exists = await stat(normalized)
  if (!exists) return null
  return { path: normalized }
}

// A line ref's path match starts at the first letter of its word, so an ASCII
// path written straight after CJK text (`請看src/a.ts:12`) is also tried alone.
async function resolveLineRefPath(candidate: string, resolve: Resolve): Promise<FileRef | null> {
  const ref = await resolve(candidate)
  const ascii = candidate.replace(/^[^\x00-\x7f]+/, '')
  if (ref || !ascii || ascii === candidate) return ref
  const asciiRef = await resolve(ascii)
  // The CJK prefix is prose, not part of the reference as written.
  if (asciiRef) asciiRef.source = ascii
  return asciiRef
}

// A line number a file can have: a safe integer from 1 up.
function isValidLine(line: number): boolean {
  return Number.isSafeInteger(line) && line >= 1
}

// A path with an optional line at its end; null for a line no file can have.
function splitLine(written: string): FileRef | null {
  const match = /^(.+?)(?::(\d+)(?:-(\d+))?|#L(\d+)(?:-L?(\d+))?)$/.exec(written)
  if (!match) return { path: written }
  const line = Number(match[2] ?? match[4])
  return isValidLine(line) ? { path: match[1] ?? '', line, end: Number(match[3] ?? match[5] ?? line) } : null
}

// A link target's file: the path as written, else with its `%20`s decoded.
async function resolveTarget(target: string, resolve: Resolve): Promise<FileRef | null> {
  const written = target.replace(/^file:\/\/(?:localhost)?(?=\/)/i, '')
  const ref = await resolve(written)
  if (ref || !written.includes('%')) return ref
  try {
    return await resolve(decodeURIComponent(written))
  } catch {
    return null
  }
}

// A line ref's text as written: the whole match, less any CJK prose prefix.
function sourceOf(fullMatch: string, path: string, ref: FileRef): string {
  return ref.source ? fullMatch.slice(path.length - ref.source.length) : fullMatch
}

export async function findFileRefs(
  text: string,
  cwd: string,
  stat: (path: string) => Promise<boolean>,
  limit: number = LIMIT,
  home?: string
): Promise<FileRef[]> {
  const resolve: Resolve = candidate => resolveAndCheck(candidate, cwd, stat, home)
  const refs: FileRef[] = []
  const seen = new Map<string, FileRef>()
  // Adds a ref unless the same path and range is in already, whose written forms
  // then gain this one; true once the cap is reached.
  const push = (ref: FileRef): boolean => {
    const key = `${ref.path}:${ref.line ?? ''}-${ref.end ?? ''}`
    const known = seen.get(key)
    if (!known) {
      const added = { ...ref, sources: ref.source ? [ref.source] : [] }
      seen.set(key, added)
      refs.push(added)
    } else if (ref.source && !known.sources?.includes(ref.source)) {
      known.sources?.push(ref.source)
    }
    return refs.length >= limit
  }

  const pieces = splitReply(text)
  // Code and links hold no prose; a backtick stands in for one inside a paragraph.
  const prose = pieces.map(p => (p.kind === 'prose' ? p.text : p.kind === 'code' ? '\n' : '`')).join('')

  // 1. Markdown links: [label](target)
  for (const { text: source, target } of pieces) {
    if (!target) continue
    const cited = splitLine(target.replace(/^<(.+)>$/, '$1'))
    const ref = cited && (await resolveTarget(cited.path, resolve))
    if (ref && push({ ...cited, ...ref, source })) return refs
  }

  // 2. Path with line: path:line, path:line-end, then path#Lline, path#Lline-Lend
  for (const regex of [PATH_LINE_COLON_REGEX, PATH_LINE_HASH_REGEX]) {
    for (const [source] of prose.matchAll(regex)) {
      const cited = splitLine(source)
      const ref = cited && (await resolveLineRefPath(cited.path, resolve))
      if (ref && push({ ...cited, ...ref, source: sourceOf(source, cited.path, ref) })) return refs
    }
  }

  // 3. Code spans holding one path, with or without a line: `path`, `path:line`
  for (const { kind, text: source } of pieces) {
    if (kind !== 'span') continue
    const cited = splitLine(source.replace(/^`+|`+$/g, '').trim().replace(CJK_EDGE_REGEX, ''))
    if (!cited || (cited.line === undefined && !isLikelyFilePath(cited.path))) continue
    const ref = await resolve(cited.path)
    if (ref && push({ ...cited, ...ref, source })) return refs
  }

  // 4. Bare paths in prose - tokens containing / or known extension
  // Split text into tokens at whitespace and CJK punctuation/brackets
  for (const token of prose.split(PROSE_SEPARATOR_REGEX)) {
    // Drop wrappers (e.g. "(README.md)," or "**package.json**")
    const cleaned = stripWrappers(token.trim())
    if (!cleaned || /^(https?:)?$/.test(cleaned)) continue
    // Skip if it looks like a URL
    if (/^https?:\/\//.test(cleaned)) continue
    if (!isLikelyFilePath(cleaned)) continue

    const ref = await resolve(cleaned)
    if (ref && push({ ...ref, source: cleaned })) return refs
  }

  return refs
}

// Each path segment escaped whole, so a `#` or `?` in a name stays in the path
// and a parenthesis cannot end the link.
export function fileHref(ref: FileRef): string {
  const path = ref.path.split('/').map(encodeURIComponent).join('/').replaceAll('(', '%28').replaceAll(')', '%29')
  return `file://${path}#L${ref.line ?? 1}`
}

const escapeRegex = (s: string): string => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
const BARE_EDGE = `\\s${CJK_PUNCT}()[\\]{}<>"'*_`

// A prose source matches only where its detection pass would have found it, so
// every detected reference is linked: a line ref after anything but an ASCII
// path character (CJK prose included) and before anything but an ASCII word
// character; a bare path as a whole prose token.
function sourcePattern(source: string): string {
  const s = escapeRegex(source)
  if (/(?::\d+(?:-\d+)?|#L\d+(?:-L?\d+)?)$/.test(source)) return `(?<![A-Za-z0-9_.@~+/\\\\:\\])\\-])${s}(?!\\w)`
  return `(?<=^|[${BARE_EDGE}])${s}(?=$|[${BARE_EDGE}]|[.,;:]+(?:$|[${BARE_EDGE}]))`
}

// Text placed as a Markdown link label: `\ [ ] ( )` escaped so a file name
// holding them cannot end the label or the link early.
export function escapeLinkLabel(text: string): string {
  return text.replace(/[\\[\]()]/g, c => `\\${c}`)
}

// Turns each found reference into a Markdown link labelled with its text as
// written; an existing link keeps its label and gets the file href. Code is
// left as it is, but a code span holding one path becomes a link's label whole.
export function linkifyText(text: string, refs: FileRef[]): string {
  const hrefBySource = new Map<string, string>()
  for (const ref of refs) {
    for (const source of ref.sources ?? (ref.source ? [ref.source] : [])) {
      if (!hrefBySource.has(source)) hrefBySource.set(source, fileHref(ref))
    }
  }
  if (!hrefBySource.size) return text

  const sources = [...hrefBySource.keys()].sort((a, b) => b.length - a.length).map(sourcePattern)
  const pattern = new RegExp(sources.join('|'), 'gu')
  const link = (source: string, label: string): string => {
    const href = hrefBySource.get(source)
    return href ? `[${label}](${href})` : source
  }
  return splitReply(text).map(piece => {
    if (piece.kind === 'code') return piece.text
    if (piece.kind === 'prose') return piece.text.replace(pattern, source => link(source, escapeLinkLabel(source)))
    // A code span is its link's label as it is, so its characters stay literal.
    return link(piece.text, piece.label ?? piece.text)
  }).join('')
}
