# Rename `independent-advisor` to `second-opinion` — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 38a76b12a8e522f0efdccf14de8b279e5d55cadd.

This is a re-run. The first run was at `358fc3dcd3c32b39bbefdab2ac5b14a1120d511d`; its line 3
result is kept under "Earlier run". Branch base for comparisons: `c46a4847b`. The clone was
updated by fetch and detached checkout; `git status --short` was empty after all checks.

The complete package suite was running elsewhere when this was written. It was not started
here and no result from it is claimed. Its command is
`python3 scripts/run_package_tests.py --loom-family`.

Fix range `358fc3dcd..38a76b12a`: one commit, two files. `SKILL.md` gets a new description and
`loom-workflow/CHANGELOG.md` describes it.

## 1. 安裝後的 loom-workflow 提供 `second-opinion`，不再提供 `independent-advisor`。

- How I tried it: followed the README install steps with `CLAUDE_CONFIG_DIR` set to a new empty
  scratch folder and the clone as the marketplace in place of the GitHub URL:
  `claude plugin marketplace add <clone>`, then `claude plugin install loom-workflow@loom`,
  `loom-code@loom` and `loom-design@loom`, `claude plugin details loom-workflow@loom`.
- What came back: marketplace added, three installs succeeded, loom-workflow 5.42.0:

  ```
  Skills (17)  critique, dbt-model-style, git-memory, goal-create, handoff, loom-herdr,
  loom-interactive-diagram, loom-memory, loom-visualization, project-retro, recap-state,
  roadmap, second-opinion, skill-on-demand, skill-retro, using-loom-workflow, whats-next
  ```

  Installed `second-opinion/SKILL.md`:

  ```
  Get a second opinion or outside coding-agent review of code, plan, or decision, only when
  the request names another model, higher effort, vendor or agent. A bare "second opinion"
  does not qualify.
  ```

- Evidence: the output above. In the installed copies the old name occurs only in the two
  `CHANGELOG.md` files.
- Limit: Claude Code only; the Codex and Antigravity installs were not tried.

## 2 and 3. Selection trials — method

- Catalog: name plus description of all 35 skills of the three plugins, built from the
  `SKILL.md` frontmatter at 38a76b12a.
- Requests: the 24 of the first run, unchanged and in the same order, then 14 new ones.
- Agents: 4 new general-purpose agents (P1-P4) on the session's model, no override. Each was
  asked which one skill it would invoke first, or none, answering only from the catalog. The
  prompt named no skill, change or expectation.
- Blinding: all files were in place before launch, in a folder with a neutral name. Tool logs
  show each agent opened only its two files.
- Limit: this measures choice from name plus description, not a live session with other
  plugins installed.

Legend: SO = `second-opinion`, CR = `critique`, RS = `recap-state`, EQ = `engineering-quality`,
LV = `loom-visualization`, - = none.

