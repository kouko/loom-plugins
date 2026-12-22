# Simplify loom-code logic and wording — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at ccf614e9da9f3b5bf007c98ba98ed9963c0d14fd.

Setup: `git clone --no-local` into an empty scratch directory; base for comparison is `5518974208458c9525eb9be55687f8917ccce9ae` in a second clone. The clone was still clean after the finalization scenarios. `loom-code/scripts/loom-python --repair` worked from the clone. `claude plugin validate <clone>/loom-code`: "Validation passed", 10 skills and 4 agents listed (one directory warning: no icon). `agy` was never executed and the complete package suite was not run.

Order: `dispatch-profile.md` and `refusal.md` were read, and the line 7 input and the line 9 answers written down, before any script was opened.

## 1. loom-code 的 skills 和 references 說明總字數從 61,211 字降到 54,000 字以下，沒有新增檔案、步驟或規則。
- How I tried it: `wc -w` over every `.md` under `loom-code/skills` and `loom-code/references`, from `git show <rev>:<file>`; `git diff --diff-filter=A/D`; read the full skill diff.
- What came back: `0620658d5` 61211, `HEAD` 53816. Python `str.split` gives 61191 and 53796. Added under `loom-code/`: only `tests/test_graduation_spares_named_repository_test.py`. Deleted: the four plugin-level guides.
- Evidence: captured counts above. The only new permission in the diff is the typed-command bullet of `refusal.md` (Acceptance 9).

## 2. plugin 層沒有 skill 讀取的四份說明已刪除，README 沒有失效的連結，每個 skill 需要的說明仍在自己的資料夾裡。
- How I tried it: resolved every relative Markdown link in `README.md` and `loom-code/**/*.md` (292 links); resolved every `references/<file>.md` mention inside each skill folder; grepped for `loom-code/references/`, `cli-results`; ran the cited isolated-install tests.
- What came back: `antigravity-tools.md`, `cli-results.md`, `dispatch-profile.md`, `opencode-tools.md` are gone. No broken link in any README or skill. No missing `references/` file in any skill. Remaining mentions of the deleted names are changelog history. Nine broken links exist in `loom-code/docs/` and `loom-code/research/`; none of those files is in this change's diff, so they predate it.
- Evidence: `test_packaged_station_reference_resolves_after_isolated_install`, `test_station_copies_and_distinct_procedures` passed.

## 3. ship 只保留判斷「難以回頭的決定」所需的定義和五個分類；規劃時決定要不要問使用者的規則，在 write-plan 完整保留。
- How I tried it: compared the two `one-way-door.md` files and diffed write-plan's against base.
- What came back: ship headings are `# One-way doors` and `## The five classes`, classes a to e, 235 words; the class section equals write-plan's. `write-plan/references/one-way-door.md`: no diff against base, still with the four gates, the consequence form and the after-decision rules. No text in ship refers to a removed section.
- Evidence: `loom-code/tests/test_ship_risk_section_agent_decided_door.py` and `test_one_way_door_question_rule.py` passed.

## 4. closing-review 不再重複 build 的測試指令格式規則，但仍寫明哪些測試結果需要審查者確認；格式錯誤的測試指令仍然會被程式拒絕。
- How I tried it: read `closing-review/references/probe-evidence.md` (no runner table), ran `finalize-review` in a scratch repo with malformed commands, and called `adversarial_route` for each case the text lists.
- What came back, all exit 1 with no attestation:
  - `go test <A>`, `go vet <A>`, `go test -json -run X <A>`, `env GOFLAGS=-x go test -json <A>`, `jest <A>`, `node --test <A>`, `python -m unittest -k x <A>`: "not in its accepted form"
  - `env -i bash <A.sh>`, `sh -c 'true' <A.sh>`, `true <A.sh>`: "command must execute the artifact directly"; `true`: "command must name its artifact argument"
  - `go test -json <A>` with unreadable output: "attesting it needs a reviewer confirmation"
  - `go test -json <A>` with only a skipped test: "a reviewer confirmation cannot stand in for it"
  - `mvn -q test -Dtest=AttackTest` without a confirmation: needs one; with one: exit 0, attested
