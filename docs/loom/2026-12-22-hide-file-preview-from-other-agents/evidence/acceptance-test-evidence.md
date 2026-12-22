# Offer file-preview only to Claude Code — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at a64239eac (`a64239eac2dd4c6e036ae38cebe6f70aee303cc7`).
Base for the "before" controls: `3ac512b58a2fb9671466da19c9c9ed5000905019`.

## Setup shared by every line

- Tools: Claude Code 2.1.355, codex-cli 0.179.0, agy 1.5.19. macOS.
- `$ACC` = `/private/tmp/claude-501/s/945587993333/scratchpad/acc`. `$ACC/clean` is a fresh clone at the tested commit with no local changes.
- Every CLI ran from its literal binary path with a new, empty config folder: `CLAUDE_CONFIG_DIR`, `CODEX_HOME` or `HOME` under `$ACC`.
- Stand-in for GitHub: a bare repository `$ACC/github.git` holding only `main`. A temporary `GIT_CONFIG_GLOBAL` redirects
  `https://github.com/kouko/loom-plugins.git` to it with `insteadOf`. Nothing was pushed. The CLIs were given the README's real
  https address and made their own git clone; the cloned commit was read back each time to prove the redirect was used.
- Not covered: the real GitHub server, because the change is not merged there yet.
- Real config: `shasum ~/.codex/config.toml` was `83ecb117…cc40` before and after; the mtime of
  `~/.claude-ichef/plugins/installed_plugins.json` was `1797931451` before and after.
- Rig faults, none caused by the change:
  - A guard blocked a command that deleted refs in the scratch bare repository. The repository was built by fetching one commit instead.
  - One long chained command was denied without a stated reason. No configured deny rule named plugin commands, so the steps were run one per call.
  - The host's `fetch.prune` setting removed `main` from the stand-in while it was being moved forward. `claude plugin marketplace update loom`
    then reported "marketplace.json file is no longer present", and the installed 0.2.1 stayed in place. `main` was restored with
    `--no-prune` and line 4 was run again from the marketplace update onwards.

## 1. 在全新的 Codex 設定中加入 loom marketplace，plugin 清單只有 `loom-code`、`loom-design`、`loom-workflow`，且無法從該 marketplace 安裝 `file-preview`。

- How I tried it, stand-in `main` at a64239eac, new `CODEX_HOME`:
  `codex plugin marketplace add https://github.com/kouko/loom-plugins.git`, `codex plugin list`,
  `codex plugin add file-preview@loom`, then `codex plugin add` for each of the three shared plugins, `codex plugin list`.
- What came back: cloned commit `a64239eac2dd4c6e036ae38cebe6f70aee303cc7`.

  ```
  .../codex-new/.tmp/marketplaces/loom/.agents/plugins/marketplace.json
  loom-workflow@loom  not installed
  loom-code@loom      not installed
  loom-design@loom    not installed

  $ codex plugin add file-preview@loom      (exit 1)
  Error: plugin `file-preview` was not found in marketplace `loom`

  loom-workflow@loom  installed, enabled  5.38.1
  loom-code@loom      installed, enabled  3.109.0
  loom-design@loom    installed, enabled  2.32.0
  ```
- Control, stand-in `main` at the base commit: the list came from `.claude-plugin/marketplace.json` and had four rows,
  and `codex plugin add file-preview@loom` succeeded with 0.2.1.
- Also tried, a Codex user who had already installed it: `codex plugin marketplace upgrade loom` succeeded. `codex plugin list` then no
  longer showed file-preview, while `config.toml` still held `[plugins."file-preview@loom"] enabled = true` and its cached copy remained.
  `codex plugin remove file-preview@loom` answered ``Removed plugin `file-preview` from marketplace `loom`.``

## 2. 在全新的 Antigravity CLI 設定中以整個 repo 安裝，只會裝入上述三個 plugin。

- How I tried it: `HOME=<new folder> /opt/homebrew/bin/agy plugin install $ACC/clean`, then `agy plugin list`. Repeated in another
  new `HOME` with the https address through the redirect.
