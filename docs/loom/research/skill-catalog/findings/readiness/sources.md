# 短指引的查核依據

下表供維護者回查。本次只是離線測試素材，沒有將這些網址加入產品讀取器，也沒有將第三方文件整份納入。

| 需核對的工作 | 已查閱依據與適用範圍 |
| --- | --- |
| 全天結束、UTF-8 折行與月末重複 | [RFC 5545 §3.6.1](https://www.rfc-editor.org/rfc/rfc5545.html#section-3.6.1) 的 VEVENT 結束為排他邊界。[§3.1](https://www.rfc-editor.org/rfc/rfc5545.html#section-3.1) 的 75 octets 為建議，不能改成 75 個中文字或逕判檔案無法讀取。[§3.3.10](https://www.rfc-editor.org/rfc/rfc5545.html#section-3.3.10) 跳過不存在的日期。 |
| JSON Canvas 節點、檔案參照與邊 | [JSON Canvas 1.0](https://jsoncanvas.org/spec/1.0/) 說明陣列堆疊順序、subpath 起始符號與邊的預設端點。可解析不證明符合圖意。 |
| 狀態、品牌字樣 | [W3C 對 1.4.1 的解說](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) 區分單靠色相和有其他可見提示的情境。[1.4.3 解說](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) 的標誌豁免不延及附近功能文字。單項檢查不等於整體可及性認證。 |
| 問卷測量 | [Pew Research Center 問卷寫作方法](https://www.pewresearch.org/writing-survey-questions/) 討論多重概念、有序選項及題目變動。屬研究方法建議。 |
| 跨反子午線地理資料 | [RFC 7946 §5.2](https://www.rfc-editor.org/rfc/rfc7946.html#section-5.2) 的跨線情況不適用單純經度排序。 |
| 部分更新 | [RFC 7396 §2](https://www.rfc-editor.org/rfc/rfc7396.html#section-2) 的物件成員 null 表示刪除，不能推及所有 JSON 操作。 |
| 原生圖表交接 | [前期來源核對](../gap/README.md) 與 [Loom 第二版](https://github.com/kouko/loom-plugins/blob/a769dfb5/loom-workflow/skills/skill-on-demand/SKILL.md) 的副本測試。操作建議不是實測報告。 |

晴頁、岸集、斑馬線、日穀、松果皆為本研究虛構手冊，用於控制版本資料可得性。沒有任何一條可當成公開業界標準。
