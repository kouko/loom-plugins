---
type: lesson
name: export-newline
description: 文字匯出必須保留結尾換行，避免消費端黏行。
sources:
  - resource: evidence.md
---

## Trigger
變更此 repo 的文字匯出時。

## Correct path
執行 `python3 src/export.py` 確認結尾換行。

## Why
消費端需要行分隔，避免黏行。

## Limits
二進位匯出不適用。