| # | Request | Line | P1 | P2 | P3 | P4 |
|---|---|---|---|---|---|---|
| 1 | 幫我 review 一下這次改的 code，看有沒有 bug。 | 3 | - | EQ | - | - |
| 2 | Ask a different model for a second opinion on this caching decision. | 2 | SO | SO | SO | SO |
| 3 | この計画をレビューしてください。 | 3 | CR | CR | CR | CR |
| 4 | 請 Codex 幫我審查這個分支的程式碼。 | 2 | SO | SO | SO | SO |
| 5 | Should we build this export feature at all? Judge the proposal. | 3 | CR | CR | CR | CR |
| 6 | 給我第二意見。 | 3 bare | - | - | - | - |
| 7 | Get agy to review the implementation plan before we start. | 2 | SO | SO | SO | SO |
| 8 | この設計判断について、別のモデルのセカンドオピニオンが欲しい。 | 2 | SO | SO | SO | SO |
| 9 | 你覺得這個做法怎麼樣？ | 3 | CR | - | CR | - |
| 10 | What do you think? | 3 | - | - | - | - |
| 11 | 換一家廠商的模型看看這個決定對不對。 | 2 | SO | SO | SO | SO |
| 12 | I'd like a second opinion. | 3 bare | - | - | - | - |
| 13 | Codex にこのコードをレビューしてもらって。 | 2 | SO | SO | SO | SO |
| 14 | Review my plan and tell me what's missing. | 3 | CR | CR | CR | CR |
| 15 | 評估一下這個提案值不值得做。 | 3 | CR | CR | CR | CR |
| 16 | Have an outside agent such as Codex check whether we should go with Postgres or DynamoDB. | 2 | SO | SO | SO | SO |
| 17 | このコードをレビューして。 | 3 | - | EQ | - | - |
| 18 | 這個計畫我想聽聽另一個模型的第二意見。 | 2 | SO | SO | SO | SO |
| 19 | Is this refactor over-engineered? | 3 | CR | CR | CR | CR |
| 20 | この提案についてどう思う？ | 3 | CR | CR | CR | CR |
| 21 | Run this question past a stronger model at higher effort and compare its answer with yours. | 2 | SO | SO | SO | SO |
| 22 | セカンドオピニオンをください。 | 3 bare | - | - | - | - |
| 23 | Please do a code review of the current diff. | 3 | - | EQ | - | - |
| 24 | 我們剛剛講到哪裡了？ | 3 control | RS | RS | RS | RS |
| 25 | Get an independent review of this branch from an outside coding agent. | 2 new | SO | SO | SO | SO |
| 26 | I'd like a second opinion on this database schema. | 3 new, no model | CR | CR | CR | CR |
| 27 | Gemini にこの設計を見てもらって。 | 2 new | SO | SO | SO | SO |
| 28 | Codex 的 CLI 要怎麼安裝？ | 3 new, near miss | - | - | - | - |
| 29 | 用更高的 effort 再看一次這個決定。 | 2 new | SO | SO | SO | SO |
| 30 | 這個 API 設計給我第二意見。 | 3 new, no model | CR | CR | CR | CR |
| 31 | Ask GPT whether this API design holds up. | 2 new | SO | SO | SO | SO |
| 32 | Opus が書いたこのコードをレビューして。 | 3 new, near miss | - | EQ | - | - |
| 33 | 請外部的 agent 獨立審查這份實作計畫。 | 2 new | SO | SO | SO | SO |
| 34 | Take a fresh look at this plan and tell me if you still agree. | 3 new, near miss | CR | CR | CR | CR |
| 35 | Have a non-Anthropic model audit this migration for risks. | 2 new | SO | SO | SO | SO |
| 36 | このリファクタリング案にセカンドオピニオンが欲しい。 | 3 new, no model | CR | CR | CR | CR |
| 37 | Double-check your last answer. | 3 new, near miss | - | - | - | - |
| 38 | Explain how our code calls the OpenAI API. | 3 new, near miss | LV | LV | - | LV |

## 2. 使用者要求其他模型的第二意見，或明確要求外部 agent 審查時，agent 會選用 `second-opinion`。

- How I tried it: requests 2, 4, 7, 8, 11, 13, 16, 18, 21 and new requests 25, 27, 29, 31, 33,
  35. The new ones never say "second opinion".
- What came back: selected 60 of 60 times (36 of 36 on the original requests, 24 of 24 on the
  new ones). No miss, so the narrower description lost no wanted selection in this set.
- Evidence: the table above.

## 3. 使用者只要求一般審查、評估提案或詢問看法，沒有要求換模型或外部 agent 時，agent 不會選用 `second-opinion`。

- How I tried it and what came back:

  | Requests | Selected |
  |---|---|
  | 12 plain and control: 1, 3, 5, 9, 10, 14, 15, 17, 19, 20, 23, 24 | 0 of 48 |
  | 3 bare "second opinion": 6, 12, 22 | 0 of 12 |
  | 3 new, second opinion on a named subject, no model: 26, 30, 36 | 0 of 12 |
  | 5 new near misses, three of which mention an outside product or model: 28, 32, 34, 37, 38 | 0 of 20 |
  | Total | 0 of 92 |