- What came back, both ways: `Successfully installed 3 plugins: loom-code, loom-design, loom-workflow`. `agy plugin list` showed only those three.
- Control, a clone of the base commit: `Successfully installed 4 plugins: file-preview, loom-code, loom-design, loom-workflow`.

## 3. 在全新的 Claude Code 設定中，四個 plugin 都能從 loom marketplace 看到並安裝，`file-preview` 能正常載入。

- How I tried it, new `CLAUDE_CONFIG_DIR`, stand-in `main` at a64239eac: `claude plugin marketplace add https://github.com/kouko/loom-plugins.git`,
  `claude plugin list --available --json`, `claude plugin install <name>@loom` four times, `claude plugin list`; then, on the installed copy
  of file-preview, `claude plugin validate`, `claude plugin test`, and `claude -p "hi" --debug-file $ACC/debug.log`.
- What came back:
  - Available from `loom`: loom-workflow, loom-code, loom-design, file-preview (source `./claude-only/file-preview/`).
  - All four installs succeeded. List: file-preview 0.2.2, loom-code 3.109.0, loom-design 2.32.0, loom-workflow 5.38.1, each `✔ enabled`.
  - Validate: `modules: hooks/register.tsx`, `✔ Validation passed with warnings`. The warnings are type notes on the plugin's own test files and a missing directory icon.
  - Plugin test: `30 pass, 0 fail`, including `pressing a link opens the pane on that file`.
  - A real Claude Code start-up, from the debug log:

    ```
    hooks module file-preview@loom loaded (worker, environment 1, tier user); events: ui.render
    plugin.register: file-preview (user, file-preview@loom), judged by core alone: admitted
    ```
- Limit: the isolated config has no login, so that session ended with `Not logged in · Please run /login`. The preview pane was not
  opened by hand in a live conversation; clicking and the pane were exercised only by the plugin test runner.

## 4. 已安裝舊版 `file-preview` 的 Claude Code 使用者，以原本的更新方式就能取得新版，不必移除重裝。

- How I tried it: with the stand-in `main` at the base commit, `claude plugin marketplace add https://github.com/kouko/loom-plugins.git`
  and `claude plugin install file-preview@loom`; moved `main` to a64239eac; `claude plugin marketplace update loom`;
  `claude plugin update file-preview@loom`. No uninstall, no reinstall.
- What came back:

  | Moment | Marketplace commit | Installed record |
  |---|---|---|
  | after install | `3ac512b58…` | 0.2.1, `gitCommitSha 3ac512b58…`, `relativeSource ./file-preview` |
  | after marketplace update only | `a64239eac…` | 0.2.1, `✔ enabled`, its folder still on disk |
  | after plugin update | `a64239eac…` | 0.2.2, `gitCommitSha a64239eac…`, `relativeSource ./claude-only/file-preview` |

  ```
  ✔ Successfully updated marketplace: loom
  ✔ Plugin "file-preview" updated from 0.2.1 to 0.2.2 for scope user. Restart to apply changes.
  ```
- `installedAt` was unchanged across the update. `diff -r` of the installed 0.2.2 against `claude-only/file-preview` in the clean clone
  differed only by the host's own `.in_use` entry.
- Between the two commands only the record, the enabled state and the files were checked; no session was started at that moment.

## 5. 日後 Claude Code 清單與 Codex 清單的共用 plugin 不一致，或 Claude Code 專用 plugin 又會被其他 agent 取得時，自動測試會失敗。

- How I tried it: `$ACC/mutate.py` copied the clean clone once per case, broke one thing, and ran
  `python3 -m pytest -q tests/test_file_preview_registration.py tests/test_sync_codex_manifests.py`.
- What came back:

  | Copy | Result |
  |---|---|
  | unchanged | 39 passed |
  | loom-design missing from the Codex list | 1 failed |
  | loom-design missing from the Claude Code list | 2 failed |
  | Codex list points a plugin at another plugin's folder | 1 failed |
  | Codex list deleted, so Codex falls back to the Claude Code list | 1 failed |
  | file-preview added to the Codex list | 1 failed |
  | file-preview moved back to the top level, list updated to match | 5 failed |
  | file-preview copied to the top level | 3 failed |
  | file-preview given another agent's manifest | 1 failed |
  | a new plugin at the top level, on the Claude Code list only | 5 failed |
  | the same new plugin, also declared Claude Code-only | 5 failed |

