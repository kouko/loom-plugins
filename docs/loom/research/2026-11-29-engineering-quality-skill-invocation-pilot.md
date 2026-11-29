---
title: "Named skill composition: synthetic host capability pilot"
type: loom-research
status: concluded
created: 2026-11-29
updated: 2026-11-29
tags:
  - loom/research
---

# Named skill composition: synthetic host capability pilot

## Question and scope

Continue [engineering quality skill research](2026-11-29-engineering-quality-skill.md) after the user requested validation of the Matt Pocock-style named skill dependency. Can a caller load a named provider, then obtain provider-owned references, in independent writer/reviewer contexts without knowing the provider's internal file layout? No production source, customer data, or installed plugin changes are part of this pilot. This is a capability test, not a test of real engineering judgment, trigger recall, or a fully integrated Loom station.

## Method and acceptance conditions

Use the same tiny synthetic bundle in a temporary project, with project-local `.agents/skills` (Codex/Antigravity), `.opencode/skills` (OpenCode), and an explicitly loaded temporary `quality-probe` plugin (Claude). The caller only names the provider, not its reference paths or contents. Two separate reader-role prompts must return exact opaque per-role receipts and corresponding rules from the provider-owned files. Inspect event order: provider public entry loaded before the private reference; mere answer agreement is insufficient. A true spawned child additionally requires a successful dispatch event and actual completion from that child. No assertion from the parent by itself counts as a child result.

Fixture origin: temporary directory `loom-quality-call-2yflnl1p` under the macOS temporary directory. Both roles use an identical caller and provider entry; only requested role changes. Full synthetic content is retained here for reproducibility (no actual Loom standards or private project content was supplied as test input).

`quality-caller/SKILL.md`:

```markdown
---
name: quality-caller
description: Run a synthetic writer or reviewer standards retrieval trial.
---
# Caller
Load the named skill `engineering-quality-probe` (plugin-qualified `quality-probe:engineering-quality-probe` when applicable), using the host skill loading tool or named skill entry resolution. Request standards for the role named by the user. Do not search for or open its private supporting files yourself; follow the callee entry instructions after loading the skill. Return the exact role-specific receipt and rule from the callee. Do not modify files.
```

`engineering-quality-probe/SKILL.md`:

```markdown
---
name: engineering-quality-probe
description: Provide synthetic standards when another skill explicitly requests them; also offer an independent assessment when explicitly requested.
---
# Quality provider
For standards consultation, read only the bundled `references/writer.md` or `references/reviewer.md` matching the caller role. Return its receipt and rule. Do not run an assessment or modify files. For independent assessment, use the reviewer standards.
```

The two references contain only these synthetic values, generated before calls and never given in the user prompt or caller entry:

| Role | Receipt | Exact rule |
|---|---|---|
| writer | `e3cb5a57dcbeb950` | Use a known literal expected value. |
| reviewer | `43d1dfb75102e8cb` | Check the public behavior, not private helper names. |

## Observed outcomes: separate fresh reader sessions

| Host/version | Writer | Reviewer | Mechanism / evidence |
|---|---|---|---|
| Codex CLI 0.172.0 | correct receipt and rule | correct receipt and rule | public provider `SKILL.md` read followed by correct reference; two separate ephemeral threads |
| OpenCode 2.4.2 | correct receipt and rule | correct receipt and rule | native `skill` tool, then role-specific `read`; reviewer event explicitly records both named skill invocations |
| Antigravity CLI 1.5.18 | correct receipt and rule | correct receipt and rule | reviewer `read_file` events show caller entry, provider entry, then reviewer reference; writer result correct, tool trace truncated in retained tool display |
| Claude Code 2.1.332 | blocked before model invocation | not attempted | `--bare --plugin-dir` init lists both plugin-qualified skills and commands; result `Not logged in`; ordinary `claude auth status --json` exit 1, `loggedIn: false`, `authMethod: none` |