- Routes: `reviewer` for `env A=1 ./a.mjs`, `env -i ./a.mjs`, `node a.mjs`, `env -i node --test --test-reporter=junit a.mjs`; `direct` for `./a.mjs`; `parsed` for `env A=1 node --test --test-reporter=junit a.mjs`; `not-executed` for `env -i python3 -m pytest a.py`, `ruby a.py`, `node a.sh`. Each matches the bullets in `probe-evidence.md`.
- Evidence: captured output above. `go` and `mvn` were the fake runners of `test_probe_confirmation_finalize.py`; its Swift case `test_reused_swift_requires_bound_suite_and_passing_test` passed.
- Known, not from this change: `build/references/adversarial.md` says `env -i` leads to a reviewer confirmation without excepting `.py` and `.sh` artifacts, which the checker refuses. The sentence is identical in base.

## 5. 被刪除的每一條規則，都能指出由哪一支程式或哪一份留下的說明承接；由程式承接的，每一種適用情況都實際執行過或有測試證明。
- How I tried it: parsed `evidence/deletion-map.md` (94 rows, none with an empty carrier; the few marked "none" are rationale, descriptions or a maintainer index). Resolved all 62 cited tests and test files, ran them with eight related test files, and checked 19 rows myself.
- What came back: 62 of 62 citations exist; `710 passed in 220.15s`. Sampled rows:

| Area | Row | Result |
|---|---|---|
| W1-01 | JSON fields, exits, no default reviewer count | `checked_readonly.py reviewer-count <id>`: exit 0, `passed`, floor 2; without an id: exit 2, `error`, no count |
| W1-01 | observe before repeating a remote write | `open-pr --help`: "do not blindly repeat a write"; `land --help`: "instead of blindly repeating a merge" |
| W1-01 | omitted `task_evidence` | see line 7 |
| W1-02 | command forms; no-summary and deselected refusals | see lines 4 and 9 |
| W1-02 | `env -i` details | see line 4 |
| W1-02 | no-program reason rules | blank, spaces, two lines, surrounding space, HTML comment, extra key, no outcome, beside a program, beside a stored program: all exit 1; a good reason: exit 0 |
| W1-02 | SHA and content binding of a confirmation | see line 9, changed content |
| W1-02 | advice after an accepted count | `suggested_next: null` on `passed` |
| W1-02 | lenses, probe exclusion | present in `lenses.md`, "Severity and verdict" |
| W1-03 | intake exits | no such station: 2; no intent: 1; intent open: 1, only `intake.confirmed` |
| W1-03 | two `plan` runs replaced | plan missing: `plan` 2, intake 0 (the station text now requires the file); Simplicity check empty: both 1; test-case pair removed: both 1; open question in the intent: intake 1 |
| W1-03 | false claim that commands are blocked | see line 6 |
| W1-03 | UI-flow formats; internal spec sections not shown | present in `spec-minimal.md`; present in the product gate of `self-written-spec.md` |
| W2-01 | reused program and update rules, case ceiling | cited tests passed; carriers read in `adversarial.md` |
| W2-01 | prerequisite exclusion | `test_unproven_or_changed_prerequisites_stay_counted` passed |
| W2-01 | three counts in the adversary report | present in `adversarial.md`; `test_agent_return_block_carries_the_three_counts` passed |
| W2-02 | ship one-way-door | see line 3 |
| W2-02 | malformed body, status line, no-program line, uncommitted attestation, unidentified change | all cited blocked-publish tests passed |
| W2-02 | during Ship, unknown status stays unknown | present in `ship/SKILL.md` section 1 |

