# Put external-review in execution order — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 487d04f1727778929ae25e5e103452b593e5fa2d.
The first run was at 8ba76d674; the last section records what the re-run repeated.
Old text = c7395ffca. ER = `loom-code/skills/external-review/SKILL.md`;
ED = `loom-code/skills/closing-review/references/external-dispatch.md`.

## Setup
- Fresh `git clone --no-hardlinks` into the scratchpad, checked out at the sha. Tree stayed clean.
- Versions: loom-code 3.121.0, loom-workflow 5.43.2; `sync_codex_manifests.py --all --check` run in the clone: exit 0.
- `check_contract_citations.py`: OK, no new citations.
- Not tried: installing the plugin into a real host. That starts a real coding-agent CLI, which was not authorized.
- `git diff --stat c7395ffca HEAD -- loom-code/scripts` is empty; `cmp` of old and new `external_review.py`: identical.
- Targeted tests (not the package suite), run with `uv run --no-project --with pytest --with pyyaml python -m pytest -q -p no:cacheprovider`:
  `loom-workflow/tests/second-opinion/test_second_opinion_readmes.py`, `loom-code/tests/test_external_review.py`,
  `loom-code/tests/test_external_review_adversarial.py`, `loom-workflow/tests/scripts/test_release_metadata.py`,
  `loom-code/tests/test_write_plan_station_text.py`, `tests/test_skill_capability_boundaries.py`: 302 passed in 41.97s.
- The complete suite (`scripts/run_package_tests.py --loom-family`) runs separately, before the change is accepted,
  and blocks it on failure. It is not part of this run and its result is not claimed here.

## 1. external-review 主說明依執行順序排列：先告知並記錄授權，再選模型、執行，最後回報。
- How I tried it: listed the headings with `grep -n '^## '` and followed them top to bottom.
- What came back: 18 Read the executor's procedure, 31 Disclose, 54 Authorize, 74 Write the consent record,
  113 Re-evaluate before each script call, 123 Select a candidate, 139 Check the record, 147 Execute, 186 Report.
- Disclose < authorize < record < select < execute < report holds. The pointer at ER:43-44 says "choice rules below",
  and those rules are below it, in "Authorize".
- Adversary finding, verified in the first run: at e7d7fc6a3 "Check the record" preceded "Select a candidate".
  At HEAD it follows it. Running the check without a model returns `explicit-model-effort-family-required`, launching
  nothing; with a model from the listing it returns `consent-record-complete`. The order is usable within ER.

## 2. external-review 和收尾審查共用的授權、告知與同一輪繼續執行的規則，只在 external-review 完整寫一次；收尾審查的步驟在告知使用者之前就要求先讀它。
- How I tried it: read all of ER and ED at HEAD and looked for each shared rule.
- What came back: ED:29-30 says to invoke external-review "and read it in full before disclosing anything to the user",
  ahead of its "Authorize" section (ED:44). "Continue in the same turn" is gone from ED. No disclosure list,
  no-second-checkpoint rule, re-evaluation rule or host-approval carry rule remains there.
- What ED keeps is specific to closing review: target is the active branch, `review_root` in the disclosure, fixed setting,
  timing of the record check, Codex sandbox approval, the single retry limit.
- The protected block `review.external-dispatch` in closing-review `SKILL.md` is byte-identical (whole file diff empty).
  Neither ER nor ED had gate markers before or after.

## 3. 收尾審查使用外部審查時，這兩份說明合計比現在的 2,524 字少至少 20%；external-review 全部說明加上收尾審查那份步驟，也比現在的 3,107 字少。
- How I tried it: `wc -w` on both revisions.
- What came back:

| File | Old | New |
|---|---|---|
| ER | 1311 | 1240 |
| ED | 1213 | 779 |
| Pair | 2524 | 2019 |
| agy / claude / codex procedures | 281 / 261 / 41 | 281 / 261 / 41 |
| All five | 3107 | 2602 |

- 505 / 2524 = 20.008%. The limit is 2019.2, so one added word would fail this line.
- No other skill text changed, so nothing was moved elsewhere.

## 4. 何時可以直接執行、何時要先問使用者、要告知哪些事、何時要停下來、失敗後能不能重試，條件都和修改前相同；原有規則都保留，也沒有新增規則或步驟。
- How I tried it: mapped each old rule in ER and ED to surviving text. Commit messages were not relied on.

| Old rule | Where it is now |
|---|---|
| Direct request with final tool and unambiguous target: one review, no second checkpoint | ER Authorize |
| Interpret full request, refusals, corrections; quote verbatim | ER Authorize; record shape |
| Ambiguous, cancelled or replaced: withhold approval, go to choice point | ER Authorize |
| Tool unclear or unlisted: choice before proceeding | ER Read the executor's procedure (same words) |
| Provider/target unclear, or scope expands: choice before dispatch | ER Authorize |
| Suggestion alone or fixed setting alone is not consent | ER Authorize; ED Authorize |
| Changed tool, root or bounds: new choice | ER Authorize |
| Show cost, data transfer, filesystem limits, local execution before discovery | ER Disclose; `review_root` in ED Authorize |
| Outside-root reads and writes | ER Disclose; executor procedures; record keys |
| Disclosure flags mean shown, for a direct request | ER Write the consent record |
| No discovery, preflight or review without a record; local binary checks allowed | ER Write the consent record |
| Re-evaluate latest choice; refresh or invalidate; sent material cannot be recalled | ER Re-evaluate |
| Same turn; no second answer; report a required second answer as failed | ER Disclose |
| Host approval separate; carry scope; preserve refusal, no bypass | ER Disclose |
| Explicit model and effort; family must match; do not guess; no default model | ER Select a candidate, Execute |
| `overrides: null`; no substitute pair after rejection | ED Prepare the packet |
| Check record; correct a field only to what the user said | ER Check the record; ED Authorize |
| Codex outside sandbox; denial is not a login diagnosis | ED Authorize |
| Fixed setting without disclosures: resolve at intent decision point | ED Authorize |
| Progress relay; completed is not a verdict; no fallback, downgrade or tool switch | ER Execute |
| Retry is newly authorized with fresh preflight; one retry in closing review | ER Execute; ED Validate |
| Report fields and filesystem limit | ER Report |