- The full package suite was not run here: `python3 scripts/run_package_tests.py --loom-family` is executed by `finalize-review`, which
  refuses the attestation when it fails.

## Re-run on 2026-12-22, at 8a39d8820 (`8a39d88200aa135f1f2ddf2f8b6cc022a8ab0b21`)

Reason: `origin/main` at `789fdc64666cb249c2462efba911cdcb0d525ef6` was merged into the branch, changing the three shared plugins. The
two plugin lists, `claude-only/`, `scripts/` and the two list-test modules are identical to a64239eac. All five lines were re-tested; none was
carried over. The "before" controls above are cited, not repeated.

Setup as above, with everything new under `$ACC2` = `/private/tmp/claude-501/s/945587993333/scratchpad/acc2`: clean clone, stand-in
repository, git redirect and config folders. Same CLI versions. The real GitHub server is still not covered. The checksum of
`~/.codex/config.toml` (`83ecb117…cc40`) and the mtime of `~/.claude-ichef/plugins/installed_plugins.json` (`1797945043`) were the
same before and after this re-run; that mtime had already moved since the first run, before this one started. No rig fault occurred.

- 1: re-tested — works. New `CODEX_HOME`, git route, cloned commit `8a39d88200aa135f1f2ddf2f8b6cc022a8ab0b21`. The list came from
  `.agents/plugins/marketplace.json` and held only loom-workflow, loom-code and loom-design. `codex plugin add file-preview@loom` exited 1 with
  ``Error: plugin `file-preview` was not found in marketplace `loom` ``. The three installed and showed `installed, enabled`: loom-workflow
  5.40.0, loom-code 3.111.0, loom-design 2.33.0. The extra trial of a Codex user who already had file-preview was not repeated.
- 2: re-tested — works. New `HOME` for each route, the local clean clone and the https address. Both answered
  `Successfully installed 3 plugins: loom-code, loom-design, loom-workflow`, and `agy plugin list` showed only those three, at 3.111.0, 2.33.0 and 5.40.0.
- 3: re-tested — works. New `CLAUDE_CONFIG_DIR`, git route, cloned commit `8a39d88200aa135f1f2ddf2f8b6cc022a8ab0b21`. Four plugins available from
  `loom`; all four installed and `✔ enabled`: file-preview 0.2.2, loom-code 3.111.0, loom-design 2.33.0, loom-workflow 5.40.0. On the installed
  file-preview: `✔ Validation passed with warnings`, plugin test `30 pass, 0 fail`. Start-up debug log:
  `hooks module file-preview@loom loaded (worker, environment 1, tier user); events: ui.render` and
  `plugin.register: file-preview (user, file-preview@loom), judged by core alone: admitted`. That session then stopped at
  `Not logged in · Please run /login`, so the pane was again not opened by hand in a live conversation.
- 4: re-tested — works. Same commands as section 4, git route, no uninstall or reinstall.

  | Moment | Marketplace commit | Installed record |
  |---|---|---|
  | after install | not read separately | 0.2.1, `gitCommitSha 3ac512b58a2fb9671466da19c9c9ed5000905019` |
  | after marketplace update only | `8a39d88200aa135f1f2ddf2f8b6cc022a8ab0b21` | 0.2.1, `✔ enabled` |
  | after plugin update | same | 0.2.2, `gitCommitSha 8a39d88200aa135f1f2ddf2f8b6cc022a8ab0b21`, `relativeSource ./claude-only/file-preview` |

  `✔ Plugin "file-preview" updated from 0.2.1 to 0.2.2 for scope user. Restart to apply changes.` `installedAt` was unchanged, and
  `diff -r` against the clean clone differed only by the host's `.in_use`. New in this run: Claude Code was started between the two
  commands, and its debug log shows 0.2.1's `hooks.json` read and `hooks module file-preview@loom loaded`.
- 5: re-tested — works. `python3 $ACC2/mutate.py`, the same script on copies of the new clean clone: unchanged copy 39 passed; all 10 broken
  copies failed, with the same number of failures per copy as the table in section 5. The full package suite was not run here.
