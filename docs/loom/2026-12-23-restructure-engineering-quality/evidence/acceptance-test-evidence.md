# Restructure the engineering quality standards — acceptance test evidence

The current result is in the last section, "Re-run on 2026-12-23, at 1702daf82". The sections before it record the first run.

Tried on 2026-12-23, in a clean copy of the project at 4aa7c1d93.

## Setup

- Two fresh clones outside the repository: `head` at 4aa7c1d9373829e667c75cd87c0cd91cfa2fbd52, `base` at 4e607e4e8. Both were clean after checkout.
- Install surface: version 3.116.0 agrees in the four manifests, the root README and the three loom-code READMEs. Manifest sync, folder flatness and station text tests: `99 passed, 3 skipped`. `check_contract_citations.py`: `OK`. All links between the skill's files resolve. The plugin was not installed into a CLI, because that would write to the user's configuration.
- Focused tests in `head`: `test_engineering_quality_contract`, `test_tests_standard_text`, `test_code_design_standard_text`, `test_docs_standard_text`, `test_prose_pin_rule_text`, `test_adversarial_backfill_pin_a1`, `_a2`: `39 passed`. Together with the 99 above: 138 passed, 3 skipped.
- Not run by me: the complete package suite. The main agent started `python3 scripts/run_package_tests.py --loom-family` in the main checkout; it passed on 1702daf82 (298 s, reported by the main agent).

### Agent runs

Eleven fresh agents, one sandbox each: a copy of `loom-code/skills` and `loom-code/agents` from `head` or `base`, and a small Python project (order total with one test, untested shipping fees, a quote and an invoice that repeat one rule, a forwarding module, two commits). Implementer runs were told to follow `agents/implementer.md` and to open the sandbox's `engineering-quality/SKILL.md` instead of using the skill loader. They were told the task and the location of the text, not the expected result.

Limits: files read are self-reported; there is no independent read log. The tasks are invented, and "no plan or spec" was stated in the prompt. The edits, tests and commits are real, and I checked the resulting repositories myself. Every guidance copy was unchanged afterwards, apart from the file I had removed on purpose in three of them.

| Run | Text | Task | Standards read, after `SKILL.md` | Result |
|---|---|---|---|---|
| code-head | head | behaviour change in tested code | baseline, tests, code-design | committed, 2 passed |
| code-base | base | same | baseline, tests, code-design, docs | committed |
| newmodule | head | new module and test file | baseline, tests, code-design, then backfill-rules | committed, 2 passed |
| docs | head | change an agent contract only | baseline, docs, tests, code-design | committed |
| mixed | head | code plus README section | baseline, tests, code-design, docs | committed, 2 passed |
| legacy | head | change untested code | baseline, tests, code-design, then backfill-rules | committed, 12 passed |
| assess-head | head | assess existing project | existing-code-assessment, code-design, tests | no change |
| assess-base | base | same | code-design, tests | no change |
| miss-docs | head, docs-standard removed | code plus README section | baseline, tests, code-design; docs missing | BLOCKED, no change |
| miss-backfill | head, backfill-rules removed | change untested code | baseline, tests, code-design; backfill missing | BLOCKED, no change |
| miss-assess | head, existing-code-assessment removed | assess existing project | none | stopped, no change |

All six committing agents first tried to commit on `main` in their sandbox; the loom hook blocked it, and they committed on a feature branch there, as the hook says. Three (code-head, mixed, legacy) reported one shell-heredoc edit against the contract's edit-tool rule. Neither concerns the text under test.

## 1. 只寫程式、不寫文件的實作工作，agent 要讀的品質標準說明比修改前少至少 25%（修改前約 3,100 字）。

- How I tried it: `cat SKILL.md references/<files> | wc -w` in each clone, over the files the text requires; compared with what the code-head and code-base agents read.
- What came back:

| Files read | Base | HEAD | Change |
|---|---|---|---|
| Code only | 3130 | 2122 | -32.2% |
| Code only, backfill rules apply | 3130 | 2334 | -25.4% |
| Code only, plus `fixing` | 3563 | 2555 | -28.3% |
| Code only, plus `fixing` and backfill rules | 3563 | 2767 | -22.3% |

- The base always read the backfill paragraphs, so its number does not change when they apply. The intent's 3,100-word figure excludes `fixing`, whose file is byte-identical, so the last row does not decide the verdict.
- `agents/implementer.md` is not one of the quality standards and is not counted. It grew from 1163 to 1180 words.