- Dropped sentences were duplicates ("consent JSON alone never establishes host approval", "make a second answer a
  condition of starting", "A missing or stale record prevents execution") or descriptions of the script. No condition lost.
- No new imperative rule. "Check the record" became its own heading, but its text stays descriptive.
- Owners write-plan and second-opinion: their files are unchanged.
- Targeted tests above cover both the script's refusals and the wording kept in ER: passed.

## 5. 用明確要求、要求不明確、使用者取消或改換工具、執行失敗四種示範情況，照新說明做出的處理和修改前說明的要求一致。
- How I tried it: walked each case through old and new text for each owner, then ran the old and new script with PATH
  holding only fake `codex`, `claude`, `agy` programs that log each call.
  Script: `/private/tmp/claude-501/s/508054712022/scratchpad/er-sim/sim.py`.
  `external_review.py` was started directly, not through `loom-python`. No real CLI ran.
- What came back; both revisions gave the same output:

| Case | Old text | New text | Script result (both) |
|---|---|---|---|
| Clear request | disclose, record, list, select, run in same turn | same | list completed; check complete, 0 calls; execute completed: discovery, probe, review |
| Unclear | ask before anything outside | same | approval withheld: refused, 0 calls; cost flag false: refused, 0 calls; after accepted selection: completed |
| Cancelled | invalidate the record, stop | same | refused, 0 calls |
| Changed tool | new choice, record for that tool | same | old record with new tool: refused, 0 calls |
| Failure | failed leg, no verdict, no silent retry | same | `probe-exit-1`: stopped after 1 probe; `review-exit-1`: stopped after 1 review; no output, no fallback |

### Order of disclosure and choice, by owner
SO = `loom-workflow/skills/second-opinion/SKILL.md`, unchanged by this change.

| Case | closing-review | write-plan | second-opinion |
|---|---|---|---|
| Clear direct request | Old ED:46-57 and 80-91, new ER:33-40 and 56-58: disclose, continue in the same turn, no second question. Same. | Old and new ER say the same. | SO:114-116 and 145-159 say the same. |
| Tool unclear | Old and new ER: "return to the owner for a choice before proceeding", ahead of disclosure. Same words. | Same words. | Asked at its single checkpoint together with the disclosures (SO:117-122). |
| Target or scope unclear | Old ED:48-68: disclosures, then the missing choice. New ER:33, then 61-66: disclosures, then the choice point. Same. | Old ER put "Show cost" ahead of the rule that routes ambiguous requests to the choice point. New ER does too. Same. | The checkpoint question itself carries cost and data transfer. |
| Tool changed after disclosure | Old ED:68-69, new ER:70-72: new choice. ER:76 needs a record for this executor; ER:115-119 refreshes or invalidates the old one. Same. | Same rules in old and new ER. | SO:140-143 repeats cost estimate and disclosure. |

- Changed tool, looked at further: neither the old nor the new ER or ED says in so many words "disclose again for the
  new tool". Both reach it through the record, which is per executor and whose flags mean "these facts were shown".
  There is no difference between revisions.
- "Do not end the turn at disclosure" (ER:40) comes before the choice rules. It does not suppress the question for an
  unclear request: its paragraph is limited to "a clear direct request" (ER:37), and ER:43-44 excludes ambiguity.
- `references/claude.md:10` (unchanged) says to disclose the spend-estimate caveat "Before authorization". The section
  order agrees with it.
- Verdict: works. All cases are handled as the old text required.

### Open point: record check before the first outside call
- Already on main. Old ED:71-72 requires the check "before the first outside call"; old ER:144 defines it as
  "the same options" as a review, which include `--model`.
- Old script, bounded record, check without a model: `explicit-model-effort-family-required`, 0 calls.
- Codex and agy listing starts the CLI (fake log: `codex app-server`), so listing is an outside call.
- It bites only for bounded selection on Codex or agy. With an exact model recorded, the check passed before any
  listing. For Claude the script lists fixed aliases without starting the CLI. HEAD behaves the same (ED:51-52).

## Re-run on 2026-12-23, at 487d04f17
- Fix range 8ba76d674..487d04f17. In ER, "Disclose" and "Authorize" swap places and one word changes ("rules above" to
  "rules below"). Comparing the lines of both versions regardless of order shows no other difference. The only other
  file touched is `loom-code/CHANGELOG.md`, which describes the order. A new clone was used, clean before and after.
- Why line 5 was `partly` at 8ba76d674: "Authorize" came before "Disclose", so with a clear tool but an unclear target,
  closing-review could ask for the choice before showing cost and data transfer.
- 1: re-tested — headings listed and followed again from top to bottom.
- 2: re-tested — ER and ED read in full again; ED is unchanged by the fix and each shared rule appears once, in ER.
- 3: re-tested — `wc -w` on all five files at both revisions: 2019 and 2602.
- 4: re-tested — old text compared with new text again; the fix adds and removes no rule. Targeted tests: 302 passed.
- 5: re-tested — every case walked for three owners (table above); `sim.py` run again on the old and the new script,
  with the same results.