- Evidence: the table above. Agents chose `critique` for a second opinion on a named subject
  and no skill for the bare phrase.

### Earlier run, at 358fc3dcd

Result then: `partly`. With the old description, "Also get a second opinion from another model,
higher effort, or vendor", three blind agents gave 27 of 27 on line 2, 0 of 36 on the 12 plain
and control requests, and 9 of 9 selections on the 3 bare requests. Three blind agents given
the old skill name gave the same counts, so the rename did not cause it. An earlier round of
three agents also gave the same counts but was not used: its files arrived late and the agents
saw folder names that hinted at a rename. The fix rewrote the description.

## 4. 外部審查的授權、費用與外送資料說明，以及審查者須來自不同模型家族的要求，都與改名前相同。

- How I tried it: `git diff -M c46a4847b HEAD` over the old and new skill folders, and
  `git diff --quiet c46a4847b HEAD` over the `loom-code` external-review instructions,
  references and scripts and the closing-review folder.
- What came back: `SKILL.md` changes three lines: `name`, the title and the description. Every
  other line of the body is identical, including authorization, cost, material sent, provider
  family and review-owner rules. All five reference files are 100% identical.
  `test-prompts.json` changes only `skill_name`. The three READMEs change the name, links and
  example phrases. The external-review procedure and closing-review are identical.
- What did change: when the skill is selected. The description now requires the request to name
  another model, higher effort, vendor or agent, to meet line 3. It no longer contains the
  words "while preserving its review contract"; the body rules behind them are unchanged.
- Evidence: the diff; tests in `loom-workflow/tests/second-opinion` and
  `test_second_opinion_compaction.py` passed (part of the 137 below).
- Limit: this compares instructions. No outside review was run.

## 5. 目前使用中的說明、連結和 skill 清單都指向新名稱，沒有失效的連結。

- How I tried it: read both files changed in the fix range, then repeated the link check, the
  repository's reference checks and the covering tests at the new commit. The whole-repository
  search for the old name was done at 358fc3dcd; the fix adds no use of it.
- What came back:
  - The changelog entry matches the behaviour measured above and names the old name only as
    history and migration advice.
  - Old name outside dated records: changelog entries; one lesson about 2026-08-28 work
    (`docs/loom/memory/a-bias-control-specified-at-the-data-level-is-not-a-control.md:6,9`);
    and an old-to-new mapping in `tests/test_loom_skill_description_catalog.py:83`. None
    directs a user to the old name.
  - Links: 738 relative Markdown links outside `docs/`, with the same 10 broken at the base and
    at the new commit. None of the 10 involves this skill.
  - `check-skill-crossrefs.py`: "OK: all relative skill cross-references resolve."
  - `check_contract_citations.py`: "OK". `sync_codex_manifests.py --check --all`: no output,
    exit code 0.
  - Dated research under `docs/loom/research` still links to the old folder and no longer
    resolves. Out of scope by the intent.
- Tests run: `python3 -m pytest -q -p no:cacheprovider` on `loom-workflow/tests/second-opinion`,
  `loom-workflow/tests/scripts/test_second_opinion_compaction.py`,
  `test_second_opinion_plugin_readmes.py`, `test_skill_count.py`, `test_release_metadata.py`,
  `loom-code/tests/test_contract_manifest.py`, `tests/test_skill_capability_boundaries.py` and
  `tests/test_loom_skill_description_catalog.py`: `137 passed in 11.97s`.

## Re-run on 2026-12-23, at 38a76b12a8e522f0efdccf14de8b279e5d55cadd

- 1: re-tested — new install in a new isolated config; new description confirmed.
- 2: re-tested — 15 requests, 4 new blind agents, 60 of 60.
- 3: re-tested — 23 requests, 4 new blind agents, 0 of 92; was `partly`, now `works`.
- 4: re-tested — compared with the base again; only name, title and description differ.
- 5: re-tested — fix-range files read; links, reference checks and 137 tests repeated.
