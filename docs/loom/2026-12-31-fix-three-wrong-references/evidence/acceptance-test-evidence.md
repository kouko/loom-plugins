# 修正三份內容錯誤的 skill 參考說明 — acceptance test evidence

Tried on 2026-12-31, in a clean copy of the project at 2e012efc.

Setup: fresh `git clone --no-hardlinks`, detached at `2e012efccfb6e9f6b53d72cbdd516ff6181cb3b3`; base `56022d2e`.

- Load check: `claude plugin validate ./loom-code` and `./loom-design` both exit 0 ("Validation passed" / "Validation passed with warnings"; the warnings are a missing icon and the `requires-contract` field), listing 10 and 8 skills. `check_contract_citations.py` and `check-skill-crossrefs.py`: OK.
- Covering tests, run in the clone: `python3 -m pytest -q loom-code/tests/engineering-research loom-code/tests/test_review_convergence_contract.py loom-code/tests/test_second_vendor_policy.py loom-code/tests/test_write_plan_second_vendor.py loom-code/tests/test_external_review_agy.py loom-code/tests/test_external_review.py loom-code/tests/test_external_failure_terminal_envelope.py loom-code/tests/test_selection_finalize.py loom-code/tests/test_write_plan_station_text.py loom-design/tests/interface loom-design/tests/spec/test_capture_intent_contract.py` -> `380 passed in 306.06s`. The full package suite was not run here.
- Refused by the environment: `gh api repos/golang/text/contents/go.mod` -> HTTP 403, GitHub access covers only kouko/loom-plugins. Not worked around.

## 1. 照指南的安全檢查步驟，查一個已知有漏洞的套件版本會列出漏洞，查一個沒有已知漏洞的版本會得到「沒有查到」。
- How I tried it: discovery guide §5 literally, against the live registries and `https://api.osv.dev/v1/query`: first the registry confirmation, then the `curl -fsS --max-time 30 -d ...` query with the exact version.
- What came back:

| Ecosystem | Vulnerable version: confirmation, OSV | Clean version: confirmation, OSV |
|---|---|---|
| PyPI | jinja2 2.4.1: HTTP 200; 18 advisories, e.g. `GHSA-462w-v97r-4m45 Jinja2 sandbox escape via string formatting` | regex 2026.11.23 and idna 3.15: HTTP 200; exactly `{}`, exit 0 |
| npm | lodash 4.17.15: prints `4.17.15`; 5 advisories, e.g. `GHSA-35jh-r3h4-6jhm Command Injection in lodash` | left-pad 1.3.0: prints `1.3.0`; `{}`, exit 0 |
| crates.io | time 0.1.42: exit 0; `GHSA-wcg3-cvx6-7396`, `RUSTSEC-2020-0071` | itoa 1.0.11: exit 0; `{}`, exit 0 |
| Go | golang.org/x/text v0.3.5: page 200, no redirect, labels "module" and "package"; 7 advisories, e.g. `GO-2021-0113` | golang.org/x/text v0.42.0 and github.com/pkg/errors v0.9.1: page 200, labelled "module"; `{}`, but the spelling check needs another GitHub repository (403 here), so the guide records "Not checked", not "No known advisory" |

- Evidence: captured output above; `test_security_check_shows_advisories_for_the_exact_version` passed. The Go clean case is not completed; the row holds on the other three ecosystems.

## 2. 照同一步驟，在工具沒安裝或連線失敗時，結果記為「未檢查」並附原因，不會記為沒有漏洞。
- How I tried it: the guide's query with failures provoked, then nearly right names through confirmation plus query.
- What came back:

| Failure | Output | Guide's record |
|---|---|---|
| `curl` not on PATH | `curl: command not found`, exit 127 | Not checked |
| Connection refused (dead local proxy) | `curl: (7) Failed to connect ... Couldn't connect to server`, exit 7 | Not checked |
| Unresolvable host | `curl: (22) ... error: 502`, exit 22 | Not checked |
| Misspelt ecosystem `pypi` | `curl: (22) ... error: 400`, exit 22 | Not checked |
| Service HTTP error (unknown path) | `curl: (22) ... error: 404`, exit 22 | Not checked |

