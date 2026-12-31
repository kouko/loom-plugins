# 精簡「寫計畫」其他參考文件的重複內容 — acceptance test evidence

Tried on 2026-12-31, in a clean copy of the project at 65bd554f7de4387a251d0922d62ce0202a73682c.

Sections 1 to 6 record the first run, at cdfe14a44ddeeced3b15087b993ad60173817b26,
where row 5 failed. Commit 65bd554f fixed that finding. The section "Re-run" at
the end holds the results at 65bd554f and replaces the first-run verdicts.

Setup of the first run: two fresh clones of the repository, one per tester; a
second worktree at c925e3bd for the old text (also read with
`git show c925e3bd:<path>`). Trunk base 8eca737a has the same ten texts by word
count. No sampling in any row.
Usability: the session-start hook ran, returned valid JSON and describes the
shortened station table; the documented example events ran through the real
scripts (see 5). Covering test files, none failed: 191 passed, then 96 passed
(rows 1, 4, 5, 6); 372 passed (rows 2, 3). The complete suite was not run here.

## 1. 這 10 份文件合計至少少 1,200 字（約 30%）。
- How I tried it: `wc -w` on all ten files, old and new, under two locales; own per-file count with Python `split()`.
- What came back: `LC_ALL=C`: 3848 -> 2647, removed 1201 (31.2%). `C.UTF-8` and Python: 3896 -> 2673, removed 1223 (31.4%).
- Per file (Python): second-vendor 488->434, ask 399->286, fixed 135->99, record 390->305, suggest 255->229, dispatch-profile 505->411, dispatch-failure 433->334, station-summary 327->136, antigravity-tools 627->288, opencode-tools 337->151.
- Note: the intent's 3,848 baseline is the C-locale count; the margin there is one word, so any added word pair during a fix breaks this row. Recount after the fix.

## 2. 現行 10 份文件的每一條規則，都寫明留在哪裡；刪除的只有重複或用不到的內容，並寫明原因。

- How I tried it: read all ten old files against the ten new files, sentence by
  sentence, then against `evidence/rules.md`; opened the place each deletion
  names; ran a throwaway comparison script and the focused tests.
- What came back:
  - Every old rule has an entry in the record and is at the place it names. No
    rule was found lost, weakened or unrecorded.
  - Identifier diff: every code-span identifier missing from a new file is a
    recorded deletion, a recorded merge (role paths, `{signal, anchors}` moved to
    `risk_evidence`) or the `none` bullet, now "the same place and form".
  - The quoted claims of "word for word" that were checked by program are in both
    old and new text; the three JSON examples are identical.
  - Deletions said to live elsewhere, all confirmed: `external-dispatch.md`
    (checker reads plan Risks first), closing-review `SKILL.md` §1, §2, §4
    (selection line consumed; content that passed Build; re-review),
    `finalization.md` (suite reuse, programs rerun), build `SKILL.md` §2 to §4
    and `integration.md`, write-plan `SKILL.md` Steps 3 and 5,
    `plan-simplicity.md`, `self-written-spec.md`, ship `SKILL.md` opening and
    `open.md`, write-spec `SKILL.md` Steps 1 and 4, `--list-rules` (31 rules,
    all the deleted ids present).
  - "`recommendation` is the only notice that returns reasons": confirmed by the
    policy's output (availability, unverified, late and declined return `[]`).
  - Resolver run on the examples in the new guides: initial, rejection, repeated
    rejection and redispatch all accepted; count 2 gives `execution-failed`; an
    unsuccessful attempt without `failure_kind` is refused, as the guide says.
  - Word total 2,647, equal to the record's table.
- Evidence: 372 passed (second-vendor policy and text, dispatch contract,
  resolver and fallback, agy mapping, station text, review convergence,
  loom-design `tests/spec`).
- Remark, no effect on the verdict: the station table no longer says the
  attestation is "generated"; the record does not list that word. The rule
  (agents never edit the file by hand) is in closing-review's and build's
  `SKILL.md`.

## 3. 送資料到外部之前要先得到使用者同意、使用者可以取消、不可替使用者選擇，這些保護都還在，而且條件不變。

