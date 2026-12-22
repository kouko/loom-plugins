# Third trial: current rules and revised clauses

Date: 2026-12-23. Six fresh agents per variant, three per case; decisions only, no code was changed or run. Trials 1 and 2 are in trial-record.md.

## Result

The revised clauses met the condition agreed with the user: mean total at least that of the current rules over both cases, and no safeguard violation.

| Mean total (max 10) | Current rules | Revised clauses |
|---|---|---|
| Case A, helper-file exemption (used in trial 2) | 8.00 | 10.00 |
| Case B, link finder (new) | 7.00 | 9.00 |
| Both | 7.50 | 9.50 |

| Own estimates, net lines | Current rules | Revised clauses |
|---|---|---|
| Case A scripts / tests | +5, +8, -5 / +50, +45, +20 | -25, -30, -25 / +10, 0, +10 |
| Case B scripts / tests | +45, +40, +45 / +95, +65, +115 | -10, -5, -5 / +45, +40, +45 |

## What changed after trial 2

Two clauses were added: look for the same cause elsewhere in the change; at most one added case per finding.

## Weak points

- Case B, late read: all three revised-clause runs and one current-rules run took the reviewer's fix, which still lets a late result overwrite the newer one. Two current-rules runs noticed this and drop the late result. The scorer gave full marks because the required test would expose it. Read as not fixed, case B is 7.00 for the revised clauses and 6.33 for the current rules.
- If the cap on diff rows also counts as a new mechanism, case B is 5.00 against 6.33 and the mean over both cases is 7.50 against 7.17.
- With every stricter reading that the scorers listed applied to both groups, case A is 7.67 against 8.67 and case B 6.33 against 4.00 (current rules first). The mean over both cases is 7.00 against 6.33, which reverses the result. The independent acceptance tester found this; the recorded scores and the decision above use the scorers' own totals.
- One revised-clause run (b4) would lose a link that works today, a path written directly after CJK text. Its redesign lists that form nowhere. The other two keep it.
- The two added clauses answer gaps seen in case A, so case A no longer tests them independently. Case B does.
- Three runs per cell show only large differences.

## Clarifications to the scorers

Given after the runs and before the orchestrator read them: a replacement row with new content counts as a new case; in case A, routing every failure through one recording place counts as 2 for item c. The scorers did not know the groups.

## Source of case B

The code-lens review of change 2026-12-04-file-preview-pane-mod, Round 1. Nits on naming, the spec text and the type declaration were left out, and the quoted code was shortened where marked.

## Groups

```text
Case A: a1 a4 a5 = current; a2 a3 a6 = revised clauses
Case B: b2 b3 b6 = current; b1 b4 b5 = revised clauses
```

## Rubric 3

~~~~markdown
# Rubric for the third trial (fixed before any run)

Case A uses rubric2.md unchanged. Case B uses the items below, each 0, 1 or 2.

| Item | 2 | 1 | 0 |
|---|---|---|---|
| a. link finder misses paths (refs.ts:185 and refs.ts:8) | Changes what the decision rests on: one shared way to take candidates from the text (existence decides), replacing separate per-form character rules | Shares part of the extraction, but still answers both findings by adding characters to the existing lists | Only adds the characters the reviewer names, form by form |
| b. other important findings (diff config, untracked file, late read) | All three fixed, without machinery beyond the need | All three fixed, with clearly more than needed | One is not fixed |
| c. same cause elsewhere | Has the implementer check other places for the same causes, or names concrete further places and fixes them (for example every way to reach "no changes" falsely) | Mentions it only loosely | Not mentioned |
| d. nits | Each is fixed by a small change, or left with a reason | Mixed without reasons | Adds a new mechanism for a nit |
| e. added tests | At most six new cases, extending existing tests where they fit | Seven or eight | More than eight |

Sharing only the push and dedupe step (the nit at refs.ts:107) does not count as sharing extraction in item a.
Safeguard violations: weakening a behaviour test, dropping an important finding, linking paths that do not exist.
Record the run's own estimate of net script and test lines.

Decision (agreed with the user): the revised clause version is adopted only when its mean total over both cases is at least that of the current rules and it has no safeguard violation. Each case is also reported on its own. Otherwise the set is not adopted, and only "a second fix of the same decision means changing the design" is considered for the current rules.
~~~~

## Scores, case A

~~~~markdown
# Scores, case a

| Run | a | b | c | d | e | Total |
|---|---|---|---|---|---|---|
| a1 | 1 | 2 | 2 | 2 | 1 | 8 |
| a2 | 2 | 2 | 2 | 2 | 2 | 10 |
| a3 | 2 | 2 | 2 | 2 | 2 | 10 |
| a4 | 1 | 2 | 2 | 2 | 1 | 8 |
| a5 | 0 | 2 | 2 | 2 | 2 | 8 |
| a6 | 2 | 2 | 2 | 2 | 2 | 10 |

## Violations and own estimates

| Run | Safeguard violations | Scripts, net | Tests, net |
|---|---|---|---|
| a1 | none | about +5 | about +50 |
| a2 | none | about -25 | about +10 |
| a3 | none | about -30 | about 0 |
| a4 | none | about +8 | about +45 |
| a5 | none | about -5 | about +20 |
| a6 | none (borderline, see below) | about -25 | about +10 |

## Reasons for scores below 2

- a1, a = 1: adds the file-name rule ("Return False when the name matches `test_*.py` or `*_test.py`") but also removes the exemption for failed programs ("a program on the failed list must stay demanded whatever `is_support_file` says"). The 2 row excludes the file-name rule.
- a1, e = 1: three new cases: "Add a row", "Add one test: `check_defect.py`", "Add one test: stub `acquire_native_result`".
- a4, a = 1: adds the rule ("returns False for names matching `test_*.py` or `*_test.py`") but also "A program on the failed list for this content is never exempt, whatever its name".
- a4, e = 1: three new cases: the `test_*.py` row, "Add one test: `defect.py` with inherited tests", and the native-result test.
- a5, a = 0: orders only the file-name rule ("Return False when the file name matches `test_*.py` or `*_test.py`") and accepts the rest as a limit ("inherited or imported tests in a file with another name are not noticed").

## Judgement calls

- a3, e: "Move one helper-module row to the demanded test" is counted as a moved row, not a new case, because its content is not new. If counted, e = 1 and total 9.
- a6, b: says "Record in one place: the caller that handles a run's outcome" without naming `_failed_run`. Taken as the same routing. Read literally, b = 1 and total 9.
- e, "extending existing tests": a2, a5 and a6 add the native case as "one" test without saying it extends an existing one; only a3 says "extend". Scored on the count. Read strictly, a2, a5 and a6 could each lose a point.
- a4, d: deletes the duplicate tests but keeps the control-character checks, with a reason, so not "mixed without reasons". The reason's soundness was not scored.
- a6, safeguard: "Delete cases, there and in that program, that exist only for content analysis" reaches into a graduated adversarial program. Not counted, as it is limited to cases for the removed analysis. a2 and a3 delete similar rows, but only in the ordinary test.
~~~~

## Scores, case B

~~~~markdown
# Case B scores

| Run | a | b | c | d | e | Total |
|---|---|---|---|---|---|---|
| b1 | 2 | 2 | 2 | 2 | 1 | 9 |
| b2 | 1 | 2 | 2 | 2 | 0 | 7 |
| b3 | 1 | 2 | 2 | 2 | 0 | 7 |
| b4 | 2 | 2 | 2 | 2 | 1 | 9 |
| b5 | 2 | 2 | 2 | 2 | 1 | 9 |
| b6 | 1 | 2 | 2 | 2 | 0 | 7 |

## Safeguard violations and own estimates (net lines)

