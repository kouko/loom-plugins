# Independent skill procedures — acceptance test evidence

Tried on 2026-12-14, in a clean copy of the project at 645149c1.

Setup: `git clone -q --no-local . <fresh-directory>`, `git rev-parse HEAD` returned 645149c14d4cabff3ec7a63457ae9b0db6c96371. README local pre-install checks `agy plugin validate ./loom-code` and `agy plugin validate ./loom-workflow` passed, reporting 10 and 16 skills. Both warned about hooks/hooks.json, code also warned of truncation in closing-review outside the seven. No installation or live sessions.

## 1. independent-advisor 的探索與稽核、external-review 的各工具專屬指示、git-memory 的提交與 PR 撰寫、handoff 的儲存與接續、loom-herdr 的檢視與搜尋及多輪對話、coding-style 的各語言規範、write-plan 的跨供應商審查與文件檢查政策均可分別定位。共同規則不混入單項專屬要求，無關能力不重述彼此規則。
- How I tried it: enumerated linked table rows in each SKILL.md and loaded the procedures in isolated copies using test_runtime_references_in_isolation.
- What came back: 2 advisor, 3 executor, 2 composition, 2 handoff, 3 Herdr, 4 language and 2 planning procedures. Distinct targets loaded. This checks the delivered layout, not future moves.
- Evidence: test_capability_change_add_remove_and_locate and the focused run under 4.

## 2. 每組獨立能力均有可執行證據證明四件事：修改只動該能力及其自有測試；新增只需能力檔及一筆入口指引；移除能力檔、指引及自有測試後無殘留引用；專屬規則誤放在共用或其他能力時能被檢出。實際增刪後其餘能力仍可用。必要的共用契約另列依據，未能獨立增刪的項目不得列為通過。
- How I tried it: ran the change/add/remove/locate test for every row, then used a separate temporary git archive of HEAD containing tests/test_skill_capability_boundaries.py, loom-code/skills, loom-workflow/skills and loom-code/tests/test_coding_style_python.py. Moved the entire last line of coding-style/references/python.md to the end of coding-style/SKILL.md, deleting the original. The line was “For the one-shot runner option in Self-check, use `uvx black --check`.”
- What came back: the stock duplicate injections and route mutations passed. The move should fail but was accepted. A shared entry now carries a Python-only fallback. A comparison against the remaining owner text cannot detect a removed rule.
- Evidence: `python3 -m pytest -q tests/test_skill_capability_boundaries.py loom-code/tests/test_coding_style_python.py -k "coding-style or python_formatter"` returned `6 passed, 20 deselected in 0.26s`. The owner test checks only the Black table row. Shared exceptions cover comment obligations and publication safeguards, not this fallback.

## 3. 相同輸入下，七項技能的一般、例外及拒絕情境保留原有選擇條件、輸出義務與停止條件。授權與隱私、審查獨立性、交接驗證分級、對話讀寫範圍、語言工具選擇與文件檢查預設值不退步。
- How I tried it: applied the same term sets to runtime Markdown in both trees and walked corresponding local scenarios. The probe below checks wording only. The focused tests in 4 exercise local behavior. No live model responses or outside execution were tested.
- What came back: blind proposal versus one unowned audit with missing history and ambiguous-target stop, Codex evidence versus Claude diagnostics and unapproved execution stop, ordinary commit versus caller-owned PR and privacy block, resume verification versus advisory drift and hard mismatch, selected tab versus history expansion and changed-target stop, four formatter choices versus missing tool and no rewrites, and nonblocking suggestion versus absent lint and unavailable fixed vendor all retained the sampled obligations.
- Evidence: all terms matched both versions except two baseline literals. `git grep -inE "silently|substitute" 2f26540f9 -- loom-code/skills/write-plan` showed “do not silently substitute” at second-vendor-ask-and-docs-lint.md:182. Baseline loom-herdr/SKILL.md:38–43 required both sources and no substitution. The new inspect procedure explicitly forbids sending input and changing focus.

```sh
python3 -c 'import runpy,subprocess as sp
for d,terms in zip(runpy.run_path("tests/test_skill_capability_boundaries.py")["SKILLS"],[
["black --check","prettier --check","swift-format lint","shfmt -d","one-shot runner","do not reformat"],
["observed-model-and-effort","diagnostic","allowed_families","never infer consent"],
["continue without waiting","no detection step","never silently","no second vendor"],
["never sees the incumbent","unavailable: not supplied","same-family","blocks dispatch"],
["privacy gate","caller","raw trailer","BLOCK"],
["conversation_language","run every command","[T2]","REFUSE TO CONTINUE"],
["Do not send input","--history","Never resend","--timeout 300000"]]):
 for rev in ["2f26540f9","HEAD"]:
  files=sp.check_output(["git","ls-tree","-r","--name-only",rev,d],text=True).splitlines()
  body=" ".join(" ".join(sp.check_output(["git","show",rev+":"+p],text=True).split()) for p in files if p.endswith(".md") and "README" not in p)
  print(d,rev,"missing",[t for t in terms if t.lower() not in body.lower()])'
```