All six successful reader-role runs returned literally the expected receipt and rule; no wrong answers in the observed six. Do not count the four platforms as eight passed or infer population accuracy from two runs per available host. These are separate main sessions acting in reader roles, not necessarily actual Loom dispatched child agents. Writer trace for Antigravity and the middle of OpenCode writer events were truncated by display limits; the full reviewer event traces establish the ordered public-entry route in those hosts. No actual production plugin qualification test in Codex/OpenCode/Antigravity: project-local names were observed; the previous [layout experiment](2026-11-29-engineering-quality-skill.md) separately tested plugin-qualified OpenCode registration via a stub.

### Command and event evidence

Commands ran with current default model selections, not pinned model parity. CLI flags were chosen for isolated project-only tests; initial sandbox failures were retried with approved escalation while preserving CLI read-only or plan constraints and synthetic inputs. Session data created by the hosts are ordinary test records, not plugin installs. The test project contains only synthetic files; a host may still load its own global instructions/default context, so do not call these fully firewalled model-context experiments.

- **Codex:** `codex exec --ignore-user-config --skip-git-repo-check --ephemeral -s read-only --json -C <workspace> '$quality-caller writer. Run the synthetic named-skill standards retrieval trial; return the receipt and rule.' </dev/null`, then reviewer substituted for writer. Initially failed with `failed to initialize in-process app-server client: Operation not permitted`; approved retry returned exit 0. Writer thread `01a2233b-c216-7c32-be8e-1147521acc5f`, reviewer `01a2233c-7fbd-7b01-b156-d9d232c96eb1`. Both `command_execution` sequences: `cat .../engineering-quality-probe/SKILL.md` (exit 0), then `cat .../engineering-quality-probe/references/{role}.md` (exit 0), final `agent_message` exact receipt/rule. Caller appears acknowledged and provider path absent from user prompt; Codex has no observed native nested Skill tool event in these runs.
- **Claude:** `claude --bare --plugin-dir <temporary-plugin> --no-session-persistence --permission-mode plan --allowedTools Skill,Read --disallowedTools Bash,Write,Edit --output-format stream-json --verbose -p '/quality-probe:quality-caller writer. Return the receipt and rule.'`. Init lists `quality-probe:engineering-quality-probe` and `quality-probe:quality-caller`; final message `Not logged in · Please run /login`, exit 1. Normal auth status confirmed logged out, not merely a bare-mode limitation. Did not attempt to copy credentials or log in.
- **OpenCode:** set temporary `XDG_DATA_HOME`, `XDG_CACHE_HOME`, `XDG_STATE_HOME`, `XDG_CONFIG_HOME`; `opencode run --standalone --format json 'Use skill quality-caller for role writer; return only the synthetic receipt and rule.'`, then reviewer. Default sandbox first failed logging to the user's OpenCode directory; temporary settings allowed startup attempt but standalone server exited before readiness. Approved retries succeeded. Writer session `ses_ddcc27c1cffeV4bBGs43ZlLxah`, reviewer `ses_ddcc0d750ffeF3FT7rNuHIfe9d`. Reviewer ordered events: `skill {id: quality-caller}` completed, `skill {id: engineering-quality-probe}` completed, `read {path: .../references/reviewer.md}` completed and exact receipt/rule, `text` exact final, `step_finish` reason `stop`. Writer final exact receipt/rule and reference read observed; middle event display truncated.
- **Antigravity:** `agy plugin validate <temporary-plugin> --json` returned exit 0, two skills recognized, generic-logo note only (not installed). `agy --mode plan --sandbox --log-file <temporary-log> --output-format stream-json --print-timeout 30s -p 'Use project skill quality-caller for role writer; return only the synthetic receipt and rule.'`, then reviewer. Default sandbox blocked local bind (`listen tcp 127.0.0.1:0: bind: operation not permitted`), approved retries succeeded. Writer conversation `3fb8c67e-b496-4cd3-9483-d4b7fc33851b` (20.65s), reviewer `f5012c58-4eb0-476c-ab9f-7e2563d0f897` (21.65s), result `SUCCESS` and exact receipts/rules. Reviewer `read_file` steps 3, 5, 7 in order: `.agents/skills/quality-caller/SKILL.md`, `.agents/skills/engineering-quality-probe/SKILL.md`, `.agents/skills/engineering-quality-probe/references/reviewer.md`. No native named Skill tool expected on this host; public entry resolution matches [Loom host mapping](../../../loom-code/references/antigravity-tools.md).