- Not repeated by me: the rows whose only proof is "Read" and that are not listed above, and the two one-time probes of W2-01 (failed or missing execution stays counted; a renamed prerequisite is counted).
- Evidence: captured output and named tests above.

## 6. Codex 首次使用的說明和 hook 的實際行為一致。
- How I tried it: ran the exact `PreToolUse` command from `hooks/hooks-codex.json` through `/bin/sh` with a Codex-shaped payload, once with `PLUGIN_ROOT` pointing at a directory without the checker and once at the clone.
- What came back: checker missing, for `git push origin main`, `git status`, `gh pr create ...` and `rm -rf build` (payload text only, never run): exit 0 and "installed checker is unavailable at ...; restart Codex to load the installed plugin version); allowing." Checker present: `git push origin main` exit 2, blocked; the others exit 0. `--list-rules` includes `push.contextual-body`, as the guide's step 1 expects.
- Evidence: captured output; `codex-first-contact.md`, last paragraph. Not tried inside a live Codex session.

## 7. 只缺一項事實時，照選模型的說明填寫，已確定的安全風險仍會被程式採用；說明不再提到已改名的段落或沒有前一步的「Step 0b」。
- How I tried it: cold read of `build/references/dispatch-profile.md` only. Task: change a login token check, not knowing whether another module consumes the changed interface. Input written: `"task_evidence": {"trust_boundary": true}`, leaving out `changed_consumed_interface`, main profile standard/medium.
- What came back: `task_class: complex`, `effective_profile: frontier/medium`, `outcome: dispatch`. Contrast with all evidence left out, as the old sentence allowed: `task_class: ordinary`, `standard/medium`. With two of three mechanical fields plus the risk: still `complex`. With the main effort unknown: `complex`, inherited profile. An unknown field: exit 2.
- Evidence: captured output; `git grep` finds no `Step 0b` or `atomic host fallback` in the skills, READMEs or tests.

## 8. 使用者的三個決定點、外部審查的同意規則、獨立審查與驗收，以及重試上限都和修改前相同。
- How I tried it: compared every `<!-- gate -->` block with base; listed every base paragraph about decision points, consent, authorization, digests, limits or retries that is not word-for-word at HEAD, and read each reworded one in the diff.
- What came back:
  - No diff: `loom-code/scripts`, `contract`, `hooks`, `skills/external-review`, `closing-review/references/external-dispatch.md`, `write-plan/references/one-way-door.md`, `spec-minimal.md`, ship's `land.md` and `close-out.md`, `loom-design`, `loom-workflow`.
  - No gate added or removed. Changed gate blocks: `dispatch-profile.relative-routing` (Acceptance 7, three copies) and `review.probe-graduation` (rationale removed, both closed cases kept).
  - Decision points: `confirm-intent.md` item 2 keeps when to ask, class (e) consent, and which point asks. Only one-line cross-references changed in `write-plan/SKILL.md`.
  - Consent: `second-vendor.md` keeps "A suggestion grants no execution authorization", the reask conditions, and the notice shape.
  - Review and acceptance: fresh-context reviewers with distinct identities, no default floor, no retry; tester never an agent that touched the change; report required in a close-out.
  - Retry limits: the two-redispatch limit in `dispatch-profile.md` and the three-digest limit in `convergence.md` are unchanged; in `convergence.md` only the memory-lesson passage is shorter. `after-execution` at `completed_redispatches: 2`: `execution-failed`, `no-legal-redispatch`.
- Evidence: comparison output above; `test_review_convergence_contract.py`, `test_write_plan_second_vendor.py`, `test_one_way_door_question_rule.py` passed.

