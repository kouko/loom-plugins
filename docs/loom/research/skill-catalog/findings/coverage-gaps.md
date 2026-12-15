# 哪些領域還需要補樣本

[回到目錄](../README.md)

六組最初交回 98 筆對應。排除 [Impeccable](https://github.com/pbakaus/impeccable) 的測試與範例後，只確認一種父目錄名，先當單一入口旁證。再補 [Google Workspace CLI](https://github.com/googleworkspace/cli) 的日程與郵件工作流。最終 98 筆，Anthropic knowledge-work-plugins 橫跨資料、人資、法務，OpenAI plugins 分別有分析與 Notion 入口，合併後為 95 個 repo。

## 重疊檢查

| 對照 | 目錄名相同 | 相同 SKILL.md Git blob 數 |
| --- | ---: | ---: |
| Microsoft skills 與 azure-skills | 59 | 55 |
| OpenAI plugins 與 Anthropic knowledge-work-plugins | 44 | 0 |
| K-Dense 與 zLanqing 學術合集 | 19 | 0 |

第一欄按篩選後的父目錄名取交集，第二欄對兩個固定版本的完整 SKILL.md blob SHA 集合取交集，口徑不同。例：[Microsoft SDK 集合](https://github.com/microsoft/skills/blob/a50fc3f32c922763fef923d8ce4623fd5badbf73/.github/plugins/azure-skills/skills/azure-quotas/SKILL.md) 與 [Azure 集合](https://github.com/microsoft/azure-skills/blob/6ba8673946c3571c5b0dcf51fe0422cc26d2ada6/skills/azure-quotas/SKILL.md) 的 azure-quotas 共用 blob 00eb182af5ceb6861ee0df92d8c3c9986af652ad。可合併正文證據，仍須另查引用資源。零個相同 blob 也可能有改寫或版本差異。

## 取樣偏差與調整

- **教育**。先前五庫的名稱探針沒有教育命中，本輪四個專域集合分別補到課堂檢核、教學鷹架、考試輔導和教材發布。保留教育大類，細分教師與學習者用途。
- **知識管理與生活**。前者已找到 Obsidian、Notion 與 Wiki。後者的兩個低星數候選承擔旅行與任務拆解等用途，仍需更成熟的生活專業來源。日程與筆記可跨列。
- **企業與專業服務**。目前偏人資與法律，供應鏈、公共政策、醫療行政與永續仍待補查。法律彙編 ThomasMoreAI 的樹遭截斷，已見 17,979 個父目錄名，與隱私集合有 252 個同名。這些數字只作抽樣線索。
- **硬體、遊戲與影音**。板卡、引擎和宿主依賴強，需用實機或編輯器驗收。相同領域可共用設計方法，不能直接推論腳本相容。
- **熱門度**。只在同領域比較星數。大型平台整庫、個人專案和剛發布的小集合吸引星數的條件不同。每頁有 3 至 5 個來源不代表每個子領域都成熟。