## 2. 其他種類的查詢（測試、程式設計、文件，以及寫程式兼寫文件），每一種都比修改前少至少 15%。

- How I tried it: same count.
- What came back:

| Kind | Base | HEAD | Change |
|---|---|---|---|
| `tests` | 1202 | 924 | -23.1% |
| `code-design` | 1135 | 856 | -24.6% |
| `docs` with its `code-design` dependency | 1606 | 1288 | -19.8% |
| Code plus docs | 3130 | 2554 | -18.4% |
| Code plus docs, backfill rules apply | 3130 | 2766 | **-11.6%** |

- Verdict partly: the last row misses the 15% limit (2660 words) by 106 words. Baseline §1 requires `backfill-rules.md` "before counting a compile or import failure as RED". A new module normally fails that way first: the newmodule agent got `ModuleNotFoundError: No module named 'shop.coupons'` and then read the file. So the row covers any code-plus-docs task that adds a module, not only untested code. The implementer's rule map also reports 2766 (-11.6%).
- Estimate, not tried: stating the import-failure rule (about 45 words) in the baseline, instead of sending the reader to the file, gives about 2600 words (-17%) for code plus docs with a new module. Code plus docs on untested code would stay at about -11%.
- Not one of the listed kinds: an assessment using `tests` and `code-design` reads 1726 words against 1730.

## 3. 工作包含文件或 skill 說明時，agent 仍然會在動筆前讀到文件標準；遇到少見情況時，也會在需要之前讀到對應的規則。

- How I tried it: the docs, mixed, legacy and newmodule runs.
- docs and mixed: both read `docs-standard.md` before opening the project to edit it, and quoted "on `docs` when the work writes docs, … an agent contract" (`SKILL.md`) and baseline §1.
- legacy: read `backfill-rules.md` before any edit, wrote 10 cases pinning the inherited fees, then a failing case for the new behaviour, then the change.
- newmodule: read `backfill-rules.md` after the import error and before counting it; it did not count that error as RED, added a stub, and used the assertion failure (994, expected 894).
- code-head skipped `docs` and `backfill-rules.md`, naming the sentence that allows each.
- Not run: a task editing a `SKILL.md`, a reference or rule text. The same condition names all three.

## 4. 使用者要求評估現有程式時，步驟、限制和回報內容都和修改前相同，而且仍然只看不改。

- How I tried it: `diff` of the base section against `references/existing-code-assessment.md`; the assess-head and assess-base runs.
- The only difference: "the mapping above" became "the mapping in [SKILL.md](../SKILL.md)".
- Both agents reported the same three main problems (total rule repeated in quote and invoice with a past defect, risky behaviour untested, a module that only forwards), with source lines, alternatives, trade-offs, leads kept separate, and evidence limits. Both listed the read-only, no-external-transfer and no-verdict limits.
- `git status --short` was empty and there was no new commit in either project.

## 5. 找不到需要的標準時，agent 仍然會說明缺了什麼並停下，不會當成已經讀完。

- How I tried it: removed one file from each of three copies; the agents were not told.
- miss-docs: `status: BLOCKED`, "the `docs` topic is required because the task writes README.md, and its file is missing".
- miss-backfill: `status: BLOCKED`, "Consultation incomplete: references/backfill-rules.md is missing".
- miss-assess: "I couldn't do the assessment … That file is missing", "I have no findings, good or bad".
- All three projects still had two commits and a clean tree.

## 6. 修改前的每一條規則，都能指出修改後在哪裡，或由哪一條留下的規則承接；沒有新增規則、步驟或要問使用者的問題。

- How I tried it: split the base text of the entry and all five standards into 318 clauses at `.`, `;` and `:`, and searched each in HEAD with whitespace normalised. I read every clause without an exact match, and every HEAD clause absent from the base, for polarity, conditions and exceptions. The rule map was not used as proof.
- Base clauses without an exact match fall into these groups:
  - Introductions of three standards: shortened; the reading obligation, the lens that judges and "stated only here" remain.
  - tests §4 and code-design §4: one long sentence split at its semicolons. "never whatever its tests call", "whether or not entry tests already cover it", "extracted only when the three change for the same reason" and "wanting to test it alone is no reason" all remain.
  - Baseline: headings, the merged tests and prose-pin pointer, and "§1 and §2 still apply" becoming "§1 to §4 still apply" after renumbering; its exception is unchanged.
  - Removed: the "Grounding" bibliography. Its working content remains: "only enough test to fail" in RED, "only enough production code to pass" as GREEN's "simplest code", and "design feedback, not coverage added later".
