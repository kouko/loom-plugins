export interface FileRef {
  path: string
  line?: number
  end?: number
  /** The reference's text exactly as written in the reply. */
  source?: string
  /** Every way this reference is written in the reply, first one first. */
  sources?: string[]
}

const MARKDOWN_LINK_REGEX = /\[([^\]]+)\]\(([^)]+)\)/g
// A path's characters are letters and digits of any script, so a CJK file name is whole.
const PATH_LINE_COLON_REGEX = /(?<![\p{L}\p{N}_.@~+/\\:\])\-])([A-Za-z]:[\\/]|~?[\\/]?|(?:\.[\\/])?)(?:[\p{L}\p{N}_.@~+/\\\-]+)(?::(\d+)(?:-(\d+))?)(?![\w])/gu
const PATH_LINE_HASH_REGEX = /(?<![\p{L}\p{N}_.@~+/\\:\])\-])([A-Za-z]:[\\/]|~?[\\/]?|(?:\.[\\/])?)(?:[\p{L}\p{N}_.@~+/\\\-]+)#L(\d+)(?:-L?(\d+))?(?![\w])/gu
const BACKTICK_PATH_REGEX = /`([^`]+)`/g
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

async function resolveAndCheck(
  candidate: string,
  cwd: string,
  stat: (path: string) => Promise<boolean>
): Promise<FileRef | null> {
  const absolutePath = isAbsolutePath(candidate) ? candidate : posixJoin(cwd, candidate)
  const normalized = normalizePath(absolutePath)
  const exists = await stat(normalized)
  if (!exists) return null
  return { path: normalized }
}

// A line ref's path match starts at the first letter of its word, so an ASCII
// path written straight after CJK text (`請看src/a.ts:12`) is also tried alone.
async function resolveLineRefPath(
  candidate: string,
  cwd: string,
  stat: (path: string) => Promise<boolean>
): Promise<FileRef | null> {
  const ref = await resolveAndCheck(candidate, cwd, stat)
  const ascii = candidate.replace(/^[^\x00-\x7f]+/, '')
  if (ref || !ascii || ascii === candidate) return ref
  const asciiRef = await resolveAndCheck(ascii, cwd, stat)
  // The CJK prefix is prose, not part of the reference as written.
  if (asciiRef) asciiRef.source = ascii
  return asciiRef
}

// A line number a file can have: a safe integer from 1 up.
function isValidLine(line: number): boolean {
  return Number.isSafeInteger(line) && line >= 1
}

// A line ref's text as written: the whole match, less any CJK prose prefix.
function sourceOf(fullMatch: string, path: string, ref: FileRef): string {
  return ref.source ? fullMatch.slice(path.length - ref.source.length) : fullMatch
}

export async function findFileRefs(
  text: string,
  cwd: string,
  stat: (path: string) => Promise<boolean>,
  limit: number = LIMIT
): Promise<FileRef[]> {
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

  // 1. Markdown links: [label](target)
  for (const match of text.matchAll(MARKDOWN_LINK_REGEX)) {
    const target = match[2] ?? ''
    // Check if target contains a line reference
    const lineMatch = target.match(/^(.+?)(?::(\d+)(?:-(\d+))?|#L(\d+)(?:-L?(\d+))?)$/)
    let path: string
    let line: number | undefined
    let end: number | undefined

    if (lineMatch) {
      path = lineMatch[1] ?? ''
      line = Number(lineMatch[2] ?? lineMatch[4])
      end = lineMatch[3] ? Number(lineMatch[3]) : (lineMatch[5] ? Number(lineMatch[5]) : line)
    } else {
      path = target
    }

    if (line !== undefined && !isValidLine(line)) continue
    const ref = await resolveAndCheck(path, cwd, stat)
    if (ref) {
      ref.source = match[0]
      if (line !== undefined) {
        ref.line = line
        ref.end = end ?? line
      }
      if (push(ref)) return refs
    }
  }

  // 2. Path with line (colon syntax): path:line, path:line-end
  for (const match of text.matchAll(PATH_LINE_COLON_REGEX)) {
    const fullMatch = match[0]
    const pathPart = fullMatch.match(/^(.+?):\d/)
    if (!pathPart) continue
    const path = pathPart[1] ?? ''
    const line = Number(match[2])
    const end = match[3] ? Number(match[3]) : line
    if (!isValidLine(line)) continue

    const ref = await resolveLineRefPath(path, cwd, stat)
    if (ref && push({ ...ref, line, end, source: sourceOf(fullMatch, path, ref) })) return refs
  }

  // 3. Path with line (hash syntax): path#Lline, path#Lline-Lend
  for (const match of text.matchAll(PATH_LINE_HASH_REGEX)) {
    const fullMatch = match[0]
    const pathPart = fullMatch.match(/^(.+?)#L\d/)
    if (!pathPart) continue
    const path = pathPart[1] ?? ''
    const line = Number(match[2])
    const end = match[3] ? Number(match[3]) : line
    if (!isValidLine(line)) continue

    const ref = await resolveLineRefPath(path, cwd, stat)
    if (ref && push({ ...ref, line, end, source: sourceOf(fullMatch, path, ref) })) return refs
  }

  // 4. Backtick-quoted paths: `path`
  for (const match of text.matchAll(BACKTICK_PATH_REGEX)) {
    const content = (match[1] ?? '').trim().replace(CJK_EDGE_REGEX, '')
    if (!isLikelyFilePath(content)) continue

    const ref = await resolveAndCheck(content, cwd, stat)
    if (ref && push({ ...ref, source: match[0] })) return refs
  }

  // 5. Bare paths in prose - tokens containing / or known extension
  // Split text into tokens at whitespace and CJK punctuation/brackets
  const tokens = text.split(PROSE_SEPARATOR_REGEX)
  for (const token of tokens) {
    // Drop wrappers (e.g. "(README.md)," or "**package.json**")
    const cleaned = stripWrappers(token.trim())
    if (!cleaned || /^(https?:)?$/.test(cleaned)) continue
    // Skip if it looks like a URL
    if (/^https?:\/\//.test(cleaned)) continue
    if (!isLikelyFilePath(cleaned)) continue

    const ref = await resolveAndCheck(cleaned, cwd, stat)
    if (ref && push({ ...ref, source: cleaned })) return refs
  }

  return refs
}

// Each path segment escaped whole, so a `#` or `?` in a name stays in the path.
export function fileHref(ref: FileRef): string {
  return `file://${ref.path.split('/').map(encodeURIComponent).join('/')}#L${ref.line ?? 1}`
}