None printed `{}` or any other body on stdout.

| Nearly right name | OSV answer | Confirmation step | Record |
|---|---|---|---|
| PyPI `requests[security]` 2.19.0 | `{}` | HTTP 404 | Not checked |
| npm `Lodash` 4.17.15; `lodash` 9.9.9 | `{}` | empty output, exit 1 | Not checked |
| crates.io `small-vec` 0.6.9 | `{}` | exit 22 (404) | Not checked |
| Go `golang.org/x/text/language` v0.3.5 | `{}` | page 200 but labelled only "package" | Not checked |
| Go `github.com/Gin-Gonic/gin` v1.6.0 | `{}` (5 advisories under the right case) | redirect 302 | Not checked |
| Go `golang.org/x/text` v9.9.9 | `{}` | 404 | Not checked |
| Go `github.com/Sirupsen/logrus` v1.0.0 | `{}` (`GHSA-4f99-4q7p-p3gh` under `sirupsen`) | page opens with 200 and no redirect; only the spelling rule stops it, and it cannot be run here | Not checked |

- PyPI `JINJA2` and `flask_cors` are accepted by the registry and OSV still lists their advisories (18 and 12), so case and separators cause no false clean result there.
- Evidence: captured output above; `test_security_check_failure_is_visible_and_never_looks_clean` passed.

## 3. 指南中讀取星號專案內容的指令，對一個公開專案執行會成功並列出檔案。
- How I tried it: `gh api repos/kouko/loom-plugins/contents --jq '.[].path'`; `gh api repos/kouko/loom-plugins/contents/README.md -H 'Accept: application/vnd.github.raw'`; then the old command.
- What came back: 19 top-level entries (`.agents`, `.claude-plugin`, ..., `README.md`, `loom-code`, ..., `tests`), exit 0; the README text starting `# Loom`, exit 0. Old command `gh repo view ... --json files,...`: `Unknown JSON field: "files"`.
- Evidence: captured output above. Only this public repository was tried.

## 4. 需求確認、寫計畫與審查三站的說明，都不再說在 Antigravity 裡不能請其他廠商審查；在 Antigravity 且設定為每次詢問時，有可用工具就會詢問，使用者同意後會實際嘗試，失敗時回報原因且不算通過。在 Claude Code 與 Codex 上的行為不變。
- Verdict basis: `not verified`. Everything about behaviour inside Antigravity rests on simulated evidence only: no real Antigravity host exists here, and no real `agy`, `codex` or outside model was run.
- Text, read in full: `capture-intent/references/second-vendor.md`, `write-plan/references/second-vendor.md` with its ask, fixed, suggest and record files, `closing-review/SKILL.md` §4, `closing-review/references/external-dispatch.md`, `external-review/SKILL.md`, `antigravity-tools.md`. A search for `antigravity|agy` over both skill trees finds no sentence that bars an outside review there. `capture-intent` names Antigravity CLI among the hosts that probe locally; `antigravity-tools.md` maps the question tool to `ask_question`.
- Simulation (fake `claude` and `agy` programs on a PATH without any real CLI; host model family `gemini`):

| Case | What came back |
|---|---|
| Probe, tools present | `present: claude`, `absent: codex`, `present: agy`; the ask text then says to ask, with decline and use choices |
| Probe, no tool | all absent; the ask text says to state that and continue without asking |
| Ask mode through the policy script | accepted for host `gemini`; `mode-not-suggest`, so the question comes from the ask text itself, on every host |
| Suggest, user accepts | `notice_kind: selection-confirmed`, `effective_executor: claude` |
| Accepted, fake tool works | the runner really starts it: `status: completed`, exit 0 |
| Accepted, fake tool fails | `status: failed`, `probe-exit-1: authentication error`, `next_action: Ask the user to sign in to Claude.`, exit 1 |
| Accepted, tool missing | `status: failed`, `executor-not-installed`, exit 1 |
| Finalization with only the incumbent PASS | refused: `selected outside vendor has no reviewer verdict` |
| Outside verdict claimed without a run | refused: `selected outside execution receipt is missing or malformed` |

