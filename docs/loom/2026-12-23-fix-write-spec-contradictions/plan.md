# Fix write-spec contradictions — plan
intent: 2026-12-23-fix-write-spec-contradictions@9691190f0
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/write-spec/SKILL.md` Step 2 sends the author to `references/spec-forms.md` for identifier rules, then Step 3 confirms a product spec and Step 4 reviews it when required.
- Reverse: `loom-design/tests/spec/test_write_spec_contract.py` pins this prose; `test_adversarial_write_spec_no_reask_unpinned_sentences.py` beside it mutates three exact passages; `loom-code/tests/test_one_way_door_copies.py` reads the door classes.
- Error: `spec-forms.md` says ids are never renumbered, while `check_req_grammar` in `loom-code/scripts/loom_checker/rule_checks/intake.py` blocks any gap, repeat or misplaced id.
- Data: `spec_identity` in the same checker file hashes the whole spec minus its `confirmed-behavior:` line, so any review edit voids the recorded confirmation; Step 4 names no recovery.
- Boundary: Step 3's second gate holds limits that also bind engineering specs, which are told to skip the step; `templates/spec-minimal.md` has no place for the Open question that gate demands.

## Task DAG

### Wave 1 — guidance

**W1-01 Correct the five contradictions in place**  after: none  acceptance: 1, 2, 3, 4, 5, 6
- Files: loom-design/skills/write-spec/SKILL.md, loom-design/skills/write-spec/references/spec-forms.md, loom-design/tests/spec/test_write_spec_contract.py
- Test: A1 positive: contiguous-ids-guidance; negative: never-renumber-gone. A2 positive: reviewed-edit-reconfirms; boundary: unchanged-spec-not-asked. A3 positive: shared-limits-bind-engineering; boundary: engineering-no-stop. A4 positive: inline-open-question; negative: marks-left-at-confirmation. A5 positive: example-uses-shall; negative: dead-citation-and-ten-question-claim-gone. A6 positive: existing-contract-suite; negative: adversarial-mutations-still-caught.
- Risk: agent-decided: rewrite sentences where they stand, because moving gated limits outside their gate was rejected before. Risks 2 to 8 fix the wording decisions. Existing contract coverage is preserved and widened.

### Wave 2 — release

**W2-01 Release loom-design 2.34.0**  after: W1-01  acceptance: 6
- Files: loom-design release metadata, README.md, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A6 positive: release-metadata-synchronized; negative: stale-version-rejected.
- Risk: agent-decided: minor bump, because station guidance changes; derived manifests come from `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- none found

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. Close-out: the confirmation message said 「對」 means merging and branch cleanup once checks pass, without another question; the user answered 「對」, a request to carry this change through its merge.
2. Numbering: one contiguous-from-1 rule replaces the monotonic, retirement and split/merge rules in both places that state them; renumbering updates citations of moved ids. The checker stays as it is.
3. Reconfirmation: once the review passes, a spec changed since confirmation is presented once more; an unchanged one is not. A correction there returns to the same reviewer first. The "one stop" sentence names this exception.
4. Hash: the old `confirmed-behavior:` line is removed before hashing, as `spec_identity` does, and the new line is committed before hand-off.
5. Open question: an inline mark on the draft's UI flows line, settled from evidence or in the existing message, and replaced before hashing. The template stays untouched.
6. Writing in the answer the user gave to an Open question is not a correction and needs no second presentation.
7. Engineering specs are bound by three limits of the gate: Acceptance count, order and mapping; Out of scope treatment; no unauthorised interface. Missing variant content is settled from evidence as `agent-decided`.
8. Those limits stay inside their gate, and Step 3's skip sentence keeps its pinned opening.
9. Exact passages, line breaks included, that the adversarial program mutates must survive; that program is never edited.
10. Existing caps hold: SKILL.md body 3500 words, `spec-forms.md` 900, `ui-flows.md` 700. No further limit; word counts before and after go into the PR.