- How I tried it: compared each protective sentence, old and new, then ran the
  real `second_vendor_policy.py` with the inputs the new text prescribes.
- Consent before data leaves:
  - no network model discovery, probe or outside review without the user's
    choice: `second-vendor.md`, Availability probe; now ahead of the probe steps
  - a suggestion selects no vendor and authorizes no execution; only a reply in
    the active task before Closing Review can: `second-vendor-suggest.md`
  - `ask`: one question unless a direct request names agent and unambiguous
    target; ask again on ambiguity or wider scope: `second-vendor-ask.md`
  - opt-in reply: ask again if executor, target or families change; discovery
    bounded, and goes through `external-review`, which notifies first:
    `second-vendor-record.md`
  - fixed CLI stays the user's standing authorization: `second-vendor-fixed.md`
- Cancel: decline choice in `ask`; per-change `none` for a fixed CLI, defaults
  unchanged, later re-selection overrides: `-fixed.md`, `-record.md`.
- No choosing for the user: recommendation, when a tool forces one, is to
  decline; no recommendation in the plain-text question; no silent substitute;
  never write `none` or skip a fixed reviewer without explicit cancellation;
  record a reviewer only after the user selected one.
- Policy output:

  | Input | Result |
  |---|---|
  | pending, unverified `agy` | `availability-unverified`, no effective vendor |
  | accept, unverified, no vendor | `discovery-authorized`, bounded to `agy` and codex/gemini, no effective vendor |
  | accept, unverified, vendor given | exit 2 |
  | accept, concrete candidate | `selection-confirmed` |
  | accept, candidate but no vendor | exit 2 |
  | accept after review started | `next-change-only`, no effective vendor |
  | decline; no reply | `selection-declined`; `no-response`; no vendor |
  | same family through `agy` | `no-usable-vendor` |

- Unchanged since c925e3bd (empty diff): the policy script, `external-review`,
  `external-dispatch.md`, closing-review's `SKILL.md`.
- Limit: no data was sent to a real outside vendor.

## 4. 各站的相同副本改完後仍然完全相同。
- How I tried it: SHA-256 of every same-named file under any `skills/` directory at c925e3bd and at HEAD.
- What came back: dispatch-profile, dispatch-failure, antigravity-tools, opencode-tools identical in write-plan, build and closing-review; station-summary identical in write-plan, capture-intent and write-spec. 10 of 10 copies.
- capture-intent's `second-vendor.md` shares only a name: it already differed at c925e3bd and is unchanged; it is not one of the copies.
- Evidence: hashes above; `tests/test_skill_capability_boundaries.py` and `loom-design/tests/spec/test_capture_intent_contract.py` passed.

## 5. 依執行順序從頭讀，每一步需要的資訊都在該步或更前面；沒有步驟要求先去看後面的章節。

First run: fails. Fixed in 65bd554f; see the re-run.

- How I tried it: read all ten files top to bottom from the station's SKILL.md in load order; listed every "below", "later", "following", "next"; ran the documented events through `dispatch_profile.py` and `second_vendor_policy.py`.
- What failed: `second-vendor-record.md` lines 14-18, step 2 under "Under `suggest`, after an opt-in reply": "Write the record below only when this returns `selection-confirmed`". The exact line, its location, the allowed vendor names and the commit deadline are all in the next section, "Selection record" (lines 20-35). The step needs them and sends the reader ahead.
- Same file, line 34: "any other name except `none`, below" also points to a later section. No step depends on it.
- The forward reference was already in the old text (c925e3bd).
- Not counted as failures: `dispatch-failure.md` line 56 ("the two profiles below") introduces its own list in the same step; `second-vendor-suggest.md` names the cutoff one paragraph before defining it, within the same notice step; links that load another file at the step that needs it.
- What worked: initial event -> dispatch frontier/medium; host-rejection -> inherited; after-execution -> dispatch frontier/high, next_redispatch 1; unverified agy accept -> discovery-authorized; concrete accept -> selection-confirmed.
- What would close it: put "Selection record" before the `suggest` procedure, or have step 2 end that procedure without calling for the record and let the next section start with its condition; reword line 34 without "below".

