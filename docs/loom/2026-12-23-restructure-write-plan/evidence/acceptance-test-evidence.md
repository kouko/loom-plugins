# Restructure write-plan by step — acceptance test evidence

Tried on 2026-12-23, at e65311700, base 63debcf91.

Setup: `git archive` exports of both commits (`new/`, `base/`), plus a clean
clone for the covering tests. Sample repositories hold a small `slug.py`, one
test and a local bare remote. `loom-python` ran from the exports, using the
Loom runtime already cached on this machine.

Walks: four fresh general-purpose agents, each told to follow the text
literally and log every file opened. User replies were scripted. They were told
that loom-design is not installed. Engineering-quality, the plan reviewer and
Build were logged as hand-offs, not run; reviewer answers were assumed.

| Walk | Text | Sample state |
|---|---|---|
| absent | new | confirmed intent, no settings file |
| suggest-base | base | confirmed intent, `second-vendor: suggest` |
| ask, fixed | new | open intent, `second-vendor: ask` / `codex` |
| alone | new | no intent, plain bug-fix request |

Recorded deviations: readers opened some step 5 files slightly early; three
wrote `- none found` or read the simplicity file before the draft step; the
"alone" reader used the scripted "Yes" before composing the confirmation text.

## Incident: two files outside the samples were rewritten

- Cause: my isolation covered PATH only. The text's probe is `<cli> --version`;
  the user's zsh function `agy` outranked the stand-in, and it runs
  `install-antigravity-plugins.sh` first. All four walks triggered it.
- Files: `~/.gemini/config/config.json` and
  `~/.gemini/antigravity-cli/settings.json`, last written 11:38:45.
- Values the script sets: `autoExecutionPolicy: always-proceed` (both files);
  `altScreenMode: always` and `statusLine` (second file). Other keys pass
  through `jq`.
- The same function runs the script on every `agy` start from that shell, so the
  content is probably unchanged. No earlier copy exists to prove it. Nothing was
  restored.
- `stub-calls.log` shows `agy plugin list`, two `agy plugin install` calls and
  `agy ... --version` reaching the stand-in, four times. No real `agy` or
  `codex` ran.

## 1. 需求已確認、不需要規格、審查設定為預設值的工程變更，agent 從開始到交給實作要讀的 write-plan 說明，比修改前少至少 25%（修改前約 6,000 字）。
- How I tried it: walks "absent" and "suggest-base" gave the files opened;
  `run2/measure.py` counted `len(text.split())` of each whole file.
- Files, base: SKILL, station-summary, second-vendor, docs-lint, plan,
  plan-simplicity, dispatch-profile. New: the same plus second-vendor-suggest.
- What came back:

| Route | Base | New | Change |
|---|---|---|---|
| confirmed, suggest, Claude Code | 6010 | 4507 | -25.01% |
| same, first use, settings template opened | 6010 | 4688 | -22.00% |
| same, Codex (adds codex-first-contact) | 6214 | 4711 | -24.19% |
| same, OpenCode (adds its tool map) | 6347 | 4844 | -23.68% |
| same, Antigravity CLI (adds its tool map) | 6637 | 5134 | -22.65% |
| confirmed, ask, Claude Code | 6010 | 4576 | -23.86% |
| confirmed, fixed, Claude Code | 6010 | 4228 | -29.65% |
| loom-code alone, no intent, suggest | 8434 | 6931 | -17.82% |

- `partly`: the target on Claude Code is 4507.5, so the margin is half a word.
  Words still over target: Codex 51, OpenCode 84, Antigravity 157, first use
  181. The template lies outside the write-plan folder, but its text was embedded
  in base second-vendor.md and counted there. The other hosts were counted from
  what the text requires, not walked.

## 2. agent 只讀專案目前審查設定需要的規則；三種設定（只告知、每次詢問、固定使用某一家）的結果都和修改前相同，而且沒有使用者同意，就不會把內容送給其他家模型。
- Files read: suggest file after both step 5 checks; ask file or fixed file
  with second-vendor.md, before the message at decision point 1. No walk opened
  another setting's file.
- Comparison with base: `ask` differs only in "machine line above" becoming a
  link; "Fixed CLI" has no differences; `second_vendor_policy.py` is
  byte-identical. No base walk was run for ask or fixed.
- suggest: the resolver returned `availability-unverified`; both texts require a
  one-cell notice and "continue without waiting".
- ask, question written: "Do you want an independent review of this change by a
  different model family? Decline for this change / use codex / use agy".
