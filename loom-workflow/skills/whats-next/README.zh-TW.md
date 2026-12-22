# 下一步

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-workflow](../../README.zh-TW.md) / whats-next

[English](README.md) | [日本語](README.ja.md) | **繁體中文**

根據目前目標推薦一個具體下一步，說明依據與預期結果；只有會改變選擇時
才提供替代方案。可以自然詢問「接下來最值得做什麼？」，或透過 host 的
skill 介面呼叫 `loom-workflow:whats-next`。

遇到阻礙、重要新證據，或仍有已授權可行工作卻準備只給建議結束時，agent
也可重新判斷方向，並在同一回合透過原流程開始選定的已授權行動。已核准且仍可行的計畫
會繼續推進，不反覆要求選擇。不在 Loom 變更裡的工作準備宣稱完成之前，agent 會依成品類型
（程式碼、文件與報告、設定與基礎設施、資料與分析、提示與 skill 及規則文字）做最低檢查，
並回報哪些檢查實際跑了、哪些沒跑或降級；屬於進行中 Loom 變更的工作，則由該工作站自己的驗證決定是否完成。
目標完成時也可以建議停止。建議不增加授權；
新範圍與必要同意仍交回該行動原本的流程處理。明確要求只給建議時不執行；取消時停止工作。

只想整理進度時使用 [recap-state](../recap-state/README.zh-TW.md)。
合成情境回答與僅憑描述的選擇測試，不能證明已安裝 host 的觸發可靠度，
也不能單獨證明比普通回答更好。

執行指引：[SKILL.md](SKILL.md)。