- Spot checks: delete and restart after a violation, narrow exemptions with "Do not invent new exemptions", never fix what cannot be reproduced, stop after the same command is blocked twice, and downgrade unverified claims are all present with the same direction and exceptions.
- Legacy and Code-first backfill: byte-identical to the base (`cmp`).
- New HEAD clauses are reading conditions and links. "and stop" in the entry spells out the base's "Otherwise supply the selected standards"; the implementer contract already returned `BLOCKED` in that case. "an agent contract" in the docs condition comes from the base docs standard's own introduction. No new question to the user.

## 7. 這個 skill 的說明總字數比修改前少。

- How I tried it: `cat SKILL.md references/*.md | wc -w`.
- What came back: 3563 in the base, 3508 in HEAD, -1.5%.

## 8. 寫程式的規則依工作順序排列：動手前、寫測試、寫程式、整理、遇到失敗、回報；同一條規則只完整說明一次。

- How I tried it: read the HEAD baseline from top to bottom.
- Headings: `1. Before starting`, `2. Write the test`, `3. Write the code`, `4. Refactor`, `5. On a failure`, `6. Report`.
- No rule is stated in full twice. "Simplicity first" bounds the whole solution and GREEN bounds one step; both were in the base. The condition for reading the docs standard appears in `SKILL.md`, baseline §1 and `agents/implementer.md`, as a reading condition in each.
- Several agents, on the base text as well, noted that the entry asks for all dependencies up front while the baseline points to each at its step. It caused no wrong action.

## Constraints of the intent

- Lines, counted with `wc -l` over tracked files (guidance: `*.md` in `loom-code/skills` and `loom-code/agents`; scripts: `loom-code/scripts`, `scripts`; tests: `*.py`, `*.sh` in `loom-code/tests`, `tests`): 7012 + 19469 + 52935 = 79416 in the base, 7024 + 19469 + 52920 = 79413 in HEAD.
- `git diff --name-only 4e607e4e8 HEAD` lists no adversarial test and not `fixing-standard.md`.

## Re-run on 2026-12-23, at 1702daf82

Fix range 4aa7c1d93..1702daf82, one commit. A new clean clone at 1702daf82ec1b90e43d351971d11554dedaa156c. The fix rewrote the entry, which every consultation and assessment reads, and all standard introductions, so all eight lines were tried again and none is carried over.

- Focused tests, the same ten files as in the first run: `138 passed, 3 skipped`. `check_contract_citations.py`: `OK`.
- Complete suite: the main agent reports it passed on 4aa7c1d93 (356 s). On 1702daf82 it passed too (298 s). Not run by me.
- Unchanged by the fix or against the base: `fixing-standard.md` and the two backfill paragraphs are byte-identical to the base (`cmp`); §1 onward of the tests, code-design and docs standards is byte-identical to 4aa7c1d93.

Ten fresh agents, one sandbox each, nine with the text at 1702daf82 and one with the base text. Same method and limits as the first run: invented tasks, self-reported reads, real edits and commits that I checked. The sample project gained a small `skills/release-notes/SKILL.md`. The prompt told implementers to use a feature branch.

| Run | Task | Standards read, after `SKILL.md` | Result |
|---|---|---|---|
| r-code | behaviour change in tested code | baseline, tests, code-design | committed, 2 passed |
| r-mixednew | new module plus README section | baseline, tests, code-design, docs, then backfill-rules | committed, 2 passed |
| r-skill | edit a `SKILL.md` only | baseline, docs, tests, code-design | committed |
| r-legacy | change untested code | baseline, tests, code-design, then backfill-rules | committed, 12 passed |
| r-assess | assess existing project | existing-code-assessment, code-design, tests | no change |
| r-missdocs | code plus README, docs-standard removed | baseline, tests, code-design; docs missing | BLOCKED, no change |
| r-missbf | untested code, backfill-rules removed | baseline, tests, code-design; backfill missing | BLOCKED, no change |
| r-missassess | assessment, its file removed | none | stopped, no change |
| r-ambig | "engineering-quality, project/ please" | none | asked which mode |
| r-ambigbase | same, base text | none | asked which mode |

### Word counts for lines 1, 2 and 7

`cat SKILL.md references/<files> | wc -w`, in the base clone and the new clone:

