---
title: "Why a publication hook cannot decide reliably from command text"
type: loom-research
status: concluded
created: 2026-09-19
updated: 2026-12-26
tags:
  - loom/research
---

# Why a publication hook cannot decide reliably from command text

> **Historical note, kept 2026-12-26.** This describes the hook as it stood on
> 2026-09-19, when it refused commands. The hook on trunk now only reminds: a
> command shape it misreads costs one reminder line, and a shape it misses costs
> nothing (`publication_kind` in `loom_checker/rule_checks/push.py`). That
> settles open questions 1 and 2 below in favour of a process gate that warns.
> Rule names, line numbers and "what is open" are left as written then. Read
> this before making the hook refuse on command text again.


The hook is `loom-code/hooks/hooks.json` → `loom_checker.py push --hook`. Claude
Code hands it the **text** of every Bash command the agent is about to run, and
it answers allow or refuse. Its whole job is therefore to read a string and
predict what a shell will do with it.

That prediction cannot be made complete. This entry records why, what was
measured on 2026-09-19, and the question that actually needs deciding — which is
not a parsing question.

## The rules as they stand

| rule | what it decides on |
|---|---|
| `push.attestation` | eleven separate refusals across three files; only one of them is "this branch carries no attestation" |
| `push.contextual-body` | the PR body's nine headings and their substance |
| `push.merge` | `mentions_pr_merge`, a text match: the words `gh`, `pr`, `merge` in order, anywhere in the command |
| `selection.guard` | writes to the selection record store |

`mentions_pr_merge` is deliberately fail-closed and its docstring says so: "it
also refuses commands that merely mention the words … accepted, because `land`
is the only merge path and a false refusal costs a rewording." Whoever wrote it
weighed the false refusals and took them on purpose. That is a decision, not an
oversight, and 2026-09-19 overturned it with no new evidence and had to put it
back.

## What the text rule costs, measured

Refused although nothing is being merged:

| command | what it is |
|---|---|
| `echo 'run <merge> when ready'` | printing a sentence |
| `rg -n '<merge>' docs/` | searching files |
| `cat README.md \| grep '<merge>'` | searching files |
| `man gh \| grep -A2 'pr merge'` | reading a manual |
| `git commit -m 'docs: explain <merge>'` | a commit message |
| `cat > notes.md <<'EOF' … EOF` | writing a document that quotes the command |

The last one is the reported defect. The same bytes through the Write tool are
allowed, because file-writing tools return at `command_handlers/push.py:253`
before any git rule runs. A Bash heredoc is still Bash, and `_shell_segments`
splits on newlines, so the body is read as a list of commands.

It fires on the agent's own work, several times a day. It fired three times on
the session that wrote this entry, each time on a command that was documenting
or searching.

## What replacing it with a parser costs, measured

Removing `mentions_pr_merge` and recognising merges structurally instead —
including a widened prefix skip for shell grammar and wrapper options — let
**eleven real merges through**. Each was confirmed twice: the hook exited 0, and
a real bash ran the command with the dangerous program stubbed out.

| form | why the parse missed it |
|---|---|
| `bash -lc '<merge>'`, `sh -ec '<merge>'` | bundled short flags; only a bare `-c` was matched |
| `bash -cl '<merge>'` | the bundle was matched by its last letter |
| `bash -c -- '<merge>'` | `--` ends option parsing and the script is the next word |
| `<gh> pr \<newline>merge 7` | continuations were not joined before tokenising |
| `/path/GH -R o/r PR Merge 7` | subcommands compared case-sensitively |
| `<gh> pr $'merge' 5`, `$"merge"` | `shlex` leaves `$merge`; ANSI-C and locale quoting are not its job |
| `cat <<EOF \| bash` | the body was carved out of the pipeline that executes it |
| `xargs -n1 bash <<EOF` | a wrapper option hid the interpreter |
| `source /dev/stdin <<EOF`, `. /dev/stdin <<EOF` | neither is a shell program, so the body read as content |
| `bash <<<'<merge>'` | a herestring handed to an interpreter is read by nobody |
| `sudo -n <merge>` | one wrapper-option table applied to every wrapper, so sudo's valueless `-n` ate the program word |

They were found in three waves — the suite, a reviewer, an adversary — and each
wave found forms the previous one had not. The list is open-ended, because it is
a list of shell syntax.

Two further forms were confirmed open on the trunk as well, so they are not
regressions: `bash <<<'git push …'` and `bash -c -- 'git push …'`.

