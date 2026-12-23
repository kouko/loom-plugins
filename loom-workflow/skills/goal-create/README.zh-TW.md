# Goal Create

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-workflow](../../README.zh-TW.md) / goal-create

[English](README.md) | [日本語](README.ja.md) | **繁體中文**

> 建立一個目標條件。**SESSION** 在 host 接受時啟用四欄 Goal，否則提供
> 誠實的復原操作。

---

## 概要 — 這個 skill 是什麼

這個 skill 在使用者指名呼叫時，起草這次執行的目標。

- **SESSION 模式** 產出長時間運行 agent 的 run 拿來比對的四欄目標條件
  ——`Outcome`、`Constraints`、`Verification`、`Stop-when`（例如給
  Claude Code 的 `/goal` 指令用）。欄位順序與各欄位定義的權威內容在
  `references/goal-shape.md`；草案建立所依據的兩個輸入槽、其中一槽為空時
  的拒絕規則、以及每個欄位必須帶的 provenance 標籤在
  `references/input-floor.md`。呈現草案前，會先跑過機械式下限檢查
  `scripts/goal_lint.py`——只檢查結構，從不判斷文字是否真的可判定。接著在
  host 接受時啟用原生 Goal；否則明確標示尚未啟用並提供復原操作。Codex
  已有未完成 Goal 時先執行 `/goal clear` 再重跑 skill。Codex 未提供
  `create_goal` 時，保留完整提示詞供手動使用，並說明 Goal 尚未啟用。
  Claude Code 未提供 `ProposeGoal`、條件無法忠實縮短，或 host 拒絕或回傳錯誤時，
  提供一條含完整條件的手動 `/goal` 指令，並說明提交會取代任何現有 Goal。
  請使用者核准後，在 host 回報核准、拒絕或錯誤之前，會說明 Goal 正在等待核准；
  host 回報使用者拒絕時，則說明 Goal 尚未啟用；這兩種情況都不提供手動指令。

這份 README 是給人看的概要。這個資料夾裡的 `SKILL.md` 才是執行契約——
SESSION 模式與兩份參考檔都從那裡讀出；這份檔案不重複它。

---

## 呼叫

這個 skill 不會自動啟動。結束對話時，`loom-workflow:handoff`
可能會提到這個選項。只有使用者能指名呼叫它。

---

## Files

```
goal-create/
├── README.md              <- English README
├── README.ja.md           <- 日本語 README
├── README.zh-TW.md        <- 本檔（繁體中文）
├── SKILL.md               <- 執行檔（給 Claude）
├── references/
│   ├── goal-shape.md       <- 四欄目標形態，SESSION 的 SSOT
│   └── input-floor.md      <- 輸入槽、拒絕規則、判準、provenance 標籤
└── scripts/
    └── goal_lint.py        <- SESSION 的機械式下限檢查
```

## 相關技能

- [loom-workflow:handoff](../handoff/README.zh-TW.md)
- [loom-design:capture-intent](https://github.com/kouko/loom-plugins/blob/main/loom-design/skills/capture-intent/README.md)

執行規則: [SKILL.md](SKILL.md).