const escapeRegex = (s: string): string => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
const BARE_EDGE = `\\s${CJK_PUNCT}()[\\]{}<>"'*_`

// A source matches only where its detection pass would have found it, so every
// detected reference is linked: a backtick or link form anywhere; a line ref
// after anything but an ASCII path character (CJK prose included) and before
// anything but an ASCII word character; a bare path as a whole prose token.
function sourcePattern(source: string): string {
  const s = escapeRegex(source)
  if (/^`.*`$|^\[.*\)$/s.test(source)) return s
  if (/(?::\d+(?:-\d+)?|#L\d+(?:-L?\d+)?)$/.test(source)) return `(?<![A-Za-z0-9_.@~+/\\\\:\\])\\-])${s}(?!\\w)`
  return `(?<=^|[${BARE_EDGE}])${s}(?=$|[${BARE_EDGE}]|[.,;:]+(?:$|[${BARE_EDGE}]))`
}

const FENCE_SPLIT_REGEX = /(^```[^\n]*\n[\s\S]*?^```[^\n]*$|^~~~[^\n]*\n[\s\S]*?^~~~[^\n]*$)/m

// Text placed as a Markdown link label: `\ [ ] ( )` escaped so a file name
// holding them cannot end the label or the link early.
export function escapeLinkLabel(text: string): string {
  return text.replace(/[\\[\]()]/g, c => `\\${c}`)
}

// Turns each found reference into a Markdown link labelled with its text as
// written; an existing link keeps its label and gets the file href. Fenced
// code blocks are left as they are.
export function linkifyText(text: string, refs: FileRef[]): string {
  const hrefBySource = new Map<string, string>()
  for (const ref of refs) {
    for (const source of ref.sources ?? (ref.source ? [ref.source] : [])) {
      if (!hrefBySource.has(source)) hrefBySource.set(source, fileHref(ref))
    }
  }
  if (!hrefBySource.size) return text

  const sources = [...hrefBySource.keys()].sort((a, b) => b.length - a.length).map(sourcePattern)
  // A whole Markdown link is consumed first, so a path inside one is never linked twice.
  const pattern = new RegExp(`\\[[^\\]]+\\]\\([^)]+\\)|${sources.join('|')}`, 'gu')
  const linkify = (segment: string): string =>
    segment.replace(pattern, m => {
      const href = hrefBySource.get(m)
      if (!href) return m
      const link = /^\[([^\]]+)\]\([^)]+\)$/.exec(m)
      // A code span keeps its characters literal; bare text is escaped.
      return `[${link ? link[1] : m.startsWith('`') ? m : escapeLinkLabel(m)}](${href})`
    })

  return text.split(FENCE_SPLIT_REGEX).map((part, i) => (i % 2 ? part : linkify(part))).join('')
}