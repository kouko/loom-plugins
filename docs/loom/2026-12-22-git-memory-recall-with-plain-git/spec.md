# git-memory recall with plain git — spec
intent: 2026-12-22-git-memory-recall-with-plain-git@847aa3c1
pre-build-review: not-required — a reversible deletion inside one skill; no trust boundary, data change or public contract

## Requirements
REQ-1 — Topic recall
  WHEN an agent follows `recall.md` for a topic, the procedure shall search full commit messages with plain git, newest first and capped, then read the matching messages that look relevant. For whats-next, close-out, herdr, visualization and coding-style it shall surface the related decisions. Carried detail: 「改成直接用 git 搜尋，只留下它檢查 commit 的功能」. → Acceptance #1
REQ-2 — Formats and paths
  WHEN a decision was written under a `## Decisions` heading or as a `Decision:` trailer, topic recall shall find it; WHEN the agent asks about a file or folder, the procedure shall list the commits that touched it. Superseded decisions appear beside newer ones, and the agent treats the newer one as current. Carried detail: 「不再自動隱藏已被取代的舊決定」. → Acceptance #2
REQ-3 — Empty result
  WHEN a search returns nothing, the procedure shall have the agent say that no record was found, never that no decision was made. → Acceptance #3
REQ-4 — Verify modes unchanged
  WHEN `memory-grep.sh` runs with `--verify`, `--verify-merged` or `--verify-strict`, the exit code and message shall equal those before the change for the same commit and arguments. → Acceptance #4
REQ-5 — Privacy gate unchanged
  WHEN the privacy gate runs, its script, judge procedure and verdicts shall be the same as before. → Acceptance #5
REQ-6 — Smaller in total
  WHEN the change is complete, `memory-grep.sh` shall have at most half of its 965 lines, git-memory's Markdown fewer words and its tests fewer lines than at 847aa3c1a, with no added file, step or rule standing in for the removed part. → Acceptance #6

## Design decision
- agent-decided: recall uses `git log -i -E --grep=<topic>` and `git log -- <path>` for candidates, then `git show -s` on the relevant ones. Subjects first keep the output small; the message body holds both formats.
- agent-decided: the script keeps its name and its three verify modes. CI-side tests, READMEs and an install test call that path, so a rename would only add edits.
- agent-decided: removed flags fail through the existing unknown-argument error. No compatibility shim.
- agent-decided: tests that exercise only recall go with it, including the old-implementation fixture and golden files. Every verify case stays covered.
- agent-decided: `Supersedes:` stays a valid trailer to write, since the writing format is out of scope; the text that computes liveness from it goes.
- agent-decided: PR bodies are no longer searched separately. Squash commits carry the PR body, and the old search read only the retired `## Memory` section.

## Alternatives considered
- Teach the script to read `## Decisions` — rejected: keeps the 965 lines and adds a parser.
- Remove the script and inline the verify checks as prose — rejected: the exit codes are tested and used.

## Current state evidence
- Forward: `loom-workflow/skills/git-memory/protocols/recall.md` "How to recall" calls `scripts/memory-grep.sh`; it reads parsed trailers and `## Memory` sections only.
- Reverse: `loom-workflow/skills/git-memory/SKILL.md` "Merge and capture verification", `protocols/compose-commit.md` Step 3, `tests/test_loom_plugin_install_layout.py` and `loom-code/tests/local/test-git-memory-delegation.sh` use only the verify modes.
- Error: at 3ac512b58, five topics returned "no memory matches" while `git log --grep` returned 2 to 18 commits each since October.
- Data: since 2026-10-01, 149 of 159 commits carry `## Decisions` and none `## Memory`; two commits in all history carry `Supersedes:`.
- Boundary: `loom-workflow/skills/git-memory/scripts/privacy-scan.py` and `protocols/privacy-judge-spec.md` are independent of recall.

## UI flows
N/A — agent-facing procedure and script; no user interface.