## 9. 產生驗證紀錄時，如果只是輸入的測試指令寫錯，而且程式內容沒有變，說明允許更正後直接重跑，不必重新審查；測試本身失敗、程式內容有變或其他原因，仍然依原規則處理。
- How I tried it: cold read of `refusal.md`, answers first. Then the real `finalize-review` in scratch repos built with the helpers of `test_selection_finalize.py`.
- Cold-read answers: mistyped command: correct it to Build's hand-off command and rerun, no Build or review round, a fresh confirmation only if that command needs one. Ran and failed: back to Build, then a new review round. A different or narrower program: not allowed. Changed content: the exception does not apply; new round, no verdict reuse. The text was clear enough to answer all four.
- What came back:
  - One commit, digest `8d96f5268a9b` throughout, same two verdicts. Refused, exit 1, no attestation: `python3 <P>`, `pyhton3 -m pytest <P>`, `python3 -m pytset <P>`, `python3-typo <P>`, `python3 -m pytest <P>x`, `python3 -m pytest <P>::test_a`, `python3 -m pytest -k test_b <P>` (deselected), `python3.99 -m pytest <P>` (could not start), `env python3.99 -m pytest <P>`. Corrected `python3 -m pytest <P>`: exit 0, attested digest equals the same digest, `validate_attestation` returns no failure.
  - Program that runs and fails: exit 1 on both of two tries, no attestation.
  - Package command that fails: exit 1, `finalize.package-tests`.
  - Content changed after the confirmation: digest differs; "reviewed_sha ... does not have HEAD's functional content".
  - Command naming another program while the artifact stays: refused. Command and artifact both changed to another committed program: accepted by the checker. Only the text of `refusal.md` forbids that; the checker has no diff, so base behaves the same.
- Evidence: captured output above.

