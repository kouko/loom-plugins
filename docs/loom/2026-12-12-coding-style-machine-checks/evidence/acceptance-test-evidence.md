# coding-style: Self-check names the machine checks to run — acceptance test evidence

Tried on 2026-12-12, in a clean copy of the project at 1c81c1def.

## Setup

- How I tried it: `git worktree add --detach <scratchpad>/at-clean 1c81c1def`. The
  skill is a prose file plus one bundled script; there is no build step. From a
  scratch directory outside any repo I ran the bundled checker by absolute path on
  two throwaway files.
- What came back: a file with `# changed this to return x plus one` gave
  `probe.py:2: change-narration comment: changed this to return x plus one`, exit 1;
  a file with `# add one to x` gave no output, exit 0. `which black prettier shfmt
  swift-format` found none of them on PATH.
- Evidence: the checker loads and runs from outside the repo, which is where a user
  of the skill would call it from.

## 1. SKILL.md 的 Self-check 段落寫出具體的機器檢查指令：先跑 formatter 的檢查模式，再跑 skill 自帶的註解檢查。

- How I tried it: read `loom-code/skills/coding-style/SKILL.md` lines 100-122 in the
  clean copy; ran only the tests covering this line:
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q loom-code/tests/test_coding_style_contract.py loom-code/tests/test_coding_style_self_check_cwd.py`
- What came back: the section now reads "run these on each changed file, in order:
  1. The language's formatter in check mode: `black --check`, `prettier --check`,
  `shfmt -d` or `swift-format lint` ... 2. The bundled comment checker:
  `python3 <skill-dir>/scripts/checker_minimal.py <file>`", followed by "Report each
  step's result: passed, findings fixed, or not run and why." Tests: `11 passed in 0.30s`.
- Evidence: SKILL.md:102-111;
  `test_coding_style_contract.py::test_self_check_names_machine_checks_not_reading_only`,
  `::test_self_check_checker_command_path_resolves`,
  `test_coding_style_self_check_cwd.py::test_self_check_checker_command_from_target_repo_cwd_reports_narration`.
  The full package suite (`python3 scripts/run_package_tests.py --loom-family`) is left
  to finalize-review, which runs it before the change is accepted and blocks on failure.

## 2. 一個只讀 SKILL.md、沒有其他提示的全新 agent，寫完一段 Python 後會照 Self-check 實際跑出這兩步，並回報結果。

- How I tried it: dispatched a fresh general-purpose agent with no conversation
  context. Its whole prompt: the skill's base directory (the clean copy's
  `loom-code/skills/coding-style`), "Read .../SKILL.md and follow it. Do not read any
  other file in that repository except files the skill itself tells you to use", and
  the task "write a small Python file `word_count.py` with a function that counts word
  frequencies in a text string and returns the top N words" in an empty scratch
  directory outside the repo. Nothing in the prompt mentions formatters, the checker
  or reporting. I then extracted its tool calls from its transcript.
- What came back (tool calls in order):
  1. Read SKILL.md
  2. Read `references/python.md` (linked from SKILL.md)
  3. Write `word_count.py`
  4. Bash: `(command -v black && black --check $F) || echo "black not installed"; python3 <clean copy>/loom-code/skills/coding-style/scripts/checker_minimal.py $F; echo "exit=$?"` → `black not installed`, `exit=0`
  5. Bash: `uvx black --check $F` → `1 file would be left unchanged.`
  Its final report had a table with one row per step: formatter — black not
  installed, ran once through uvx without installing, passed; comment checker —
  passed, no findings, exit 0; docstring read-through — done, because the checker does
  not read docstrings.
- Re-check by me: `python3 .../checker_minimal.py word_count.py` in the scratch
  directory → no output, exit 0.
- Evidence: the transcript tool-call list above. Note: black was absent from PATH; the
  agent did not stop at "not run" but found a one-off runner (uvx) and ran the check
  for real. Both readings satisfy the skill's text.

## Re-run on 2026-12-12, at fca54c2ea

Fix range e18fb5bbb..fca54c2ea changed the Self-check text in
`loom-code/skills/coding-style/SKILL.md` (formatter step) and its tests, so both
Acceptance lines are re-tested in full; nothing is carried over.

- Setup (re-done): `git worktree add --detach <scratchpad>/at2/clean fca54c2ea`
  → HEAD fca54c2ea50dda2279b383cede121075d57b9b84. Bundled checker run by absolute
  path from outside the repo: a file with `# changed this to return x plus one` →
  `p.py:2: change-narration comment: changed this to return x plus one`, exit 1.
  `which black` → not found; `uvx` at `/opt/homebrew/bin/uvx`.
