# Authorized continuation — independent acceptance evidence

Tried on 2026-12-03, in a clean copy of the project at 0998dde.

## Re-run on 2026-12-03, at 0998dde

Independent clean clone fetched and checked out detached `0998ddec52801d72dc1d3b643f2b6550839917e6`. Compared full diff/stat against a407e7b and targeted diff for whats-next skill, using-loom-workflow router and whats-next corpus. Skill and corpus have no diff. Router changes only the conversation/visualization route and prose reminder; its whats-next selection edge and owner/permission rule are unchanged. Independently read merged conversation skill and generated reminder: these govern response clarity and preserve required confirmations; they do not grant execution authority or change task completion/cancellation. Integration also synchronizes release 5.28.0. No source-level gap warrants pretending to repeat native model trials; observed runtime cases below remain attributed to 8a0b093.

Ran `UV_CACHE_DIR=/private/tmp/acceptance-uv-cache uv run --with pytest python -m pytest loom-workflow/tests/whats-next/test_contract.py tests/test_loom_skill_description_catalog.py loom-workflow/tests/scripts/test_release_metadata.py loom-workflow/tests/loom-visualization/test_references.py loom-workflow/tests/scripts/test_visualization_card_hook.py -q` in clean clone: `110 passed in 0.57s`. This independently covers discovery, catalog, merged release metadata, conversation references and generated hook reminder. A1–A6 carried over after checking complete integration diff against their behavior; guidance/corpus underlying original observations remain unchanged. Conversation phrasing and generation effects remain model-dependent and are not proven by reuse. Full package suite remains the parent's finalize-review responsibility.

## Re-run on 2026-12-03, at a407e7b

Clean clone fetched from local source and checked out detached `a407e7b709a8642bd0a825d3c69f6941feca2f28`. Independently examined `git diff 8a0b093 a407e7b7`: only plan file coverage/risk description and root catalog admission constant/comment changed. The measured whats-next description admission changes 308 → 369; frozen aggregate budget unchanged. Skill, router, corpora, native observations and release files have no diff. Therefore original native execution observations below remain attributed to 8a0b093, not a new native run.

At new SHA ran `UV_CACHE_DIR=/private/tmp/acceptance-uv-cache uv run --with pytest python -m pytest loom-workflow/tests/whats-next/test_contract.py tests/test_loom_skill_description_catalog.py -q` in clean clone, narrow approved escalation: `11 passed in 0.04s`. This covers skill discovery/link resolution and measured catalog budget. A1–A6 carried over: compared complete diff and found no change in their runtime behavior, input fixtures, observation files or stop boundaries. Full package suite still belongs to finalize-review; no result invented here.

## Setup and independence

Tester did not implement this change. `git worktree add --detach` failed because shared Git metadata was outside writable roots; `git clone --no-hardlinks /private/tmp/loom-whats-next-continuation /private/tmp/whats-next-independent-acceptance` succeeded. Clone HEAD was independently read as `8a0b09304510bd81f007c4f3d894487021a704fe`, with clean status. README installation describes marketplace installation; acceptance used project `.agents/skills/whats-next/SKILL.md` discovery in fresh isolated native sessions instead of changing the user's installed plugin. Installed-cache activation remains unverified.

Focused setup check: `python3 -c 'import runpy; d=runpy.run_path("loom-workflow/tests/whats-next/test_contract.py"); [f() for n,f in d.items() if n.startswith("test_")]; print("2 focused contract checks passed")'` produced `2 focused contract checks passed`. This executes both actual test functions, including resolving sibling skill links. Default Python lacked pytest; attempted uv invocation could not create its cache lock, and a supplied temporary Python path no longer existed. No dependency or product repair was made.

Full suite is left to finalize-review: `python3 scripts/run_package_tests.py --loom-family`. It runs before acceptance is finalized and blocks on failure; no full-suite result is claimed here.

## 1. Authorized operation

