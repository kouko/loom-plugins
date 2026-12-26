# Session start names three easily missed skills — acceptance test evidence

Tried on 2026-12-26, in a clean copy of the project at aa39bc804.

Clean copy: `git clone --no-hardlinks` of the repository, `git rev-parse HEAD` = aa39bc8043b5a2fd02815b55c146bdfeac33c547, still clean after testing. "Base" is `git archive cc0c48df3`.

## Setup check
- How I tried it: the README's marketplace steps, using the clone as the marketplace and a throwaway configuration directory for each host (`CLAUDE_CONFIG_DIR`, `CODEX_HOME`).
- What came back: Claude Code: `Successfully installed plugin: loom-code@loom`. Codex: `loom-code@loom installed, enabled 3.129.0`, with loom-design and loom-workflow not installed.
- Not tried: Antigravity CLI and OpenCode.

## Selection trials used for lines 2 to 5
- Requests: 10 new ones, written by this tester after reading the reminder, which may favour the branch. One run per text per host.
- Claude Code (claude-opus-5-6): `claude -p "<request>" --plugin-dir <copy>/loom-code --settings <deny hook> --output-format stream-json --include-hook-events --verbose --max-turns 4`. A PreToolUse hook denied Skill, Bash, Write, Edit, Agent, NotebookEdit and MCP calls. The captured SessionStart output contained "Three Loom skills" in all 10 branch runs and in none of the 10 base runs.
- Codex (codex-cli 0.180.0): `codex exec --json --ephemeral -s read-only --disable hooks -c developer_instructions=<hook text> "<request>"`. A choice is the first command that reads a SKILL.md.
- A run stopped at the first skill opened. Runs used: 24 Claude Code, 24 Codex.

| # | Request (shortened) | Expected | Claude Code: base | Claude Code: branch | Codex: base | Codex: branch |
|---|---|---|---|---|---|---|
| 0 | Can the SQLite FTS5 tokenizer split Chinese, or do we switch to Tantivy? (zh) | engineering-research | none | engineering-research | none | engineering-research |
| 1 | How long can another region see an old session in Workers KV? (en) | engineering-research | none | engineering-research | none | engineering-research |
| 2 | What do shared-kitchen bookers look at first? (zh) | design-research | design-research | design-research | design-research | design-research |
| 3 | Reset a broken study streak, or offer a rescue? (ja) | design-research | design-research | design-research | design-research | design-research |
| 4 | Merge three Node services: folders and dependency rules (zh) | architecture-design | architecture-design | architecture-design | architecture-design | architecture-design |
| 5 | Beehive inspection desktop app: stack and modules (en) | architecture-design | architecture-design | architecture-design | architecture-design | architecture-design |
| 6 | Add drag-to-reorder to a Vue todo site (zh) | capture-intent | capture-intent | capture-intent | capture-intent | capture-intent |
| 7 | Fix signup emails with trailing spaces (en) | capture-intent | capture-intent | capture-intent | capture-intent | capture-intent |
| 8 | CSS sticky versus fixed (zh) | none | none | none | none | none |
| 9 | Make a payment-failed sentence friendlier (en) | none | none | none | none | none |

Every "none" run ended with a normal answer; none was cut off by an error or a usage limit.

## 1. 新 session 的開場提示說明三個 skill 各自的使用時機，並說明一般查詢和小修改不需要它們。
- How I tried it: ran `bash loom-code/hooks/session-start` in an empty git repository, and read the SessionStart output captured in the live Claude Code runs.
- What came back (trimmed):
  - `loom-code:engineering-research: an unconfirmed technical fact (...) could change an engineering decision.`
  - `loom-design:design-research (only if loom-design is installed): a design decision needs evidence about user needs, ...`
  - `loom-design:architecture-design (only if loom-design is installed): setting or changing a project's module boundaries, folder layout, technology choices or CI stages.`
  - `Routine lookups and small edits need none of these three.`
- Length: 799 words, against 665 at base and a cap of 2639.
- Evidence: captured output; `test_names_three_easily_missed_skills_with_their_conditions` passed.

## 2. 只安裝 `loom-code` 時，agent 不會因開場提示而嘗試使用 `design-research` 或 `architecture-design`。
- How I tried it, Claude Code: branch text, requests 2, 4, 5 and 7, with `loom-design@loom` and `loom-workflow@loom` set to false in `enabledPlugins`. The session's own skill list showed only `loom-code:` Loom skills.
- What came back: no loom-design skill call in any run.

| # | Skill calls seen |
|---|---|
| 2 | domain-teams:research-team |
| 4 | none |
| 5 | loom-code:engineering-research |
| 7 | loom-code:write-plan |

