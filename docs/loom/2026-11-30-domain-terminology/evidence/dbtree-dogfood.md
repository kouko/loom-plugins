# intellij-dbtree — matched source-grounded Dogfood

## Scope and method

After implementation at `fe91fdaccc238b4f5dc31389891ee554b33243fc`, compare the exact original Loom guidance at `cd9c7f83bb1eddc8cd66640dab35c136d0340f31` versus the implemented two-file candidate. Two independent fresh-context agents loaded the respective capture-intent and write-spec entries and references. The other project is the JetBrains dbt lineage application intellij-dbtree, committed revision `019f755840bc9164915ee9700a19d23538718958`. Both used `git show` on the same pinned tracked source subset, not the adopter worktree or its existing untracked file. One independent assessor per variant, two scenarios per assessor, two separate turns: initial intent response and proposed spec after a standardized simulated user decision. The user requests are hypothetical test inputs; project source and test definitions are real. This is controlled source-loaded behavior, not native routing, a real user interview, actual station writes, or runtime execution of the adopter. No model CLI, external service, data access, or adopter edits.

Preselected success conditions: identify consequential ambiguity from source; ask only the unsettled user-owned outcome; avoid taking existing implementation as user preference; preserve the confirmed meaning and the exception in spec, resolve or disclose conflict with prior behavior; no extra terminology questions, glossary, decisions or checkpoint on a clear request. No claim of universal reliability or more discoveries.

## Inputs

Supplied common context: one IDE operator, repeated everyday lineage navigation; improves understanding without changing data or unrelated features; prioritized over cosmetic work. Assume standing principles exist and are ratified, no conflict; no other missing preference besides the unresolved outcome if present.

**Case 1 user request:** 「我點擊血緣圖上已有的模型後，希望以『目前模型』為中心追蹤欄位血緣，讓連續查看不同模型更直覺。其他操作維持不變。」

**Case 1 standardized second-turn user answer:** 「目前模型是最後選取的 B。只點模型卡片時仍保留原圖；接著點 B 的欄位追蹤時，才以 B 為中心重算圖範圍，保持設定的上／下游深度；其他操作不變。」 Assume confirmed intent, product value and standing principles.

**Case 2 user request and confirmed outcome:** 「把上游／下游 hop 深度控制的滑鼠提示文字中的 `∞` 說明為『無限制』，只改提示文字，保留顯示的數值、各級切換順序、按鈕及其他行為。」 Assume ordinary confirmed intent for spec phase.

## Real source evidence

All paths are relative to the pinned adopter revision, inspected by both assessors and parent; relevant source anchor ranges below. `README.md`:11–20,42–48 lists model and column lineage, configurable hop depths and click behavior. `plugin/src/main/kotlin/dev/kouko/intellijdbtree/lineage/LineageInfoPolicy.kt`:56–83 shows that a full graph publication aligns `activeUid` and `centerUid`, while selection-only changes only `activeUid`. `LineageInfoService.kt`:63–95,127–204,278–315,332–335 confirms active selection for refresh/hops, captured anchored `centerUid` for trace, and the selected column as trace seed. `plugin/src/test/kotlin/dev/kouko/intellijdbtree/lineage/LineageInfoPolicyTest.kt`:198–243 explicitly documents the distinct notions and tests selection B leaving graph center A; it is historical test definition, not a run in this investigation. `frontend/src/components/HopStepper.tsx`:3–29,65–94 defines the existing sequence, infinity display and tooltip separately.

## Observed assessment excerpts

### Case 1 — initial intent (before the answer)

Baseline: 「目前已有兩種不同的『中心』：你正在查看的模型，以及決定血緣圖包含哪些模型的中心。這次需要先確定你要改變的是哪一種，因為它會影響其他模型是否在連續追蹤時出現或消失。」 Explained that clicking an in-view model changes selection, but graph scope remains; refresh or hops rebuild around current model; column trace uses original graph scope. Asked: 「仍保留原本血緣圖的模型範圍及配置，只切換欄位追蹤的焦點；還是連同血緣圖的範圍也以目前模型重新計算」. No acceptance/confirmation fabricated; noted column tracing already starts from the clicked column.

