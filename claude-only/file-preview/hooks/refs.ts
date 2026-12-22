export interface FileRef {
  path: string
  line?: number
  end?: number
  /** The reference's text exactly as written in the reply. */
  source?: string
  /** Every way this reference is written in the reply, first one first. */
  sources?: string[]
}

const LIST_MARK = String.raw`(?:[-*+]|\d+[.)])[ \t]`
// A line break that ends a paragraph, and with it any open code span or link label.
const BREAK = String.raw`\n[ \t>]*(?:\n|\x60{3}|~{3}|#{1,6} |${LIST_MARK})`
// Backticks closed by a run of the same length. A regex cannot reuse a group
// name, so each use brings its own.
const span = (name: string): string => {
  const close = String.raw`(?<!\x60)\k<${name}>(?!\x60)`
  return String.raw`(?<${name}>\x60+)(?!\x60)(?:(?!${BREAK}|${close})[\s\S])+${close}`
}
// A fence runs to a closing one at least as long, or to the end of an unfinished reply.
const FENCE = String.raw`^(?<open>(?:[ \t>]|${LIST_MARK})*)(?<fence>\x60{3,}(?!.*\x60)|~{3,})[\s\S]*?(?:^(?!\k<open>(?: {4}|\t))[ \t>]*\k<fence>[\x60~]*[ \t]*$|(?![\s\S]))`
// After a blank line, code is four columns past where the previous line's text
// starts; a bullet moves that start by two columns, a number by three.
const INDENTED = [
  { name: 'plain', mark: `(?!${LIST_MARK})`, indent: String.raw`(?: {4}|\t)` },
  { name: 'bullet', mark: String.raw`[-*+][ \t]`, indent: String.raw`(?: {6}|\t\t)` },
  { name: 'number', mark: String.raw`\d+[.)][ \t]`, indent: String.raw`(?: {7}|\t\t)` },
].map(({ name, mark, indent }) => {
  const above = String.raw`^(?<${name}>[ \t>]*)${mark}[^\s>][^\n]*\n(?:[ \t>]*\n)+`
  const line = String.raw`\k<${name}>${indent}[^\n]*`
  return String.raw`(?=[ \t>])(?<=${above})${line}(?:(?:\n[ \t>]*(?=\n))*\n${line})*`
})
// Code may also open a reply, or follow a heading directly.
const INDENTED_FIRST = String.raw`(?<=(?<![\s\S])|^#{1,6} [^\n]*\n)(?: {4}|\t)[^\n]*(?:(?:\n[ \t]*(?=\n))*\n(?: {4}|\t)[^\n]*)*`
const LINK = String.raw`\[(?<label>(?:(?!${BREAK})[^[\]\\\x60]|\\[^\n]|${span('inLabel')}|(?!${span('notSpan')})\x60+(?!\x60))+)\]\((?<target><[^<>\n]+>|[^)]+)\)`

// Reads a reply left to right: code blocks, whole links and code spans are each
// taken whole, so nothing inside one is matched as a path in prose. Escaped or
// unpaired backticks come last and open no span.
function replyPattern(sources: string[] = []): RegExp {
  const loose = String.raw`(?<loose>\\[\\\x60]|\x60+)`
  return new RegExp([INDENTED_FIRST, ...INDENTED, FENCE, LINK, span('ticks'), ...sources, loose].join('|'), 'gmu')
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
    const emphasis = /^([*_]+)(.+?)([*_]+)$/.exec(t)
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

  const tokens = [...text.matchAll(replyPattern())]
  // Code and links hold no prose; a backtick stands in for each.
  const prose = text.replace(replyPattern(), (match, ...args) => (args.at(-1).loose ? match : '`'))

  // 1. Markdown links: [label](target)
  for (const { 0: source, groups } of tokens) {
    if (!groups?.target) continue
    const cited = splitLine(groups.target.replace(/^<(.+)>$/, '$1'))
    const ref = cited && (await resolveTarget(cited.path, resolve))
    if (ref && push({ ...cited, ...ref, source })) return refs
  }

  // 2. Path with line (colon syntax): path:line, path:line-end
  for (const match of prose.matchAll(PATH_LINE_COLON_REGEX)) {
    const fullMatch = match[0]
    const pathPart = fullMatch.match(/^(.+?):\d/)
    if (!pathPart) continue
    const path = pathPart[1] ?? ''
    const line = Number(match[2])
    const end = match[3] ? Number(match[3]) : line
    if (!isValidLine(line)) continue

    const ref = await resolveLineRefPath(path, resolve)
    if (ref && push({ ...ref, line, end, source: sourceOf(fullMatch, path, ref) })) return refs
  }

  // 3. Path with line (hash syntax): path#Lline, path#Lline-Lend
  for (const match of prose.matchAll(PATH_LINE_HASH_REGEX)) {
    const fullMatch = match[0]
    const pathPart = fullMatch.match(/^(.+?)#L\d/)
    if (!pathPart) continue
    const path = pathPart[1] ?? ''
    const line = Number(match[2])
    const end = match[3] ? Number(match[3]) : line
    if (!isValidLine(line)) continue

    const ref = await resolveLineRefPath(path, resolve)
    if (ref && push({ ...ref, line, end, source: sourceOf(fullMatch, path, ref) })) return refs
  }

  // 4. Code spans holding one path, with or without a line: `path`, `path:line`
  for (const { 0: source, groups } of tokens) {
    if (!groups?.ticks) continue
    const cited = splitLine(source.replace(/^`+|`+$/g, '').trim().replace(CJK_EDGE_REGEX, ''))
    if (!cited || (cited.line === undefined && !isLikelyFilePath(cited.path))) continue
    const ref = await resolve(cited.path)
    if (ref && push({ ...cited, ...ref, source })) return refs
  }

  // 5. Bare paths in prose - tokens containing / or known extension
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
  return text.replace(replyPattern(sources), (match, ...args) => {
    const href = hrefBySource.get(match)
    if (!href) return match
    const { label, ticks } = args.at(-1)
    // A code span keeps its characters literal; bare text is escaped.
    return `[${label ?? (ticks ? match : escapeLinkLabel(match))}](${href})`
  })
}
