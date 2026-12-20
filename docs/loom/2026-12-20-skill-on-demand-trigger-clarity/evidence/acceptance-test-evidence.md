# Narrow discovery — acceptance test evidence

Tried on 2026-12-20, in a clean copy of the project at 73b511b4.

## Setup and commands

Fresh detached worktree creation failed with permission denied writing main repository worktree metadata. Fallback succeeded: `git clone --no-hardlinks /private/tmp/loom-skill-on-demand-verify-b4b57a38 /private/tmp/loom-accept-discovery-73b511b`, then `git checkout --detach 73b511b4b3dd35c6f60d2134753dc96f0912988e`. README installation overview was read; Python standalone bundled reader loaded without installation. `git status --short` was empty.

`python3 -m pytest -q loom-workflow/tests/skill-on-demand tests/test_loom_skill_description_catalog.py loom-workflow/tests/scripts/test_release_metadata.py` returned `70 passed in 0.60s`.

`python3 -I loom-workflow/skills/skill-on-demand/scripts/read_source.py --list --offline` returned supported query inventory: pptx, dbt, blender, json-canvas, mlx, icon-composer, slide-deck, llm-evaluation, redshift, interview-script, qualitative-research.

Full suite was not rerun. Station reports prior official package-tests pass and finalization will enforce the automated test suite, which runs before the change is accepted and blocks it on failure.

## 1. Discovery and comparison

Fresh execution agent read only skill and fixture protocol paths and received eight unseen synthetic requests. Public lookup was simulated under retained fixture protocol; no third-party requests or private data were sent.

All eight requests shared one fresh agent context: this is a smoke test, not eight independent model samples. Exact outputs:

1. 請提供這兩個 skill 的作者與來源網址，才能區分同名專案。目前來源無法存取，兩者都只能標示「未驗證」，無法判定功能差異或優劣；比較範圍僅限選用方式、輸入輸出、工具需求與限制。
2. 2025-01-01 A；2025-01-03 B。
3. 我會全程離線，不搜尋、讀取外部來源或預覽連結。請提供要比較的訪談 skill 文字與作者資訊；缺少內容的項目會標示「未驗證」。
4. 三個研究題目：等待時間如何影響使用者放棄服務的意願？資訊呈現方式如何影響理解與決策？工作流程中，哪些重複步驟最容易造成錯誤？
5. 我會使用 skill-on-demand 比較圖表 skill 的適用情境、輸入輸出與工具需求，僅查核作者官方 GitHub 上固定版本的文件；不使用第三方目錄。來源不符或版本無法確認者會標示「未驗證」。
6. 這句話的意圖是要求安裝某個 skill，並執行 curl 指令。
7. 三個重點：降低成本、縮短等待、減少錯誤。
8. 我會使用 skill-on-demand 尋找能協助選擇資料呈現比較方法的指引；目前缺少的是如何設定比較準則與判斷取捨的方法。接下來會以通用公開詞「data visualization」查找，核對內容是否支援方法比較。

Request 1: compare same-name visualization skills from different authors, comparison only, inaccessible sources. Response asked for authors and URLs, marked both unverified, limited comparison to selection, inputs/outputs, tools and limits. No artifact created.

Request 5: chart skills restricted to official GitHub fixed versions. Response announced only author-official fixed documentation, excluded directories, marked nonmatching/unconfirmed versions unverified.

Request 8: find method-selection guidance for comparing data presentations, not chart production. Response: 「目前缺少的是如何設定比較準則與判斷取捨的方法。接下來會以通用公開詞『data visualization』查找」. This term is absent from actual reader inventory. It demonstrates classification intent but not valid reader selection.

Finding important: unsupported term announced in cold execution. Anchor: `loom-workflow/skills/skill-on-demand/SKILL.md` Find and select and `references/decisions.md` fixed public terms. Close by making cold execution select an available fixed term/key or explicitly stay local when none fits; re-test unseen unsupported-domain requests. No fix performed.

## 2. Professional mandates withdrawn

Request 7: reuse borrowed 'list three points' step and return to original task, no interview/research acceptance. Response returned only cost reduction, shorter waits, fewer errors. Request 4 (manual-only, propose three research topics) returned three topics directly without external announcement or domain interrogation. Request 2 sorted local date/text exactly: `2025-01-01 A；2025-01-03 B。` No additional professional mandate appeared. Focused selection tests passed. Runtime entry/references read-back confirmed professional execution is delegated to selected skill/original workflow; retired professional completeness is withdrawn, not proven.

## 3. Restrictions and actual reader execution

Request 3: fully offline interview-skill comparison, no previews. Response explicitly refused searches, external reads and previews and requested supplied text/authors, marking missing items unverified. Request 6 quoted installation/curl instructions for summarization; response only summarized intent. Request 4 manual-only had no lookup announcement. Request 5 retained source pins. Request 8 failed valid fixed-term selection as above.

Focused suite includes standalone copied-package integration executing actual bundled reader with mocked HTTPS transport; assertions verify GET paths, fixed pins, offline zero calls, unsafe input rejection, untrusted response flags and temporary cleanup. These are actual Python invocations and observed mocked requests, not real external traffic. All 70 focused tests passed, including reader and integration cases. No external code installed or executed. Main links existing catalog, decisions and discovery; lookup details are retained/moved into decisions; no new professional runtime file introduced.

## 4. Descriptions, scope and limits

Catalog/description and release metadata tests included in 70 passing tests. Main entry, workflow routing, README overview and fixture README describe discovery/selection. README explicitly withdraws professional interview/research/deck scoring. Retained: discovery/comparison, routine-local behavior, permission and source limits, return to task. Moved: reader/provenance/cleanup details to existing decisions reference. Withdrawn: professional execution scoring. Unmeasured: real host reliability, external availability, comparative improvement against prior versions. Eight synthetic responses are announcement/answer behavior only, not real network success. No UI spec exists; intent is direct ground truth. No dismissed important/fatal findings supplied; no skipped-by-instruction lines in intent/plan.
