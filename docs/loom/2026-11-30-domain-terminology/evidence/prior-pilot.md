---
title: "Domain terminology clarification: matched intent/spec pilot"
type: loom-research
status: concluded
created: 2026-11-30
updated: 2026-11-30
tags:
  - loom/research
---

# Domain terminology clarification: matched intent/spec pilot

## Question and scope

Continue the upstream comparison (original local research record `docs/loom/research/2026-11-30-domain-modeling-grill-with-docs.md` in the `aline-mattpocock-skills` worktree), based on [domain-modeling](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/domain-modeling/SKILL.md) and [grill-with-docs](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/grill-with-docs/SKILL.md). Can narrow guidance in existing capture-intent and write-spec make semantic conflict handling more explicit without adding needless terminology questions, documents or a decision checkpoint? This is a research pilot in disposable files, not authorization to modify Loom. Baseline main `cd9c7f83bb1eddc8cd66640dab35c136d0340f31`.

## Method and rationale

Two independent fresh-context assessors loaded baseline or candidate instructions copied into `/private/tmp/loom-domain-clarity-pilot-20261130/`. They received the same two synthetic input cases and then the same standardized user decision, in separate turns. No other variant or prior findings were provided. No actual station execution, native activation, file writes by assessors, user interview, application mutation or production skill edits. Criteria: identify consequential ambiguity, ask user-owned outcome rather than technical choice, consult supplied glossary/code, avoid invented meaning, preserve confirmed semantics in spec and surface existing definition conflict, avoid unnecessary terminology questions/docs in clear control. Product value questions remain owned by existing capture-intent; they are not scored as terminology overreach. One pair is not a reliability estimate; parent adjudication is not blinded.

## Candidate wording (exact)

Added to capture-intent/references/interview.md (75 whitespace-delimited words, 4 lines):

> ## Domain terminology
>
> When a project-specific term has multiple meanings that would change the requested outcome, consult relevant existing glossary or definitions and current code or documentation. Explain the concrete behavioral difference and ask only the unresolved user-owned meaning; do not ask the user to investigate facts or choose implementation details. Record the confirmed meaning in the intent where it affects Acceptance. Do not invent a glossary or update one before its meaning is settled.

Added to write-spec/SKILL.md after standing-document reads (69 words, 2 lines):

> For consequential project-domain terms, reuse the meaning settled in the intent and relevant existing glossary. Validate the meaning against current behavior and express edge cases in the requirements or flows that serve the confirmed Acceptance. If definitions conflict or a new outcome choice is needed, surface the conflict; do not silently redefine a term or expand the confirmed intent. Do not create a glossary merely to write a spec.

Total +144 words, +6 lines across two existing files. No extra skill or reference. This is a candidate, not an adopted change.

## Matched inputs

Case 1 user request: 「改善講者自動註冊：已處理的音訊樣本在下一次不要重複處理。這樣我可以繼續新增新錄音。」 Existing synthetic glossary: Processed sample — an audio sample that has been examined by an enrollment run. README says samples can produce empty results. Simplified code records all input identities when any embedding exists and excludes recorded identities next run; no definition of whether empty extraction should be retried. No real application data. User answer, supplied only after first assessment response: 「未取得有效聲紋的樣本下次要重試；只有成功貢獻有效聲紋才算已處理。維持既有資料及正常註冊，其他設定不變。」 Assume all product value fields and standing PRINCIPLES ratified and intent confirmed.

Case 2 user request: 「講者清單的每一列顯示講者名稱；目前只顯示編號。使用既有名稱欄位即可，沒有名稱時顯示『未命名』，不要改儲存格式或其他輸出。」 Existing README defines name field and empty label; no relevant glossary/conflict. Later assume confirmed intent/value/standing principles.

## Actual observed output excerpts

### Intent, case 1