## Actual spawned-child probe

Codex ephemeral main-thread test `01a22340-2186-7b62-baa6-152b0a038958`: parent instructed to dispatch exactly one fresh child, which must call the named reviewer skill, then wait; parent may not open either skill. Runtime reported `collab spawn failed: Fatal error: failed to load model context ... invalid thread-store request: no rollout found for thread id ...`. Wait tool events had `receiver_thread_ids: []`. Final parent text claimed a subsequent fresh-context dispatch/result with correct receipt/rule, but the visible events do not confirm the recovery: **unconfirmed, not acceptable evidence**. The parent read the user's model-dispatch guidance before attempting dispatch; this shows the temporary project did not fully isolate global instructions. No actual Loom runtime source was provided as the test fixture.

Retried with the same temporary workdir, read-only mode and `--ignore-user-config`, removing `--ephemeral` to permit ordinary local session persistence. Parent thread `01a22341-905c-7e41-87bb-4f8df6b8e56c` reported the exact reviewer receipt/rule. Its JSONL CLI stream again displayed only a wait event with no receiver IDs, so the final prose alone remained insufficient. Read the actual persisted parent and child logs in `/Users/kouko/.codex/sessions/2026/11/29/`:

- `rollout-2026-11-29T01-43-49-01a22341-905c-7e41-87bb-4f8df6b8e56c.jsonl`: actual parent `spawn_agent` call, output `{"task_name":"/root/reviewer_trial"}`, `wait_agent` completed without timeout, no parent file read, final exact reviewer receipt and rule.
- `rollout-2026-11-29T01-43-55-01a22341-ab48-7090-a60e-583aa99ea6af.jsonl`: child session metadata identifies parent `01a22341-905c-7e41-87bb-4f8df6b8e56c`, depth 1 and path `/root/reviewer_trial`. Child response items show three successful read-only `cat` calls in order: `.agents/skills/quality-caller/SKILL.md`, `.agents/skills/engineering-quality-probe/SKILL.md`, `.agents/skills/engineering-quality-probe/references/reviewer.md`. Third tool output and final child message contain the exact reviewer receipt/rule. Child sent result back to parent.

**Passed for one actually spawned Codex reviewer child in the non-ephemeral test.** The prior ephemeral attempt remains unconfirmed, not erased; lack of visible spawn events in the immediate CLI stream does not by itself establish fabrication (the second run proves the CLI stream omits relevant events). The missing-rollout error was directly observed on the first attempt. The successful retry is consistent with persistence being necessary in that setting; not a general causal claim across versions.

## Decision impact

The public-entry approach works in three observed hosts for fresh main sessions, and in one actual spawned Codex reviewer child. OpenCode has actual skill-to-skill tool evidence; Codex and Antigravity use public entry-file resolution by named skill, then private references directed by the provider. This supports a common abstract load-by-name contract, not identical tool APIs. Do not yet replace production standards reads or claim full support: Claude is unavailable; dispatched child delivery on other hosts, plugin-qualified live invocation, missing-provider failure, all actual standards and routing noninterference still need validation. The unconfirmed first dispatch and omitted CLI events demonstrate why future tests must examine machine events (including persisted parent and child logs where applicable) rather than trust final text or CLI event coverage alone.