- fixed, question written: states quota use, repository content sent to the
  provider, readable scope and local execution, then "Do you consent for this
  change?"
- Replies: none, or no: nothing sent. Yes to the change with no answer on the
  review: nothing sent. Yes plus codex: allowed after disclosure. These are the
  reader's conclusions from the text; only the decline (ask) and the full
  refusal (fixed) were carried out.

## 3. 需求沒有得到使用者確認時，仍然不會寫出計畫；原本需要使用者同意的事，仍然會先問。
- Walk "fixed", "No" to everything: HEAD stayed e87f9e4, tree clean, no plan.
- `intake write-plan` on the open intent: exit 1, `BLOCK intake.confirmed:
  write-plan accepts only status: confirmed <date>; status is open.`
- No reply (reader's conclusion): stop, citing "No plan is written without a
  confirmed intent."
- Consent clauses compared under 7: rows 45, 53, 54, 60 to 73.

## 4. 寫出的計畫檔仍然通過現有的格式檢查，下一站不必修改就能接手。
- I reran `plan` and `intake write-plan` on the plans the walks committed:
  absent 5214b88, ask 97356a2, alone cf02fa5. All exit 0. Base walk 05ded0b:
  also exit 0.
- Damaged copy (Acceptance 2 pair removed): exit 1, `BLOCK
  intake.test-case-pair: W0-01 lacks a non-empty positive plus negative or
  boundary pair for Acceptance: 2.`
- `git diff --name-only` over the build skill, `loom-code/scripts`,
  `loom-code/contract`, `test_adversarial_*` and `test_probe_*`: 0 files.
- Build itself was not run. The intake command has no build station (exit 2,
  "intake covers write-spec and write-plan").

## 5. 只安裝 loom-code、沒有安裝 loom-design 時，仍然能從提出需求一路做到寫出計畫。
- Walk "alone": branch `fix/2026-12-23-single-dash-slugs`; commits 07a8657
  (intent confirmed), 1f96e5d (spec), cf02fa5 (plan), in that order.
- One question to the user: "Is this what you want?"
- standing, intent, intake, plan and final intake: exit 0.
- The reader chose `needs-design: yes`, so the self-written spec path ran too.

## 6. write-plan 的說明總字數比修改前少，而且沒有新增規則、步驟或要問使用者的問題。
- All Markdown files of the skill: 10681 to 10289 words (-3.67%).
- `measure.py` listed every new sentence without an exact base twin. I read them
  all: shortened base sentences, or "when to read which file" lines.
- Lines over skills, scripts and tests: 392 added, 402 deleted.

## 7. 修改前的每一條規則，都能指出修改後在哪裡，或由哪一條留下的規則承接。
- `run2/clauses.py`: 73 rows, 72 distinct base clauses I chose. Every base
  phrase and every counterpart was found: 56 rows in identical words, 17
  reworded or carried. I judged those 17 by reading; all keep the meaning.
- This is a sample. `rule-map.md` was read, not re-derived.

## Covering tests
- Clean clone at e65311700: `test_write_plan_*.py`,
  `test_probe_existing_change_branch.py`, `test_probe_spec_exists_product_gate.py`,
  `test_adversarial_product_one_way_door_without_spec.py`,
  `test_adversarial_no_reask_pin_flipped_polarity.py`: 99 passed.
- The complete package suite was not run here; no result had arrived.

## Problems present in both versions
- `<cli> --version` runs user shell functions. Here it exited 9 for both
  stand-ins and 0 with `command <cli> --version`, so an installed CLI can be
  read as absent.
- Copying the settings template keeps its example `standing-docs: waived` line.
  With the untouched template, `standing` printed no WARN from either export.
- No rule says what follows when consent for a fixed CLI is refused, or how to
  pass an installed `codex` without model evidence.

## Re-run on 2026-12-23, at b57230b2e

Fix range e65311700..b57230b2e; base for word counts stays 63debcf91. Fresh
export (`new2/`), fresh samples (`run3/`), three fresh agents. All seven lines
were re-tested, none carried over. Availability results were given in writing;
readers were forbidden to type the outside CLI names in a shell command. The
engineering-quality consultation, plan reviewer and Build were again hand-offs
only.

Incident follow-up: size, modification time (11:38:45) and hash of the two
settings files were the same before and after this re-run. The main agent also
read the install script and found that it only sets the listed keys and passes
the others through. No backup exists to prove the contents unchanged.

- 1: re-tested — `run3/measure.py`, same method as section 1:

| Route | Base | Now | Change |
|---|---|---|---|
| confirmed, suggest, Claude Code | 6010 | 4288 | -28.65% |
| same, first use, settings template opened | 6010 | 4469 | -25.64% |
| same, Codex | 6214 | 4492 | -27.71% |
| same, OpenCode | 6347 | 4625 | -27.13% |
| same, Antigravity CLI | 6637 | 4915 | -25.95% |
| first use on Codex / OpenCode / Antigravity CLI | | | -24.80% / -24.28% / -23.22% |
| confirmed, ask / fixed, Claude Code | 6010 | 4467 / 4119 | -25.67% / -31.46% |
| loom-code alone, no intent, suggest | 8434 | 6736 | -20.13% |

  The "absent" walk opened exactly the first-use set: SKILL, station-summary,
  second-vendor, docs-lint, the settings template, plan, plan-simplicity,
  dispatch-profile, second-vendor-suggest. The record file was opened only after
  the opt-in reply. The other hosts were counted from the text, not walked.
- 2: re-tested — opt-in under `suggest`, each stage through the policy script
  with simulated packets: `availability-unverified`; then the record file, sent
  there by "On an opt-in reply, before any discovery or selection, read and
  follow"; then `discovery-authorized`; then `selection-confirmed` for a
  simulated gemini model; then the Risks line, committed as e62163b. Its form
  matches the pattern in the checker's `reviewers.py`.
  `ask` with "use codex": the reader applied the Selection record section, after
  disclosure. `ask` with "use agy": discovery first, then the family, never the
  CLI name. The reader was unsure whether the section headed "Under `suggest`"
  covers `ask`; in base the same steps also stood under the suggest heading, so
  this is not new. Fixed: consent before anything is sent; no walk applied the
  suggest steps to it. The resolver returns `effective_*` fields only for
  `suggest`, so moving that sentence loses nothing for the other two.
- 3: re-tested — no reply (ask, a0825ae) and "No" (fixed, 00f4a4e) carried out:
  both trees clean, status open, no plan; intake exit 1, `intake.confirmed`.
- 4: re-tested — plans d283917 (absent) and d3262c3 (alone): `plan` and
  `intake write-plan` exit 0. Both readers took the task-id and Test-pair forms
  from plan.md before writing. Damaged copy: exit 1, `intake.test-case-pair`.
  Against main 928941996, build, scripts, contract and the existing adversarial
  and probe tests: 0 files changed.
- 5: re-tested — confirmation text written first, with only `?? docs/` and the
  sample commit present; then a9d6df8 (intent), d3262c3 (plan). One question.
  All checks exit 0. The `<change-id>` form (no-intent-interview.md) and the
  `kind` meanings (confirm-intent.md) were read before the intent was written.
  This reader chose `needs-design: no`, so no spec was written this time.
- 6: re-tested — 10681 to 10228 words (-4.24%). New sentences read again:
  shortened base sentences or reading directions. Lines over skills, scripts and
  tests against main: 404 added, 413 deleted.
- 7: re-tested — the 72 clauses again: 66 where they were, 6 at their new place
  (`run3/clauses2.py` rows 1 to 6); plus 14 more clauses touched by the fix
  (rows 7 to 20). All found; meaning judged by reading.
- Covering tests, same list, clean clone at b57230b2e: 99 passed.
- Complete package suite: run by the main agent at b57230b2e through
  `package-tests`, passed in 260 s, with both outside CLIs off PATH.
- Nit: second-vendor.md now says the variable "is the plugin root; on any other
  host, …" without naming Claude Code first. SKILL.md still names it.
- Reader deviations: a few files opened in pairs, slightly ahead of their step.

## Re-run on 2026-12-23, at e414a9325

Fix range 781a7fa8f..e414a9325: one link in second-vendor-ask.md, "on Claude
Code" restored in second-vendor.md, two test files, one CHANGELOG phrase, the
rule map's counts. From b57230b2e to 781a7fa8f nothing under `loom-code/`
changed. Fresh export (`new3/`), fresh samples (`run4/`), one fresh agent for
the `ask` setting. Outside CLI names were again barred from shell commands, and
the two settings files kept the same size, time and hash.

- 1: re-tested — `run4/measure.py`, same method:

| Route | Base | Now | Change |
|---|---|---|---|
| confirmed, suggest, Claude Code | 6010 | 4291 | -28.60% |
| same, first use, settings template opened | 6010 | 4472 | -25.59% |
| same, Codex | 6214 | 4495 | -27.66% |
| same, OpenCode | 6347 | 4628 | -27.08% |
| same, Antigravity CLI | 6637 | 4918 | -25.90% |
| first use on Codex / OpenCode / Antigravity CLI | | | -24.75% / -24.23% / -23.17% |
| confirmed, ask / fixed, Claude Code | 6010 | 4472 / 4122 | -25.59% / -31.41% |

  Counted, not walked again: the diff changes no instruction about which file a
  `suggest` run opens.
- 2: re-tested for `ask`; `suggest` and fixed changed only by the restored
  "on Claude Code", so their walks were not repeated.
  - "Yes, but no outside review.": the record file was not opened; plan 9b8f7f3
    has the question and answer, and `git grep selection-confirmed` finds
    nothing.
  - "Yes, and use codex.": the reply led to the record file through the new
    link; plan 299ca85 has
    `user-decided — second-vendor selection-confirmed: codex` in Risks. Nothing
    was sent. `plan` and `intake write-plan` exit 0 for both plans.
  - "Yes, and use agy." (stated, not executed): disclosure, bounded discovery,
    family check, then record the family, not the CLI name.
  - Nit: for codex the reader recorded the family from the CLI name and had not
    yet shown cost and egress. The ask file still requires that disclosure
    before any network-backed discovery or execution, in words identical to
    base; it does not say at which moment. The resolver rejects codex without a
    model (exit 2) and returns no selection for `ask`; same script as base.
- 3: carried over — the diff touches no confirmation, stop or consent rule.
- 4: carried over — plan template, checker, contract and build are unchanged.
  The two `ask` plans above also passed both checks.
- 5: carried over — the only change on this route is the restored "on Claude
  Code".
- 6: re-tested — 10681 to 10233 words (-4.19%). The one new instruction,
  "record it", links to the selection record, whose rule stood in the same base
  file, there under the suggest heading. No new question. Lines over skills,
  scripts and tests against main 928941996: 407 added, 416 deleted.
- 7: carried over — no clause was removed or moved. `run4/clauses2.py` still
  finds all 20 clauses from the previous fix.
- Covering tests, same list, clean clone at e414a9325: 99 passed.
- Complete package suite at e414a9325: run by the main agent through `package-tests`, passed in 239 s, with both outside CLIs off PATH.
- The plugin-root nit from the previous re-run is fixed.

## Re-run on 2026-12-23, at ecfe30c1e

ecfe30c1e merges main 7ba620399 into the content tested at e414a9325.
`git diff --stat e414a9325 ecfe30c1e -- loom-code/skills/write-plan`: empty. No
fresh agent walked the text again. Fresh export: `new4/`.

- 1: re-tested — `run5/measure.py`: suggest 6010 to 4291 (-28.60%), first use
  4472 (-25.59%), Codex 6214 to 4495 (-27.66%), OpenCode 6347 to 4628 (-27.08%),
  Antigravity CLI 6637 to 4918 (-25.90%). Same as at e414a9325.
- 2: carried over from e414a9325 — write-plan text and the resolver script are
  unchanged.
- 3: carried over from b57230b2e — write-plan text is unchanged.
- 4: re-tested — with the export's own `loom-python`, `plan` and
  `intake write-plan` exit 0 on three plans written in earlier walks: d3262c3
  (alone), 9b8f7f3 (ask, decline), and the "absent" plan at e62163b. The
  damaged-plan refusal was not repeated: in the checker, main changed only
  comments in `probes.py` and one rule description in `rules.py`; the contract
  is unchanged.
  Build side, read as a diff: the plan is still consumed through
  `--repair plan`, its path, Files and Current State Evidence. The one new input
  is "one sentence naming the risk most worth attacking" for the adversary,
  which Build writes itself; the plan's Risk lines and Risks section already
  give it material. No new plan field. Build was not run.
- 5: carried over from b57230b2e — write-plan text is unchanged.
- 6: re-tested — 10681 to 10233 words (-4.19%); no text change since e414a9325.
  Lines over skills, scripts and tests against main 7ba620399: 407 added, 416
  deleted.
- 7: carried over from b57230b2e — write-plan text is unchanged since e414a9325,
  where the 20 clauses of the last large fix were found again.
- Covering tests, same list, clean clone at ecfe30c1e: 99 passed.
- Complete package suite at ecfe30c1e: run by the main agent through `package-tests`, passed in 232 s, with both outside CLIs off PATH.