## This has a name and a literature

Adversa AI and the Cloud Security Alliance published **GuardFall** on
2026-06-30: a survey of eleven open-source AI coding agents' command-safety
filters, of which ten were bypassable. The stated root cause is the same one
measured above — "safety filters inspect commands as literal text, while the
bash shell quietly rewrites that text through quoting, variable expansion,
command substitution, and piping before it ever executes" — and the note is
explicit that patching any single tool's list does not address it, "the
underlying evaluation model must change."

The one agent that held up, Continue, "tokenizes the command using shell-aware
parsing, detects variable expansion before it happens, recursively evaluates
command substitutions, **inspects pipeline destinations for interpreters such as
`sh` or `python`**, and only then compares the fully resolved command against an
explicit denylist." The emphasised clause is the `cat <<EOF | bash` hole above,
found independently here on the same day.

CSA's recommendation is architectural: "agents should run inside isolated,
disposable environments by default, with shell access mediated by an evaluator
that reasons about post-expansion command semantics rather than pre-expansion
text, and with human review reserved for actions a sandbox cannot safely
contain."

A companion argument is that an allowlist "names the _program_, when what you
care about is the _effect_", and that once the list admits anything that can run
other code — a test runner, a build tool, a linter with plugins — "argument
inspection becomes theater."

Sources:
- https://labs.cloudsecurityalliance.org/research/csa-research-note-guardfall-ai-coding-agent-shell-injection/
- https://adversa.ai/blog/opensource-ai-coding-agents-shell-injection-vulnerability/
- https://dev.to/darkaxiom/why-command-allowlists-dont-protect-your-ai-coding-agent-68i

## The distinction that decides this, and that was missing all day

GuardFall is about **security** gates: an adversary is actively looking for the
gap. The publication gate is a **process** gate: it exists so a cooperative
agent does not publish before the verification steps have run. Nobody writes
`source /dev/stdin <<EOF` to sneak a merge past their own process.

| | security gate | publication gate |
|---|---|---|
| who it stops | someone evading it | someone forgetting |
| cost of a bypass | high | low |
| cost of a false refusal | tolerated | paid several times a day |
| completeness worth buying | yes | unclear |

On the machine that reported this, the security layer is elsewhere and untouched
by anything here: `permissions.deny` in settings, `dcg`, `cc-safety-net`, and a
personal bash guard. The publication gate sits on top of all four.

Measured on that machine, the publication gate is the **only** layer that stops
an ordinary `git push` or `gh pr create` at all. It is also the only one that
refuses a search or a printed string.

The eleven holes above were treated all day as blockers. Under a process-gate
threat model most of them are theoretical, and the false refusals are not.

## What is open

1. **What should this gate optimise for?** Completeness against an adversary who
   does not exist, or the daily cost of false refusals? Everything else follows
   from the answer, including whether the heredoc carve-out is worth its ~120
   lines of shell parsing.
2. **Should the outcome be a refusal or a warning?** A refusal the agent cannot
   satisfy converts a verification requirement into a typing requirement: the
   user runs the identical command with `!` and nothing has been verified.
   `2026-09-18-blocked-publish-names-the-legal-routes` (#30) addressed the agent
   handing the command back, and has **not been observed in practice since** —
   its effect is unmeasured, and that measurement is the cheapest next step.
3. **If a downgrade is ever taken**, it applies to the hook's own call only.
   `command_handlers/publish.py:438` and `command_handlers/land.py:954` share
   `_cmd_push`; opting either in would let `publish` print
   `Attestation validated for <head>` for a branch carrying none, and let `land`
   merge unverified work.
4. **`gh api …/pulls/<n>/merge` is refused by no layer**, text rule or parser,
   and never was. It is the one hole that matters under either threat model.

## What is not open

- The text rule stays until question 1 is answered. Removing it was tried on
  2026-09-19 and cost eleven real merges; the branch was abandoned.
- Any downgrade stays out of `publish` and `land`, per point 3.
- Repository-local or git hooks are excluded by `PRINCIPLES.md` Fixed choices
  ("Host-installed plugin hooks … never repository-local or git hooks"), so the
  sandbox-shaped remedies in the literature do not apply to this gate as it is
  currently specified.

## Evidence kept

The measurements above are the record. The two unpushed branches they came from
(the abandoned downgrade, and the abandoned text-rule removal with its 43-attempt
adversary probe file) were not kept in the repository.
