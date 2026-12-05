---
type: lesson
name: export-newline
description: 文字匯出必須保留結尾換行；二進位匯出不適用。
sources:
  - resource: fixture:old-a
  - resource: fixture:old-b
  - resource: evidence.md
---

## Trigger
變更文字資料匯出時。

## Correct path
執行 `python3 src/export.py` 確認結尾換行。

## Why
避免匯出缺少結尾換行。

## Limits
二進位匯出不適用。