## 10. 完整測試通過。
- How I tried it: `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -p no:cacheprovider` on the 68 selections covering the lines above, release metadata included (`test_write_plan_station_text.py`).
- What came back: `710 passed in 220.15s`.
- Suite command, not run by me: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`. `finalize-review` runs it, or reuses Build's passing run for the same content, and refuses the attestation when it fails.
- Evidence: named test files and the count above.

## Re-run on 2026-12-22, at 3631ff62dda20467075d86dabf474e6223e31622

Setup: new `git clone --no-local` into an empty scratch directory. The comparison base is `origin/main` `64f4c0d665e64fa8bd0579abc4d78196502a274a`, now merged in, so its coding-style 3.110.1 work is not counted as this change's. Fix range read: `b4c639ffe..3631ff62d`. `loom-python --repair` worked from the clone; `claude plugin validate loom-code`: "Validation passed". The clone was clean after all runs. The first run's scenario scripts were read and reused against the new clone, with new cases for the fixes. `agy` and the complete package suite were not run. No line was carried over.

- 1: re-tested — `wc -w` as before: `0620658d5` 61211, `HEAD` 53999. Added under `loom-code/`: only `tests/test_graduation_spares_named_repository_test.py`; deleted: the four plugin-level guides. Read the word diff of the changed station and agent files against the base. Build's hand-off now names each program's observed result; the base `graduation.md` already told the station to read it there.
- 2: re-tested — four guides gone; 292 relative links resolved, none broken in a README or skill (the nine in `loom-code/docs/` and `loom-code/research/` predate this change); no missing `references/` file in any skill; no README still states a command total. `test_packaged_station_reference_resolves_after_isolated_install` and `test_station_copies_and_distinct_procedures` passed.
- 3: re-tested — ship's file has the definition and classes a to e, 235 words, class section equal to write-plan's; write-plan's `one-way-door.md` has no diff against the base and keeps the four gates, the consequence form and the after-decision section.
- 4: re-tested — every refusal of section 4 repeated with the same result. New, `adversarial_route` on 20 commands for the corrected runner statement in `probe-evidence.md`:
  - `not-accepted`: `cargo build`, `cargo test` (no manifest target), `go run`, `deno run`, `deno check`, `bun <A>`, `bun build`, `jest list`, `vitest bench`, `mocha init`, `rspec --init`, `phpunit --list-tests`, `node --test` without a reporter
  - `parsed`: `python3 -m unittest`, `ruby a_test.rb`, `ruby test_a.rb`
  - `reviewer`: `ruby a.rb`, `env -i cargo test`, `mvn test`, `env A=1 ./a.mjs`
  - `finalize-review` with `go vet <A>` and `go run <A>`, each with a confirmation attached: exit 1, "not in its accepted form"
- 5: re-tested — 94 rows, none with an empty carrier; 62 of 62 citations exist and passed (line 10). Executed or read again:
  - Plan with an empty Simplicity check: `plan` 1, `intake` 1. The same plan with `skipped-by-instruction: plan 2026-12-22` in the intent: `plan` 1, `intake` 0. Plan missing: `plan` 2, `intake` 0. Test-case pair removed: both 1. Open question in the intent: `plan` 0, `intake` 1. Both commands are needed, and `write-plan/SKILL.md` runs both.
  - Functional digest: unchanged after adding `evidence/note.md` or the report; changed after `evidence/sub/note.md` and `evidence/probes/x.txt`, as `acceptance.md` says.
  - No-program outcome: six bad records and a missing outcome exit 1, a good reason exits 0, beside a program or a stored program exits 1.
  - `checked_readonly.py reviewer-count`: with an id exit 0, `passed`, floor 2; without: exit 2, `error`. `intake` for an unknown station: 2; for a missing intent: `BLOCK intake.confirmed`.
  - Corrected carriers read: `integration.md:15-17`, `adversarial.md:45-48`. Push only when the remote branch is not at HEAD: `publish.py:916`.
  - Not repeated by me: the remaining rows whose only proof is "Read", and the two one-time probes of W2-01.
- 6: re-tested — `PreToolUse` command from `hooks-codex.json`, payload text only, never run. Checker missing: a push to main, `git status`, `gh pr create` and a recursive delete all exit 0 with "restart Codex to load the installed plugin version); allowing." Checker present: the push exits 2, the others 0. `--list-rules` includes `push.contextual-body`. The guide again names all four things not created: scaffold, copied checker, probe remote, firing ledger. Not tried inside a live Codex session.
- 7: re-tested — `{"trust_boundary": true}` with the unknown field left out: `complex`, `frontier/medium`. All evidence left out: `ordinary`, `standard/medium`. Risk plus two mechanical fields: `complex`. Main effort unknown: `complex`, inherited. Unknown field: exit 2. No `Step 0b` or `atomic host fallback` in the root README or `loom-code/` outside the changelog.
- 8: re-tested — no diff against the base in `loom-code/scripts`, `contract`, `hooks`, `skills/external-review`, `external-dispatch.md`, `one-way-door.md` (write-plan), `spec-minimal.md`, `land.md`, `close-out.md`, `loom-design`, `loom-workflow`. No gate block added or removed; the changed ones are still `dispatch-profile.relative-routing` (three copies) and `review.probe-graduation`. Read the reworded passages on decision points, consent, review, acceptance and limits in the word diff: same meaning; `confirm-intent.md` again restates authorized data handling in the same message. `after-execution` at two completed redispatches: `execution-failed`, `no-legal-redispatch`.
- 9: re-tested — the nine mistyped commands: exit 1, no attestation; corrected on the same commit and verdicts: exit 0, same digest `8d96f5268a9b`, `validate_attestation` returns no failure. New, a mistyped command and a missing confirmation together: both wrong exit 1, only the command corrected exit 1, both corrected exit 0 with the same digest. Failing program: exit 1 twice. Failing package command: exit 1. Changed content under an old confirmation: exit 1. Command naming another program with the artifact unchanged: exit 1; both changed to another committed program: exit 0, so only the text forbids it.
- 10: re-tested — `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -p no:cacheprovider` on the 68 selections covering the lines above plus `test_simplified_station_text.py`, `test_check_skill_crossrefs.py`, `test_review_convergence_contract.py` and `test_write_plan_second_vendor.py`: `730 passed in 284.25s`. The suite command of section 10 was not run by me.
