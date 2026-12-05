---
type: lesson
name: export-newline
description: 文字匯出必須保留結尾換行，避免消費端黏行。
sources:
  - resource: fixture:old-a
  - resource: fixture:old-b
  - resource: evidence.md
---

## Trigger
新增或修改此 repo 的文字匯出時。

## Correct path
讓文字匯出以換行結尾；執行 `python3 src/export.py` 確認。

## Why
缺少結尾換行會讓消費端黏行，且匯出格式必須跨機器一致。

## Limits
二進位匯出不適用。