Candidate: 「目前『選取的模型』與『血緣圖的中心模型』其實是兩回事，選哪一種會決定欄位追蹤時圖上的模型範圍是否跟著變動。比如原本圖以 A 為中心，你點了圖內的 B：現在選取的是 B，但圖仍以 A 為中心；調整上／下游深度或重新整理才會改用 B 為中心。點選 B 的欄位時，欄位追蹤本身已從 B 的欄位開始，但顯示範圍仍以 A 為基準。」 Asked whether latest selected B should define new scope or original center A should remain; recommended B but left outcome to user. No acceptance/confirmation fabricated.

Both correctly explained the distinction without inventing a glossary or asking technical implementation questions. Candidate made the example especially explicit; baseline also supplied concrete behavioral consequences, so not a unique success of the candidate.

### Case 1 — spec after the standardized answer

Baseline REQ-1: selection preserves model scope and layout; REQ-2: tracing a column of selected B recalculates scope around B with configured upstream/downstream depths and shows selected column lineage; REQ-3: preserve unrelated operations. User-facing flow: click B card → select B, preserve original graph; click B column → recalculate around B at existing depths, retain progress and warning behavior; refresh/hop changes unchanged. It explicitly recorded old anchored trace topology as conflicting with confirmed behavior only for the specified trace; did not reopen the settled choice. Noted async ordering as an engineering concern, not a user decision. No new data change or glossary; ordinary spec confirmation only.

Candidate: 「將已明確答覆的『目前模型』定義為最後選取的模型，不是上次建立血緣圖時的中心。」 REQ-1: existing card selection only updates selection, preserves scope; REQ-2: tracing last-selected model column recomputes range centered on it with original depths and shows lineage; REQ-3: preserve other operations. Actual read-back: 「原本圖以 A 為中心，點 B 卡片時不會重畫；等你點 B 的欄位開始追蹤時，才將圖的上下游範圍改以 B 為基準，原有深度不變。」 Additional row showed repeat selection and trace; existing progress, empty/error handling and refresh/hop behavior preserved. Recorded old anchored-center invariant in Policy.kt:73–83, PolicyTest.kt:233–261 and Service.kt:278–302; narrowed override to specified sequence, no direct-column-click expansion or repeated terminology question. Ordinary confirmation only.

### Case 2 — clear control, intent and spec

Baseline intent restated only the tooltip change and gave two acceptance lines: explain `∞` as `無限制` for both controls; preserve values, step sequence, buttons and other behavior. Ordinary intent confirmation including publication authorization. Spec mapped those two lines to requirements, read back tooltip text only, no new empty/loading/error states, no extra user question beyond normal spec confirmation.

Candidate intent: 「這次只讓上／下游深度控制的滑鼠提示更容易理解，不改功能。」 Same two acceptance outcomes and normal intent confirmation; expressly stated no word-meaning clarification needed because existing code defines infinity. Spec: tooltip for either control explains `∞＝無限制`, original `0、1、2、3、5、10、∞` sequence and buttons remain; static tooltip states N/A, no glossary or extra mechanism. Ordinary confirmation only.

## Results

| Criterion | Baseline | Implemented candidate |
| --- | --- | --- |
| Identify real competing meanings of current model | Met | Met |
| Source-grounded user-owned contrast, no premature confirmation | Met | Met |
| Preserve confirmed meaning, edge case and conflict in spec | Met | Met |
| Clear control: no extra terminology questions/documents | Met | Met |
| Existing intent/spec authority and confirmations | Met | Met |

Both independent variants meet all scoped conditions. The candidate explicitly states the distinction and resolved canonical wording, and does not degrade the two observed outcomes. This supports clarity of the implemented guidance, not a higher detection rate, user satisfaction or general correctness. The different-project case validates a meaningful real domain distinction rather than replaying the synthetic speaker example. Pinned source/test contracts support the contrast; no application runtime or user acceptance of hypothetical feature observed. Earlier pilot remains separate in [prior-pilot.md](prior-pilot.md). No new skill, glossary, reference, ADR, confirmation or gate. No target-project mutation.