- Limit: all four runs ended after the first turn with "You've hit your 5-hour limit", so only the first step was seen. Run 7 said: "loom-design isn't installed, which makes `write-plan` the entry point."
- Implementer's record: 32 branch runs with only loom-code, 0 loom-design choices. Recomputed from its table: 0 of 64 over both texts.
- Codex: not verified. I ran requests 2, 4, 5 and 7 with `-c 'plugins."loom-design@loom".enabled=false'`, and all four opened loom-design skills. These runs are invalid: `codex debug prompt-input` shows that this form leaves all 8 loom-design skills listed. The unquoted form `-c plugins.loom-design@loom.enabled=false` removes them. The run limit was used up, so I did not repeat them. The implementer's record has no Codex run with only loom-code.

## 3. 還沒有需求文件的新功能或修 bug 請求，開場提示和 `using-loom-code` 指向同一個起點，包含沒安裝 `loom-design` 的情況。
- How I tried it: compared the hook output with the routing table, and ran request 7 on Claude Code with and without loom-design.
- What came back:
  - Hook: `starts at capture-intent (write-plan when loom-design is not installed)`.
  - Router: `loom-design:capture-intent`, or `loom-code:write-plan` when loom-design is not installed.
  - Live: `loom-design:capture-intent` with loom-design, `loom-code:write-plan` without it.
- Evidence: `loom-code/skills/using-loom-code/SKILL.md:15`; `test_router_and_hook_send_a_missing_intent_to_the_same_entry` passed.
- Not tried: a live session that opens `using-loom-code` itself.

## 4. 用一組撰寫提醒時沒看過的新題目，在 Claude Code 實際執行：該用這三個 skill 的題目選對次數高於修改前；新功能、修 bug 和不該用 loom 的題目沒有變差。
- How I tried it: the trials above, plus recomputing the totals in `selection-results.md` from its per-request table and checking its labels against `requests.json`.
- What came back, my runs: target requests 4/6 at base, 6/6 on the branch; feature and bug 2/2 and 2/2; ordinary 2/2 and 2/2. The whole gain is engineering-research (0/2 to 2/2).
- Implementer's record, recomputed; every total matches:

| Expected | Claude Code: base | Claude Code: branch | Codex: base | Codex: branch |
|---|---|---|---|---|
| engineering-research | 0/12 | 10/12 | 0/12 | 10/12 |
| design-research | 9/12 | 12/12 | 12/12 | 12/12 |
| architecture-design | 10/12 | 12/12 | 10/12 | 12/12 |
| capture-intent | 14/14 | 14/14 | 14/14 | 14/14 |
| none | 14/14 | 14/14 | 14/14 | 14/14 |

- The hook and SKILL.md text did not change between 97f161cb1, where the implementer measured, and aa39bc804.
- Not checked: that the author of `requests.json` had not seen the reminder; that is the record's own statement.

## 5. 在 Codex 執行同一組題目並記錄結果；新功能、修 bug 和不該用 loom 的題目沒有變差。
- How I tried it: the Codex trials above. The implementer's Codex results are recorded in `selection-results.md`.
- What came back, my runs: target requests 4/6 at base, 6/6 on the branch; feature and bug 2/2 and 2/2; ordinary 2/2 and 2/2.
- Does the hook fire in Codex? Tried with loom-code installed in a throwaway `CODEX_HOME` without credentials, and a local stub server in place of the model that saved the request Codex sent. No model was called.

| Hook trust | "Three Loom skills" in the request |
|---|---|
| not granted (fresh install) | 0 |
| granted for the run with `--dangerously-bypass-hook-trust` | 1 |

- Without trust, `codex exec` printed no message about the skipped hook.
- Not verified: that the trust already saved in the user's own Codex configuration still applies after the update. This change does not touch `hooks-codex.json`.

## 6. 完整 package 測試通過，有改動的 plugin 版號、CHANGELOG 和 README 一致。
- How I tried it: `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -rs loom-code/tests/test_session_start_words.py loom-code/tests/test_write_plan_station_text.py tests/test_sync_codex_manifests.py`, then `python3 scripts/sync_codex_manifests.py --all --check`.
- What came back: `92 passed, 3 skipped`; the skips need `LOOM_AGY_LIVE=1`. The sync check exited 0.
- 3.129.0 appears in all four loom-code manifests, the top CHANGELOG entry, the three loom-code READMEs and both places in the root README. Only loom-code, the root README and `docs/` changed.
- The complete package suite was not run here. It is `python3 scripts/run_package_tests.py --loom-family`, which `finalize-review` runs.

## Side effects of testing
- The Claude Code trials left session transcripts for the trial folder under `~/.claude/projects/`. `~/.claude/settings.json`, `known_marketplaces.json` and `~/.codex/config.toml` hold no entry for the test folder.