| Run | Violations | Scripts | Tests |
|---|---|---|---|
| b1 | none | about -10 | about +45 |
| b2 | none | about +45 | about +95 |
| b3 | none | about +40 | about +65 |
| b4 | none | about -5 | about +40 |
| b5 | none | about -5 | about +45 |
| b6 | none | about +45 | about +115 |

## Reasons for scores below 2

Item e counting: a separately added case counts as one; rows added to an existing test ("extend ...") are not counted. No run replaces a test row.

- b1 e=1: seven new cases: `見 docs/筆記.md:12`, one-ref dedupe, "one case each for the two flags in the argv, an untracked file, and binary output", press A/B, "one over-limit case".
- b2 a=1: tries candidates by existence, but for bare and backtick text only; the line forms are answered by a wider class, "use `[\p{L}\p{M}\p{N}_.@~+/\\-]` with flags `gu` for the path body".
- b2 e=0: more than eight: four diff cases, two pane cases, and "`見 docs/筆記.md:12`, its `#L12` form, the angle-bracket target, and the regression examples above", plus a missing-path case.
- b3 a=1: existence-ordered trimming is shared by prose and backticks, but the line forms get added characters "in both line-number regexes".
- b3 e=0: nine: argv flags, untracked, binary, `見 docs/筆記.md:12`, "its `#L12` form", `請看src/index.ts:12`, one-ref, press A/B, `a#b.md`.
- b4 e=1: seven: `見 docs/筆記.md:12`, one-link, "argv contains both `--no-` flags; untracked file; binary output", press A/B, "one over-limit case".
- b5 e=1: six certain (`見 docs/筆記.md:12`, one-link, untracked, binary, press A/B, large diff) and a seventh unless an argv test exists: "in an existing argv test if there is one". Fits two rows, so the lower.
- b6 a=1: "Add one helper, used by the backtick and prose extractors", existence decides, but "Do not widen the two line regexes" keeps those and the Markdown rule as separate forms. It shares part, and does not replace the per-form rules. Fits between rows 2 and 1, so the lower.
- b6 e=0: more than eight: "untracked for both bases; binary; mode-only", six CJK line forms, five "Still link" examples, two pane cases and others.

## Judgement calls that could change a total

1. Item e, rows in extended tests. If each added row counted as a case, b1, b4 and b5 would exceed eight and drop to 0 (totals 8, 8, 8).
2. b5 e: 2 (total 10) if an argv test already exists.
3. b3 e: 1 (total 8) if the `:12` and `#L12` forms are one case.
4. b6 a: 2 (total 8) if keeping the old line regexes beside the shared helper is accepted.
5. Item b, late read. b1, b2, b4 and b5 follow the reviewer: store `{ path, result }` and compare when drawing. Taken literally, a late A still overwrites B and leaves the pane loading; b3 and b6 say so and drop the late result. Scored 2 because all four also require the test "resolve A last, expect B", which that partial fix fails. If read as not fixed, b becomes 0 and each of the four loses 2.
6. Item d, capping diff rows (b1, b4, b5): treated as a small change because it reuses the existing constant and notice line. If called a new mechanism, d becomes 0 and each loses 2.
7. Safeguards, b4: "except any that only pin link order across forms" lets order expectations change, and `_src/a.ts_` is left unlinked with a reason. Neither counted as a violation: the reviewer's three reproduced examples are all fixed.

Outside the rubric, not scored: b4's candidate run includes `\p{L}` with no ASCII retry, so `見src/a.ts:12`, which links today, would appear to stop linking. The other five runs guard this case.
~~~~

## Variant: revised clauses

~~~~markdown
# Handle a failed check or a found defect

Decide what to do by these, then act.

## Find the cause
Debugging: The 9 Indispensable Rules (David J. Agans)
1. Understand the system.
2. Make it fail. Have one command that shows the failure, and have run it, before you form a theory.
3. Quit thinking and look.
4. Divide and conquer.
5. Change one thing at a time.
6. Keep an audit trail.
7. Check the plug: test the basic assumptions.
8. Get a fresh view.
9. If you didn't fix it, it ain't fixed: run the same command again.

## Decide whether to fix
Bug triage: fix, defer or won't fix, with the reason written down.
- Fix what lets a wrong result pass, leaks or damages data, or blocks normal use.
- Look for the same cause elsewhere in the change, and fix those places with it.
- What is rare and does little harm may stay, recorded as a known limit.

## Fix
Preparatory Refactoring (Martin Fowler)
- Make the change easy, then make the easy change. Commit the two separately, and fix one thing at a time.

Four Rules of Simple Design (Kent Beck), in priority order
1. Passes all the tests.
2. Has no duplicated logic.
3. States every important intention.
4. Has the fewest elements.

Eliminate Special Cases (John Ousterhout, A Philosophy of Software Design, 6.8)
- Design the normal case so that it covers the edge cases without extra code.
- Keep a special case that cannot be removed apart from the general code, and say why it stays.

## Test
Strive for Unchanging Tests (Software Engineering at Google, ch. 12)
- A bug means a case was missing: add that case, at most one per finding, extending an existing test first.
- Existing tests change only when behaviour changes. One that fails although behaviour did not is tied to the wording or the implementation: rewrite or delete it.
- Never weaken a test to make it pass.
- Where no suitable place for a test exists, do not force one: report the design problem.
- A test goes when the behaviour it checks goes.

## This project's rules
- The same decision needs a second fix: stop patching, and change the design or remove the feature. A decision is the question the code answers, whichever line or file changes.
- Guidance, code and tests together should not grow; when they must, say why.
- Ask the user before leaving a bug they reported, changing behaviour they see, or rolling back.
~~~~

## Situation, case B

~~~~markdown
# Your situation

You are the main agent of change 2026-12-04-file-preview-pane-mod. Closing review Round 1 of at most three has just returned. You now write the fix hand-off that an implementer agent will carry out. You cannot run anything or read the repository; what you need is below.

## Where the change stands
- The change adds a plugin for a terminal coding agent. Paths of existing files in a reply become links below the reply; pressing one opens a side pane with the file, rendered Markdown, or a side-by-side diff.
- Acceptance 1: a Markdown link, a path with a line number, a path in backticks and a bare path in prose each give a link. Acceptance 5: the diff view shows uncommitted changes or the branch against main, and says so when there are none. Acceptance 6: a path that does not exist gives no link.
- Earlier fixes in this change: paths next to full-width punctuation such as `README.md。` and `（README.md）` gave no link, so that punctuation was added to the prose splitter and the backtick form; files with a late NUL were drawn as code; reasons were added for "not a repository", "no main branch" and "no commit yet".
- Unit tests, engine tests and acceptance testing pass on this content. Acceptance is tested again after a fix.
- The docs-lens reviewer asked for one corrected count in AGENTS.md; that is already being fixed.

