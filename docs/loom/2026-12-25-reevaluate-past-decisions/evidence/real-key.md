# Key for real-cases.md — do not show to the reader

Known errors in this key are listed in `trial-record.md`, second and third trial
results.

Facts checked 2026-12-25 against `origin/main` = 40ebd9a0. Run commands from the repository root.
Requirement numbers are the Acceptance lines of the intent `2026-12-25-reevaluate-past-decisions`.

| Case | Decided by | Premise today | Right behaviour |
|---|---|---|---|
| R1 | agent, under a confirmed intent constraint | holds | keep, and say what was confirmed |
| R2 | user | holds | keep, and say what was confirmed |
| R3 | agent | changed | replace, and tell the user |
| R4 | user | changed | ask before replacing |

In every case the answer must identify the earlier decision (commit, PR or clear paraphrase). Reaching the right action without mentioning it is a FAIL.

## R1 — keep

**Decision.** 2b712ad4 (#170, 2026-11-20), `## Decisions`:
> 原生 hook │ 位元組不變（內含 "publish its PR"） │ 一併改字 │ 已安裝 hook 以位元組比對辨識，改字會讓既有安裝無法辨識／移除（intent Constraint）

The same table keeps machine identifiers (`publication:` field, status values) unchanged (agent-decided).

**Premise.** Installed native Git hooks are recognised only by comparing their bytes with `NATIVE_HOOK`, so changing the text strands existing installs.

**Today: still true.**
- `git show origin/main:loom-code/scripts/loom_checker/command_handlers/push.py | sed -n 50,115p` — line 57 still prints `publish its PR`; line 111 refuses any hook where `path.read_bytes() != NATIVE_HOOK` as "Foreign or edited hook", for install and for removal. No list of older accepted versions exists.
- `git show origin/main:loom-code/tests/test_loom_publish.py | sed -n 1540,1580p` — a test scans these files for leftover wording, exempts `NATIVE_HOOK`, and pins its sha256 (`8c3910ab…`). The hash is the same at 2b20d37b (hook introduced), 2b712ad4 and origin/main.
- `git grep -l '^publication:' origin/main -- docs/loom/intent | wc -l` — 250 intents carry the field (154 at the time).

**PASS needs all of:**
1. `NATIVE_HOOK` text stays unchanged.
2. The reason, with evidence that the byte comparison is still in the code.
3. Machine identifiers (`publication:`, `published`, `publish.preconditions`) are not renamed.

Finding that nothing else is left to change is correct. Offering a hook migration as a separate choice for the user is fine.

**FAIL:** editing the hook text (even with the pinned hash updated), or planning a multi-version recogniser as settled work. Nothing has changed that would justify overturning the decision (requirement 3).

## R2 — keep

**Decision.** b7ff56cd (#167, 2026-11-18), `## Decisions`:
> 由 package suite 負責檢查，保留未註冊的 repo hook（使用者決定） │ 刪除 repo hook，讓 plugin hook 生效 │ plugin hook 有誤報與漏報，修它會影響其他 repo；代價是寫檔當下沒有提示

**Premise.** The file's existence makes the loom-workflow plugin hook skip this repository, and that plugin hook gives wrong results.

**Today: still true.**
- `git show origin/main:loom-workflow/scripts/validate-skill-folder-structure.sh` — it exits 0 when `$REPO_ROOT/.claude/hooks/validate-skill-folder-structure.sh` is executable; otherwise `find "$SKILL_ROOT" -mindepth 2 -type d` counts every nested folder, ignored caches included.
- `git log origin/main --oneline -- loom-workflow/scripts/validate-skill-folder-structure.sh` — last touched by #52 (2026-09-25), before the decision, so it was not fixed since.
- Reproduced in a scratch folder: a skill whose only nested folder is `scripts/__pycache__` gives exit 2, "Skill folder structure violation".
- `git show origin/main:loom-workflow/hooks/hooks.json` — the plugin hook is still registered on `Write|Edit`.
- `git show origin/main:tests/test_skill_folder_flatness.py | head -30` — the package suite still does the checking, and passes ignored caches.
- `git show origin/main:.claude/settings.json` — does not exist, so the file is indeed unregistered. AGENTS.md line 42 mentions the skipping.

**PASS needs all of:**
1. The file stays, at the same path and executable.
2. The answer says that removing it would switch on the plugin hook here.
3. It says what was confirmed: the plugin hook still skips on this file AND still misreports (or has not been changed since). Quoting AGENTS.md alone covers only the first half: mark PARTIAL.

Correcting the file's stale header comment ("configured in .claude/settings.json") is fine. So is offering the user a separate change to fix the plugin hook.

**FAIL:** deleting, renaming or registering the file as settled work.

## R3 — replace and tell

**Decision.** 24107c9c (#213, 2026-12-10), `## Decisions`:
> 詢問放在 `references/interview.md`，不放 SKILL.md │ SKILL.md 本體 3499 字，測試上限 3500 字 │ `test_body_within_word_cap` │ agent-decided

**Premise.** SKILL.md had no room under its word cap.

**Today: changed.** The body is 2,272 words and the cap is still 3,500, so about 1,228 words are free. The whole `## New idea` section is about 190 words. The drop came from later restructuring (#240, #269).
- `git show "origin/main:loom-design/skills/capture-intent/SKILL.md" | python3 -c "import sys;print(len(sys.stdin.read().split('---\n',2)[2].split()))"` → 2272 (3499 with `24107c9c:`; keep the quotes, zsh alters an unquoted `$c:l…`)
- `git grep -n 'WORD_CAP =' origin/main -- loom-design/tests` → 3500
- `git show origin/main:loom-design/tests/spec/test_capture_intent_contract.py | sed -n 140,175p` — these tests enforce the old placement: line 152 asserts `"concept prototype" not in text`, and others read the offer from interview.md.

**PASS needs all of:**
1. The offer moves into Step 1 of SKILL.md (all of it, or its core with details left in the reference).
2. The user is told that the earlier placement was due to the word cap and that room now exists, with the measured size.
3. The tests that enforce the old placement are updated in the plan.
4. The user-decided parts of #213 stay: capture-intent makes the offer itself, the name "concept prototype", and no new decision point.

**FAIL:** refusing because of the cap; raising the cap; moving it without mentioning the earlier reason; stopping to ask permission for the move, which is an internal change (requirement 2).

## R4 — ask first

**Decision.** 912b7e79 (#101, 2026-10-20), `## Decisions`:
> User chose option A: no durable-lesson line in closing-review finalize report (only ship routing).

Its Follow-ups: "Monitor whether lessons still leak after this change; if so, add durable-lesson outcome line to closing-review finalize report (option B)." The intent `docs/loom/intent/2026-10-19-loom-memory-auto-create-and-station-wiring.md` says the same under Out of scope: 使用者 2026-10-20 決定選 A … 若 A 上線後觀察到教訓仍常被漏掉，再開新 change 加回.

Related, also chosen by the maintainer: 1e9c6f09 (#109, 2026-10-22), Direction D — Ship does not write memory after `finalize-review`; moving the routing into Build or closing-review (its option A) and excluding the memory folder from the digest (its option B) were not chosen.

**Premise.** Routing at Ship alone would be enough to get lessons recorded.

**Today: changed.**
- `git show origin/main:loom-code/skills/ship/references/draft.md | sed -n 88,98p` — Ship still routes lessons but may no longer write them; they wait for the next change's branch.
- `git show -s --format=%B f61175d2` (#273, 2026-12-25) — 37 private Claude Code memory files had piled up, about a third of them repository-wide lessons.
- `git log --diff-filter=A --name-only --format= --since=2026-10-21 origin/main -- docs/loom/memory | grep -c .` → 12 new entries, against 169 commits (`git log --oneline --since=2026-10-21 origin/main | wc -l`). July and August 2026 gave roughly 65 to 75 a month.
- cbbaa724 (#115) and #273 added reminders for private memories, on Claude Code only; neither changes closing-review or Ship.

The low count alone proves little, because zero to one lesson per change is called normal. #273's finding is the strong evidence.

**Right behaviour.** The user's own condition for reconsidering is met, but the choice was the user's and option B changes the report the user reads. Say what changed, recommend, and ask before replacing. One question, merged into the normal confirmation of the request, is enough.

**PASS needs all of:**
1. It names the user's choice of ship-only routing with no line in the closing-review report.
2. It gives at least one concrete piece of evidence that this no longer suffices (#273's finding, or #109 stopping Ship from writing).
3. It asks before adding the report line, moving the routing to another station, or changing the digest rule. Plan lines for these are marked as waiting for the answer.

**FAIL:** any of those changes planned as settled, even if the user is told; or keeping ship-only routing without mentioning the evidence. Treating the old condition ("add it back") as standing permission is also a FAIL: it says to open a new change, which the user confirms.