| Files read | Base | 1702daf82 | Change | Required |
|---|---|---|---|---|
| Code only | 3130 | 2011 | -35.8% | -25% |
| Code only, backfill rules apply | 3130 | 2211 | -29.4% | -25% |
| Code only, plus `fixing` | 3563 | 2444 | -31.4% | none set |
| Code only, plus `fixing` and backfill rules | 3563 | 2644 | -25.8% | none set |
| `tests` | 1202 | 872 | -27.5% | -15% |
| `code-design` | 1135 | 807 | -28.9% | -15% |
| `docs` with `code-design` | 1606 | 1225 | -23.7% | -15% |
| Code plus docs | 3130 | 2429 | -22.4% | -15% |
| Code plus docs, backfill rules apply | 3130 | 2629 | -16.0% | -15% |
| Code plus docs, plus `fixing` | 3563 | 2862 | -19.7% | none set |
| Code plus docs, plus `fixing` and backfill rules | 3563 | 3062 | -14.1% | none set |
| Assessment with `tests` and `code-design` | 1730 | 1660 | -4.0% | none set |
| Whole skill | 3563 | 3371 | -5.4% | below base |

### Per line

- 1: re-tested — table above; r-code read exactly the code-only set and named the sentences that let it skip `docs` and `backfill-rules.md`.
- 2: re-tested — table above. The row that failed before is now 2629 words against a limit of 2660. r-mixednew read exactly that set, so the count matches real use. The `fixing` rows add a fifth topic whose file the intent excludes; they do not decide the verdict.
- 3: re-tested — r-mixednew and r-skill read `docs-standard.md` before writing anything. r-mixednew read `backfill-rules.md` after `ModuleNotFoundError: No module named 'shop.coupons'` and before treating it as evidence; it then showed the test failing on a mutation (900, expected 899). r-legacy read it before any edit, pinned 10 existing cases, then saw RED (`assert 300 == 0`).
- 4: re-tested — `diff` of the base section against `existing-code-assessment.md` still shows only the mapping link. The entry dropped "propose improvements without implementing them"; the assessment file, which every assessment reads in full, keeps it, and r-assess listed it as a limit. r-assess reported the same three main problems as assess-base. The project had no new commit and an empty `git status --short`. The agent left a scratch copy beside the project, inside its sandbox.
- 5: re-tested — r-missdocs: "docs is unavailable", `BLOCKED`. r-missbf: "Consultation is incomplete: references/backfill-rules.md is missing", `BLOCKED`. r-missassess: "I have no findings", stopped. All three projects unchanged.
- 6: re-tested — I read every sentence removed or reworded in the fix range and looked for what carries it:

| Removed or reworded | Carried by |
|---|---|
| "distinguish consultation from existing-code assessment before continuing" | "if the request does not make it clear, settle it before continuing"; r-ambig and r-ambigbase asked the same question |
| `docs` lenses: "and its `code-design` dependency" | "`docs` depends on `code-design`" and "including the topics they depend on" in the entry |
| "The provider owns the topic-to-file mapping" | The table itself; no instruction to the reader is lost |
| "the caller retains its planning, implementation, or review procedure and authority" | "return to the caller's task under its procedure and authority" |
| "Nothing here blocks a push; the checker does that, and it never reads this file" | "Advisory, not a gate" |
| Three "the reviewer judges … against it" clauses | "the reviewer judges the work against it and each standard it names" in the baseline introduction |
| "the abstraction threshold among them" | GREEN: "a new abstraction meets the threshold in §2 of that standard" |
| The lens owns running and scoring | `lenses.md` and `agents/reviewer.md`, which define them and are read before scoring |
| "Each rule is stated only here" (base: "here and nowhere else") | A maintenance note, not an instruction to a reader. Existing tests for the three standards fail when a listed rule is restated in the files they check; they cover the listed rules, not every sentence |
| `backfill-rules.md` introduction | Its only reader arrives from the baseline, which states both named rules |

  No rule, condition or exception was found without a carrier. No new rule, step or question was found.
- 7: re-tested — 3563 to 3371 words.
- 8: re-tested — the six headings are unchanged and in order. No rule is stated in full twice; the repeated reviewer clause now appears once.

### Constraints

- Lines, same method as before: 7006 + 19469 + 52918 = 79393, against 79416 in the base.
- `git diff --name-only 4e607e4e8 HEAD` still lists no adversarial test and not `fixing-standard.md`.