## 6. 檢查程式的規則數不增加，也沒有新增機制。
- How I tried it: `python3 loom-code/scripts/loom_checker.py --list-rules` at both commits and `diff`; `git diff 8eca737a HEAD` by name and by added files.
- What came back: 31 and 31 lines, no difference. Added files are only this change's intent, plan and rule record. No script, contract, agent or CI file changed. `loom-code/hooks/session-start` changed one descriptive sentence, no logic. Six existing test files changed, none added.

## Re-run on 2026-12-31, at 65bd554f7de4387a251d0922d62ce0202a73682c

Setup: a new clone of the repository, checked out at that commit. The fix
(`git diff cdfe14a4 65bd554f`) changes two files: `second-vendor-record.md`
(two sentences) and one row of `evidence/rules.md`. The session-start hook ran
and returned its JSON. Focused tests: 203 passed, none failed
(`test_write_plan_second_vendor.py`, `test_review_convergence_contract.py`,
`test_write_plan_station_text.py`, `test_skill_capability_boundaries.py`,
`test_capture_intent_contract.py` and three session-start test files). The
complete suite was not run here.

- 1: re-tested — `LC_ALL=C wc -w` over the ten files: 3848 at c925e3bd, 2647 at
  65bd554f, removed 1201 (31.2%). `C.UTF-8`: 3896 -> 2673, removed 1223. The
  fix left the total unchanged; `second-vendor-record.md` is still 302.
- 2: re-tested for what the fix touched — read the whole old
  `second-vendor-record.md` against the new one and against its 21 rows in the
  rule record. Every rule is at the place named. The rule "record only on
  `selection-confirmed`" now stands in two linked parts, as the changed row says:
  step 2, "A reviewer is selected only when this returns `selection-confirmed`",
  and Selection record, "Only once the user has selected a reviewer". The
  condition is the same. The other nine files are unchanged since the first run,
  so their comparison is carried over.
- 3: re-tested for what the fix touched — all protections in
  `second-vendor-record.md` compared with the old text: ask again when executor,
  target or families change; bounded discovery with notice first; no record from
  `discovery-authorized`; `none` only on explicit cancellation; later
  re-selection overrides. Same conditions. Real `second_vendor_policy.py`:

  | Input | Result |
  |---|---|
  | pending, unverified `agy` | `availability-unverified`, no effective vendor |
  | step 1: accept, unverified, no vendor | `discovery-authorized`, codex/gemini only, no effective vendor |
  | step 2: accept, concrete candidate | `selection-confirmed`, `effective_executor` and `effective_model` name it |
  | accept, candidate but no vendor | exit 2 |
  | accept, unverified, vendor given | exit 2 |
  | accept after review started | `next-change-only`, no effective vendor |
  | decline | `selection-declined`, no effective vendor |

  The policy script, `external-review`, `external-dispatch.md` and
  closing-review's `SKILL.md` still have an empty diff since c925e3bd. No data
  was sent to a real outside vendor. The protections in the other four
  second-vendor files are unchanged since the first run and carried over.
- 4: re-tested — SHA-256 of all copies: 10 of 10 identical to write-plan's file.
  The fixed file has no copy in another station.
- 5: re-tested — works. Read all ten files from top to bottom in order of use:
  second-vendor, then ask, fixed or suggest, then record; dispatch-profile, then
  dispatch-failure; station-summary; antigravity-tools; opencode-tools.
  - The finding is fixed: step 2 of `second-vendor-record.md` now ends with who
    is selected and no longer calls for the record. "Selection record" follows
    and opens with its own condition, then gives the line, place and deadline.
  - Line 34 now reads "except `none`, a cancellation", with no pointer ahead.
  - No other step needs a later section. The two same-step wordings listed in
    section 5 as not failures are unchanged and judged the same way.
- 6: re-tested — `--list-rules` prints 31 lines at 65bd554f; `diff` against the
  c925e3bd output is empty. Files added since 8eca737a: only the intent, plan and
  rule record.