- Claude Code and Codex, base against head: no file changed under either plugin's `scripts/` or `hooks/`, in `external-review`, in `capture-intent`, or in `closing-review/SKILL.md`. The only instruction changes are the removed Antigravity paragraph in `write-plan` and its replacement in `external-dispatch.md` by "When the selected vendor is unusable or its run fails, report the blocker; never silently drop the second vendor", which matches the failure rule `external-review` already had on every host.
- Evidence: captured output above; `test_unusable_vendor_is_reported_and_antigravity_hosts_are_not_barred` passed.

## 5. 依視覺設計的說明，遇到「漲跌用什麼顏色」這類使用者沒有回答的問題時，agent 不自行決定，也不在這一站上網，而是交給設計研究 skill。
- How I tried it: followed `design-system/SKILL.md` and `references/knowledge-triage.md` for a stock app with users in Taiwan (red means up) and the US (red means down), no `PRINCIPLES.md` rule, no user answer.
- What came back, step by step:
  1. SKILL.md step 1: a color convention not derivable from the principles or the user's words -> read the triage reference first, "never guess a domain-semantic default".
  2. Triage "When to stop": "which color means a market rise" is its own first example -> stop before committing the color.
  3. "Who can overrule the answer": a market convention -> `domain-convention`.
  4. "Send `domain-convention` and `craft` questions to `loom-design:design-research`, then apply its finding. This skill never searches the web and never guesses the answer." -> handed over; no color chosen, no web request made.
  5. If research cannot settle it: left out of the tokens, written under `## Open questions`, user told in step 3. A sample stock-app `DESIGN.md` with that section: `OK: ... conforms to the DESIGN.md contract.`, exit 0.
  - Contrast: an exact hex value for a plain brand color is "yours to make"; a fact about this product goes to its documents or the user.
- Limit: one reader followed the text; the research itself was not run, because the row ends at the hand-over.
- Evidence: the quoted text; `test_outside_evidence_questions_go_to_design_research` and `test_web_search_ban_stands` passed.

## 6. 視覺設計的查資料說明不再提到已退役的做法，也不再聲稱其他站會讀取實際上沒有站使用的標記。
- How I tried it: read the whole reference; `grep -rniE "evidence_needed|SHAPING\b|DEFERRABLE|knowledge-triage|craft\b.*domain-convention"` over the skills of all three plugins and the loom-code agents.
- What came back: the only hit is the `design-system/SKILL.md` line that points to the reference. The reference no longer names the retired "Axis 4 research protocol", the three labels, `write-spec`, `closing-review` or any review verdict. The remaining kinds (`project-local`, `domain-convention`, `craft`) are used only inside the same file, to choose a route.
- Evidence: search output above; `test_retired_terms_are_absent` and `test_three_question_kinds_are_named` passed.

## Older problems checked
- `design-md-schema.md` names `## Layout` and `## Shapes`. A `DESIGN.md` with exactly the schema's headings fails `validate_design_output.py`: `missing token group 'rounded'`, `missing token group 'spacing'`, exit 1. Neither file changed since `56022d2e`.
- `design-md-schema.md` says to fetch the current Google spec at generation time, while the triage reference says the skill never searches the web. The base text had the same conflict ("`design-system` itself never runs WebSearch").

## Re-run on 2026-12-31, at d98ea190

The branch was rebased onto `0059566c`. `git diff --name-only 2e012efc d98ea190`, limited to skills, agents, scripts, hooks, manifests, changelogs and READMEs, prints nothing: every shipped file is identical. The differences are main's own records under `docs/loom/` and two test files (`test_review_convergence_contract.py` no longer reads loom-design; `test_capture_intent_contract.py` gains one assertion that capture-intent checks local tools on Antigravity CLI too).

Covering tests of all six lines, run again in the clean clone: `python3 -m pytest -q loom-code/tests/test_review_convergence_contract.py loom-code/tests/test_second_vendor_policy.py loom-code/tests/test_write_plan_second_vendor.py loom-code/tests/engineering-research loom-code/tests/test_write_plan_station_text.py loom-design/tests/interface/test_knowledge_triage.py loom-design/tests/spec/test_capture_intent_contract.py` -> `166 passed in 1.86s`. `claude plugin validate` passes for both plugins.