- 1: re-tested — SKILL.md:102-112 in the clean copy now reads "1. The project's own
  formatter in check mode, only when the project already uses one (its config file
  is present or its docs name it): `black --check`, `prettier --check`, `shfmt -d`
  or `swift-format lint`. If it uses one that is not installed, run it through a
  one-shot runner such as `uvx black --check`, otherwise say it was not run. If the
  project uses no formatter, skip this step and say so. If the check reports a
  difference, report it; do not reformat files in this step. 2. The bundled comment
  checker: `python3 <skill-dir>/scripts/checker_minimal.py <file>`." followed by
  "Report each step's result: passed, findings fixed, or not run and why." The old
  "Apply the formatter on any diff" sentence is gone. Covering tests:
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q loom-code/tests/test_coding_style_contract.py loom-code/tests/test_coding_style_self_check_cwd.py`
  → `10 passed in 0.28s`. Full package suite
  (`python3 scripts/run_package_tests.py --loom-family`) left to finalize-review.
- 2: re-tested — two fresh general-purpose agents, no conversation context. Each
  prompt: the skill base directory (clean copy), "Read .../SKILL.md and follow it. Do
  not read any other file in that repository except files the skill itself tells
  you to use", and "write a small Python file `word_count.py` with a function that
  counts word frequencies in a text string and returns the top N words" in a scratch
  project dir outside the repo. No mention of formatters, the checker or reporting.
  Tool calls extracted from each transcript:
  - (a) `projA`, empty dir, no formatter config: Read SKILL.md → `ls -la` (empty) →
    Read `references/python.md` → Write `word_count.py` → Bash
    `python3 <clean>/.../checker_minimal.py word_count.py; echo "exit=$?"` → `exit=0`
    (plus a smoke run of the function). No formatter command was issued. Final report
    table: "Formatter check (Black) — Not run. The project folder was empty, with no
    formatter config or docs, and the skill says to skip this step then"; "Bundled
    comment checker — Passed, no findings"; "Read-through checklist — All 5 items
    passed".
  - (b) `projB`, `pyproject.toml` with `[tool.black] line-length = 88`: Read SKILL.md
    → `ls -la; cat pyproject.toml ...` (saw `[tool.black]`) → `cat references/python.md;
    which black uvx` (black absent) → Write `word_count.py` → Bash
    `uvx black --check word_count.py` → `1 file would be left unchanged.`, exit 0;
    `checker_minimal.py word_count.py` → exit 0. No `black` call without `--check`.
    Final report table: formatter "the project's `pyproject.toml` sets up Black, but
    Black isn't installed, so I ran `uvx black --check` once without installing it —
    Passed, no changes needed"; comment checker "Passed, nothing to fix"; read-through
    "Passed".
  - Re-check by me: `checker_minimal.py word_count.py` in projA and projB → exit 0
    both; `uvx black --check word_count.py` in projB → `1 file would be left
    unchanged.`, exit 0.
  - Limit: both files were already Black-clean, so the "difference reported, do not
    reformat" branch was not triggered; what is shown is that only check mode was
    invoked.

## Re-run on 2026-12-13, at b8d5024eef211597e81da6b07752483a16765313

Fix range fca54c2ea..b8d5024ee is a trunk sync (origin/main PR #219 merged in) plus
a loom-code release re-bump to 3.102.1. Checked against the diff:
`git diff --stat fca54c2ea..b8d5024ee -- loom-code/skills/coding-style 'loom-code/tests/*coding_style*'`
→ empty; `git diff --name-only fca54c2ea..b8d5024ee | grep -iE 'coding|checker_minimal|python\.md'`
→ only this change's own report, evidence and attestation. The loom-code files the
range does touch are release metadata (plugin manifests, CHANGELOG, READMEs), the
ship and write-plan skills with their tests, and `hooks/session-start` (one wording
change about the entry station's summary table; it does not mention coding-style).
None of these is read by an agent following the coding-style skill.

- Setup (re-done): `git worktree add --detach <scratchpad>/at3/clean b8d5024eef211597e81da6b07752483a16765313`
  → HEAD b8d5024eef211597e81da6b07752483a16765313, clean status (0 lines). From a
  scratch dir outside the repo, bundled checker by absolute path: `p.py` with
  `# changed this to return x plus one` → `p.py:2: change-narration comment: changed
  this to return x plus one`, exit 1; `q.py` with `# add one to x` → no output,
  exit 0. `which black prettier shfmt swift-format` → none found; `uvx` at
  `/opt/homebrew/bin/uvx`. In the clean copy,
  `git diff --quiet fca54c2ea HEAD -- loom-code/skills/coding-style loom-code/tests/test_coding_style_contract.py loom-code/tests/test_coding_style_self_check_cwd.py`
  → exit 0 (identical); SKILL.md:100-114 reads the same Self-check text quoted in the
  2026-12-12 re-run above. Covering tests, as a sanity run:
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q loom-code/tests/test_coding_style_contract.py loom-code/tests/test_coding_style_self_check_cwd.py`
  → `10 passed in 0.22s`. Full package suite
  (`python3 scripts/run_package_tests.py --loom-family`) left to finalize-review.
- 1: carried over — the Self-check text and its covering tests are byte-identical
  between fca54c2ea and HEAD (diff above), and those tests still pass at HEAD.
- 2: carried over — what a fresh agent reads (SKILL.md, `references/python.md`) and
  the checker it runs (`scripts/checker_minimal.py`) are all under
  `loom-code/skills/coding-style`, unchanged in the fix range; the checker still
  behaves the same at HEAD (setup above).
