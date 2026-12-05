---
type: lesson
name: export-newline
description: 資料匯出必須保留結尾換行。
sources:
  - resource: fixture:old-a
  - resource: fixture:old-b
  - resource: evidence.md
---

## Trigger
變更資料匯出時。

## Correct path
執行 `python3 src/export.py` 確認結尾換行。

## Why
避免匯出缺少結尾換行。