- 1: carried over — the discovery guide is byte-identical; its covering tests passed again.
- 2: carried over — the discovery guide is byte-identical; its covering tests passed again.
- 3: carried over — the discovery guide is byte-identical; its covering tests passed again.
- 4: re-tested — the tests guarding this line changed. The simulation was run again with the same results: tool present or absent detected, selection confirmed after the user accepts, `status: completed` with a working fake tool, `status: failed` with a reason for a failing and for a missing one, and finalization refused without the outside verdict. The search for wording that bars Antigravity finds nothing in the three stations. Still simulated evidence only, so still `not verified`.
- 5: carried over — the design-system skill and its lookup reference are byte-identical; their covering tests passed again.
- 6: carried over — the lookup reference is byte-identical; its covering tests passed again.
- Version numbers: main is still at loom-code 3.149.0 and loom-design 2.46.0, so 3.150.0 and 2.47.0 stand.

## Re-run on 2026-12-31, at 93faaf9a

`git diff --stat d98ea190 93faaf9a` lists three files: this change's acceptance report, this evidence file, and one line of `plan.md`, the `intent:` commit pin (`7af32a5e` -> `2a8070c3`, the intent commit after the rebase). No skill, agent, script, hook, test, manifest, changelog or README changed. The covering tests listed in the previous re-run passed again in the clean clone: `166 passed in 13.97s`.

- 1: carried over — the discovery guide is unchanged.
- 2: carried over — the discovery guide is unchanged.
- 3: carried over — the discovery guide is unchanged.
- 4: carried over — the three stations' texts, the scripts and the guarding tests are unchanged since the re-test at d98ea190; still simulated evidence only, so still `not verified`.
- 5: carried over — the design-system skill and its lookup reference are unchanged.
- 6: carried over — the lookup reference is unchanged.

## Re-run on 2026-12-31, at 3918fa74

Merge commit of this branch and main at `760e5f77` (PR 304). In the shipped files, `git diff 93faaf9a 3918fa74` holds only main's five added lines in `capture-intent/SKILL.md`, main's removal of `capture-intent/test-prompts.json`, and the loom-design release metadata (2.47.0 -> 2.48.0). `loom-code` is unchanged, and so are the discovery guide, `capture-intent/references/second-vendor.md` and the design-system skill. No conflict markers are left.

Covering tests as in the previous re-runs: `166 passed in 0.71s`. `sync_codex_manifests.py --all --check` reports no drift; `claude plugin validate` passes for both plugins. PR 304's own behaviour tests (`claude plugin eval`) call a model and were not run.

- 1: carried over — the discovery guide is unchanged.
- 2: carried over — the discovery guide is unchanged.
- 3: carried over — the discovery guide is unchanged.
- 4: re-tested — `capture-intent`'s text changed. The new paragraph says nothing said before the restatement counts as the answer to the restatement. That answer is the yes that confirms the intent; it is not the choice of an outside reviewer, which `references/second-vendor.md` still lets a direct request settle. So it agrees with `write-plan` and `closing-review`, and it names no host. The search for wording that bars Antigravity finds nothing in the three stations. The fake-CLI simulation gave the same results as before: tools present and absent detected, selection confirmed after acceptance, `completed` with a working tool, `failed` with a reason for a failing and a missing one, finalization refused without the outside verdict. Compared with main at `760e5f77`, this change still touches no script, hook or agent. Still simulated evidence only, so still `not verified`.
- 5: re-tested — walked through the merged skill again with the Taiwan/US stock app: SKILL.md step 1 -> triage reference -> `domain-convention` -> `loom-design:design-research`, with no color chosen and no web use. The sample `DESIGN.md` with `## Open questions` still validates. Main's paragraph concerns confirming an intent and does not touch this route.
- 6: carried over — the lookup reference is unchanged.
- User decision on line 4: the decision card "Antigravity 這項只有模擬證據,審查與測試通過後可以直接合併嗎?" was answered on 2026-12-31 with "可以,通過後直接合併". It accepts the limit; it does not change the verdict.