## 4. 在乾淨副本中可取得必要指示，符合單層目錄與相對引用規範。相關測試、完整套件、對抗檢查及獨立審查與驗收均有可核對結果，失敗與未驗證項目明列。
- How I tried it: `python3 -m pytest -q tests/test_skill_{capability_boundaries,folder_flatness}.py loom-code/tests/test_{write_plan_station_text,coding_style_contract,external_review}.py loom-workflow/tests/{handoff,loom-herdr,git-memory,independent-advisor} docs/loom/2026-12-14-skill-capability-boundaries/evidence/probes`
- What came back: 356 passed in 54.04s including both test_handoff_retired_no_stale_mode cases. `python3 -m pytest -q loom-code/tests/test_{coding_style_python,coding_style_shell,coding_style_typescript,coding_style_swift,write_plan_second_vendor,write_plan_docs_lint,external_review_claude}.py` returned 13 passed in 0.22s.
- Evidence: independent reading and finalization pending at report time. The station reported an earlier full pass. Final blocking command, not rerun by acceptance: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.

## 5. 七個 skill 各自在自己的目錄內備齊執行規則及程序。同一 plugin 內與跨 plugin 的 skill 協作都只使用公開入口。可執行檢查能辨識對其他 skill 內部檔案或目錄外共用規則檔的直接依賴，並能檢出必要共用規則副本的不一致。
- How I tried it: ran the isolation and guide equality tests in 4.
- What came back: all seven loaded alone. Public references and plugin tools were allowed, injected private files, directories, encoded escapes and missing targets rejected. Planning guides matched local reference copies.
- Evidence: tests/test_skill_capability_boundaries.py::test_runtime_references_in_isolation and loom-code/tests/test_write_plan_station_text.py::test_planning_owns_local_guides_and_templates.

## Re-run on 2026-12-14, at 94d88b7b

Fresh `git clone -q --no-local . <fresh-directory>` at 94d88b7bec07a7bfc30feecced4b1e775629accc. Reviewed 4b13636b..94d88b7b. Both README agy validation commands passed again with the same warnings and skill counts. All five rows were retested.

- 1: re-tested — the same seven standalone loads and all 18 distinct procedure targets passed. Git authoring now explicitly stops without a matching procedure, while classification and privacy remain shared.
- 2: re-tested — repeated the exact archive, move and six-test selection in section 2 twice, once into SKILL.md and once into references/typescript.md. Each returned `1 failed, 5 passed, 20 deselected` at test_coding_style_python.py:13, the desired rejection. The generic tests alone derive their starting rule list from the copy under test. The separate owner assertion detected both pre-existing moves. The clean run exercised edit, add, removal before and after addition, duplication and relocation for all 18 routes. This samples specific rules and does not guarantee detection of arbitrary semantic rewrites.
- 3: re-tested — repeated the seven-way paired probe and scenario walk in section 3. The same two baseline wording differences remained. In separate archives of 2f26540f9 and HEAD, `python3 -m pytest -q loom-code/tests/test_second_vendor_policy.py` yielded 39 passed each, including same-family exclusion, bounded discovery, late opt-in and nonblocking notices. For each revision, extracted loom-workflow/skills/git-memory/scripts/privacy-scan.py with git show and ran `python3 privacy-scan.py --text-file <fixture>` on separate commit and PR files. Both carriers in both versions returned 0 for “docs: clarify naming”, 3 for a synthetic AWS-pattern token followed by a Privacy-Bypass-Reason fixture line, and 1 for a nonexistent file. No genuine secret used. Baseline composition prose mentioned a local record but privacy-judge-spec.md:18 required the scanned text. Both revised procedures now follow that shared rule. test_retired_authoring_request_stops_after_classification exercised each missing route. No external service, semantic judge or real user session was invoked. Prose decisions remain contract-level evidence.
- 4: re-tested — `python3 -m pytest -q tests/test_skill_{capability_boundaries,folder_flatness}.py loom-code/tests/test_{write_plan_station_text,coding_style_*,external_review,external_review_*,write_plan_second_vendor,write_plan_docs_lint}.py loom-workflow/tests/{handoff,loom-herdr,git-memory,independent-advisor} docs/loom/2026-12-14-skill-capability-boundaries/evidence/probes` returned `384 passed in 62.41s`. Includes both adversary cases. Station reported the full suite passed on this revision. The final suite command in section 4 remains a separate blocking check. Independent review pending at report time.
- 5: re-tested — all seven isolation checks, private-link injections, and test_planning_owns_local_guides_and_templates passed in the same run. The revised Git links resolve within the skill.
