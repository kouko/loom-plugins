# Historical program source records

`recorded-program-sources.json` preserves all 18 historical experiment and
fixture source files as inactive data. Its `original_relative_paths` mapping
uses the original repository-relative path as each key; each record states its
kind, history and exact source text. All 18 source strings were encoded as
UTF-8 and compared with both the original file bytes and committed HEAD bytes
before removing the runnable copies.

The inventory is three baseline helpers (`fixture-input.py`, `operation-log.py`,
`summarize.py`), ten candidate `snapshots/<case>/src/export.py` fixture copies,
the candidate `trace-runner.py`, two iteration-2 outcome checkers, the
iteration-3 outcome checker and `loom-memory-candidate-proof.py`. A scan of the
entire change store and all branch changed files used the checker's program
suffix, executable-mode and shebang checks; no additional store programs were
found. The other three changed programs are existing package test modules.

Paths and commands in older traces, assessments and execution results describe
the historical experiment. The removed paths now identify archive keys, not
current runnable files; those historical commands are not directly runnable
from this checkout. Raw answers, traces, fixture archives, JSON snapshots and
measurements remain unchanged, including earlier failures and limitations.
The JSON snapshots also retain their original fixture program text.

This record supplies source provenance for inspection. It has no runtime
loader, execution adapter, CI hook or finalization execution step. Current
verification reuses the existing package tests; the historical experiments are
not newly executed by archiving their sources.
