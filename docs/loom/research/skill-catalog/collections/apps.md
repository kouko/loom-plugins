# 03　應用程式

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

Android、React Native、macOS 的建置與驗收條件不同，先確認目標平台。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [android/skills](https://github.com/android/skills) · 官方 | Android Gradle 升級、相機整合與車用應用 | 以評估結果找模型弱項，選定值得補充的工作流 |
| 2 [expo/skills](https://github.com/expo/skills) · 官方 | Expo 應用、模擬器驗收與商店發行 | 可借用模擬器記錄與崩潰檢查，發行需要服務授權 |
| 3 [daveebbelaar/bama](https://github.com/daveebbelaar/bama) · 個人 | 原生 macOS 應用設計、圖示與建置 | 可先取應用需求摘要，圖示編譯須具備 macOS 與 Xcode |
| 4 [callstackincubator/agent-skills](https://github.com/callstackincubator/agent-skills) · 官方 | React Native 測試、遷移評估及裝置驗收 | 把遷移前評估與實機測試分開，裝置操作另需環境 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 11,008 | 44 | 2026-12-14 · 10 | 7 | [27](https://github.com/android/skills/pull/313) | [8](https://github.com/android/skills/issues/310) | — | 互動 |
| 2 | 4,410 | 25 | 2026-12-12 · 11 | 30 | [23](https://github.com/expo/skills/pull/338) | [1](https://github.com/expo/skills/issues/320) | [檔案](https://github.com/expo/skills/blob/6ec5639dbb9c75b2e5ee89ff7f0b2c1c0bae9f1f/tests/fixtures/expo-brownfield/app/index.ts) | [修正](https://github.com/expo/skills/issues/320) |
| 3 | 2,278 | 21 | 2026-11-05 · 3 | 3 | [12](https://github.com/daveebbelaar/bama/pull/17) | 0 | — | 待核 |
| 4 | 1,736 | 13 | 2026-10-08 · 14 | 17 | [22](https://github.com/callstackincubator/agent-skills/pull/83) | [2](https://github.com/callstackincubator/agent-skills/issues/48) | — | 互動 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [camerax](https://github.com/android/skills/blob/be1f7881aa19e20341208930ef7527eaca102d83/camera/camerax/SKILL.md)、[wear-widgets](https://github.com/android/skills/blob/be1f7881aa19e20341208930ef7527eaca102d83/wear/wear-widgets/SKILL.md)
2. [eas-simulator](https://github.com/expo/skills/blob/6ec5639dbb9c75b2e5ee89ff7f0b2c1c0bae9f1f/plugins/expo/skills/eas-simulator/SKILL.md)、[expo-native-ui](https://github.com/expo/skills/blob/6ec5639dbb9c75b2e5ee89ff7f0b2c1c0bae9f1f/plugins/expo/skills/expo-native-ui/SKILL.md)
3. [app-icon](https://github.com/daveebbelaar/bama/blob/22dc792ea040a35270c219c669f626594267aa1f/skills/design/app-icon/SKILL.md)、[clone](https://github.com/daveebbelaar/bama/blob/22dc792ea040a35270c219c669f626594267aa1f/skills/plan/clone/SKILL.md)
4. [upgrading-react-native](https://github.com/callstackincubator/agent-skills/blob/59e9d17446a248b21d86f078fcd0bd2d36db1ca4/skills/upgrading-react-native/SKILL.md)、[create-react-native-library](https://github.com/callstackincubator/agent-skills/blob/59e9d17446a248b21d86f078fcd0bd2d36db1ca4/skills/create-react-native-library/SKILL.md)
