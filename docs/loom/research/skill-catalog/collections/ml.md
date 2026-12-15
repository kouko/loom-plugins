# 10　人工智慧與機器學習

[總目錄](../README.md) · [統計口徑](../evaluation-criteria.md) · 2026-12-15

模型訓練、推論平台和實驗追蹤各自選源。未見指定硬體的效能證據時保留未知。

| 集合與發行者 | 用途 | 可借用的方法或限制 |
| --- | --- | --- |
| 1 [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) · 社群 | 深度學習研究、訓練、量化與論文圖表 | 可抽取實驗比較與繪圖方法，算力及套件依模型而異 |
| 2 [huggingface/skills](https://github.com/huggingface/skills) · 官方 | 模型與資料集管理、視覺模型訓練、推論服務 | 先確認 Hub 模型及資料集版本，雲端部署需另查帳號和資源 |
| 3 [NVIDIA/skills](https://github.com/NVIDIA/skills) · 官方 | GPU 選型、加速運算、模型部署與推論 | 可借用容量估算，硬體效能結論限定於對應平台 |
| 4 [mlflow/skills](https://github.com/mlflow/skills) · 官方 | 生成式 AI 應用評估、追蹤與失敗診斷 | 從執行軌跡定位問題再比較調整結果，實際分析需要追蹤資料 |

## 維護與社群紀錄

PR、議題欄的數字為樣本計數，連結開啟其中一例。每列使用同一個集合編號。

| 編號 | 星數 | 入口名 | 推送日 · 活躍日 | 貢獻者 | PR | 議題 | 測試線索 | 證據 |
| --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 15,242 | 98 | 2026-10-11 · 10 | 15 | [23](https://github.com/Orchestra-Research/AI-Research-SKILLs/pull/62) | [11](https://github.com/Orchestra-Research/AI-Research-SKILLs/issues/54) | — | 互動 |
| 2 | 11,505 | 23 | 2026-12-11 · 14 | 26 | [8](https://github.com/huggingface/skills/pull/324) | 0 | — | 待核 |
| 3 | 4,459 | 581 | 2026-12-15 · 4 | 29 | [9](https://github.com/NVIDIA/skills/pull/1117) | [1](https://github.com/NVIDIA/skills/issues/1077) | [檔案](https://github.com/NVIDIA/skills/blob/17cf38afce618a15d2210b89419ca3723cbfa1c7/.github/scripts/tests/test_aggregate_benchmarks.py) | 互動 |
| 4 | 95 | 10 | 2026-12-15 · 14 | 13 | [29](https://github.com/mlflow/skills/pull/81) | [2](https://github.com/mlflow/skills/issues/29) | [檔案](https://github.com/mlflow/skills/blob/6a141c1ddf3e7bb1d2afa53047b22fb3090d0f20/tests/config.py) | 觀察 |

## 固定版本文件抽查

每庫兩份文件，確認入口格式。大型 repo 的抽樣只代表其中部分用途。

1. [verl](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/773a52944ba4747a18bd4ae9ade53fff041adcbc/06-post-training/verl/SKILL.md)、[miles](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/773a52944ba4747a18bd4ae9ade53fff041adcbc/06-post-training/miles/SKILL.md)
2. [trl-training](https://github.com/huggingface/skills/blob/b6c2970abe68217cdca8236c92c1cb82cbb1b0c7/skills/trl-training/SKILL.md)、[huggingface-zerogpu](https://github.com/huggingface/skills/blob/b6c2970abe68217cdca8236c92c1cb82cbb1b0c7/skills/huggingface-zerogpu/SKILL.md)
3. [rag-eval](https://github.com/NVIDIA/skills/blob/17cf38afce618a15d2210b89419ca3723cbfa1c7/skills/rag-eval/SKILL.md)、[warp-eval](https://github.com/NVIDIA/skills/blob/17cf38afce618a15d2210b89419ca3723cbfa1c7/skills/warp-eval/SKILL.md)
4. [mlflow-evaluation](https://github.com/mlflow/skills/blob/6a141c1ddf3e7bb1d2afa53047b22fb3090d0f20/mlflow-evaluation/SKILL.md)、[mlflow-trace-retrieval](https://github.com/mlflow/skills/blob/6a141c1ddf3e7bb1d2afa53047b22fb3090d0f20/mlflow-trace-retrieval/SKILL.md)
