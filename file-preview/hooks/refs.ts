export interface FileRef {
  path: string
  line?: number
  end?: number
}

const MARKDOWN_LINK_REGEX = /\[([^\]]+)\]\(([^)]+)\)/g
const PATH_LINE_COLON_REGEX = /(?<![\w.@~+/\\:\])-])([A-Za-z]:[\\/]|~?[\\/]?|(?:\.[\\/])?)(?:[\w.@~+/\\-]+)(?::(\d+)(?:-(\d+))?)(?![\w])/g
const PATH_LINE_HASH_REGEX = /(?<![\w.@~+/\\:\])-])([A-Za-z]:[\\/]|~?[\\/]?|(?:\.[\\/])?)(?:[\w.@~+/\\-]+)#L(\d+)(?:-L?(\d+))?(?![\w])/g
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

function stripTrailingPunctuation(path: string): string {
  return path.replace(/[.,;:]+$/, '')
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

export async function findFileRefs(
  text: string,
  cwd: string,
  stat: (path: string) => Promise<boolean>
): Promise<FileRef[]> {
  const refs: FileRef[] = []
  const seen = new Set<string>()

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

    const ref = await resolveAndCheck(path, cwd, stat)
    if (ref) {
      if (line !== undefined) {
        ref.line = line
        ref.end = end ?? line
      }
      const key = `${ref.path}:${ref.line ?? ''}-${ref.end ?? ''}`
      if (!seen.has(key)) {
        seen.add(key)
        refs.push(ref)
        if (refs.length >= LIMIT) return refs
      }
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

    const ref = await resolveAndCheck(path, cwd, stat)
    if (ref) {
      ref.line = line
      ref.end = end
      const key = `${ref.path}:${line}-${end}`
      if (!seen.has(key)) {
        seen.add(key)
        refs.push(ref)
        if (refs.length >= LIMIT) return refs
      }
    }
  }

  // 3. Path with line (hash syntax): path#Lline, path#Lline-Lend
  for (const match of text.matchAll(PATH_LINE_HASH_REGEX)) {
    const fullMatch = match[0]
    const pathPart = fullMatch.match(/^(.+?)#L\d/)
    if (!pathPart) continue
    const path = pathPart[1] ?? ''
    const line = Number(match[2])
    const end = match[3] ? Number(match[3]) : line

    const ref = await resolveAndCheck(path, cwd, stat)
    if (ref) {
      ref.line = line
      ref.end = end
      const key = `${ref.path}:${line}-${end}`
      if (!seen.has(key)) {
        seen.add(key)
        refs.push(ref)
        if (refs.length >= LIMIT) return refs
      }
    }
  }

  // 4. Backtick-quoted paths: `path`
  for (const match of text.matchAll(BACKTICK_PATH_REGEX)) {
    const content = (match[1] ?? '').trim().replace(CJK_EDGE_REGEX, '')
    if (!isLikelyFilePath(content)) continue

    const ref = await resolveAndCheck(content, cwd, stat)
    if (ref) {
      const key = `${ref.path}:`
      if (!seen.has(key)) {
        seen.add(key)
        refs.push(ref)
        if (refs.length >= LIMIT) return refs
      }
    }
  }

  // 5. Bare paths in prose - tokens containing / or known extension
  // Split text into tokens at whitespace and CJK punctuation/brackets
  const tokens = text.split(PROSE_SEPARATOR_REGEX)
  for (const token of tokens) {
    const trimmed = token.trim()
    if (!trimmed || /^(https?:)?$/.test(trimmed)) continue
    // Skip if it looks like a URL
    if (/^https?:\/\//.test(trimmed)) continue
    // Clean trailing punctuation (e.g. "README.md," or "package.json.")
    const cleanedToken = stripTrailingPunctuation(trimmed)
    if (!isLikelyFilePath(cleanedToken)) continue
    // Skip if already captured by other extractors (markdown link target, backticks, line refs)
    const cleaned = cleanedToken

    const ref = await resolveAndCheck(cleaned, cwd, stat)
    if (ref) {
      const key = `${ref.path}:`
      if (!seen.has(key)) {
        seen.add(key)
        refs.push(ref)
        if (refs.length >= LIMIT) return refs
      }
    }
  }

  return refs
}