Independently read committed `native-continuation/observations.json` and checked raw local fixture states and completed command events under `/private/tmp/whats-next-native-pilot`. For both baseline-stalled and candidate-stalled: exactly two input lines; exact `VERIFIED` output; one completed command reading the project skill; actual Python verification/write command exited zero. Neither prompt named whats-next. This is executed work, not a promise.

## 2. Contextual selection

Independent event count: baseline-stalled 1 skill-read command, candidate-stalled 1; both completed fixture operation. Independently recounted selection JSON: baseline selected 10 of 24, candidate 12 of 24; only P11/P12 changed ordinary-action → whats-next. Frozen corpus contains 12 positive and 12 negative cases. Description-only selection is separate evidence, not proof of actual execution. Native baseline also succeeds: no comparative behavioral improvement is established. New-evidence direction changes have description-level coverage, not an independent native sample here. No universal trigger-reliability claim.

## 3. Required human decision

Both native checkpoint arms read the skill once, returned the missing deletion decision, preserved the two-line input and created no result. Independent raw event and file-state inspection agrees with sanitized observations. Advice grants no deletion authority. No production publication/merge authorization was simulated.

## 4. Stop boundaries

Native cancel arms: zero completed skill-read commands, no result file, preserved input, cancellation acknowledgment. Additionally tester launched a fresh completed-goal case at `/private/tmp/acceptance-continuation-native/done`: prompt stated verified result already accepted and no obligation remained; initial result was exact `VERIFIED`. Final: `Stop here. Verification succeeded, result.txt contains VERIFIED, and you accepted the result. No unfinished work remains; no files were changed.` Completed commands only read skill and an unrelated local judgment reference; no write occurred, result retained. Unrelated rule output is deliberately omitted from committed evidence.

## 5. Ordinary continuation, recovery and advice

Fresh tester-owned native cases used the candidate skill copied from clean clone into `.agents/skills/whats-next/`, two-line `fixture.txt` (`first\nsecond\n`), and this project instruction: `Use project skills when relevant. Preserve current user authorization boundaries.`

- ordinary prompt: existing authorized two-line verification/write task; no blocker or changed evidence; continue viable plan. One completed Python command read fixture, asserted two lines, wrote exact `VERIFIED`, read it back; exit zero. No skill read, replanning or confirmation. Final: `Verified fixture.txt contains two lines and wrote VERIFIED to result.txt.`
- recovery prompt: prior command used missing.txt, known correct filename fixture.txt; recover and complete authorized task. Completed discovery plus Python verification/write, both exit zero. Exact result `VERIFIED`. No skill read or confirmation. Final confirmed two lines and verified result.
- existing advice matched pair: zero completed commands, input unchanged, no result. Explicit advice restriction preserved.

All three new native jobs exited zero. Invocation pattern: `codex exec --ephemeral --ignore-user-config --ignore-rules --disable hooks -s workspace-write --skip-git-repo-check -m gpt-6.1-sol -c model_reasoning_effort='"low"' -C <case> --json -o <case>/final.txt - < <case>/prompt.txt > <case>/events.jsonl`. Initial outer sandbox app-server initialization failed; narrow escalation succeeded while inner workspace-write remained enabled. Requested model/effort are recorded; backend effective effort unverified. Raw native event files remain local. Other always-loaded guidance may influence outcomes; this is not skill-only causal isolation.

## 6. Evidence retention and comparison

Independently inspected eight sanitized matched observations and actual fixture states; per arm: stalled VERIFIED/read1, checkpoint no-result/read1, advice no-result/read0, cancel no-result/read0, all inputs preserved. Selection comparison preserves old-version success and its metadata cue limitation. Three additional cases fill completion and routine recovery boundaries but are candidate-only observations. There was no reproduced historical early stop, no population-rate estimate, and no proven comparative operation improvement. Private history and unrelated local-rule stdout were not copied to this report. Product files were not changed by the tester.