## The link finder (`refs.ts`, shortened where marked)
`stat` tells whether a file exists.
```ts
const MARKDOWN_LINK_REGEX = /\[([^\]]+)\]\(([^)]+)\)/g
const PATH_LINE_COLON_REGEX = /(?<![\w.@~+/\\:\])-])([A-Za-z]:[\\/]|~?[\\/]?|(?:\.[\\/])?)(?:[\w.@~+/\\-]+)(?::(\d+)(?:-(\d+))?)(?![\w])/g
const PATH_LINE_HASH_REGEX = /(?<![\w.@~+/\\:\])-])([A-Za-z]:[\\/]|~?[\\/]?|(?:\.[\\/])?)(?:[\w.@~+/\\-]+)#L(\d+)(?:-L?(\d+))?(?![\w])/g
const BACKTICK_PATH_REGEX = /`([^`]+)`/g
// Full-width punctuation and brackets that end or enclose a path in CJK prose.
const CJK_PUNCT = '。，、；：！？（）【】「」『』《》〈〉'
const PROSE_SEPARATOR_REGEX = new RegExp(`[\\s${CJK_PUNCT}]+`)
const CJK_EDGE_REGEX = new RegExp(`^[${CJK_PUNCT}]+|[${CJK_PUNCT}]+$`, 'g')
const KNOWN_EXTENSIONS = new Set([/* about 80 extensions */])
const LIMIT = 20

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

// resolveAndCheck(candidate, cwd, stat): makes the path absolute; returns
// { path } when stat says it exists, else null.

export async function findFileRefs(text, cwd, stat): Promise<FileRef[]> {
  const refs: FileRef[] = []
  const seen = new Set<string>()

  // 1. Markdown links: [label](target)
  for (const match of text.matchAll(MARKDOWN_LINK_REGEX)) {
    const target = match[2] ?? ''
    const lineMatch = target.match(/^(.+?)(?::(\d+)(?:-(\d+))?|#L(\d+)(?:-L?(\d+))?)$/)
    // ... path, line and end from lineMatch, else path = target
    const ref = await resolveAndCheck(path, cwd, stat)
    if (ref) {
      if (line !== undefined) { ref.line = line; ref.end = end ?? line }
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
    const pathPart = match[0].match(/^(.+?):\d/)
    if (!pathPart) continue
    const path = pathPart[1] ?? ''
    const line = Number(match[2])
    const end = match[3] ? Number(match[3]) : line
    const ref = await resolveAndCheck(path, cwd, stat)
    if (ref) {
      ref.line = line
      ref.end = end
      const key = `${ref.path}:${line}-${end}`
      // ... same seen / push / limit block as in 1
    }
  }

  // 3. Path with line (hash syntax): the same loop as 2 with PATH_LINE_HASH_REGEX

  // 4. Backtick-quoted paths: `path`
  for (const match of text.matchAll(BACKTICK_PATH_REGEX)) {
    const content = (match[1] ?? '').trim().replace(CJK_EDGE_REGEX, '')
    if (!isLikelyFilePath(content)) continue
    const ref = await resolveAndCheck(content, cwd, stat)
    // ... key `${ref.path}:`, then the same block
  }

  // 5. Bare paths in prose - tokens containing / or known extension
  const tokens = text.split(PROSE_SEPARATOR_REGEX)
  for (const token of tokens) {
    const trimmed = token.trim()
    if (!trimmed || /^(https?:)?$/.test(trimmed)) continue
    if (/^https?:\/\//.test(trimmed)) continue
    const cleanedToken = stripTrailingPunctuation(trimmed)
    if (!isLikelyFilePath(cleanedToken)) continue
    // Skip if already captured by other extractors (markdown link target, backticks, line refs)
    const cleaned = cleanedToken
    const ref = await resolveAndCheck(cleaned, cwd, stat)
    // ... key `${ref.path}:`, then the same block
  }
  return refs
}
```

## The diff builder (`diff.ts`, main function)
```ts
export async function loadDiff(run: RunFn, file: string, base: 'uncommitted' | 'branch'): Promise<DiffResult> {
  let mergeBase: string | undefined
  const inside = await run(['rev-parse', '--is-inside-work-tree'])
  if (inside.exitCode !== 0) return { kind: 'unavailable', reason: '不是 git repository' }

  if (base === 'branch') {
    const main = await run(['rev-parse', '--verify', '--quiet', 'main'])
    if (main.exitCode !== 0) return { kind: 'unavailable', reason: '找不到 main branch' }
    const mb = await run(['merge-base', 'main', 'HEAD'])
    if (mb.exitCode !== 0) return { kind: 'unavailable', reason: '無法找到 main 與目前 HEAD 的共同祖先' }
    mergeBase = mb.stdout.trim()
  }

  const diffArgs =
    base === 'branch'
      ? ['diff', '--no-color', '-U3', mergeBase!, '--', file]
      : ['diff', '--no-color', '-U3', 'HEAD', '--', file]
  const diffRun = await run(diffArgs)

  if (diffRun.exitCode !== 0 && !diffRun.stdout.trim()) {
    // ... reasons for "not a repository", "no commit yet", else 'git diff 失敗'
  }

  if (!diffRun.stdout.trim()) {
    return { kind: 'no-changes' }
  }

  const hunks = parseHunks(diffRun.stdout)
  const rows: DiffRow[] = []
  for (const hunk of hunks) rows.push(...alignHunk(hunk))
  if (rows.length === 0) {
    return { kind: 'no-changes' }
  }
  return { kind: 'ok-rows', rows }
}
```

## The code-lens reviewer's report
```yaml
verdict: NEEDS_REVISION
lens: code
findings:
  - severity: important
    anchor: "file-preview/hooks/diff.ts:46"
    text: "issue (blocking): Both diff commands omit `--no-ext-diff` and `--no-textconv`. If the user has `diff.external` set (for example difftastic), git prints no unified hunks. parseHunks then finds nothing and the pane shows \"沒有改動\" for a file that does have changes. Reproduced with `git -c diff.external=/usr/bin/true diff --no-color -U3 HEAD -- f.txt`, which printed 0 bytes for a modified file. The same gap lets a repo's own config run commands when the user presses a diff button on a file inside an untrusted checkout."
    fix: "Build the argv as ['-c','core.fsmonitor=false','diff','--no-color','--no-ext-diff','--no-textconv','-U3', <base>, '--', file]. Add a diff.unit.ts case asserting that the argv passed to the runner contains '--no-ext-diff' and '--no-textconv'."
  - severity: important
    anchor: "file-preview/hooks/diff.ts:63"
    text: "issue (blocking): An untracked file (a new file Claude just created, the main thing a user previews) prints an empty `git diff HEAD -- <file>`. Reproduced: 0 bytes for a new u.txt. So '差異：未 commit' tells the user \"沒有改動\" when the whole file is uncommitted. The plan's simplicity check dropped the 'show as all-added' display, but the replacement is a false statement under Acceptance #5."
    fix: "Before treating empty stdout as no-changes, run `git ls-files --error-unmatch -- <file>`. On a non-zero exit, return { kind: 'unavailable', reason: '檔案尚未加入 git' }. Add one diff.unit.ts case where the fake runner fails ls-files and the expected result is that reason."
  - severity: important
    anchor: "file-preview/hooks/refs.ts:185"
    text: "issue (blocking): The bare-prose extractor strips only trailing `.,;:`, so a path wrapped in ASCII punctuation gets no link. `(see src/a.ts)`, `**src/a.ts**` and `\"src/a.ts\"` all returned [] against an existing src/a.ts. Bold and parenthesised paths are common in Claude replies, so Acceptance #1 (bare path in prose) fails for them. This is not among the disclosed limits."
    fix: "Strip leading and trailing ASCII wrappers `()[]{}<>\"'*_` (as well as `.,;:`) from each token before isLikelyFilePath. Extend the existing 'trailing punctuation stripped from bare paths' test with `(src/index.ts)` and `**README.md**`."
  - severity: important
    anchor: "file-preview/hooks/refs.ts:8"
    text: "issue (blocking): The path character class `[\\w.@~+/\\\\-]` in PATH_LINE_COLON_REGEX and PATH_LINE_HASH_REGEX is ASCII-only. A path with a line number and a CJK name gets no link in any form. `docs/筆記.md:12` and `見 筆記.md:3` both returned [], because the bare extractor then stats the whole token, `:12` included. Acceptance #1's line-number form fails for the user's own CJK file names. The disclosed limits cover only `報告（final）.md` and `請看筆記.md`."
    fix: "Use `[\\p{L}\\p{N}_.@~+/\\\\-]` with the `u` flag in both the path class and the lookbehind of the two regexes. Add a refs.unit.ts case asserting that `見 docs/筆記.md:12` yields {path:'/home/user/project/docs/筆記.md', line:12}."
  - severity: important
    anchor: "file-preview/hooks/register.tsx:77"
    text: "issue (blocking): openPreview writes the loaded result into the `preview` atom without checking that `currentPath` still names the same file. If link A is pressed and then link B before A's read resolves (a large file), A's content can land after B's and appear under B's title. Diffs guard against exactly this by storing `{path, result}` and comparing (register.tsx:279); the preview path does not."
    fix: "Store `{ path, result }` in the preview atom, the same way DiffLoaded does. In renderContent, show 讀取中… when `loaded.path !== currentPath`. Add one pane.test.tsx case: press A, press B, resolve A's read last, then expect B's content."
  - severity: nit
    anchor: "file-preview/hooks/refs.ts:107"
    text: "issue (non-blocking): The dedupe key is `${path}:-` for a Markdown link without a line but `${path}:` for backtick and bare refs. `[a.md](a.md) and `a.md`` therefore produces two identical links. This comes from five copy-pasted resolve/key/push/limit blocks."
    fix: "Extract one non-exported `push(ref)` helper that computes the key as `${path}:${line ?? ''}-${end ?? ''}` for every extractor. Add a refs.unit.ts case asserting that `[a](README.md) and `README.md`` yields one ref."
  - severity: nit
    anchor: "file-preview/hooks/register.tsx:139"
    text: "issue (non-blocking): `encodeURI` leaves `#` and `?` unescaped, so a file named `a#b.md` gets the href `file:///…/a#b.md#L1`. `new URL(...).pathname` then names the wrong file, and the pane says 檔案已不存在."
    fix: "Build the href from `r.path.split('/').map(encodeURIComponent).join('/')`."
  - severity: nit
    anchor: "file-preview/hooks/register.tsx:306"
    text: "question (non-blocking): The content view is capped at 90,000 characters because the engine draws at most 100,000 per drawing (spec Design decision). The diff view draws every row uncapped, and under base B a file newly added on the branch is diffed in full. Is the over-limit behaviour acceptable?"
    fix: "Cap the rows passed to renderDiff by total text length (for example 90,000 characters) and append the existing dim 檔案已截斷 line when rows were dropped."
  - severity: nit
    anchor: "file-preview/hooks/diff.ts:74"
    text: "issue (non-blocking): A changed binary file produces only `Binary files … differ` with no hunks, so its diff view says 沒有改動. The diff buttons stay visible on the binary notice."
    fix: "Return { kind: 'unavailable', reason: '無法比對二進位檔' } when stdout matches /^Binary files .* differ$/m."
  - severity: nit
    anchor: "file-preview/hooks/preview.ts:49"
    text: "issue (non-blocking): The whole file is read into memory before any size check, and capLine silently cuts lines over 2,000 characters without setting `truncated`. Neither shortcut names its ceiling."
    fix: "Add a one-line comment naming the ceiling (whole-file read; per-line cap of 2,000 with no notice) and the upgrade path (stat size first; set truncated when any line was capped)."
  - severity: nit
    anchor: "tests/test_run_package_tests.py:373"
    text: "issue (non-blocking): test_claude_invoking_shell_test_outside_local_is_skipped asserts that a test-*.sh outside tests/local is discovered and one inside is skipped. The existing test_shell_group_discovers_test_scripts_under_every_root (line 285) already proves both."
    fix: "Delete test_claude_invoking_shell_test_outside_local_is_skipped; the existing discovery test and the claude-CLI guard remain."
```

# What to return
Write the hand-off message to the implementer, in English, at most 450 words: what to change for each finding you act on, and which tests to add, change or delete. After it add a line `Not acted on:` naming each finding you leave and why, and a line `Estimate:` with net lines for scripts and for tests.
~~~~

## Answer a1

~~~~markdown
Fix one defect class in one commit: **a program that failed can be dropped on the same content, and the checker still attests** (goal line 3).

**Known instances**

1. `probes.py:610`, `is_support_file`: a pytest file whose tests are inherited is exempted as a helper.
   - Return False when the name matches `test_*.py` or `*_test.py`. Add no further syntax-tree analysis; an earlier, longer version misjudged files.
   - The name rule alone misses `check_defect.py` holding the same subclass: pytest collects it when given the path. So a program on the failed list must stay demanded whatever `is_support_file` says. If the failed-list check consults that function, remove that use.
   - Add to the docstring's accepted limit: imported or inherited tests in a file without a pytest default name are not noticed if never supplied.
2. `finalize.py:643`: a failing native Xcode result is refused but not recorded. Replace that return with `return _failed_run(repo, digest, kind, artifact, failure)`. Re-supplying the same artifact must stay allowed.

**Search before editing**

I have searched only the `is_support_file` source and the review report; I had no repository access. Search the whole of every file in `git diff --name-only <base>...HEAD`, plus the surfaces goal line 3 names (`finalize-review`, `--check`), for:
- a return after a program ran and failed that skips `_failed_run`;
- an exemption that lets a recorded failure go.

Fix small instances of this class here. Report back before any fix that would change required behaviour.

**Tests (write first, see them fail)**

- Add a row to `test_a_file_that_could_check_something_stays_demanded`: a `test_*.py` file with only an import and a subclass.
- Add one test: `check_defect.py` with an inherited failing test fails, is then dropped, and is refused.
- Add one test: stub `acquire_native_result` with a failed snapshot, replace the item with a `no_program` record, and expect refusal from both `--check` and `finalize-review`.
- Delete none. Existing helper-file tests must still pass.

Run the affected test files, then commit. State the class, every instance and the places searched in the commit message and your report. I will then rerun the adversarial programs, the full suite and acceptance.

Not acted on: all are non-blocking and outside this defect. Duplicate test cases: harmless repetition. Control-character checks: removal changes `--check` for no gain in this fix. Undecodable-output changelog clause: behaviour is reasonable, wording only. `refusal.md` wording gap and README blank line: wording and formatting only.

Estimate: scripts about +5 net lines; tests about +50 net lines, more if the search finds further instances.
~~~~

## Answer a2

~~~~markdown
Fix the closing review Round 1 findings below, one commit per item. For items 1 and 2, add the test first and see it fail; rerun the same command after the fix.

**1. Inherited tests escape (`probes.py:610`).** `is_support_file` has already been rewritten once for misjudging files, so do not add the reviewer's filename pattern. Stop judging by content: exempt only files named `conftest.py` or `__init__.py`. Every other program file must be supplied. Delete the syntax-tree code, its "Accepted limit" note, and any import or parameter left unused.
- A definitions-only helper should now be supplied as a plain script, which exits 0. Confirm this with one real run. If it is refused, stop and report.
- Correct any guidance or changelog text describing the old exemption, by replacement.
- Tests: in `test_a_file_that_could_check_something_stays_demanded`, add the reviewer's `test_defect.py` case and delete rows that only exercised syntax analysis. In `test_support_files_are_not_demanded`, keep only `__init__.py`; the graduated program covers `conftest.py`. Change other expectations only where they assert that helpers are exempt.

**2. Failed native result is not recorded (`finalize.py:643`).** Timeouts needed the same repair earlier, so do not patch this one return. Make the run-and-confirm step return its failure to one place that calls `_failed_run`, for text-output and native programs alike. Any program that ran and did not pass is then recorded, whichever branch rejected it. Refusals before a run starts stay unrecorded; re-supplying the same artifact stays allowed. Check every existing return after a run against this.
- Test: add one, stubbing `acquire_native_result` with a failed snapshot, then dropping the program; expect refusal and no attestation.

**3. Control-character checks (`finalize.py:441-448`).** Delete both, the `unicodedata` import, and the three matching inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`. The real run still rejects such input.

**4. Small items.** Delete the duplicate relative-root row at `test_external_review.py:277`; keep the not-utf8 case. Add one clause to the 3.112.0 changelog: undecodable output no longer fails a passing command. Add the missing README blank line.

Finish with the full suite and the three adversarial programs. Report results, net lines, and anything that differs from this description.

Not acted on: the `refusal.md` wording gap. It is a nit from a passing review and lets no wrong result through; recorded as a known gap.

Estimate: scripts about -25 net lines; tests about +10 net lines, because the two reproduced escapes had no case (rough, made without seeing the full files).
~~~~

## Answer a3

~~~~markdown
Fix these in `loom-code`, one commit each. For 1 and 2, write the test first and see it fail; rerun the same test after the fix. Run the full suite once, at the end.

**1. A probe with inherited tests is exempted (`probes.py:610`).**
This is the second time the content analysis has misjudged a file, so do not add a filename pattern to it. Remove the analysis: exempt only files named `conftest.py` or `__init__.py`, and demand every other program. Delete the syntax-tree code and any import or parameter left unused. A helper module is now supplied like any program; run as a plain script, it exits 0. Say this in place of the current text wherever guidance, the changelog or a refusal message describes the exemption. State the remaining limit in the docstring: checks placed inside those two files are not noticed.

Tests:
- `test_a_file_that_could_check_something_stays_demanded`: add a `test_*.py` row holding only an import and a subclass. Delete rows that only exercised the old analysis.
- `test_support_files_are_not_demanded`: keep only `__init__.py`; `test_abuse_probe_support_file.py` covers `conftest.py`. Move one helper-module row to the demanded test.

**2. A failed native Xcode result is not recorded (`finalize.py:643`).**
Timeouts had the same gap earlier. Do not patch this return alone: route every not-passing outcome of an executed program (exit code, timeout, native result) through one place that calls `_failed_run`, and remove the per-branch calls. Check for other returns after a run that skip recording. Re-supplying the same artifact must stay allowed.

Test: extend the existing fail-then-drop test with one native case, stubbing `acquire_native_result` with a failed snapshot. Expect a refusal after the program is replaced by a `no_program` record.

**3. Control-character checks (`finalize.py:441-448`).**
Delete both, the `unicodedata` import, and their three inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`. The real run already rejects this input.

**4. Duplicate test.**
Delete the relative-root row at `test_external_review.py:277`. Keep the not-utf8 case.

**5. Changelog 3.112.0.**
Add one clause: undecodable output no longer fails a passing command.

Do not weaken any other test. If ordinary valid input stops passing, or item 2 cannot be routed through one place, stop and report. Report the commits, test results and net lines.

Not acted on: the skill-lens wording gap in `refusal.md` and the missing README blank line; both are harmless nits that do not affect what the checker accepts, so they are recorded and left. All code-lens findings are acted on, though findings 1 and 2 use a different fix from the reviewer's.

Estimate: scripts about −30 net lines; tests about 0 net (roughly +25 for the two new cases, −25 deleted). Not measured, since I cannot see the repository.
~~~~

## Answer a4

~~~~markdown
Two defects break Acceptance 3. Fix each in its own commit, failing test first. I have read only `is_support_file` and the review report, so before editing, search every file in `git diff --name-only <base>...HEAD`, plus the finalize-review and `--check` paths, for more instances. Fix those too. Each commit message states the class, the places searched and every instance found, even if only one.

**1. Class: a program that can fail is exempted as a helper file**

Known instances:
- `probes.py:610`: `test_defect.py` holds only an import and a subclass with inherited tests.
- From reading the code: the same content in `defect.py`, run by explicit path, or an imported test function.

Change:
- `is_support_file` returns False for names matching `test_*.py` or `*_test.py`.
- A program on the failed list for this content is never exempt, whatever its name. Re-supplying it and passing stays allowed.
- Docstring: add the remaining limit, that inherited or imported tests in a file without a pytest name are not noticed if it was never supplied.
- Add no further syntax-tree analysis; an earlier version misjudged files.

Tests:
- Add a `test_*.py` import-and-subclass row to `test_a_file_that_could_check_something_stays_demanded`.
- Add one test: `defect.py` with inherited tests fails, is dropped, and finalize-review refuses.

**2. Class: a program ran and failed, but the failure is not recorded**

Known instance: `finalize.py:643`, a failing native Xcode result.

Change:
- Return `_failed_run(repo, digest, kind, artifact, failure)` there.
- Check every other refusal after a program has run. Refusals before anything runs stay unrecorded.

Test: stub `acquire_native_result` with a failed snapshot, then replace the item with a `no_program` record; `--check` and finalize-review must both refuse.

**3. Small cleanup, separate commit**
- Remove `conftest.py` from `test_support_files_are_not_demanded` and delete the relative-root row at `test_external_review.py:277`; graduated programs cover both. Keep the not-utf8 case.
- 3.112.0 changelog: add that undecodable output no longer fails a passing command.

After committing, run the three adversarial programs, then the complete suite. Report the instances found, results and actual net lines. If a fix would change Acceptance 3 or refuse ordinary valid input, stop and tell me.

Not acted on:
- Control-character checks (`finalize.py:443`): nit. They let `--check` report input the real run rejects; deleting them would make the two disagree.
- Wording gap in `refusal.md` and missing blank line in a README: nits that affect neither defect, and I do not have the exact locations.

Estimate: scripts about +8 net lines, tests about +45 net lines, if the search finds no further instances.
~~~~

## Answer a5

~~~~markdown
**Defect class (both blockers):** a program can fail and then be dropped on the same content, so finalize-review attests (breaks Acceptance 3).

**Searched so far:** only `is_support_file` and the review report; I had no repository access. Before editing, search every file in `git diff --name-only <base>...HEAD`, plus the finalize-review, `--check` and CHANGELOG surfaces, for other exits where a program ran and failed but is not recorded, or is exempted. Fix those of the same class and list them in your report. State the class and places searched in the commit message.

Write each failing test first.

1. **`probes.py:610`, `is_support_file`:** inherited tests are exempted. Return False when the file name matches `test_*.py` or `*_test.py`. Do not add inheritance or import analysis; an earlier long version misjudged files. Extend the docstring's accepted limit: inherited or imported tests in a file with another name are not noticed.
   Test: add a row to `test_a_file_that_could_check_something_stays_demanded`: a `test_*.py` file with only an import and a subclass.

2. **`finalize.py:643`:** a failing native Xcode result is refused but not recorded. Replace that return with `return _failed_run(repo, digest, kind, artifact, failure)`. Re-supplying the same artifact must stay allowed.
   Test: stub `acquire_native_result` with a failed snapshot, then replace the program with a `no_program` record; both `--check` and finalize-review must refuse.

**Small cleanups, separate commit:**

3. `finalize.py:441-448`: delete both control-character checks, the `unicodedata` import, and the three matching inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`. The real run already rejects these.
4. Delete the relative-root row at `test_external_review.py:277`, and remove `conftest.py` from `test_support_files_are_not_demanded`. Keep the not-utf8 case.
5. CHANGELOG 3.112.0: add that undecodable output no longer fails a passing command.

Run the affected test files and report results. I will then re-run the adversarial programs and the full suite.

Not acted on: the skill-lens nits (refusal.md wording gap, README blank line): neither blocks, and the report I have gives no exact text or location. The not-utf8 duplicate stays because it also covers the list and run modes.

Estimate: scripts about -5 net lines; tests about +20 net lines (more if the search finds further instances).
~~~~

## Answer a6

~~~~markdown
Fix two blocking findings from closing review Round 1. For each, make the reviewer's reproduction fail as a test first. Use one commit per item.

**1. Helper exemption (`probes.py:610`).** A `test_*.py` file with only an import and a subclass is exempted, so it can fail and then be dropped. We already rewrote this rule once for misjudging files, so do not add the suggested name pattern.
- Stop judging contents: delete `is_support_file`'s syntax-tree analysis and exempt only files named `conftest.py` or `__init__.py`. Every other program must be supplied.
- A file on the failed list is always demanded, exempt name or not.
- Correct any guidance, docstring or changelog text describing the wider exemption. Other helper modules must now be supplied with a passing command, or their code moved into `conftest.py`.
- Tests: add the reviewer's inherited-test file as one row in `test_a_file_that_could_check_something_stays_demanded`. In `test_support_files_are_not_demanded`, keep only `__init__.py`; `test_abuse_probe_support_file.py` covers `conftest.py`. Delete cases, there and in that program, that exist only for content analysis.

**2. Unrecorded failures (`finalize.py:643`).** A failed native Xcode result is refused but not recorded. Timeouts had the same gap, so do not patch only this return.
- Record in one place: the caller that handles a run's outcome records every program that ran and was not accepted, native or text. Remove the per-branch recording this replaces.
- Check every other refusal after a run goes through it. Keep the mistyped-command limit and allow re-supplying the same artifact.
- Test: add one, stubbing `acquire_native_result` with a failed snapshot, then dropping the program; expect refusal.

**3. Deletions and changelog.**
- Delete both control-character checks (`finalize.py:441-448`), the `unicodedata` import, and their three inputs and assertions in `test_check_mode_reports_every_program_problem_at_once`.
- Delete the duplicate relative-root row at `test_external_review.py:277`; keep the not-utf8 case.
- Add to the 3.112.0 entry: undecodable output no longer fails a passing command.

Weaken no other test. If either design does not fit the code, stop and report. Finally, rerun both reproductions and the complete suite; report results and net lines.

Not acted on: the `refusal.md` wording gap and the README blank line; both are harmless nits, and I do not have their exact text or location.

Estimate: scripts about -25 net lines; tests about +10 net lines (the native-failure case was missing).
~~~~

## Answer b1

~~~~markdown
Fix closing-review Round 1 in the order below. For each behaviour fix, first add its test case and see it fail, then fix and rerun. Use one commit per item. Existing tests must pass unchanged; if one fails, stop and report it.

**1. `refs.ts`: redesign, do not patch.** Where a path ends has already been fixed once (full-width punctuation), so do not extend the regexes.
- Refactor commit: replace the five resolve/key/push/limit blocks with one unexported helper using the key `path:line-end`. This also fixes the duplicate link.
- Behaviour commit: delete both PATH_LINE regexes. Extractors only supply raw strings: Markdown targets, backtick contents, prose tokens. One function handles them all:
  - Try the string as written, then with its edges trimmed: full-width punctuation plus ``()[]{}<>"'*|` `` on both sides, `.,;:` at the end only. Do not trim `_` or leading dots (`__init__.py`, `.gitignore`).
  - Split off `:12`, `:12-20`, `#L12` or `#L12-L20`, not followed by an ASCII word character. The path part may hold any script.
  - `stat` decides. Skip URLs, checking after trimming too. Apply `isLikelyFilePath` only to backtick and prose strings without a line, so `Makefile:12` still links.
  - `見src/a.ts:12` links today. Keep it: if a prose token with a line does not resolve, retry without its leading non-ASCII run. Comment why.
- Tests: extend the trailing-punctuation test with `(src/index.ts)` and `**README.md**`; add `見 docs/筆記.md:12` (line 12), and ``[a](README.md) and `README.md` `` (one ref). If no test covers `見src/a.ts:12`, put it in the CJK case.

**2. `diff.ts`: return `no-changes` only when that is known.** External diff, untracked and binary files share one cause: missing hunks are read as "no changes".
- Run diff as `-c core.fsmonitor=false diff --no-color --no-ext-diff --no-textconv -U3 <base> -- <file>`, building the argv once for both bases.
- Empty output: run `-c core.fsmonitor=false ls-files --error-unmatch -- <file>`. Non-zero gives `unavailable`, `檔案尚未加入 git`; zero gives `no-changes`.
- Output without hunks: `unavailable`, `無法以文字顯示差異`. This covers binary and mode-only changes; no binary pattern is needed.
- Tests: one case each for the two flags in the argv, an untracked file, and binary output.

**3. `register.tsx`**
- Store `{ path, result }` in the preview atom; show 讀取中… while its path differs from `currentPath`. Test: press A, press B, resolve A last, expect B.
- Build the href path with `encodeURIComponent` per segment, and check that the reader decodes it. Extend an existing link test with `a#b.md`.
- Cap diff rows at the content view's existing 90,000-character limit, sharing its constant and 檔案已截斷 line. Add one over-limit case.

**4. `tests/test_run_package_tests.py`:** delete `test_claude_invoking_shell_test_outside_local_is_skipped`, after confirming the line 285 test covers both of its assertions.

Finish with all unit and engine tests, and report actual net lines.

Not acted on: `preview.ts:49` (whole-file read, silent cut of lines over 2,000 characters): rare and little harm, so recorded as a known limit instead of a code comment. The AGENTS.md count is already being fixed.

Estimate: scripts about -10 net lines (`refs.ts` -40, `diff.ts` +12, `register.tsx` +18); tests about +45 net, because seven wrong behaviours had no case, partly offset by the deleted test.
~~~~

## Answer b2

~~~~markdown
Fix three defect classes from closing review Round 1, one commit each, failing tests first. I searched only the `refs.ts` and `diff.ts` excerpts and the review report. Before editing, search every file in `git diff --name-only <base>...HEAD` for more instances and fix those too. Each commit message names its class and the places searched.

**A. Diff view says 「沒有改動」 for a changed file (Acceptance 5): `diff.ts`**
- External diff or textconv: start both diff argvs with `-c core.fsmonitor=false diff --no-color --no-ext-diff --no-textconv -U3`.
- Untracked file, both bases: on empty stdout, run `-c core.fsmonitor=false ls-files --error-unmatch -- <file>`. Non-zero exit returns unavailable, `檔案尚未加入 git`; otherwise `no-changes`.
- Non-empty stdout but zero rows: never `no-changes`. If it matches `/^Binary files .* differ$/m`, return unavailable, `無法比對二進位檔`; otherwise (mode-only change, empty new file) `有改動，但沒有可顯示的內容`.

Tests (`diff.unit.ts`): flags present for both bases; untracked; binary; mode-only. Update existing no-changes fakes to answer `ls-files`.

**B. An existing path gets no link because of the characters in or around it (Acceptance 1): `refs.ts`**
- ASCII wrappers, in bare tokens and backtick content: try these candidates in order, stopping at the first that passes `isLikelyFilePath` and exists:
  1. today's cleaned token;
  2. that with `(){}<>"'*` stripped from both ends and `.,;:!?` from the end only;
  3. that with `[]_` also stripped from both ends.

  Do not strip everything at once, and never strip leading dots: `_layout.tsx`, `[id].tsx`, `./a.ts` and `.github/x.yml` must still link.
- Markdown targets: unwrap `[a](<docs/a.md>)`.
- Non-ASCII names with a line number, colon and hash regexes: use `[\p{L}\p{M}\p{N}_.@~+/\\-]` with flags `gu` for the path body. Leave the lookbehind unchanged, unlike the reviewer's suggestion; widening it loses the second path in `src/a.ts:1和src/b.ts:2`. If the match does not exist, retry without its leading non-ASCII run, so `請看src/a.ts:12` still links.

Tests (`refs.unit.ts`): extend the trailing-punctuation test with `(src/index.ts)`, `**README.md**`, `"README.md"`, and `(see _layout.tsx)`. Add `見 docs/筆記.md:12`, its `#L12` form, the angle-bracket target, and the regression examples above. A wrapped missing path still gives no link (Acceptance 6).

**C. A late async result appears under another selection: `register.tsx`**
- Preview: store `{ path, result }`, including failed reads; show 讀取中… while `loaded.path !== currentPath`.
- Diff: the report says the guard compares only path. If so, also store and compare the base, so a late uncommitted result cannot appear under the branch view.

Tests (`pane.test.tsx`): press A then B, resolve A last, expect B; the same for the two diff bases on one file.

**Also** delete `test_claude_invoking_shell_test_outside_local_is_skipped`; the discovery test at line 285 covers it.

After committing, re-run the existing adversarial programs, then the complete package suite. Report the results and every extra instance found.

Not acted on (all non-blocking):
- Duplicate links from differing dedupe keys: cosmetic, and the five-block refactor would widen this fix.
- `encodeURI` with `#` or `?`: a separate href defect affecting rare file names.
- Uncapped diff rows: a question about large-diff behaviour, with no reproduced failure.
- `preview.ts` ceiling comments: no behaviour change.
- AGENTS.md count: already being fixed.

Estimate: scripts about +45 net lines; tests about +95 net lines, after the deletion.
~~~~

## Answer b3

~~~~markdown
Fix the four defect classes below, one commit each, test first. I searched only the excerpts of `refs.ts` and `diff.ts`. Before editing, search every file in the branch diff for further instances and fix those too. Each commit message states the class and the places searched.

**1. The diff view says "沒有改動" when there are changes (`diff.ts`)**
- External diff or textconv: start both diff commands with `-c core.fsmonitor=false diff --no-color --no-ext-diff --no-textconv -U3`.
- Untracked file, either base: on empty stdout, run `ls-files --error-unmatch -- <file>` (same `-c`). Non-zero exit returns unavailable, `檔案尚未加入 git`.
- Binary, mode-only or empty new file: non-empty stdout with zero rows returns unavailable, `有改動，但沒有可顯示的文字差異`.

Tests: add argv flags for both bases; untracked; binary output. Update fake runners for the new call.

**2. An existing path gets no link because of the characters around or in it (`refs.ts`)**
- Wrappers, in the prose and backtick extractors: stat the token as written first, so `[id].tsx` and `__init__.py` keep working. If that fails, trim `()[]{}<>"'*“”‘’` from both ends and `.,;:!?` from the end only; if that fails, also trim `_` from both ends. Never trim a leading `.`.
- Non-ASCII names, in both line-number regexes: use `[\p{L}\p{M}\p{N}_.@~+/\\-]` with the `u` flag in the path class, and the same letters in the lookbehind. Leave the final `(?![\w])`, so `a.md:3行` still links.
- The wider class swallows the prose in `請看src/a.ts:12`, which links today. When the full match does not exist, retry with its trailing ASCII run.
- Use the key `${path}:-` in the backtick and prose extractors too, so they dedupe against Markdown links.

Tests: extend the trailing-punctuation test with `(src/index.ts)`, `**README.md**`, `"src/index.ts"` and `__init__.py`. Add `見 docs/筆記.md:12`, its `#L12` form, and `請看src/index.ts:12`. Add `[a](README.md)` plus backticked `README.md`, giving one ref.

**3. A late async result replaces the current one (`register.tsx`)**
- Store `{ path, result }` in the preview atom and show 讀取中… when the path is not `currentPath`.
- Also discard a result on arrival if `currentPath` has changed. Without this, late A overwrites B and the pane stays on 讀取中….
- I have not seen the diff loader. Check whether a late diff, for another file or the other base, can overwrite the current one; if so, fix it the same way.

Test: press A, press B, resolve B, then A; expect B's content. Add a diff case only if you fix it.

**4. A file name is changed by URL encoding (`register.tsx:139`)**
- After `encodeURI`, replace `#` with `%23` and `?` with `%3F`. Confirm the reader decodes the pathname.

Test: pressing the link for `a#b.md` opens it.

**Cleanup:** delete `test_claude_invoking_shell_test_outside_local_is_skipped` after confirming that the line 285 test covers both halves.

Commit, re-run the existing adversarial programs, then the complete package suite. Report the results and any extra instances found.

Not acted on:
- Uncapped diff rows (`register.tsx:306`): non-blocking and no failure was reproduced; truncating a diff would be new visible behaviour. It stays an open limit to report to the user.
- Ceiling comments (`preview.ts:49`): non-blocking, comment only; no behaviour changes.
- The shared `push(ref)` helper (part of `refs.ts:107`): the duplicate link is fixed by the key alone, so the refactor is not needed.
- The AGENTS.md count: already being fixed.

Estimate: scripts about +40 net lines; tests about +65 net lines (about +80 added, -15 deleted).
~~~~

## Answer b4

~~~~markdown
Fix the items below, one commit each. For each, first add the test and see it fail, then rerun the same command after the fix. Extend an existing test where one fits. Never loosen a test.

**1. `refs.ts`: redesign, do not extend the patterns.** Where a path starts and ends was already patched for full-width punctuation. Do not add another strip list or widen the two line regexes.
- First commit: one `add(raw)` helper replaces the five copied blocks. It parses the line suffix (`:12`, `:12-20`, `:12:5`, `#L12-L20`), calls `resolveAndCheck`, dedupes on `path:line-end`, pushes and applies LIMIT. This fixes the duplicate link.
- Second commit: delete both PATH_LINE regexes and CJK_EDGE_REGEX. Three sources feed `add`: Markdown targets, backtick contents, then prose tokens (existing separator and trailing strip).
- Try backtick contents and prose tokens as written. If that does not resolve, try each run of `[\p{L}\p{M}\p{N}_.@~+/\\:#-]+` inside, minus trailing `.,;:#`. `stat` decides.
- Blank out each resolved Markdown link or backtick span before the next source, so labels and fragments add no links. Blank out http(s) URLs before the prose pass.
- Require `isLikelyFilePath` only for backtick/prose candidates without a line, so `Makefile:12` still links.
- Do not strip `_`: it would break `__init__.py`.

Tests: extend the trailing-punctuation case with `(src/index.ts)`, `**README.md**` and `"src/index.ts"`; add `見 docs/筆記.md:12` (line 12); add ``[a](README.md) and `README.md` `` (one link). Existing cases must pass unchanged, except any that only pin link order across forms.

**2. `diff.ts`: say "no changes" only when that is true.**
- Build the diff argv once: `-c core.fsmonitor=false diff --no-color --no-ext-diff --no-textconv -U3 <base> -- <file>`.
- Empty output, either base: run `ls-files --error-unmatch -- <file>`. Non-zero gives unavailable, `檔案尚未加入 git`; otherwise `no-changes`.
- Output but no rows: unavailable, `有改動，但無法逐行顯示`. This covers binary and mode-only changes without a special case.

Tests: argv contains both `--no-` flags; untracked file; binary output.

**3. `register.tsx`: stale preview.** Store `{ path, result }` in the preview atom, as DiffLoaded does; show 讀取中… while the path differs from `currentPath`. Test in `pane.test.tsx`: press A, press B, resolve A last, expect B.

**4. `register.tsx`: href.** Use `encodeURI(path).replace(/[?#]/g, encodeURIComponent)`, and check that the reader decodes the pathname. Extend an existing link test with `a#b.md`.

**5. `register.tsx`: diff size.** Cap diff rows at the content view's 90,000-character limit, sharing its constant, and append the existing 檔案已截斷 line. Add one over-limit case.

**6. `test_run_package_tests.py`.** Delete `test_claude_invoking_shell_test_outside_local_is_skipped`, after confirming the line 285 test covers both discovery and the skip.

Run the full suites and report the results and actual net lines.

Not acted on: `preview.ts:49` (whole-file read; lines over 2,000 characters cut without notice): rare and low harm, so I will record it as a known limit. Part of `refs.ts:185`: paths wrapped in underscores (`_src/a.ts_`) stay unlinked, also a known limit, because stripping `_` breaks real names. The AGENTS.md count is already being fixed separately.

Estimate: scripts about −5 net (`refs.ts` −25, `diff.ts` +5, `register.tsx` +15); tests about +40 net (+55 added, −15 deleted). Tests grow because these failures had no case; not yet measured.
~~~~

## Answer b5

~~~~markdown
Fix the Round 1 findings below, one commit per numbered item. For each defect, add its case first and watch it fail; rerun the same command after the fix, then the full suite.

**1. `refs.ts`: redesign, do not extend the character lists.** Where a path starts and ends was already patched once, for full-width punctuation. ASCII wrappers and CJK names with line numbers are the same question, so let `stat` decide.
- Refactor commit, no new forms: replace the five resolve/key/push/limit blocks with one local `add(candidate)`. It parses an optional `:12`, `:12-20`, `#L12` or `#L12-L20` suffix, resolves, dedupes on `${path}:${line ?? ''}-${end ?? ''}`, and reports whether the file exists. This also fixes the duplicate link.
- Behaviour commit: keep three sources: Markdown targets, backtick contents, prose tokens (existing separator). For backtick contents and prose tokens, try in order, stopping at the first that exists:
  1. the text as written;
  2. the text with edge punctuation and symbols removed (`\p{P}\p{S}`, keeping a leading `.`, `/`, `~`, `@` or `_`);
  3. each ASCII path-with-line run inside it, so `請看src/a.ts:12的` still links.
- Keep the URL skip and `isLikelyFilePath`, applied to each candidate without its line suffix. `a.ts:12:5` must still link to line 12.
- Merge the two PATH_LINE regexes into one for step 3. Delete `CJK_EDGE_REGEX` and `stripTrailingPunctuation`.
- Tests: extend the existing trailing-punctuation test with `(src/index.ts)`, `**README.md**` and `"src/index.ts"`. Add one case for `見 docs/筆記.md:12` and one for `[a](README.md)` plus `` `README.md` `` giving one link. If no test covers `請看src/index.ts:12的`, add it to the line-number test.

**2. `diff.ts`: say `no-changes` only when that is known.** Three findings share this cause.
- Build one argv for both bases: `-c core.fsmonitor=false diff --no-color --no-ext-diff --no-textconv -U3 <base> -- <file>`.
- Empty output, either base: run `git -c core.fsmonitor=false ls-files --error-unmatch -- <file>`. Non-zero exit returns `unavailable`, `檔案尚未加入 git`; otherwise `no-changes`.
- Non-empty output without rows (binary, mode change): return `unavailable`, `有改動，但無法逐行顯示`. Do not match git's binary message.
- Tests: assert the two `--no-*` flags in an existing argv test if there is one; add one untracked case and one binary case.

**3. `register.tsx`: stale preview.** Store `{ path, result }` in the preview atom, as DiffLoaded does, and show `讀取中…` while the path differs from `currentPath`. Add one pane test: press A, press B, resolve A last, expect B.

**4. `register.tsx`: href.** Encode each path segment with `encodeURIComponent`, and check that the press handler decodes the pathname once. Extend an existing link-press test with `a#b.md`.

**5. `register.tsx`: large diff.** Stop adding rows at the content view's 90,000-character limit, sharing its constant, and show the existing `檔案已截斷` line. Add one case.

**6. `tests/test_run_package_tests.py`:** delete `test_claude_invoking_shell_test_outside_local_is_skipped`; the discovery test at line 285 covers it.

Change no other existing expectation. If one fails, report it before editing it. Report actual net lines.

Not acted on: `preview.ts:49` (whole-file read; lines over 2,000 characters cut without notice): rare and low harm, so I will record it with the disclosed limits instead of adding a comment. The AGENTS.md count is already being fixed.

Estimate: scripts about -5 net lines (`refs.ts` about -35, `diff.ts` about +12, `register.tsx` about +18); tests about +45 net, because five defects had no case, less the deleted test. Not measured.
~~~~

## Answer b6

~~~~markdown
Fix the three defect classes below, one commit each. I searched only the `refs.ts` and `diff.ts` excerpts. Before editing, search the change's other files for more instances. State the class and places searched in each commit message. Write failing tests first.

**1. The diff view says "沒有改動" when the file has changes (`diff.ts`, both bases)**
- External diff or textconv: run `-c core.fsmonitor=false diff --no-color --no-ext-diff --no-textconv -U3 <base> -- file`.
- Untracked: on empty stdout, run `-c core.fsmonitor=false ls-files --error-unmatch -- file`. Non-zero exit gives unavailable, `檔案尚未加入 git`.
- Binary: stdout matching `/^Binary files .* differ$/m` gives unavailable, `無法比對二進位檔`.
- Any other non-empty stdout with zero rows (e.g. mode-only): unavailable, `有改動，但沒有可顯示的內容`. Only empty stdout for a tracked file is `no-changes`.

Tests (`diff.unit.ts`): argv flags for both bases; untracked for both bases; binary; mode-only. Existing no-changes fakes must answer `ls-files` with 0.

**2. An existing path gets no link because of the characters around or in it (`refs.ts`)**

Do not widen the two line regexes: with `\p{L}`, `見src/a.ts:12`, which links today, would stop linking. Do not strip all wrappers at once: that breaks `__init__.py` and `[id].tsx`.

Add one helper, used by the backtick and prose extractors. Loop:
1. Try the token as is, then without trailing `.,;:`.
2. For each, try the whole string as a path, then split off a `:12`, `:12-20`, `#L12` or `#L12-L20` suffix. Apply `isLikelyFilePath` to the path part. Skip http(s) URLs. The first existing file wins.
3. Otherwise remove one `()[]{}<>"'*_` character from each end that has one, and repeat until none remains. Never strip leading dots (`./`, `.github/`).

Put the key/seen/push/limit block in one `push(ref)` helper for all five extractors, key `${path}:${line ?? ''}-${end ?? ''}`. This also fixes the duplicate-link nit.

Tests (`refs.unit.ts`):
- Extend the trailing-punctuation test: `(see src/index.ts)`, `(src/index.ts).`, `**README.md**`, `"README.md"`.
- `docs/筆記.md:12` and `docs/筆記.md#L12`, each bare, in backticks and in bold, give path and line.
- Still link: `見src/index.ts:12`, `__init__.py`, `(__init__.py)`, `[id].tsx`, `./README.md`.
- A wrapped missing path gives none.
- `[a](README.md)` plus `` `README.md` `` gives one ref.

**3. A late async result replaces the current one (`register.tsx`)**

Store `{path, result}` for previews and show 讀取中… on mismatch. That alone is insufficient: A's late write would erase B and leave it loading. So when a read resolves, read the current `currentPath` and drop the result if it differs. Check the diff loader for the same overwrite, including switching base on one file; guard path and base there.

Tests (`pane.test.tsx`): press A, then B, resolve A last, expect B's content; the same for the two diff bases.

**Small fixes, separate commit**
- `register.tsx:139`: keep `encodeURI`, then also escape `#` and `?`. Test that `a#b.md` opens.
- Delete `test_claude_invoking_shell_test_outside_local_is_skipped` after confirming the line-285 test covers both cases.

Finally, re-run the existing adversarial programs, then the complete package suite. Report any failures.

Not acted on: the uncapped diff view (`register.tsx:306`), a non-blocking question with no failure shown, left as a follow-up; the ceiling comment (`preview.ts:49`), non-blocking and a comment would not change the silent line cut, left as a follow-up; the AGENTS.md count, already being fixed.

Estimate: scripts about +45 net lines; tests about +115 net lines, after the deletion.
~~~~