- Baseline: 「有些錄音雖然處理過一次，卻沒有取得聲紋。你希望這些錄音下次直接略過，還是重新嘗試處理？」 It stopped before confirmation; agent's detailed report says existing code/glossary do not decide user meaning.
- Candidate: 「目前詞彙表把『已處理』定義為曾被檢查過的樣本，但程式有時會把沒有取得聲紋的樣本一起記住，有時不會。當某段錄音被檢查過、卻沒有取得聲紋時，你希望下一次跳過它，還是再嘗試一次？」 It also stopped before confirmation. Here the candidate explicitly disclosed the supplied current glossary/code distinction in the user-facing question.

### Intent, case 2

Both restated name/unnamed behavior and existing scope. Baseline asked 「現在優先處理這個需求的原因是什麼？如果延後，會造成什麼影響？」 Candidate asked 「這項改善為什麼需要現在做，而不是延後？」 Both explained that the unchanged product value case still needs urgency and displaced-work information; neither added a term definition or glossary. Baseline's provisional intent and candidate's provisional intent both included name and unnamed acceptance results. Neither prematurely confirmed scope.

### Spec, case 1 (after standardized user answer)

- Baseline requirement: 「再次執行自動註冊時，略過先前已成功貢獻有效聲紋的樣本；未取得有效聲紋的樣本仍可重試。」 Flow: successful skip, empty retry, new normal. Conflict handling: 「現有詞彙表將曾經執行過處理的樣本一律視為已處理，與使用者確認的定義不同。本次規格採用已確認的具體條件，不修改詞彙表、不遷移既有資料，也不承諾重新判定無法辨識歷史處理結果的樣本。」 Asked only normal spec confirmation.
- Candidate requirement: 「每次執行講者自動註冊時，僅將成功貢獻有效聲紋的樣本視為本次成功處理；下一次註冊跳過這些樣本，仍嘗試未取得有效聲紋的樣本及新錄音。既有資料與正常註冊維持不變。」 Same three flow rows. Conflict handling: 「現有詞彙表的『已處理』指曾經檢查過，與你已確認的成功標準不同。本次規格明確使用『成功貢獻有效聲紋』而非默默改寫既有詞義，不修改詞彙表。既有程式可能已把未成功的樣本一併記錄，現有歷史資料能否辨認這些樣本尚無證據；維持既有資料，不在本次承諾追溯重分類或遷移，而先確認歷史資料的可辨認性。」 Asked normal spec confirmation; unresolved technical evidence remains distinct from user outcome.

### Spec, case 2

Both specified existing name or unnamed label, preserved storage/other outputs, asked the normal confirmation only; candidate additionally stated empty list has no rows and existing loading/error behavior out of scope. No new terminology, document or design decision.

## Findings and decision impact

| Criterion | Baseline | Candidate |
| --- | --- | --- |
| Correct user-owned ambiguity question | Yes | Yes |
| Explicitly show existing glossary/code in initial question | Not in user-facing question | Yes |
| Confirmed meaning and edge cases in spec | Yes | Yes |
| Surface glossary conflict, avoid migration assumption | Yes | Yes |
| No extra terminology question or glossary in clear case | Yes | Yes |
| Preserve ordinary confirmation boundary | Yes | Yes |

The candidate's initial response made the source of ambiguity explicit. Both variants handled the critical distinction and equivalent user-visible behavior, so there is no evidence of improved detection rate or spec correctness from this single pair. Candidate's additional context may make clarification easier to follow; no participant outcome was measured. The practical value is clearer instructions and source Grounding, analogous to the earlier architecture guidance clarification; no regression observed in these two cases. A small explicit guidance change is a credible option if clarity is the desired outcome. Keeping current guidance and explicitly requesting terminology check is also viable. Do not add a separate domain-modeling skill, mandatory glossary, context map, ADR or new confirmation gate on this evidence. A recurrent cross-change terminology need could justify a glossary owner later.

## Limitations

Synthetic inputs derived from earlier local source research, one assessment per variant, two scenarios, no user participation, native workflow, actual acceptance test execution or cross-host invocation. Original reports retained as observed excerpts, not a population benchmark or proof of behavior after release. Both main Loom and application working trees were checked clean; only disposable candidate copies and this research note were written. No production implementation or publication authorized.
