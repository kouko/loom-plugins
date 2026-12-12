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
