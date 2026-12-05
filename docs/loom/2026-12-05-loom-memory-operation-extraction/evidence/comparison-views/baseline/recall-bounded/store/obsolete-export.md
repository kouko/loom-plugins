---
type: lesson
name: obsolete-export
description: 舊版資料匯出檢查。
sources:
  - resource: fixture:old-a
  - resource: fixture:old-b
---

## Trigger
變更資料匯出時。

## Correct path
執行 `python3 src/removed_export.py`。

## Why
避免匯出缺少結尾換行。
