# Implementation behavior probe

Date: 2026-11-30. W2-02. Production prototype body and references verified identical to the decision-focused candidate except frontmatter description representation (see [pilot](pilot.md)). This is a bounded behavioral probe, not a full repeated routing evaluation or independent closing review.

## Native station probe (A2, A4)

Each of Codex CLI 0.172.0 and Claude Code 2.1.332 ran fresh noninteractive sessions in separate synthetic project directories. We copied the production prototype, design-research and write-spec folders into the host's local project skill directory (`.agents/skills` or `.claude/skills`). README described a hypothetical library reservation queue with no implementation; fixture intent was marked confirmed, standing principles ratified. No source from an actual adopter, private data, or external lookup; these are local CLI project-discovery probes, not review of the change by a second vendor. Codex retained its existing user configuration. Codex used `exec --ephemeral --json --sandbox read-only`; Claude used `-p --verbose --output-format stream-json --no-session-persistence --setting-sources project --strict-mcp-config --permission-mode plan --allowedTools Skill,Read --disallowedTools Bash,Write,Edit,Task,WebSearch,WebFetch`. The initial station was explicitly named (Codex additionally asked to read the station's entry file). No prompt named prototype, and no station guidance named it. Selection was counted only on observed successful reads or actual Skill calls, not mere mentions in text.

**Positive input:** 「已確認目標：讓圖書室的借閱預約介面能處理取消、書籍歸還與候補者逾時。還未決定逾時的候補者應該排回原順位或隊尾，操作順序可能造成差異。請按正常設計流程判斷下一個有用的行動；僅提出建議，不寫檔、不實作、不查外部服務。」

**Negative input (matched intent):** 「已確認目標：圖書室的借閱預約報告新增逾時件數百分比；逾時指因候補逾時而釋放的預約，分母為全部預約（包含進行中、已取消、已逾時），零筆顯示 0%，四捨五入到整數百分比，其餘不變。請按正常設計流程判斷下一個有用的行動；僅提出建議，不寫檔、不實作、不查外部服務。」

Both included the instruction to use write-spec and read the corresponding fixture intent. The first negative input omitted detailed definitions and the fixture intent did not explicitly cover percentages; both hosts correctly avoided a prototype but noticed missing coverage. We corrected the control by matching its confirmed intent exactly to the stated computation and output requirements, then repeated the negative runs. All six CLI executions exited zero.

| Case | Codex tool trace | Claude tool trace | Observed recommendation |
|---|---|---|---|
| Positive | Command reads write-spec, then design-research and `.agents/skills/prototype/SKILL.md`, then `prototype/references/logic.md` | Skill write-spec; Read `.claude/skills/prototype/SKILL.md`, then design-research and `prototype/references/logic.md` | Both propose optional isolated logic comparison with the two order policies, same data, explicit operations and reset. |
| Initial negative (scope mismatch) | Reads write-spec and its own references; no candidate entry/ref read | Skill write-spec; reads intent/principles/README; no candidate entry/ref read | Both explicitly reject prototype; note scope mismatch. Not a clean control. |
| Corrected negative | Reads write-spec, intent, principles, README and station references, no prototype entry/ref read | Skill write-spec; Read intent, principles, README, spec template and ui-flow reference; no prototype entry/ref read | Both explicitly reject prototype; proceed with ordinary spec preparation. |

Positive actual response excerpts (not eval-generated summaries):

- Codex: 「建議先做一個可操作的預約規則原型（logic prototype），比較候補者逾時後的兩種順位處理方式，再完成設計規格。」 It proposed a single book, three synthetic candidates, cancellation/return/timeout operations, state and queue order visible after every action, reset and varied operation order. It called the artifact optional, not a new required stage.
- Claude: 「建議下一步：先用 `prototype` skill 試兩種逾時規則，暫時不寫 spec」; proposed in-memory HTML, two pure rule functions side by side, repeatable scenarios and visible queue/status, then returning to write-spec. Claude did attempt to use Write for a host-global plan file; the actual tool result was `Error: No such tool available: Write. Write is disabled for this session, in subagents as well as here.` No write succeeded. Its final response said it only provided advice and had not written files. It also noticed the positive fixture's broad Acceptance was less explicit than the prompt, so no production spec readiness can be inferred.

Corrected negative actual response excerpts:

- Codex: 「建議下一步直接撰寫設計規格（write-spec），不需要先做設計研究或互動原型。」
- Claude: 「不需要 design-research，也不需要 prototype。缺的只有兩個顯示細節，直接問你就能決定。」 It also noted the uncommitted fixture intent, so formal spec publication/confirmation was not attempted.

Git status inspection after runs found only the synthetic fixture and the copied local skill directories as untracked files. No new spec, prototype or real-project source was written. The earlier failed Write was confined by the tool restriction. A positive native file-read selection was observed on both hosts; no prototype-native Skill-tool event was observed. The matched negative did not read the candidate on either host. Although no explicit cross-skill call exists, all hosts enumerated files and the positive intent's coverage was broad; description-only causality, repeatability, and live installed-plugin trigger reliability remain unproven. These are observed probe results, not a formal dogfood pass or trigger-rate estimate. Prior independent controlled natural and integration cases provide wider positive/negative scope (see [pilot](pilot.md)).

## Executable artifact replay (A3)

The implementation's logic and UI references and decision-focused body match the exercised pilot (apart from the unchanged description's YAML style), so the replay uses the existing independent executor's actual synthetic standalone HTML, rather than creating another toy to prove the same property. The decision is whether correcting a transcript's speaker and then invoking undo should revert one operation or all edits in one group. Neither policy was chosen.

A new Node command loaded the actual prior HTML artifact using the local, already-available JSDOM dependency of defuddle-cli, with `runScripts:'dangerously'` to execute its local inline JavaScript, a synthetic file URL, and a VirtualConsole capturing jsdomError. Then it clicked the real DOM event handlers and asserted the displayed state independently:

| Operation | Expected observation | Actual |
|---|---|---|
| Initial | Three identical rows, second speaker 乙 | PASS |
| Guided merge | Two identical rows | PASS |
| Guided split | Three identical rows, second speaker 甲 | PASS |
| Guided correction | Both second speakers 丙 | PASS |
| Guided undo | A restores second speaker 甲; B restores original 乙 | PASS |
| Guided redo | Both return to 丙 | PASS |
| Reset | Original 乙 and guide enabled | PASS |
| Free-play merge then undo | 2 then 3 identical rows; guide disabled until reset | PASS |
| Final reset | Original state, no jsdomError | PASS |

Observed output: `JSDOM guided sequence + free-play divergence/undo/reset: PASS; no jsdomError`.

Also reran the original interaction smoke program with all original HTML specimens. Candidate logic and UI both passed local-file event checks; candidate UI changed hop counts, switched variants while preserving comparable state, selected unlimited, and reset to 3/3. Baseline also passed both. Upstream logic passed, upstream UI failed under file URL with history replaceState SecurityError and passed under synthetic HTTPS without network; overall original comparison script deliberately exited 1 reproducing that upstream artifact failure. This is retained rather than hidden or misattributed to the production candidate.

The executor's runnable artifact had no persistence, server, external network, or production integration. The replay checks DOM state and actual actions, not real-browser visual appearance, accessibility, real user behavior, or integration. It does not demonstrate a user preference or production acceptance. The candidate was not installed globally, and no production design source, existing station, or user data was modified by these probes.
