# Candidate plugin compatibility — release hold

Status: **incomplete**. The user requires actual isolated candidate-plugin operation on all four supported hosts before publication/release. Passing package validation and explicit public-entry behavioral trials are not substitutes for end-to-end native installation and discovery. No active installed plugin was changed.

## Tested builds and fixtures

- Original runtime candidate: c230c86c954fb70ecefff5d3800d381a3d4433c9, loom-code 3.94.0. Four canonically moved standards match the base byte for byte (9312, 3529, 3051, 2834 bytes respectively); no root duplicates. The package did not change between that commit and f082b61b except tests/plan.
- Final functional candidate: 98a559d2, includes a fix explicitly selecting docs standards for spec and spec+adversarial review lenses. Regression and focused live checks are separated below.
- All role/assessment test inputs were public Loom artifacts and synthetic fixtures. No project private data, extra outside-review consent, credential copies, or global plugin installation changes. OpenCode package retries used isolated local Git sources. The raw tool events were reduced to selected sanitized records in [host-event-excerpts.md](host-event-excerpts.md).

## Native host matrix (original candidate)

| Host | Native candidate package/name | Implementer consultation | Independent reviewer consultation | Direct read-only assessment | Missing dependency | Full native acceptance |
|---|---|---|---|---|---|---|
| Codex CLI 0.172.0 | Native isolated install of 3.94.0; model-visible qualified name | Child read all four standards via explicit public entry | Separate child read all four via explicit public entry | Retry completed via explicit public entry | Both cases blocked | **Partial:** isolated login absent, native model call 401 |
| Claude Code 2.1.332 | Native plugin validate passes, lists qualified provider and roles | Not run | Not run | Not run | Not run | **Blocked:** loggedIn false, authMethod none |
| OpenCode 2.4.2 | Actual native registration from pinned isolated local Git package | Native registered implementer child, four refs | Native registered reviewer child, four refs | Native named skill, source/tests/history; no edits | Missing provider/ref returned blocked | **Passed** for original standards-only matrix |
| Antigravity 1.5.19 | Native package validate 9 skills, 4 agents | Native self child, explicit candidate entry, four refs | Independent native self child, explicit candidate entry, docs/design refs | Explicit candidate entry, tests+design refs, fixture unchanged | Both blocked | **Partial:** native installed candidate name resolution unverified; global 3.90.2 untouched |

Codex native installation ran in an isolated Codex configuration with local marketplace source, candidate package cache and no authentication. Native debug prompt-input exposed the qualified skill; a native model request instead failed 401. The normal authenticated CLI ran candidate public-entry consultation separately: parent 01a224fd-75d6-7c72-8912-237d8c8aef0e, implementer 01a224fd-a732-7921-984a-e5cd71a06860, reviewer 01a224fd-b826-7363-884f-1f2c995e2ffb. Persisted child identity and actual file read events establish independent consultation, not just parent output. A first ephemeral survey had no filesystem tool; a non-ephemeral retry read actual source and standards, returned an advisory and noted unavailable caller/test/history evidence. Missing public entry or docs standard both returned BLOCKED, despite CLI transport exit 0.

Claude native manifest validation lists all nine qualified skills (including engineering-quality) and four agents, with a pre-existing missing-icon warning. It does not establish model behavior. Auth status remained false; no model inference or external review attempted.

OpenCode initial file-directory and direct index.js package lookup failed. The first unavailable-package attempt tried a private-path fallback, which was not counted as a successful consultation or a fail-closed pass; the second returned an explicit incomplete result. A pinned local Git package loaded successfully and the actual named Skill tool and installed reference reads completed. The implementer and reviewer were registered subagents with distinct child sessions, not parent assertions. Direct survey ran a synthetic test and checked actual history; tree unchanged. Missing dependency was tested at provider level, not in a child. An extra reviewer retry misinterpreted public standards and attempted a generic web search; it is not counted as a pass and unrelated user instruction content is excluded from evidence.

Antigravity native validation reports 9 skills, 4 agents, and pre-existing warnings for nested hooks and truncation of closing-review body after 24 KB. Native self implementer and reviewer children returned results with separate GUIDs after actual candidate entry and full reference reads, plus direct read-only survey. Absence cases report BLOCKED. The CLI offered no isolated install path and two tested environment hints did not change global lookup, so actual installed candidate name discovery remains unverified.

## Final candidate focused regression

The spec and spec+adversarial lenses use docs dimensions, so the final behavioral candidate requires the named docs and code-design consultation before scoring, including in a consented outside-review packet. On 98a559d2:

- Codex: second native isolated installation, four changed runtime files byte-matched; actual authenticated independent child 01a22504-9488-7c13-82f6-f272cce3bd5d read docs and code-design via its explicit candidate public entry. Parent 01a22504-7272-70f3-8471-7ca71eef1ca6. Native isolated runtime still blocked.
- OpenCode: exact archived package installed natively in isolated cache, 347 tracked files byte-identical. Native planner consulted code-design; fresh registered reviewer child ses_ddafc029fffeO3KBxP9h0Lnr2b consulted only docs and code-design with full reads, completed and did not score or edit. Other role/survey/negative trials ran on the earlier candidate; their unaffected paths are retained as evidence, not a final complete re-run.
- Antigravity: native candidate validation and eight relevant files byte-parity; native self child f3c95bd4-4271-4d1e-88f7-55d02842e5fb read docs/design and full public skill/role/lens; COMPLETE, 14 numbered headings. Native installed registration remains unverified.
- Claude: no model run, login still absent.

The focused regression set passed 40 tests. The full locked package suite on the final functional commit 98a559d2 (command specified in KICKOFF-DEFAULTS.md) exited 0: 17 pytest groups, 4225 passed and none skipped; all shell and Mermaid checks passed (17 shell summaries total 145 pass, 0 fail; 13/13 Mermaid blocks parsed). First full run exposed an unclassified new structure test and an outdated exact OpenCode user-command inventory; those existing checks were fixed without dropping either check, and the subsequent full runs passed.

The fresh adversary examined five attack points, found no new program-earning case, and reused tests/test_loom_plugin_install_layout.py to check isolated package dependency failures. The reused program passed all 29 tests. No formal closing review or attestation has been claimed.

## Release decision

**Hold.** A1 source ownership verified; A2/A3/A5 have partial live evidence; A4 remains incomplete for Claude, Codex isolated native runtime and Antigravity native installed-candidate discovery; A6 complete suite passed; independent acceptance remains pending. The user was informed and asked for native Claude login and permission if necessary to temporarily install candidate versions and restore current installations. No PR opened, merged or installed update performed. Pending affirmative authorization and actual successful tests, no release claim.
