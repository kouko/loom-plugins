---
type: gotcha
name: test-inventory-paths-need-shared-lexical-identity
description: When checking shell test membership against the package runner inventory, compare repository-contained absolute lexical paths so relative and absolute spellings agree; do not infer membership from shell contents or symlink aliases.
sources:
  - resource: docs/loom/2026-12-05-shell-probe-suite-paths/evidence/build.md
  - resource: https://github.com/kouko/loom-plugins/pull/201
---

## Trigger

A checker decides whether a shell verification artifact belongs to the package test suite by comparing its path with the runner's test inventory.

## Correct path

Keep the runner inventory authoritative. Normalize the artifact and inventory token to the same absolute lexical path inside the repository before comparing them. Preserve existence, repository containment and test-selection restrictions.

## Why

The package runner emits absolute shell test paths while an artifact may be recorded relative to the repository. Comparing those strings directly rejects the same listed file and can block finalization despite suite coverage.

## Limits

This establishes membership of the listed shell script. It does not infer indirect Node or other dependencies by parsing shell contents, and it does not resolve symlink aliases into inventory membership.
