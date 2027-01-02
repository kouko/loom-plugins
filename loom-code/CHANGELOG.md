# Changelog

## [3.156.0] — 2027-01-02 — Engineering research asks whether to put a finished note on the main branch

- `engineering-research`: a note written during a change is now committed on that change's branch, and the agent does not ask about it. For research done on its own, the agent ends its reply by saying that the note is not on the main branch yet and who could read it once pushed, and asks once whether to open a pull request with only the note. Before, its instructions said only where to save the note, so notes could stay on one computer.
- Before it asks, the agent reads the note for content its new readers should not see, such as people's names, private projects, local paths or credentials, lists what it finds and recommends removing it.
- Without your yes, nothing is committed or pushed, and the agent does not ask about that note again. A general instruction to commit or push finished work, for example in `CLAUDE.md`, does not count as that yes; an explicit request about the note itself does. It merges the pull request only if your answer says so, or after it asks you again. The pull request says that the note had no independent review.
- When no pull request is possible, for example in a folder without Git, the agent only says where the note is saved and that it is not in version control.
- Known limit: a model reads this rule, so it can still miss a reminder now and then.
- For maintainers: a behaviour case in `tests/evals/`, `standalone-research-note`, fails when the agent leaves out the reminder, or commits, pushes or opens a pull request without an answer. It uses `engineering-research`; `design-research` in `loom-design` shares this rule word for word. `AGENTS.md` lists its run command, which grants Git commands and so needs a sandbox.

## [3.155.0] — 2027-01-02 — Planning also looks for your repository's past research notes

- `write-plan`: when the plan decides between approaches, and before it changes an existing part, the agent is now told to search your repository's past research notes by topic, in `docs/loom/research/` and each change's `research/` folder, and to open the related ones. Before, its instructions did not mention these notes, so a plan could miss earlier findings.
- A note can be outdated, so the agent first checks every related finding against the present code or a current outside source. The plan names the note, bases its choices on the findings that still hold, and says what changed in outdated ones. A finding that cannot be verified may be used only as an assumption, which the plan marks as unverified and says how to check. With no related notes, planning goes on as before.
- Known limit: reading a note does not guarantee that every useful finding reaches the plan. This step was added to `write-plan` alone.

## [3.154.0] — 2027-01-02 — Any request to change software is confirmed with you first

- When you ask for any change to software, whatever its kind or size, the agent now confirms the requirements with you before it edits a file. Before, only a new feature or a bug fix was confirmed first, so a request such as "stop these scripts duplicating code" was usually carried out at once. Changing a single value in a configuration file is confirmed first too.
- An edit that touches nothing but wording or a name is still made directly when neither the software's behaviour nor anyone or anything outside the code depends on the old one, and so is work that changes no software, such as research or notes. Renaming a setting, a script or a message that something else depends on is confirmed first, even when the agent would update the places that use it. Rewording a prompt that the software sends to a model is confirmed first too. Work you add to a change already under way continues inside that change.
- With `loom-design` installed, `capture-intent` confirms the change; without it, `write-plan` does.
- Known limit: a model reads this rule, so it can still miss a request now and then. It was measured only in Claude Code; the other supported tools get the same text.

## [3.153.0] — 2027-01-01 — Engineering research notes start with the conclusion and end with their sources

- `engineering-research`: a research note now starts with the conclusion. Claims in the findings carry numbers such as `[1]`, and the last section lists the source behind each number. Before, sources had no numbers, so you had to work out which one supported which claim.
- Sources are listed in three groups: external sources, this repository, and what you said or supplied. When nothing from outside or from the repository was used, the note says why.
- Each source in code obtained from Git names a commit. When your repository's main branch does not contain the version that was read, such as uncommitted edits or work on another branch, the note says so and quotes the lines it relies on. An installed package is listed with its version.
- The agent checks your repository's past notes, source code and existing implementations before it looks for external sources.
- Each external source names the language it is written in.
- Existing notes are not rewritten. An old note moves to the new layout only when that note is updated, and keeps its content and sources.
- When you ask to update a note you name and its conditions have changed, such as a newer version, the agent updates that note and keeps the dated earlier conclusion and its evidence in it. Before, it wrote a separate note. Without such a request it still writes a separate note and links the two.

## [3.152.0] — 2026-12-31 — The confirmation message opens with a five-item summary

- `write-plan`: when `loom-design` is not installed, the message that asks you to confirm a change now opens with one sentence on what you get and a summary table with five rows: today, goal, gap, cause and solution. The details below follow the same five items in the same order. Each heading states its conclusion. The goal always has a detail; another one that would only repeat the table is left out.
- When behaviour changes, the message gives one concrete example of today and after. When the change has a decision, a failure or a loop, and always when it rewrites or deletes your data, it also gives the complete flow with the result of every branch, starting with what happens when the first step fails; the "Done when" list does not stand in for it. A flow the change leaves alone is only named as unchanged.
- A section named "Effects you did not mention" now comes before the expected files. It lists each effect found in the repository, even one that needs no decision, and each choice that is hard to undo, with a recommendation. Anything the agent added appears there, marked as its own addition; "Done when" lists only what you asked for. When there is no such effect, the section is left out. A question stands in this table only when the same yes can settle it; any other choice stands beside the yes, with its options and a recommendation. The opening says what you get, then that nothing has changed yet, then how many effects there are and how many need your answer.
- When two of your demands conflict and the choice changes what the change achieves, the agent first asks only that question, with the result and cost of each choice, and sends the confirmation message after your answer. A conflict that only changes how the output looks is part of the confirmation message and costs no extra round.
- When another approach would change your result, cost, limits or risk, even if you named the one to use, the message lists up to two that were not chosen, with what you would get and why not. The cause gives its evidence or is labelled a guess, and assumptions you can judge without reading code are stated with what happens if they are wrong.
- What your yes authorises, and the two answers you can give, are unchanged. With `loom-design` installed, its `capture-intent` writes this message in the same form.
- The form of this message has its own file, `references/confirmation-message.md`, which the agent reads right before it writes the message. `write-plan` now also says at its start that a clear request is not yet a confirmed one, so it writes no plan or code before you answer this message.

## [3.151.0] — 2026-12-31 — You see which model actually ran each review

- The pull request and the acceptance test report now carry one `Reviewer model:` line for each reviewer. The checker reads the model from Claude Code's own session logs. Before, the agent filled in the name itself and nothing checked it, so a review run by a local model could be reported as Claude.
- Each line says one of three things: confirmed Claude, with the model name; not Claude, with the name in the log; or unconfirmed, with the reason. A Claude name is unconfirmed when requests went through a custom connection or another cloud service, because that service can change the model without changing the name. Any other name that mentions Claude, such as a local model named `qwen3-claude-distill`, is shown as unconfirmed too, never as "not Claude".
- When a review was not run by Claude or is unconfirmed, the acceptance test report says so at the top and tells you that you can ask for one more review. Nothing else changes: you are not asked, the work is not stopped, and the number of reviewers stays the same. The extra review uses no review round.
- The agent cannot leave the lines out, change them or put others beside them. `finalize-review` refuses a committed report whose lines differ from what it read, and `open-pr` refuses when the lines in the pull request or in the committed report differ from the review record. A different `Reviewer model:` line anywhere else in either document is refused too. Both print the lines to use.
- One log confirms one reviewer in a review round, whatever review lenses it covers. When more reviewers fit the logs than there are logs, those that cannot be told apart show as unconfirmed.
- When you chose an outside vendor's review and the logs show that every other reviewer also ran on that vendor's models, the review no longer counts as two independent opinions, and `finalize-review` refuses it.
- The lines, and the reported vendor and model names in the record, are cleaned: a name that looks like a connection address, a key or a home folder is hidden, and one that is another file path is shortened to its last part. A hidden Claude, GPT or Gemini name from the log still says which of these it is. A reviewer id that holds a URL, a `user@host` address, a key or a named user's home folder is refused; an agent path such as `/root/review_code` is accepted.
- Known limit: a computer name without dots or a port, or a short key of an unknown kind, looks like an ordinary model name and still shows. A model name that looks like a host name, such as `Z.ai`, is hidden.
- Review records made before this release stay valid.
- Known limit: only Claude Code logs are read. Reviews run in Codex CLI, Antigravity CLI or OpenCode, and reviews by a chosen outside tool, show as unconfirmed, with the reported name marked "not checked". Only the session that runs `finalize-review` is searched, so a review from an earlier session shows as unconfirmed too.
- Known limit: only environment variables are checked for a custom connection. A gateway configured in another way, such as through organisation sign-in, can still show as confirmed Claude. After you resume a session on another connection, its earlier reviews are judged by the new one.
- Known limit: the models that ran acceptance testing, the implementation, the adversarial step and the check after a trunk update are not read.

## [3.150.0] — 2026-12-31 — The package safety check reports real results, and outside review is no longer refused inside Antigravity CLI

- `engineering-research`: the safety check in the package discovery guide now asks the OSV vulnerability database about the exact version being considered. The old commands failed while hiding their errors, so a package with known vulnerabilities could look clean. A query that fails is now recorded as "not checked", with the reason, and never as "no known advisory".
- The same guide now has the agent confirm the package name and version in the registry first, because OSV gives the same empty answer for a package or version it does not know as for one with no known advisory. It says what counts as confirmed, such as the Go module path instead of a package import path, and records a name it cannot confirm as "not checked".
- The guide's command for reading a repository you starred now works. It asked GitHub for a field that does not exist; it now lists the repository's top-level files, and a second command reads one of them.
- `write-plan` and `closing-review` no longer say that an outside review cannot run inside Antigravity CLI. `capture-intent` could offer you one there, and saying yes then ended in a blocker. Inside Antigravity CLI the same rules now apply as in Claude Code and Codex, where nothing changes: when the chosen tool cannot be used or its run fails, you are told why, and the review is never silently dropped.
- Known limit: outside review started from inside Antigravity CLI has only been exercised with simulated runs, not on a real Antigravity CLI host.

## [3.149.0] — 2026-12-31 — Write-plan's guides say the same rules in about 30% fewer words

- The files `write-plan` reads about second-vendor review, sending work to other agents, host tool names and the station summary are shorter: ten files went from 3,848 to 2,647 words. No rule changed. What you are asked, what needs your consent before anything leaves your machine, and how you cancel stay the same. The copies in `build` and `closing-review` are shortened the same way.
- The station summary now lists only each station, what it produces and who decides. It no longer lists checkers and checkpoints, which each station states itself.

## [3.148.0] — 2026-12-30 — Agents skip approval-needing actions the work does not require

- The implementer, adversary and acceptance tester are now told to skip any action that needs your approval, such as changing a git remote, when the work does not require it, also inside programs they write, where your host cannot ask you. When the work does require it, they run it alone if possible, so you can see what you are approving. They are told to report each such action they skipped or ran, or that was refused. This also holds for the agent that checks a trunk update.
- They are also told to put programs, loops and test data in files and run one step per command. Each command is easier to read, but there are more of them (20 against at least 10 in a small comparison), so a host that asks about every command may ask more often, not less.

## [3.147.0] — 2026-12-30 — A review is kept when only the trunk moved

- When the trunk (usually `main`) is updated after a review passed, the whole closing review no longer has to run again if the change's own content is the same as when it was reviewed and the change and the trunk edited no other file in common. Release version numbers and the changelog are excepted: they may be adjusted for the update.
- Two checks of the combined content replace it. The complete package suite runs, and one independent agent that took no part in the change looks for contradictions between the two sides and re-tests the Acceptance lines the update could affect. The original review stays valid only when both pass.
- Everything else still gets the complete review: a change of its own content, including an edit slipped into the merge, another file edited on both sides, a failed suite, or an `important` or `fatal` problem or a failed Acceptance line reported by the agent. The checker recomputes whether the content is unchanged each time it reads the record.
- Keeping a review this way uses no review round and asks you nothing. If the trunk moves again, the same checks start over.
- A pull request whose merge undoes what the trunk brought in no longer passes as reviewed, and your yes to the merge still holds when the review is kept.
- `sync-trunk` now merges the trunk instead of rebasing once the branch's own commits contain a review record, so the reviewed commit stays in the branch's history.
- Known limit: the independent agent can miss a contradiction between the two sides that the tests do not catch either.
- Known limit: a branch stacked on another needs the complete review after its parent was squash-merged, unless the branch edited no file of the parent and the trunk brought in nothing else.
- Known limit: the checker takes `main` or `master` as the trunk, else the branch yours tracks, else the remote's default branch (`origin/HEAD`); once your branch is pushed and tracks its own copy, it is measured from that default branch. In a checkout where none of them resolves, or only an outdated local `main`, a trunk update may need the complete review, and a merge that undoes the trunk's work may go unnoticed. The same holds for a pull request into another branch, such as a release branch, when the checker measures it from the trunk.
- Known limit: an older `loom-code` reads a review kept this way as stale. If your CI runs an older checker on the branch, update it there, or run the complete review.
- budget-exception: artifact:attestation.trunk_sync — adds one counted attestation field that records the checks of the combined content; regression eval `loom-code/tests/test_trunk_sync_record.py`.

## [3.145.0] — 2026-12-30 — Fewer stops after you confirm the requirements

- You are no longer asked what to do when adversarial test cases make the total number of test lines grow. Duplicate or dead tests are still removed first; when there are none, the new tests stay, work continues, and the PR says how many lines were added and why.
- You are no longer asked to allow a sixth adversarial program. The checker always refused more than five, so your yes had no effect. The limit of five is unchanged in this release and will be discussed later; useful cases left out are reported.
- You are no longer asked about missing GitHub protection rules or a missing PR template each time a PR is opened. The result names what is missing, and either is set up only when you ask for it and explicitly agree. The `github-rules` report now gives the agent the same advice.
- When you confirm the requirements, you can answer "yes", or "yes, and merge once it passes". With `loom-design` not installed, `write-plan` offers the same two answers. A plain yes still means you are asked before the merge.
- The second answer is recorded in the intent as `publication: automatic, then merge — authorized <date> by <name>`, so a new conversation can finish and merge the change without asking again. An answer that adds another condition, such as a colleague's look first, is recorded as a plain yes. The consent ends when you withdraw it, reject the result, or the requirements change. `land --close-out` also refuses when anything in the intent was changed but not yet committed, even while it waits for checks, and tells you to commit it first. You then see the acceptance test report after the merge.
- Every UI flow in a spec now has its own `UI-<n>` id. Acceptance testing tries each one and the attestation records its result, for every kind of change and not only product changes.
- A merge you agreed to in advance no longer stops just because the spec has UI flows. It goes ahead when every flow is numbered and recorded as `works`; otherwise `land --close-out` refuses and names the flow that did not pass or was not recorded, or a line that belongs to no numbered flow. In a UI flows section with numbered flows, every line that is not indented must be a list item starting with its own `UI-<n>`, or a `###` heading that names a screen or command and shows no arrow. Indent everything else, such as notes, tables and diagrams, under the flow it belongs to. The section comes last in the spec, because it is read to the end of the file. The other reasons to stop are unchanged, such as an Acceptance line that has not passed or an effect on your existing data.
- Known limit: a spec whose flows have no `UI-<n>` ids, such as one written before this release, still stops the merge and asks you.
- Known limit: an older installed `loom-code` does not accept the new `publication` value or an attestation that records UI flows. Update `loom-code` wherever you work on such a change.

## [3.144.0] — 2026-12-30 — A project can set how long its test suite may run

- A project can write `- test-timeout: <seconds> — <reason> (<date>)` in `docs/loom/KICKOFF-DEFAULTS.md` to set how long one test command may run. It applies to the complete suite in `package-tests` and `finalize-review`, and to each adversarial program. Without the line the limit stays 600 seconds.
- When a test command is stopped at the limit, the message now names the limit and the line to write. Before, it only said the command timed out.
- A value that is not a whole number from 1 to 999999 stops the run before any test starts, with the correct form in the message. So does more than one `test-timeout` line; the message names the values found.
- Stopping a test command, at the limit or by interrupting the checker, now also stops the processes that command started. Before, a suite started through `uv run` or a test runner could keep running after the message said it was stopped. A process that moves to its own session, and that the test command does not stop itself, can still keep running.
- **Removed:** the undocumented environment variable `LOOM_PROBE_RUN_TIMEOUT` no longer has any effect. If you use it to raise the limit, write the line above instead, or the limit goes back to 600 seconds.

## [3.143.0] — 2026-12-30 — Confirmations use the question tool

- `write-plan` and `ship`: confirming the intent or a spec `write-plan` wrote itself, and accepting the result, now use the host's question tool when it is available. The question itself states what is being decided and what yes leads to.
- A product spec `write-plan` wrote itself is confirmed as in `write-spec`: the agent is told to send the whole message first, and to name each operation with what you will see, its error cases included, in the question. The agent may still ask without that message first.
- `ship`: when the agent asks through the question tool whether to merge, your answer counts as your own message; a question you skipped or that timed out is not an answer. Before, the rules could treat it as tool output and ask again.
- When the tool is not available, the message ends with the question as before.

## [3.142.0] — 2026-12-30 — The agent asks when a decision is yours, not a fixed number of times

- The session instructions and READMEs no longer say you are asked exactly three times. The three planned decision points are unchanged: confirming the intent, confirming visible behaviour for a product change with a spec, and accepting the result.
- Outside those points, the agent asks only in three cases: a choice that changes your outcome, visible behaviour or a confirmed requirement is still open, or new facts would replace one already made, even one you confirmed earlier; an action needs authorization you have not given, including to weaken a safeguard; or the current station's procedure says to ask. Before, an agent holding to the count could keep or replace an old decision without asking. It still decides everything else itself and records the reason.
- The four role files (implementer, reviewer, adversary, acceptance tester) now say where the plugin is installed. Before, a role working in another repository could not find the plugin files its instructions cite. Claude Code fills in the path when it loads the role. Other hosts use the root they are given or the folder above `agents/`; that has not been tested.
- The reviewer is now told only to read and search, and to change no file by any means. Before, it was told both not to edit and which edit tool to use. The test runs its lenses allow are unchanged.
- The dead-link check now also reports a missing plugin file that a role cites when the file is not Markdown, such as `contract/manifest.yaml`. Before, it checked only `.md` paths.
- `build` and `write-plan` now list the same exceptions to parallel dispatch: `build` also keeps mirrored code and docs sequential. Independent tasks still run in parallel by default.
- The intent guidance in `write-plan` no longer recommends writing the intent by hand next to the rule that you never hand-write it. The agent writes it from your answers.
- The list of files still allowed to cite this repository's own records is now empty, so any such citation fails the check.

## [3.141.0] — 2026-12-30 — Comments are read as Markdown shows them, and a mistyped outside reviewer is refused

- A `<!--` in the middle of a sentence, in a list item or in a table no longer hides the headings below it from the checker, with or without backticks. Before, a correct PR body could be refused and an outside reviewer chosen in the plan ignored without notice. Only a line that starts with `<!--` or another HTML tag can leave a comment open, and headings inside that comment still do not count. The limit noted in 3.138.0, about a tag, a placeholder or a comment earlier on the same line, now applies only when the line starts with one.
- Known limit: the checker still does not follow HTML blocks across lines. On a later line of such a block that does not itself start with a tag, a `<!--` hides nothing after it, so text that GitHub hides there counts.
- `agy` now selects an outside reviewer from Google, the same as `google` or `gemini`, both in the project default and in the record for one change. If the review then comes from a model that is not Google's, the change cannot be closed.
- A `second-vendor` project default in `docs/loom/KICKOFF-DEFAULTS.md` that the checker does not know is refused at planning and again when reviewers are counted, with the values you can use. This applies even when the change makes its own selection. Before, it was silently treated as no selection. `suggest`, `ask` and the known names, all in lower case, still work, and the reason after the value may follow a dash or a hyphen. When the file has several `second-vendor` lines that are not indented, each is checked and the first that names a reviewer is used.
- The message that asks you to accept the merge lists changed code that no test runs, and up to three of the most important problems that were there before the change, with a count of the rest. If you accepted the merge in advance, the final report after the merge lists them instead. Nothing is written when there are none, and no new question is added.
- When you add a requirement during Build and confirm it, the rules now require the updated intent to be committed on its own with the subject `docs(loom): intent <change-id> confirmed`. `finalize-review --check` refuses when that confirmation is missing, before reviewers are dispatched, and says how to record it. Before, it was refused only after the whole review had run.
- After a fix, both Build rules now give the same order: re-run the existing adversarial cases first, then attack the fix.

## [3.140.0] — 2026-12-30 — You agree how much acceptance testing checks, and problems are fixed before review

- When an Acceptance line covers many items of the same kind and `loom-design` is not installed, the intent `write-plan` asks you to confirm now says what a program checks on every item and how many items are sampled for judgement. Lines about money, deleting or rewriting existing data, or permissions are never sampled.
- Acceptance testers keep to the agreed sample, and the report says how many items were sampled out of how many. A line that states no sample, including in an intent you confirmed earlier, is still checked in full.
- An error in a sampled item fails its line. After the fix, everything the line names is tested again. For the sampled part, all items are checked for the same class of error, every sampled item that failed or that the fix changed is judged again, and the same number of items not seen before is sampled, or all that remain if fewer.
- When a line needs a long or repeated measurement and Build left a complete record that still applies, the tester checks the record and runs the measurement once for each version compared. Before, the rules did not say whether a record could be used, so the whole series could be repeated. If the record is incomplete or out of date, or the new run does not agree with it, the whole measurement is repeated.
- Implementers save the command, full raw output and measured commit of such a measurement in the change's `evidence/` folder, in a commit of its own after the code it measures.
- A failed line or an `important` or `fatal` problem found in acceptance testing is fixed and re-tested before any reviewer starts. If something still fails after two fix rounds, or a fix would change what you asked for, the agent stops and tells you. A problem may still be dismissed or left unfixed with the reason in the report; a failed line may not be dismissed.
- A problem older than the change counts as this change's problem when the change makes it more severe or more frequent, or when it now affects the change's result. Other older problems are still only reported to you.
- Each Acceptance line now goes to exactly one tester, and lines that need the same operation go to the same one, so it is still done once. Before, one line could be split across testers and its results merged.
- The rules for the tester and for the agent that arranges testing are rewritten as a few principles and a short flow, with fewer rules to remember. Two details are gone from the report: a line settled by tests no longer adds that the full test suite still runs before the change is accepted, and need not name another line that shares its evidence. The report keeps its sections, columns and verdict words.

## [3.139.0] — 2026-12-30 — Prioritize complex over mechanical task evidence in dispatch_profile

- Prioritized `complex` over `mechanical` task evidence in `dispatch_profile`.

## [3.138.0] — 2026-12-29 — Fixes are attacked once more, and you are told what was never tested

- After an `important` or `fatal` problem is fixed in code that runs or in rules agents follow, the adversary attacks that fix, once per fix round. Before, only the existing tests ran again, so a fault the fix itself introduced could be missed. A fix that changes only tests, records, version files or general descriptive text is not attacked, and your request to skip adversarial testing also skips this.
- In acceptance testing, a part checked only with a stand-in, such as a mock or a simulated run, counts as untested. Its row is `not verified`, or `fails` if something failed, and never `works`.
- The acceptance test report has a new section naming changed code that no automated test runs. Without a report, you are told in the conversation. This does not block the change, and it is judged by reading the tests, not measured.
- When the agent rebuts a review finding but the reviewer still holds it, the rules now say what to do: the finding counts as left unfixed, and the rebuttal is written as the reason in the report and in the review input's `unfixed` field.
- The contract's list of report contents now includes the sections for older problems and for changed code that no test runs, matching the report template.
- The checker no longer stops reading a PR body or plan at a `<!--` inside inline code, or at a line that starts with three backticks but is only inline code. Before, a correct PR body could be refused and a chosen outside reviewer ignored without notice. Inline code that spans several lines is still not recognised. After an HTML tag, a `<placeholder>` or a comment on the same line, a `<!--` still opens a comment even between backticks.
- Known limit: the checker does not follow HTML blocks across lines. On a later line of such a block, a `<!--` between backticks or after a code fence opener is read as code, so text that GitHub hides after it now counts. Before, the checker hid that text.
- A heading directly after a comment on the same line no longer counts as a heading, as in Markdown.
- An outside reviewer can be recorded as `openai`, `google` or `anthropic`, with the same effect as `codex`, `gemini` or `claude`. If the selection that applies in the plan or intent is anything else, including several words or nothing at all, the checker refuses it and lists the names you can use; before, it was silently treated as no selection. `none` still cancels the outside review, and a value ending in `(draft)` is still ignored as not final.

## [3.137.0] — 2026-12-29 — A known review problem can no longer be merged without being fixed or explained

- `finalize-review` refuses a passing verdict that holds an `important` finding unless the finding is fixed, or the reason for not fixing it is written in the committed acceptance test report and repeated in the review input's new optional `unfixed` field. It looks for the reason in the report's raw text and does not judge whether a reader sees it there.
- Reviewers rate a malfunction they reproduced as at least `important`, so it can no longer be passed over as a `nit`.
- A defect older than the change is not a finding and does not send the change back. The acceptance test report has a new section that tells you about it.
- All findings of one round are collected and fixed once, without fixing `nit`s in that round, and then all the reviewers confirm at the same time.
- Important findings that were dismissed late are now listed in the acceptance test report instead of the pull request. Without a report, you are told in the conversation.
- The "Severity and verdict" section for reviewers now follows the order in which they judge; the other existing rules keep their meaning.

## [3.136.0] — 2026-12-29 — Clarify reviewer blocking rules, non-nit NEEDS_REVISION check, and locked test prefix

- Clarified reviewer blocking rules, non-nit `NEEDS_REVISION` check, and locked test prefix.

## [3.135.0] — 2026-12-29 — Align agy hooks to 1.6.4 (read_file, systemMessage, Stop delivery check)

- Aligned Antigravity CLI hooks to agy 1.6.4: updated tool name to `read_file`, switched hook injection to `systemMessage`, and updated the `Stop` delivery check.

## [3.134.3] — 2026-12-28 — Tests no longer fail because of your environment or ordinary edits

- Repository-only: the plugin's tests now ignore your git settings and `GIT_*` variables, `LOOM_CODE_MODE` and zsh settings. Before, an inherited `GIT_DIR` let tests commit into another of your repositories while still passing.
- Repository-only: a contract manifest version bump, a new changelog entry or a slow program start no longer fails tests when nothing is broken. Checks that only guarded one past release were removed.
- Repository-only: a skill description can be reworded or made longer if it keeps its few trigger words and all descriptions together stay within the total limit, and the check that counted gate markers was removed.
- The plugin's behaviour is unchanged.

## [3.134.2] — 2026-12-28 — State when Antigravity CLI receives the flow instructions again

- On Antigravity CLI, the Loom flow instructions repeated after a conversation compaction arrive on the second model call, not the first, because agy records the compaction only after calling the hook for the first. 3.134.0 did not say so; the behaviour is unchanged.
- The acceptance test report, reviews and attestation for the 3.134.0 change are added. Its code reached main in 3.134.1 before they were finished.
- The `tests` review lens no longer says that prose changes need acceptance testing only when behavior changes. Only your recorded request to skip it or the checker's narrow-change rule exempts a change.
- When `finalize-review` refuses because the acceptance test report is missing, the message now also shows how to record your request to skip acceptance testing, so a mistyped record is easy to correct.

## [3.134.1] — 2026-12-28 — Prevent brittle data and context tests in tests standard

- Added §7 to `engineering-quality`'s `tests-standard.md` covering data sensitivity (small fixed fixtures for logic tests, invariants/properties for growing real datasets, no hardcoded mutable totals/unique-match counts/historical exceptions, no full-text hash snapshots of growing datasets in unit tests) and ambient context sensitivity (system clocks, time zones, local paths, unisolated network, shared mutable state).
- Updated `closing-review`'s `tests` lens row to point to the new rule without restating it.

## [3.134.0] — 2026-12-28 — Acceptance testing can no longer be omitted by the agent

- `finalize-review`, with or without `--check`, now refuses under the new rule `finalize.acceptance` when no acceptance test report is committed. Only two things excuse a missing report: a recorded request from you to skip acceptance testing, or a change the checker finds narrow enough to be exempt. Which changes count as narrow is unchanged.
- The agent used to decide by itself that acceptance testing was unnecessary when every Acceptance line could be settled mechanically. `closing-review`, `build`, `ship`, the station summary, the contract notes and the READMEs no longer allow that.
- A change in progress without a report is refused the next time it is finalized. Attestations already committed stay valid.
- On Antigravity CLI, the Loom flow instructions are repeated once after each conversation compaction. Before, they were given only at the start of a conversation.

## [3.133.0] — 2026-12-28 — A test-suite or CI line no longer interrupts an agreed merge

- When `loom-design` is not installed, `write-plan` no longer writes "the full test suite passes" or "CI passes" as an Acceptance line. That result may not exist yet when acceptance is tested, so the line was reported as not verified, and a change you had already agreed to merge once checks pass stopped to ask you again.
- If you ask for either one, it is recorded in Constraints. Other outcomes in the same request, such as "no existing test is lost", stay in Acceptance.
- When the change itself alters test or CI behaviour, that behaviour is still an Acceptance line. The tests and CI checks that run before a merge are unchanged.

## [3.132.1] — 2026-12-26 — Checking which committed files are programs takes one git call

- To find committed files that start with a `#!` line, the checker now reads their contents with one git call instead of one call per file. The results are identical.
- Repository-only: a complete package suite run now executes most of its test groups at the same time.

## [3.132.0] — 2026-12-26 — Refusals name the uncommitted files, and incomplete reviews are refused

- When the working tree is not clean, `finalize-review` (with or without `--check`), `package-tests` and `reviewer-count` now name the absolute path of the folder they checked and the uncommitted files, so a run in the wrong worktree is easy to recognise. Files inside untracked folders are listed one by one, non-ASCII names stay readable, and past ten files the rest are given as a count.
- New finalization refuses a verdict that is incomplete, stale or milder than its own findings. Every reviewer, not only a selected outside one, must have a nonblank `reviewer`, `vendor` and `model`, a closing-review lens, a valid score for each of that lens's dimensions, well-formed findings, `reviewed_sha`, and a `review_target_sha` that is HEAD or an ancestor of it with the same functional content. A score or verdict may be stricter than the findings, never milder. The refusal names the reviewer and the kind of problem, and asks for the original output or a real review.
- Orchestrators must now copy every field of each reviewer's original output into the finalization input, including `dimension_scores`, `reviewed_sha`, `review_target_sha` and `notes`, and never fill one in themselves. A reviewer resumed after a fix returns its full scores and the current `review_target_sha` again, with only unresolved findings in `findings`.
- Commits that add only the acceptance report or other publication records after a review need no new review. This now also holds when finalizing with a selected outside review, whose target previously had to be HEAD itself.
- A finding may give a line range as its anchor, such as `x.py:318-319`.
- `closing-review`'s guides, the `reviewer` agent, `finalize-review --help` and the contract manifest describe the same required content, and the refusal guide says what to do for each kind of refusal.
- Attestations already committed stay valid and are not checked against the new requirements.
- A complete review that someone deliberately invents still cannot be detected; these checks catch dropped, outdated and contradictory review data.

## [3.131.0] — 2026-12-26 — Confirmation and result messages show the full flow and the files

- When `loom-design` is not installed, the confirmation message from `write-plan` now explains the complete flow whenever the result has a decision or a loop: every branch with its condition and result. A before/after comparison no longer stands in for it.
- That message and the saved intent also list the files expected to be added, modified and deleted, each with its purpose and what will change in it. The list is labelled an estimate; a later difference in files needs no new confirmation unless your outcome changes. The contract manifest now allows this one list in an intent.
- `ship` has one format for telling you the result, in the new `references/result-message.md`. The question asking you to accept the change gives, in order: conclusion, purpose, before and after, how it works, actual files, completion conditions, what to know before merging, and what yes means. Empty parts are left out.
- The file list comes from git and accounts for every file the branch changed. Differences from the confirmed behaviour are marked, and differences from the expected files are marked with the reason.
- When you asked for the merge in advance, no extra question is asked; the final report gives the purpose through what to know before merging in the same format. The PR body keeps its nine headings and uses the same purpose, comparison, flow and file list.
- `write-plan`'s confirmation guide and the `ship` entry, `draft`, `land` and `close-out` guides now state each rule before the step that needs it. When you are asked and what authorizes a merge are unchanged.

## [3.130.0] — 2026-12-26 — Acceptance testing stops repeating work

- The `acceptance-tester` agent first checks whether automated tests cover every part of an Acceptance line or UI flow. When they do, it runs only those tests; when they cover some parts, it also tries the uncovered parts by hand; when they cover none, it tries the whole row by hand as before.
- An operation that several rows need is done once, and its result is judged separately against what each row expects. When those rows go to different testers, `closing-review` names one tester to do it and return an entry for each of them. A row with entries from several testers takes the lowest verdict; a row missing an expected entry is `not verified` unless another entry is `fails`. Each row keeps its own report row, verdict and evidence section.
- The tester's steps are reordered so the rules on tests, evidence and not repairing come before the step that walks the rows.
- The number of testers and the default parallel split are unchanged.

## [3.129.0] — 2026-12-26 — New sessions say when to use three easily missed skills

- New sessions now say when to use `loom-code:engineering-research`, `loom-design:design-research` and `loom-design:architecture-design`. The two `loom-design` skills apply only when that plugin is installed. Routine lookups and small edits need none of the three.
- `using-loom-code` now sends a change without a confirmed intent to `loom-design:capture-intent`, or to `write-plan` when `loom-design` is not installed. Before, it always chose `write-plan`, while the session-start text already named `capture-intent`.

## [3.128.0] — 2026-12-25 — State rules before the steps that need them

- `write-plan`, `build`, `closing-review`, `ship` and `engineering-research`, plus the `implementer` and `acceptance-tester` agents: rules and checks that were stated after the step needing them now come before it. Their meaning is unchanged.
- `write-plan`: the `no` branch of the spec decision now runs the intake check before the plan, as that check's heading already required.

## [3.127.0] — 2026-12-25 — Planning and building let go of decisions whose reason is gone

- For every technical choice, and before changing an existing part, `write-plan` looks up earlier decisions by the files it will touch, or by topic for a new part. A decision whose reason no longer leads to the same choice yields to the present need: every caller and existing data moves over and the old way is removed. Otherwise the decision stays. A plan that needs a detour, a special case or a duplicate to obey a decision re-evaluates it first. The full rule is in `loom-workflow:git-memory`; a short version covers repositories without loom-workflow. The plan says which decisions it keeps or replaces and why, or that none was found. No field or check was added.
- During `build`, an implementer that can obey an earlier decision, the plan's included, only through a detour, a special case or a duplicate stops and reports it instead of building around it. The main agent re-evaluates the decision before that work goes on.
- You are asked before a replacement that changes your outcome, visible behaviour, anything used outside the repository, a confirmed requirement or a ratified rule, weakens a safeguard, or needs authorization. Other replacements are reported afterwards.
- When `write-plan` confirms the intent itself, it looks up decisions on the parts you named first, so a question about replacing one can join that confirmation.
- An earlier decision of yours is not asked again unless new facts or needs are shown to defeat its reason. The confirmed intent and `PRINCIPLES.md` stay binding as before. `closing-review` judges repeated questions by the same rule.

## [3.126.4] — 2026-12-25 — Default to parallel dispatch for independent subagent work

- `build/references/implementation.md` now defaults to dispatching tasks with genuinely independent file sets or read-only research scopes in parallel in the same turn, while keeping tasks with overlapping files, shared symbols, or producer/consumer dependencies sequential.
- `closing-review/references/acceptance.md` now defaults to splitting independent Acceptance lines across parallel fresh-context `acceptance-tester` subagents in the same turn, with one final fresh-context tester or the orchestrator assembling the single canonical report and evidence file.
- `closing-review/references/reviewer-dispatch.md` now dispatches all `data.reviewer_floor` distinct reviewers in parallel in the same turn once `finalize-review --check` exits 0, unless the host lacks concurrent execution support.

## [3.126.3] — 2026-12-24 — Guard safety rules, exclude flat-rate subscriptions, and require fix level record

- `fixing-standard.md` now clarifies that asking before spending money excludes existing flat-rate subscriptions, while keeping the ask requirement for irreversible data actions, changing confirmed Requirements or visible behaviour, leaving a reported bug, or rolling back.
- `build/references/fix.md` now requires both the fix hand-off and the fix commit message to record the fix level (`1 Requirements` / `2 High-level design` / `3 Detailed design and construction`, per `fixing-standard.md`), even for a single instance.
- `test_engineering_quality_contract.py` now guards `external-review/SKILL.md`'s no-choice/suggestion rule, `fixing-standard.md`'s ask-before-high-risk rule and flat-rate subscription exclusion, and `fix.md`'s fix-level recording requirement.
- budget-exception: SessionStart::triage_host_memory.py — shipped in loom-workflow 5.45.0 (user requested automatic SessionStart detection of un-triaged local host memory notes); recorded here because CI runs `check_mechanisms.py --baseline origin/main` against `loom-code/CHANGELOG.md`.

## [3.126.2] — 2026-12-24 — Allow per-change cancellation of fixed external review

- `selected_outside_family` now honors `selection-confirmed: none` in `plan.md` Risks or the intent's Constraints to cancel a repository's fixed `second-vendor` review CLI for that change, while ignoring fenced or commented examples and letting a later `plan.md` vendor selection override an intent `none`.
- `write-plan` and `closing-review` guidance now require explicit user instruction before writing `selection-confirmed: none` and report any per-change cancellation in the closing-review handoff.

## [3.126.1] — 2026-12-24 — Make three tests able to fail for their own rule

- Tests that passed or hung whatever happened to the rule they name were repaired, and a search for one old version number was removed. Behaviour and guidance are unchanged.

## [3.126.0] — 2026-12-24 — Outside reviews send without a consent record

- **Check your repository's `second-vendor` setting before updating.** If it is a fixed CLI, each change's closing review now sends its review material to that vendor without asking you. Material already sent cannot be recalled. To stop this, set it to `suggest`.
- A tool you name for this change, or one you accept when asked, also runs without a second question. That choice covers every review round of the change until you cancel or replace it. A request that names one artifact, such as "ask Codex to review the plan", covers only that artifact's review rounds. With `suggest` or no setting and no tool named, nothing is sent and no outside model is looked up.
- Before the first outside call of each review round and each retry, the agent tells you which tool and vendor receive the material, what is reviewed, that it uses that tool's quota or money, and that the tool may read outside the review folder. It does not wait for an answer.
- If you cancel or change the tool, the old choice is not followed. If the tool or the review target is unclear, the agent asks first.
- A failed outside review is retried once automatically with the same tool, model and effort, and you are told. If the failure needs an install, a sign-in, a wait, or another model or effort, the agent asks you first and does none of these itself. A second failure is reported as incomplete, with no switch to another tool. Before, each retry needed your authorization. A cancellation or a host refusal is not retried.
- `external_review.py` no longer has `--consent-record` or `--check-consent`; a command that still passes either one fails. The script no longer refuses a run for lack of consent: only the skill's guidance keeps an agent from starting without your choice.

## [3.125.0] — 2026-12-24 — Fix what contradicts confirmed requirements without asking

- A fix for a result that plainly contradicts the confirmed requirements needs no question; the user is told afterwards. Fixes that spend money or act irreversibly on the user's data, results the requirements leave open, and visible results that are right today are still asked about.
- The guidance for a stuck review and for failed CI now points to this rule instead of repeating it.

## [3.124.0] — 2026-12-24 — A fresh agent finds the cause of every later fix

- From the second fix of a decision on, the cause is found by an agent that did not diagnose, decide or write any earlier fix. Before, the rule covered the second fix only.
- The rules for choosing a fix's level are unchanged.

## [3.123.0] — 2026-12-24 — Retire two tools that nothing calls

- `coldread_role_split.py`, a one-time measurement of how agent roles split findings, and `rehearse_probes.py`, which ran tests in a CI-shaped clone, were removed with their tests. The CI rehearsal lesson now gives the git steps.
- Stations, guidance and checks are unchanged.

## [3.122.1] — 2026-12-23 — Trim tests that only compare wording

- Tests that only compared the wording of guidance were removed or shortened. Behaviour and guidance are unchanged.

## [3.122.0] — 2026-12-23 — Name the acceptance report words that stay English

- The acceptance report template now names the two parts that stay in English, the "Tried on" sentence and the verdict words, and the acceptance tester's contract points to it. The rest of the report is still written in the user's language. Before, a report with those parts translated was blocked at `finalize-review`.
- What `finalize-review` accepts did not change.

## [3.121.0] — 2026-12-23 — external-review in execution order

- `external-review` now reads in the order an agent acts: read the executor's procedure, disclose, authorize, write the consent record, re-evaluate the user's latest choice, select a model, check the record, execute, report.
- The outside-review step of `closing-review` has the agent read `external-review` before disclosing anything to the user, and keeps only its own rules instead of a second copy of the shared ones.
- An outside closing review reads 2,019 words across those two files instead of 2,524.
- When authorization is needed, what is disclosed, when a retry is allowed, the script that runs the review and the supported tools are unchanged.

## [3.120.1] — 2026-12-23 — Remove duplicate and dead adversarial tests

- Adversarial tests that duplicated another test or could not fail were removed. Behaviour and guidance are unchanged.

## [3.120.0] — 2026-12-23 — Follow the rename to `second-opinion`

- The contract manifest and the `external-review` README now name the loom-workflow skill `second-opinion`, which was `independent-advisor` before loom-workflow 5.42.0.
- No loom-code station, rule or review behaviour changed.

## [3.119.0] — 2026-12-23 — Choose the agy review model by risk

- An outside review through Antigravity CLI now has a default model choice by review risk when Google is an authorized family: Gemini Carbon for high risk, Neon for ordinary reviews, Helium for small and low-risk ones. Otherwise the agent chooses a listed model from an authorized family. Before, the guidance only said to pick one listed model.
- The name comes from the current `agy models` list, and when a name ends in an effort, that effort must equal the chosen one. A listed model the user names is used, within the same family and authorization rules, and when nothing listed fits, the agent reports it.
- The rule that the reviewer's model family differs from the host's is unchanged, and so is the script that runs the review.

## [3.118.0] — 2026-12-23 — Dispatch guide in work order, failure rules on demand

- The guide an agent reads before a dispatch, `dispatch-profile.md`, is 504 words instead of 871 and follows the work: judge the task, fill in the event, run the resolver, apply the result.
- The rules for a rejected profile and for a failed attempt moved to `dispatch-failure.md`, which is read when the host rejects the profile, or a host-native attempt is incomplete, unsuccessful, non-conforming, or later found wrong or unsettled.
- A successful attempt no longer needs a second resolver call, which only answered that it succeeded. A conforming `NEEDS_REVISION` still counts as a completed review, not a dispatch failure.
- The resolver, the models and efforts it chooses, and the limit of two redispatches and how they are counted are unchanged.

## [3.117.1] — 2026-12-23 — Follow the moved write-spec one-way-door text

- The test that keeps the three copies of the one-way-door rule in step now reads write-spec's copy from `references/product-confirmation.md`, where loom-design 2.35.0 moved it.
- Only a test changed; runtime behaviour is unchanged.

## [3.117.0] — 2026-12-23 — Repeated fixes: the cause decides how far to go

- The `fixing` standard now defines three levels of a fix, taken from the SWEBOK Guide v4.0a: Requirements; High-level design; Detailed design and construction. They replace the old rule for a second fix, "change the design or remove the feature", which did not say what counted as design.
- When the same decision needs a second fix, an agent that neither decided nor wrote an earlier fix finds the cause. The cause decides the level, and staying at the same level needs a reason. A third or later fix goes at least one level above the previous one, up to Requirements. The user is asked before Requirements change. These rules are the project's own, not SWEBOK's.
- When a closing review is stuck, the technical design re-look finds the cause and sets the fix's level by the same standard. When a review counts as stuck and the limit of three review rounds are unchanged.
- Known limit: fresh agents tried the text on constructed and real cases. With the first wording 4 of 6 runs were right, below the bar of 5; with the second, 9 of 9 were right, against a bar of 8 of 9. After those nine runs, the wording of who finds the cause and of the third-or-later rule changed. Acceptance testing then ran three fresh agents, one per case, and 3 of 3 were right. Nine more runs on the final text of the standard were all right. The rule for a third or later fix, a change of Requirements and the stuck-review path were not tried.

## [3.116.0] — 2026-12-23 — Quality standards read by need

- `engineering-quality` gives an agent only the standards its work needs. An implementer that writes only code reads over a third fewer words, or over a quarter fewer when the backfill rules apply, and a consultation on tests, code design, docs, or code plus docs reads at least 15% fewer, with or without the backfill rules.
- `baseline` brings in the `docs` standard only when the work writes docs, a SKILL.md, an agent contract, a reference or rule text. The steps for assessing existing code and the backfill rules, for code without tests or older than its tests, moved to their own files, which are read when they apply.
- The baseline now follows the order of the work: before starting, write the test, write the code, refactor, on a failure, report. Long sentences about module entries and extraction are split.
- The rules, their conditions and their strictness are unchanged, and an assessment of existing code is still read-only.

## [3.115.0] — 2026-12-23 — write-plan in step order

- write-plan now starts with what the station does and then follows its six steps. For a confirmed engineering intent with the default `suggest` setting, an agent reads at least a quarter less of it before handing off to Build, on Claude Code, Codex, OpenCode and Antigravity CLI.
- The rules for asking about another vendor's review are split by setting: an agent reads the shared part and only the file for `suggest`, `ask` or a fixed CLI. Rare branch states, skipped steps, missing product principles and the steps after a user accepts a suggested reviewer are also read only when they occur.
- What the user is asked, the consent needed before another vendor sees anything, and the plan format are unchanged.

## [3.114.0] — 2026-12-23 — Shorter adversarial testing guide, fewer kept tests

- The main adversarial testing guide (`adversarial.md`) is about half as long. It names the norms it adopts, from the ISTQB Foundation Level Syllabus, Session-Based Test Management and Software Engineering at Google, and lists this project's own rules separately.
- After an attack, each cause of a behaviour defect keeps one row in the feature's table test or, failing that, in another existing test; a new test is added only when neither exists. When a design change makes the defect impossible, or the problem is in documentation or test wording, no test is kept.
- Total test lines do not grow: Build first removes duplicate or dead tests, and asks the user when there are none.
- Build's dispatch names the one risk most worth attacking. The adversary tries both what the change wrongly lets through and what it wrongly breaks or refuses, and only summarises failed attacks.
- Cases go straight into the repository's suite unless `finalize-review --check` says they must be in the change's store, so closing-review no longer has a graduation step. Only the adversary edits its programs and kept cases. When no case is kept, the no-program outcome says what was found and why nothing was kept.
- Command forms for languages other than Python moved to `runner-commands.md`, which is read only when needed. The checker's results are unchanged.
- A test now fails when the limit of three review rounds changes.
- Known limit: in a small blind trial on two past changes, the second version of the new guide found slightly fewer known important faults on one: a mean of 2.0 of 3 against 2.125 for the old guide, over four runs each; the first version averaged 1.75. On the other, both found 4 of 4 in one run each. This proves neither that it is worse nor that it is equal. It kept far fewer test lines. Case placement, ownership and command wording changed after the trial, and the released text was not tried again.

## [3.113.2] — 2026-12-23 — One definition for each open-pr re-check

- While opening or updating a PR, `open-pr` re-checks that HEAD, origin and the remote branch have not changed. Each of these checks is now defined once instead of being copied into every phase.
- A test now covers origin changing after an existing PR is updated; the check existed but was untested.
- The order of the checks, the commands run, the messages and the exit codes are unchanged.

## [3.113.1] — 2026-12-23 — Fewer false comment findings in coding-style

- In files recognised as Python (a `.py` suffix or a python shebang), the coding-style comment checker no longer reports the content of strings as comments. A Python file that cannot be tokenized is still scanned line by line, so its string content can still be reported.
- A comment wrapped over several lines is judged as one comment and reported at its first line; a line continues the comment above, including one that follows code, when it has the same marker in the same column. So the opening words of a later line no longer cause a finding. As a result, the script no longer finds a violation in the middle of such a comment; the reading pass in Self-check still covers it.
- coding-style now tells agents to check each finding against the comment and the code, fix only a comment that breaks a rule, and say which findings were false. It previously told them to fix every finding.
- The coding-style rows in the root README and the three loom-code READMEs now say that dbt model rules are included and plain SQL outside dbt is not covered yet; they still described SQL rules as waiting for dbt integration.
- The checker's usage, output format, exit codes and missing-opening results are unchanged.

## [3.113.0] — 2026-12-23 — One standard for fixing

- A new standard, topic `fixing` in `engineering-quality`, says how to handle a failed check or a found defect: find the cause, decide whether to fix, fix, and test. It states established engineering principles and this project's own limits, and replaces the four-phase debugging and wrong-direction sections of the baseline. The main agent reads it before deciding on or assigning a fix, and implementers read it before making one.
- When the same decision needs a second fix, the agent stops patching and changes the design or removes the feature. It asks the user before leaving a bug they reported, changing behaviour they see, or rolling back.
- A problem found by an adversarial attack is added to an existing test first; a separate program is kept in the suite only when no existing test covers the behaviour. Known limit: `finalize-review` does not notice when such an extended test is left out of its input or a no-program outcome is recorded instead, although the package suite still runs it. Tests that only check a deleted feature are deleted with it. Review rounds and required checks are unchanged.
- The repository test that starts the real `agy` command now runs only with `LOOM_AGY_LIVE=1`. The loom-code CI sets it; local test runs skip it.
- Corrected for 3.112.0: the changelog names one more known limit of the failed-program check, the checker help states which support files need not be supplied, and `--check` is described as running no suite, adversarial program or reviewer, although pytest may list tests, which imports them.

## [3.112.0] — 2026-12-22 — Earlier review checks, no swapped programs

- `finalize-review --check` validates the review input before any reviewer is dispatched and lists every problem at once, such as a combination of reviewers that finalization would refuse. It runs no suite, adversarial program or reviewer and writes no attestation; passing it is not review evidence.
- `finalize-review` now refuses an input that leaves out an adversarial program this change stored or added to the package suite. A new suite test with a `concern:` line counts as one, so supply it with its command.
- `finalize-review` also refuses when a program ran and failed and is no longer supplied while the functional content is unchanged. Supply it again, with a corrected command if that was the fault, or fix the failure through Build; another program cannot take its place. Known limit: when a reused repository test never ran because its command was mistyped, swapping it for another test is not detected. Known limit: a program whose tests pytest collects only with extra options on its command, such as `-o python_functions=check`, can be left out unnoticed and, after failing, passes when supplied again as a plain `python3` command. Output that is not valid UTF-8 no longer fails a command that passed.
- `external_review.py --check-consent` checks the consent record and the other options for an outside review and names the first failing field and what it must be. It launches nothing and grants no authorization; the consent rules are unchanged. A consent file that is not UTF-8 or is nested too deeply is now refused with a reason instead of a traceback.
- closing-review and Build guidance now follows the order of the work, and procedures for rare situations are read only when the situation occurs.
- Build runs the adversarial programs before the complete package suite. When acceptance testing is needed, it may start while that suite still runs; no reviewer starts before the suite passes, and a suite failure returns the change to Build.
- The adversarial test guide (`adversarial.md`) now says what the checker does with `env`: pytest and shell commands may not start with it, and an option such as `env -i` is refused for a `.py` or `.sh` program and otherwise needs a reviewer confirmation. The checker's behaviour here is unchanged.

## [3.111.1] — 2026-12-22 — Accept Chinese and Japanese principles

- The product principles check accepts a signed PRINCIPLES.md with three full, distinct Chinese or Japanese sentences; it previously found 0 items because it counted only space-separated words.
- Two Chinese or Japanese characters count as one word, rounded up, so an item written only in them needs at least five; a shorter slogan does not count. In a mixed item, other words and numbers are added. Items that differ only in punctuation count once.
- The rejection message names the five-character minimum. Items without Chinese or Japanese characters are judged as before; a hand-spaced item of three or four characters no longer counts.

## [3.111.0] — 2026-12-22 — Shorter guidance, correctable probe commands

- Station, reference and agent guidance is shorter: a rule is stated once, without repeating it in neighbouring text or restating what the checker enforces. Apart from the changes below, station behaviour and guarantees are unchanged; no file was added to the skills or references.
- Four plugin-level guides that no skill read are removed: `references/antigravity-tools.md`, `references/cli-results.md`, `references/dispatch-profile.md` and `references/opencode-tools.md`. The stations keep their own copies of the dispatch, Antigravity CLI and OpenCode guides; the CLI result guide has no replacement.
- When `finalize-review` refuses only because the adversarial command was typed wrongly, closing-review may correct the command and rerun it without a new Build or review round, as long as the functional content is unchanged and the command runs the same committed program. A program that ran and failed still returns to Build.
- The Codex guide in write-plan now says what the push hook does when the installed checker is missing: it checks nothing, allows every command, `git push` included, and prints a restart instruction. It previously said that such commands were blocked. The hook itself is unchanged.
- When choosing a subagent's model and effort, one unknown fact no longer drops the proven risk evidence: only the unsupported fields are left out.

## [3.110.1] — 2026-12-22 — coding-style file-opening first line stays unwrapped

- coding-style now says the opening's first line is one complete sentence kept on that line, within the project's line length or PEP 8's 72 characters as a reference; a longer sentence is shortened, not wrapped. The rule names the native leading comment each language uses and the files it skips; the Swift reference keeps a `#!` line, or the `// swift-tools-version:` line of a `Package.swift`, first; the TypeScript and Shell references do the same for a Jest docblock and a zsh `#compdef` line.
- The comment checker no longer crashes on a NUL byte or an expression deep enough to raise `RecursionError`, and accepts a module docstring written in single `'` or `"` quotes in a file that fails to parse, unless it is empty or part of an expression.

## [3.110.0] — 2026-12-22 — Shorter station guidance

- The guidance for choosing a subagent's model and effort is shorter. It now lists the exact task fields (including the three that mark a task mechanical), failure kinds and failure triggers the resolver accepts, and no longer repeats rules that the resolver computes. The resolver itself is unchanged.
- write-plan and the Codex first-use steps no longer check loom-code's own contract version, which could not fail because both ship in the same plugin. Codex hook checks and trust confirmation remain, and the `contract` command still works as before.
- closing-review states the reviewer-count command where it is used and no longer loads the CLI result guide. An invalid or failed result still dispatches no reviewer. The report instructions drop a section about a Gate-only flow that no longer exists.
- Ship's CI and delivery guidance keeps what the agent must do and drops descriptions of what the commands and hooks do internally.
- Station behaviour and guarantees are otherwise unchanged; no file, step or rule was added to the skills or references.

## [3.109.0] — 2026-12-22 — Close out by intent, without setup

- Ship now judges from the meaning of the maintainer's own message whether it asks to finish the current change through its merge; no phrase has to be registered and no settings file edited. "Merge it" before the result was shown counts, and so does a condition the close-out checks itself, such as passing CI. The request runs every remaining step; merge wording alone skips none. A condition the close-out cannot check, a request for part of the chain, or merge wording relayed by a tool, file or another agent does not merge, and an unclear message is asked about once. Before merging, Ship quotes the maintainer's typed request; text a hook adds is never one.
- A close-out obtains the acceptance test report even when tests settle every Acceptance line, unless its skip is recorded or the narrow-change rule applies. When it is missing, `land --close-out` still refuses, but points to closing-review instead of asking the maintainer.
- A question in the acceptance test report stops a close-out only when it bears on an Acceptance line, reports that something that worked before the change has stopped working, or names a harm the change introduces, or when that is unclear. The final report lists every other question. A disclosure about existing data still stops it.
- When a close-out stops, the acceptance question names every item still open, not only the one that stopped it. With a kept worktree, the final report gives the observed state of the remote branch, or says that it is unconfirmed. A conflict with the trunk goes to Build, because `sync-trunk` refuses conflicts.
- `land --close-out` says that the spec defines a UI flow or that its UI flows section is more than one `N/A` line, instead of always claiming a UI flow. Which changes it refuses is unchanged.

## [3.108.0] — 2026-12-22 — Close out a branch in one request

- A close-out phrase registered in the maintainer's own repository or user-level instructions now counts as merge acceptance when they type it: Ship commits, verifies, pushes, opens the PR, merges, removes the branch and returns to the trunk, repairing obstacles on the way and stopping only for what it cannot repair or the maintainer must decide. The plugin names no phrase; without a registered one, Ship still presents the result and asks before merging.
- `land --accepted-by <name>` accepts `--close-out`, which refuses the merge unless verification is valid, the spec defines no UI flow, and the attestation records at least one Acceptance status, all `works`, or, with no report, the acceptance test was skipped by a recorded instruction or the narrow-change rule. `land` without the flag is unchanged.
- Startup guidance says that a registered close-out phrase counts as acceptance in advance.

## [3.107.0] — 2026-12-17 — Load Ship procedures by operation

- Ship can check CI or merge an accepted PR without loading the PR drafting instructions.
- Ship now bundles the criteria for identifying hard-to-reverse decisions when describing PR risks.

## [3.106.0] — 2026-12-17 — coding-style requires a file-opening description

- coding-style now requires every Python, TypeScript, Shell and Swift file, temporary files included, to open with a one-sentence purpose in the language's native doc comment, with no author, date or changelog lines; each language reference says where the opening goes.
- The bundled comment checker reports a file that lacks the opening, including an extensionless script identified by its shebang, and ignores a leading byte-order mark; its two existing checks are unchanged.

## [3.105.1] — 2026-12-16 — Count on-demand skill discovery

- budget-exception: skill-on-demand — admit one discovery skill in loom-workflow 5.36.2. The checker accepts 32 counted skills and rejects 33. Regression coverage lives in `loom-workflow/tests/skill-on-demand/test_integration.py` and `loom-code/tests/test_check_mechanisms.py`.

## [3.105.0] — 2026-12-16 — Separate Build and Closing Review procedures

- Build now carries the adversarial test recipes and repair instructions. Closing Review evaluates the resulting evidence using its own guidance.
- Both skills use shorter entries that direct agents to the procedures they need, including recovery steps when a check fails.

## [3.104.0] — 2026-12-16 — coding-style carries the dbt model style

- coding-style now bundles the dbt-model-style rules (`references/dbt-model.md`), its references, self-check checklist and `scripts/validate_header.py`, and routes dbt model work to them; an agent reading only coding-style can write dbt models by the current rules.
- loom-workflow:dbt-model-style is unchanged and keeps the same rules during the transition; a repository test (`tests/test_coding_style_dbt_copy_identity.py`) keeps the two copies in step.
- Plain (non-dbt) SQL is not covered yet.

## [3.103.0] — 2026-12-14 — Separate planning policies, review tools and language conventions

- Bundle planning templates and host guides with `write-plan` and separate cross-model review policy from documentation lint settings.
- Keep executor instructions in individual `external-review` procedures and formatter checks in each `coding-style` language reference.

## [3.102.1] — 2026-12-12 — coding-style self-check names machine checks

- The coding-style Self-check now lists the formatter check-mode commands and the bundled comment checker before the read-through items; docstring meaning stays a reading judgement.

## [3.102.0] — 2026-12-12 — Isolate recovery and planning responsibilities

- Route Ship recovery procedures to dedicated owners while retaining shared authorization boundaries.
- Load the portable station summary before planning and keep second-vendor policy mechanics in their existing reference.

## [3.101.0] — 2026-12-12 — Load conditional closing-review procedures

- Move external-dispatch and native-confirmation details into directly routed references, preserving consent and result-validation boundaries.
- Keep ordinary review instructions inline and preserve existing external retry test coverage through the new resource location.

## [3.100.1] — 2026-12-12 — Follow bundled station summary in contract tests

- Test-only: cross-station contract checks read the directly routed write-spec summary while retaining all assertions. Runtime guidance and checker behavior are unchanged.

## [3.100.0] — 2026-12-11 — Add coding-style skill

- New `coding-style` skill at `loom-code/skills/coding-style/`: SKILL.md plus Python, TypeScript, Shell and Swift references, defining cross-language comment and interface documentation standards (public items documented, in-function comments say *why* only, inline comments allowed at flow nodes, change-narration and restatement comments forbidden, formatting delegated to each language's formatter). Temporary and throwaway code follows the same doctrine; SQL-specific rules deferred to dbt-model-style integration (`待 dbt 整合後補足`).
- `dbt-model-style` unchanged; coding-style's boundary with engineering-quality stated in SKILL.md (coding-style = comment style + interface docs; engineering-quality = naming, abstraction, Rule of Three).
- Bump 3.99.0 → 3.100.0 (new skill = minor).
- budget-exception: coding-style — adds one counted coding-style skill; regression eval `loom-code/tests/test_coding_style_contract.py`.

## [3.99.0] — 2026-12-08 — Allow corresponding remote-trunk fast-forward synchronization

- The shared host hook permits explicit `git merge --ff-only origin/main` on `main`, likewise `master` or another configured remote, with one unambiguous corresponding remote-tracking ref and optional `--no-edit` / `--no-autostash`. Standard wildcard or exact corresponding-trunk fetch mappings are required; custom mappings, feature sources, tags, revision expressions, extra sources and other merge options remain refused.
- The hook only allows the command; Git rejects divergent history or obstructing local work without discarding it. Recognized directory changes, `git -C` and shared host adapters use the same exception. Direct commits and pushes, the existing feature-branch behavior and opt-out, unsupported wrappers, and `land` cleanup policy retain their behavior.
- Nonempty inherited `branch.<trunk>.mergeoptions` are refused. Optional `--no-autostash` is required when `merge.autostash` is enabled and tracked/index changes are present, preventing an implicit stash from bypassing obstruction checks. Clean or untracked-only work retains the original command form; the hook never stashes or resets work.
- Synchronization refuses leading environment assignments, redirections and preceding commands beyond recognized `cd`. Fetch and merge need separate tool calls so the hook checks actual fetched refs, including newly followed tags; use an unambiguous full remote-tracking ref if a tag shadows the short name. The trusted-fetch prefix helper was removed rather than predicting shell side effects. Feature operations and explicit protection opt-out retain their existing behavior.

## [3.98.0] — 2026-12-07 — Finalize-review reuses a checker-recorded passing package suite run

- New checker command `package-tests <change-id>` runs the package suite and records a passing run; finalize-review reuses that recorded run instead of running the suite again while it still matches. New BLOCK rule ids guard the record.

## [3.97.2] — 2026-12-07 — Keep the package suite passing on current uv

- Test-only: the fake launcher runtime keeps the uv isolated virtual environment, so the declared package suite passes locally under uv 0.13.7. No station, field, rule or contract change.

## [3.97.1] — 2026-12-05 — Recognize absolute shell inventory paths

- Suite membership recognizes the same repository-contained shell test whether the package runner lists its relative or absolute lexical path, including checkout paths with spaces. Existing file and repository restrictions remain; symlink aliases and unlisted scripts gain no membership, and shell contents are not parsed for indirect dependencies.

## [3.97.0] — 2026-12-01 — Reuse existing Swift verification

- Reused Swift tests outside the change's store can complete review when collection is unsupported, with a current reviewer's source-to-test mapping and matching passing output. Supported collection failures and confirmed non-membership remain refused; store-contained probe confirmation stays compatible.
- Recognize ordinary Swift source and test files in shared program discovery. Attestation validation checks committed evidence without executing collection commands.
- Read completed `.xcresult` bundles from Xcode app or xcodebuild through one schema-0.4.0 reader. Target-qualified native IDs support duplicate methods, display names and parameterized cases; retained snapshots support later validation without the original bundle. A current reviewer must inspect committed run/build provenance and bind the source, build and native result; hashes alone do not prove provenance. Known negative or incomplete results cannot fall back to text confirmation. Standalone Swift confirmation remains available. CLI result ingestion is covered; actual CLI test initiation remains unavailable in the measured environment.

## [3.96.0] — 2026-11-30 — Clarify same-turn continuation

- The shared SessionStart guidance tells agents to take the next authorized action in the same turn after an execution request or confirmation, rather than stop at a promise. Existing confirmation, permission and Stop boundaries remain unchanged.
- In bounded, isolated Codex CLI dogfood comparisons, the original prompt and both candidate variants each completed 2/2 authorized execution cases and held on 3/3 legitimate stop cases. The shortest candidate is adopted for clarity; the baseline ceiling means these results do not demonstrate improved continuation or a root-cause fix.

## [3.95.0] — 2026-11-30 — Register optional prototype exploration

- Register loom-design’s independent optional prototype tool without creating a station, gate or caller rule; raise the counted skill ceiling from 29 to 30 for this explicit addition.
- budget-exception: prototype — adds one counted prototype skill; regression eval `loom-design/tests/test_prototype_package.py`.
- budget-exception: tool:prototype — adds its counted contract registration; regression eval `loom-code/tests/test_contract_manifest.py::test_tools_count_and_owner`.

## [3.94.1] — 2026-11-30 — Clarify architecture exploration in existing-code assessments

- `engineering-quality` clarifies how to use comprehension friction as exploration leads, compare the maintenance and testing impact of the smallest viable alternative, and order candidates by evidence strength and expected impact. The assessment remains advisory and read-only; standards consultation, shared standards and gate ownership are unchanged.
- Independent comparisons did not demonstrate improved discovery rates or changed principal recommendations; this patch adopts clearer guidance, not a claim of superior assessment performance.

## [3.94.0] — 2026-11-29 — Shared engineering-quality skill

- The new `engineering-quality` skill owns the existing engineering baseline, test, code design and documentation standards. The station and agent consumers load the skill by its public name rather than reading another skill's private reference files; the original quality obligations and gate ownership stay unchanged.
- Users can request a standalone read-only assessment of existing engineering work. This is advisory, not a closing-review verdict or an authorization to edit.
- budget-exception: engineering-quality — adds one counted shared quality skill; regression eval `loom-code/tests/test_engineering_quality_contract.py`.
- budget-exception: tool:engineering-quality — adds its counted contract registration; regression eval `loom-code/tests/test_contract_manifest.py::test_tools_count_and_owner`.

## [3.93.0] — 2026-11-28 — Reviewer raises behaviour the intent did not ask for

- `agents/reviewer.md`: reconciliation now runs a fourth direction, excess, beside omission, overclaim and contradiction. Behaviour the change delivers that the intent leaves unrequested, or that the intent's Out of scope excludes, is a finding the reviewer must raise. This applies to every change, including one that skipped the spec, and under every lens; the lens rows themselves are unchanged. An excess finding is filed under `deletion-first`, or under the lens's only dimension for the `design` and `principles` lenses.

## [3.92.0] — 2026-11-28 — Confirm a mutation landed before its RED counts

- `references/tests-standard.md` §1: a RED forced by deliberately mutating code, a fixture or text counts as evidence only after confirming the mutation landed (a non-empty diff against the pristine copy, or the edit anchor matched exactly once, in the code, fixture or text the test covers, where a matched anchor counts only once the edit was applied and the text changed) and that the unmutated version passes; an unconfirmed RED is not evidence. A mutation tool that applies and checks its own mutants has already confirmed they landed, and its run on the unmutated code must still pass.
- `references/engineering-baseline.md`: the False-green diagnostic and Code-first backfill point to that rule instead of restating it.
- `closing-review/references/adversarial.md`: a probe-update report now states, for each mutation, how it was confirmed landed, alongside its command and observed result.

## [3.91.0] — 2026-11-28 — Shared standard files read by writer and judge

- New `references/tests-standard.md`, `references/code-design-standard.md` and `references/docs-standard.md`: the implementer (via `engineering-baseline.md`), write-plan's task-size rule and the closing-review lenses now read one text per topic.
- The abstraction threshold is one rule: two concrete users now, an explicit request, or a visible motivation (the baseline's stricter "no abstraction for a single use" is replaced).
- New rules: tautological assertions (expected values from an independent source), implementation-coupled tests (tell: a behaviour-preserving refactor breaks the test), shallow modules and the deletion test, and testability design (accept dependencies, return results).
- Reviewer dimension names and verdict format are unchanged; red → green → refactor is unchanged.

## [3.90.2] — 2026-11-25 — Document Codex hook re-approval after update

- README (en, ja, zh-TW): after updating loom-code in Codex, start Codex interactively once and approve the changed hooks; until then Codex may skip the agent hook, which then may not stop commits, merges or pushes to main.

## [3.90.1] — 2026-11-25 — agent hook refuses more spellings of committing or pushing to main

- The agent PreToolUse guard now also refuses `cd <main> && git commit|merge` and `git -C <main> commit|merge`.
- Every simple command in the text is now judged, not only the first (e.g. `true; git commit` on main is refused).
- An earlier `git switch`/`git checkout` in the same command and the scope of a `( … )` subshell are honoured; heredoc bodies and `$( … )`/backtick substitution text are not judged.
- It refuses pushes to main/master from any branch: a refspec destination of main/master, `--delete`, and `--mirror`; `--all`/`--branches` are refused only when a local main or master branch exists.
- `bash -c` / `sh -c` wrappers remain outside the guard.

## [3.90.0] — 2026-11-25 — add discovery-guide.md for candidate discovery

- Add `loom-code/skills/engineering-research/references/discovery-guide.md` with a 9-step package/tool discovery sequence for building candidate lists before F2 trade study. Covers package registry (pip index versions + browser search), GitHub topics, awesome lists, dependents verification, security/license filters, and personal starred repos.
- Update `loom-code/skills/engineering-research/SKILL.md` with a "Building a candidate list" section that references discovery-guide.md before "Choosing an evaluation approach".
- Empirical corrections: pip index search removed (dead since PyPI XML-RPC deprecation), pip-audit/OSV API for security, null-safe jq for starred repos, gh search code for dependents.

## [3.89.0] — 2026-11-24 — sweep never removes kept worktrees

- `land --keep-worktree` records the keep in git config (`branch.<branch>.loomKept`), outside the worktree and never committed.
- `land --sweep` lists kept changes on a `kept` line, even when they have local changes; the confirm token excludes them and sweep never removes them.
- `land --cleanup <branch>` removes a kept change and its record.
- A keep land whose record cannot be written exits 1 after the merge and prints the `git config branch.<branch>.loomKept <date>` command to write it.
- Ship §5 has the agent leave `kept` lines alone and clean other earlier-work changes only after the maintainer's yes.

## [3.88.1] — 2026-11-24 — README follow-ups: remove duplicates, align the three languages

- English README states the delivery pre-result failure (no JSON, stderr text, exit 2) and the whitespace stripping of the contract manifest version, which the translations already said.
- Traditional Chinese README states that delivery failure exits 2 and drops its repeated suggested_next and data-null paragraphs; Japanese README drops its repeated `--help` and data-null sentences.
- Add the English README correction to the 3.87.2 entry.

## [3.88.0] — 2026-11-20 — land can keep the worktree

- The accepted land form gains `--keep-worktree`: it merges with the same checks, acceptance line and trunk sync, then keeps the change worktree and the local and remote branch, and prints the later `land --cleanup <branch>` command instead of `next: cd`.
- `--keep-worktree` is a usage error with `--cleanup` or `--sweep`, alone, or repeated.
- Ship §5 and `land --help` tell the agent to pass `--keep-worktree` when the maintainer asks to keep the worktree.

## [3.87.2] — 2026-11-23 — README sync: restore missing checker details to ja/zh, version bump

- Restore missing checker details to loom-code's Japanese and Traditional Chinese READMEs (five JSON-command list, data table with two read-only formats, envelope fields, suggested_next rules, delivery's stderr exception).
- Correct the English README: only `contract` and `reviewer-count` carry `data`; `plan` and `intake` output has none.
- Update version strings across 4 manifest files and 3 README files per plugin, and the root README table/section.

## [3.87.1] — 2026-11-21 — stale doc references

- PRODUCT-SPEC.md lists the current station skill paths.

## [3.87.0] — 2026-11-19 — implementer intent follow-ups

- Build names the confirmed intent's path on every implementer dispatch, not only some of them.
- The implementer leaves work beyond its task undone and describes it in `self_review` under status `DONE_WITH_CONCERNS`.
- The intent joins the implementer's read-only inputs.
- The outside-file exception is limited to edits the task requires.
- The scope pin rejects a weakened rewrite of the task bound.

## [3.86.0] — 2026-11-19 — open-pr replaces the publish sub-command

- Rename the checker's `publish` sub-command to `open-pr`. The old name is now an unknown sub-command; no alias is kept.
- Reword the PR-opening output, station prose and hook failure message (`loom: push hook failed (…); allowing.`) so user-facing text no longer says publish or publication.

## [3.85.0] — 2026-11-19 — implementer reads the confirmed intent

- Add the confirmed intent's path to the implementer dispatch inputs, beside the plan.
- Tell the implementer to read the intent for the change's goal, while Role contract 1 still bounds the task to its plan row; work the intent suggests beyond the task is reported under status `DONE_WITH_CONCERNS`, never committed.

## [3.84.0] — 2026-11-17 — verify prerequisite probe attribution

- Exclude unchanged prerequisite programs from automatic probe counting only when pre-intent canonical attestations validate at their historical trees and record passing executions; preserve path, blob and mode across intervening history, including unchanged merges.
- Keep explicitly supplied prerequisites in the distinct-path union and retain the five-program ceiling, ordinary-test distinction, existing rename behavior, branch-wide review and full package testing.
- Fail closed on missing, invalid or late evidence, copies, changes and restored versions; leave historical evidence unchanged. Filter automatic candidates before historical validation and ignore unrelated execution records.

## [3.83.0] — 2026-11-16 — retire map-origin intent contracts

- Replace decision-map with roadmap in the shared tool inventory and remove map-existence intent validation and its optional field.
- Retire the PURPOSE scaffold while preserving ordinary intent schema checks, historical documents and passive citation recognition.

## [3.82.0] — 2026-11-16 — recover authorized sandbox network failures

- Distinguish connectivity evidence from authentication and permission failures without treating every transport error as DNS failure.
- Guide policy-permitted retries of the same authorized Loom command in the appropriate host execution context, preserving publication and merge checks.
- Retain failure evidence and stop when permissions are unavailable, the platform denies the retry, or the retry still fails.

## [3.81.1] — 2026-11-15 — complete next-action skill admission

- budget-exception: whats-next — admit the counted advice skill released in loom-workflow 5.25.0, raising the measured skill ceiling from 26 to 27 while rejecting 28.
- Register its regression evaluation and account for its 308-character description separately from the unchanged frozen catalog and its 60% limit.

## [3.81.0] — 2026-11-14 — clarify post-merge delivery completion

- Align completion guidance with Ship: after the same change's land execution confirms merge, verification and complete cleanup, report from that full result without repeating a delivery observation that depends on the cleaned branch.
- Explain unidentified-change diagnostics and applicable post-merge evidence while preserving unconfirmed delivery, incomplete cleanup recovery, existing checks and publication authorization. A merge line, directory hint or prior change's success alone does not establish completion.

## [3.80.0] — 2026-11-14 — ground engineering research in evidence conditions

- Define decision-relevant unknowns and sufficient evidence before selecting proportionate research methods. Relate findings to supported, unsupported or unresolved conditions without weakening requirements to claim completion.
- Compare credible smaller alternatives under the same mandatory constraints, explain important additions and their burdens, and preserve necessary complexity. Keep revised conditions and recommendations consistent with the retained record and their evidentiary basis.
- Integrate optional question-purpose prompts into the existing guidance and template without new fields, tools or checkpoints. Retain bounded baseline/candidate case outputs and independent assessments; no general superiority, trigger-rate or installed-host improvement is claimed.

## [3.79.0] — 2026-11-14 — complete advisory next steps across the CLI

- Cover all sixteen checker commands with optional `Suggested next step:` guidance while preserving diagnostics, classifications, exits and authority. Keep unsynced/unconfirmed exit-zero results explicit; standing warnings and PR verification notices remain nonblocking.
- Add `suggested_next` to existing plan/intake JSON and alias delivery's legacy `next` without removing its fields or introducing an envelope. Preserve the four version-1 contracts, two checked consumers and raw result validation; add no JSON mode or automatic execution, retry or repair.
- Share a standard-library-only advice formatter with best-effort text writes. Preserve hook payloads/native-hook ownership bytes, setup scripts, CI annotations/summary writes, progress and mandatory cleanup cwd/token handoffs. Align help and the all-command executable coverage guide; no installed-host or efficiency improvement is claimed.

## [3.78.0] — 2026-11-14 — add advisory next steps to two CLI results

- Add optional `suggested_next` advice to existing `contract` and `reviewer-count` JSON: nonblank English advice for blocked/error results, null for passed. Text refusals/errors append `Suggested next step:` while retaining original diagnostics and Help hints.
- Add locally generated advice to checked-consumer faults without changing authoritative validation, exits, raw numeric precision, single execution, runtime repair ownership or authorization. Missing or unusable advice never changes classification or permits automatic execution, retries or text fallback.
- Document optional advisory consumption and the bounded migration: sixteen checker commands, five JSON modes, two migrated advice interfaces. Preserve preparation shapes, delivery's legacy `next`, existing operation recovery and installed plugin state; no efficiency improvement is claimed.

## [3.77.0] — 2026-11-14 — validate and adopt read-only CLI observations

- Add one bounded checked consumer for `contract` and `reviewer-count`: validate the published envelope, required types, unchanged request identity and exit/status agreement, preserving compatible extra fields and numeric precision. Reject malformed or contradictory results without fallback, retry or fabricated success.
- Use checked compatibility in write-plan and its Codex first-contact guidance, and checked reviewer floors in closing-review. Preserve usage/internal/startup distinctions, domain policy, authority, host trust and existing operation reconciliation.
- Publish the sixteen-command result inventory and remaining migration direction: five direct JSON commands and two checked station consumers. Keep runtime preparation separate from the read-only helper, preserve Python import isolation, and configure a 30-second child timeout without claiming full migration or efficiency gains.

## [3.76.0] — 2026-11-14 — expose typed read-only CLI JSON observations

- Add optional final `--json` selectors to `contract` and `reviewer-count`, reusing the bounded version-1 result envelope with typed compatibility and reviewer-floor data. Preserve existing text streams, exits, checks and preparation/delivery JSON shapes.
- Reject invalid selectors and arguments before domain work; caught usage/internal failures return unavailable data as null, one JSON object and empty checker stderr, including late failures after partial handler output.
- Document all five JSON commands, their distinct contracts and real field-consumer examples. Reviewer floor two remains a conservative requirement rather than completed classification or review; launcher failures remain outside the loaded-checker guarantee.

## [3.75.0] — 2026-11-14 — complete safe help for all sixteen CLI commands

- Provide dedicated exact `<command> --help` and `<command> -h` discovery for all sixteen principal commands before handler execution, stdin reads or repository/network work. Update overall discovery, including native Git hook modes.
- Align guidance with actual inputs, prerequisites, output states, advisory exits, partial writes, protection limits and recovery actions. Explain ready-runtime discovery separately from runtime repair that may provision dependencies.
- Preserve ordinary parsing, default text streams, exits, authorization and existing preparation/delivery JSON interfaces. Non-exact help combinations retain ordinary command behavior; this release adds no JSON interface.

## [3.74.0] — 2026-11-14 — identify the added protection before adding tests

- Reuse sufficient existing coverage during planning and implementation; identify the distinct defect or uncovered behavior when extending permanent tests, while preserving defect reproduction, test-first work and independent boundary coverage.
- Compare duplicate tests by the protection they provide, preserving unique integration and environment risks and requiring replacement evidence before recommending removal.
- Keep existing test budgets, required adversarial probe graduation and quality checks unchanged; add no test inventory, deletion mechanism or new report field.

## [3.73.0] — 2026-11-13 — continue explicitly authorized external reviews

- Continue a clear named external-review request in the same active turn after nonblocking disclosure, using its existing bounded authorization through execution and owner validation.
- Keep user authorization separate from host execution approval. Carry the original request, review target, receiving vendor and minimized packet scope into any required host request; report refusal as incomplete without bypass, and a required second user answer as failed uninterrupted execution.
- Preserve cancellation, scope, model-selection and fresh-authorization retry requirements; local contract checks do not establish host acceptance for future requests.

## [3.72.1] — 2026-11-13 — retire obsolete test preconditions and prepare CI environments

- Retire six obsolete historical test preconditions while preserving the historical changelog heading and existing release, collection, collision and migration failure guards.
- Strengthen deterministic temporary-Git migration fixtures to verify exact lesson inventory, metadata, body bytes, provenance, complete charter preservation and regenerated index validity.
- Prepare each Python CI suite from the shared hash-verified package lock, install the code suite's zsh, uv and pinned Antigravity CLI tools, and prepare Mermaid dependencies in the workflow Python job before testing. Dependency changes trigger their consuming workflows; setup failures remain fatal and `PYTEST_ADDOPTS` enables pytest skip-reason logs through the unchanged suite runner.
- Keep production behavior and archived historical evidence unchanged.

## [3.72.0] — 2026-11-13 — pilot optional JSON preparation results

- Add an optional final `--json` selector to `plan` and `intake`, with a versioned result object for passed checks, ordered rule blockers, notices and usage/internal errors. Rule diagnostics are serialized directly rather than recovered from human output.
- Keep default text streams, exits, evaluated checks and hook behavior unchanged. Structured status covers only the selected invocation, not completed verification or publication authority; startup failures remain outside the in-process result guarantee.
- Document the bounded schema and selector grammar in help, and preregister a matched-task text/JSON comparison without promising efficiency improvement.

## [3.71.0] — 2026-11-13 — actively compare smaller equivalent engineering proposals

- Check important new or materially restructured engineering proposals for smaller alternatives that preserve confirmed outcomes and mandatory correctness, security and compatibility constraints.
- Explain removed engineering or operating burden, or why retained complexity is necessary, within existing research findings and decision impact.
- Revisit only consequential unresolved premises; stop with sufficient support or an explicit unknown. Keep routine facts and adequate-evidence reuse direct, without new workflow stages, quotas or required deletion.

## [3.70.0] — 2026-11-12 — extend planning-command help and recovery guidance

- Add exact `--help` and `-h` forms for `plan`, `intake` and `reviewer-count`, reusing the existing help mapping and failure hints. Explain each check's inputs and limited outcomes without executing its handler.
- Preserve existing plan field-cap validation, intake prerequisites and conditional `interface-surfaces` stdout, reviewer-floor computation, exits and hook behavior. A successful preparatory check is not completed review or verification.
- Extend public-entry regression coverage for discovery, input recovery, real blocked checks and unchanged result streams; no new parser, output envelope or automatic repair.

## [3.69.0] — 2026-11-12 — expose command help and input recovery guidance

- Add exact `--help` and `-h` forms for `finalize-review`, `publish` and `delivery`, before command dispatch and repository lookup. Describe authentic review inputs, publication authorization and body requirements, and delivery outcomes; help performs no validation or publication.
- Append command-specific help hints to covered failures while preserving original diagnostics, stdout and exit status. Preserve hook behavior and internal-error handling; no automatic retry, new output envelope or handler rewrite.
- Retain focused test-first evidence and disclose untested first-use, publication and host boundaries separately from mechanical test results.

## [3.68.0] — 2026-11-12 — keep research ownership and stage handoffs bounded

- Use engineering research for consequential evidence gaps in planning, build, review, ship and maintenance; retain each stage's authority and verification requirements.
- Compare material alternatives with applicable evidence and keep saved conclusions consistent with follow-up recommendations.
- Stabilize existing external-review timeout fixtures against observed cold CLI startup, retaining branch-start, elapsed-bound and process-group cleanup checks; production defaults remain unchanged.
- Admit separately owned design research: the counted skill cap rises from 25 to 26; artifact and session-start budgets stay unchanged.
- budget-exception: design-research — adds one design-owned research skill; regression eval `loom-design/tests/test_design_research_package.py`.
- budget-exception: tool:design-research — adds its counted contract registration; regression eval `loom-code/tests/test_contract_manifest.py::test_tools_count_and_owner`.

## [3.67.0] — 2026-11-12 — expose bounded CLI progress and avoid irrelevant collection

- Add flushed stderr progress for publish CI observation and finalization verification stages while preserving stdout, exit behavior, authorization and evidence validation. Stage success requires accepted evidence; progress does not establish final attestation success.
- Check concern markers before graduated-probe test collection. Preserve marked/moved-path handling, unavailable-collection policy and all required verification.
- Document first-rollout CLI applicability and preserved delivery/dispatch JSON. Broader help, typed errors and global JSON migration remain future work; host hook protocols are unchanged.
- Keep conversion outside production after the [local comparison](../docs/loom/2026-11-11-agent-tool-efficiency/evidence/conversion-comparison.md): stricter parsing still needs caller-supplied identity and context and demonstrates no reduction in caller operations, latency or token cost.

## [3.66.0] — 2026-11-11 — clarify existing planning intake observations

- Clarify existing intake exit codes and blocking reasons before and after planning, including confirmation early exits, unknown crash completeness and recovery/rerun. Preserve the text CLI and all existing checks.
- Retain confirmation, review and acceptance requirements; intake readiness is a scoped observation, not workflow authorization.
- Adopt guidance-only after the bounded comparison found no JSON consumption advantage over guided text. Withdraw the trial JSON interface while preserving its reproducible evidence and input-provenance research; no universal accuracy, token or latency improvement is established.

## [3.65.0] — 2026-11-11 — frame Stop feedback for each host

- Select Claude Code and Codex explicitly in packaged delivery hooks. Use normal continuation feedback for Claude Code and retain Codex's blocking continuation response; repeated Stop events are silent before delivery lookup.
- Allow Claude Code background tasks and scheduled wakeups to pause normally. Report unavailable delivery evidence without requesting continuation, preserving explicit delivery checks and publication authorization.
- Request automatic publication continuation only for matching verified committed work without attributable pending changes. Unverified, stale and explicitly skipped review paths pause silently before remote lookup; explicit publication remains available with disclosure. Changed HEAD yields an unconfirmed diagnostic, and human-wait guidance remains conditional.
- Keep literal-path recovery commands valid with the new host argument. Native Claude Code UI behavior remains unverified because account quota prevented the probe from reaching Stop.

## [3.64.0] — 2026-11-11 — scope skill-review gate requirements

- Apply Loom gate-marker and registration requirements only when the reviewed skill is governed by that contract; using Loom to develop a skill alone does not establish applicability. Preserve review of applicable requirements, substantive usage errors and unmet acceptance criteria.

## [3.63.0] — 2026-11-11 — recover invalid planning commands

- Explain missing launcher modes and redundant checker paths with a valid planning command; keep invalid calls rejected instead of silently correcting them.
- Provide launcher help before runtime provisioning and complete checker usage, including plan and charter; preserve custom-script argument forwarding.
- Correct emitted recovery hints to include the launcher path, mode and original arguments while preserving hook execution and failure policy.

## [3.62.2] — 2026-11-10 — scope document-path test assertions

- Scope personal-path assertions to portable document-delivery guidance and separately validate the current installation's launcher path; preserve runtime behavior.

## [3.62.1] — 2026-11-10 — remove unused delivery state

- Remove the unproduced `unauthorized` member from `DeliveryResult.state`; preserve delivery observation and publication authorization behavior.

## [3.62.0] — 2026-11-09 — observe Git delivery and protect ordinary trunk operations

- Reuse publish/land evidence for read-only `delivery --goal local|published|merged`: distinguish pending, failed and unconfirmed results, with safe next actions. Observation never grants publication or merge authorization; working-copy withdrawal immediately revokes a committed grant.
- Offer explicit repository-scoped static native Git hooks without launcher/cache dependencies; preserve foreign hooks, linked worktrees and safe trunk synchronization. Disclose history-operation limits and inspect effective server PR/check protection without changing it.
- Connect bounded Claude Code/Codex Stop feedback to the shared observer. OpenCode and Antigravity expose the same executable check with explicit termination-enforcement limitations. Small and engineering-only changes retain branch/PR policy.
- budget-exception: delivery.observed — one executable delivery rule exposes evidence-based completion; regression eval `loom-code/tests/test_delivery.py`.
- budget-exception: action:delivery — register Ship's shared read-only observation; regression eval `loom-code/tests/test_delivery.py`.
- budget-exception: action:native-git-protection — register opt-in static native protection; regression eval `loom-code/tests/test_native_git_protection.py`.
- budget-exception: Stop::loom-python — count Claude Code's actual Stop entry; regression eval `loom-code/tests/test_delivery_stop.py`.
- budget-exception: Stop::loom-python@codex — count Codex's actual Stop entry; regression eval `loom-code/tests/test_delivery_stop.py`.

## [3.61.0] — 2026-11-09 — evidence-led search languages for engineering research

- Normally start external exploratory discovery with separate English and Japanese queries, preserving exact technical identifiers. Reuse sufficient local artifacts, existing evidence or applicable official sources and stop without a language-count quota.
- Consider Chinese and Korean independently when original material, regional conditions or consequential unresolved gaps warrant them; use known relevant original languages early and allow other necessary languages. Translations and repeated summaries remain one source, with existing acceptance, authorization, recording and stopping rules preserved.
- Adopt bounded guidance supported by eight observed tasks. Delayed language expansion remains unobserved, query-specific attribution is partial in one supplemental case, one supplemental query has a malformed site operator, and the original factual disagreement remains unresolved. These observations do not establish general quality gains, stable activation rates or host compatibility.

## [3.60.0] — 2026-11-08 — optional engineering research and preservation handoff

- Add the optional code-owned `engineering-research` skill for consequential evidence gaps during Loom tasks and standalone engineering discussions, with question-scoped Markdown records, applicable source checks and proportionate evaluation methods.
- Plan and Build may delegate consequential evidence gaps to `loom-code:engineering-research`; Ship may offer post-merge preservation through that skill without making research or Vault writes a completion gate. No workflow plugin is required for research, and design contains no direct research handoff.
- Preservation requires verified merge, release evidence for release-dependent claims and per-instance destination and scope authorization. Preserve project originals and report unavailable writes honestly.
- Ship eight skills, including the research leaf's separately admitted 238 description characters; preserve the frozen catalog and its existing 60% budget.
- Admit research as a counted contract tool. The compatible tool addition keeps the contract version at 2.3.1; no new runtime gate, checker rule or artifact schema is introduced.
- Raise the counted-skill measurement ceiling from 24 to 25. The mechanism population increases by two: one code-owned skill and one contract tool.
- budget-exception: engineering-research — adds one counted research skill; regression eval `loom-code/tests/engineering-research/test_package.py`.
- budget-exception: tool:engineering-research — adds its counted contract registration; regression eval `loom-code/tests/test_contract_manifest.py::test_tools_count_and_owner`.

## [3.59.0] — 2026-11-06 — keep local document delivery concise

- When delivering a local document, provide its actual absolute location in the current project, worktree or external directory; ordinary filename mentions and quoted examples stay outside this rule.
- Where local Markdown links are known to be supported, use the document's project-relative path as the link text (or its filename for an external document) with an absolute target; otherwise show the full absolute path. Keep bundled references, stored relative paths and repository document links portable.
- Keep the delivery rule at 62 words, including a space-safe Markdown target example, while retaining its location, link, fallback and portability obligations, including copyable instructions.

## [3.58.0] — 2026-11-05 — clarify intent confirmations

- Explain the requested change with necessary context, scope and confirmation consequences; keep the structure proportionate to the request.

## [3.57.1] — 2026-11-03 — link readable skill guides from the README catalogs

- Add human-facing guides for all seven skills, with usage examples, outputs, boundaries and links to their runtime instructions.
- Link project, plugin and skill READMEs in both directions. Separate the main change flow from on-demand tools and show design branches explicitly.
- Check documentation coverage and local destinations against the live skill inventory.

## [3.57.0] — 2026-11-03 — preserve fallback feedback and bounded continuation

- Accept completed execution feedback for the existing `inherited` and `host-default/unverified` profiles without inventing model or effort overrides. Validate explicit profile pairs before every result branch; preserve legal malformed-response retries, completed-redispatch counts and stops when an unknown baseline cannot justify escalation.
- Require feedback for every completed host-native execution. Treat a conforming defect verdict as successful review work, separate artifact fix rounds from failed reviewer retries, and retain existing review-round and retry limits.
- After a substantive requirements change, require renewed intent confirmation and reassess affected design, plan and evidence while retaining applicable work. Wording-only confirmation, technical repairs and reviewer changes do not reset review rounds; retries of the same failed task retain their count.

## [3.56.0] — 2026-11-02 — detect incomplete and stale verification evidence

- Add four checker rules for missing or repeated Acceptance report rows, mismatched tested and reviewed functional content, changed confirmed intent content, and missing named boundary/probe programs. Planning checks task references; post-Build checks require the concrete named files to exist.
- Extend generated attestations with `intent_confirmed_sha`, `tested_commit`, `reviewed_commit`, and per-line `acceptance_status`. Finalization and publication recheck report coverage and status agreement, commit identities, confirmation history, and boundary programs against the selected committed tree, without substituting checkout contents.
- Both intent-entry paths write the confirmation pin after all confirmed frontmatter. The latest pinned canonical confirmation commit anchors the expected version, so restoring an older complete intent cannot erase its baseline.
- Declare the intent pin and four attestation fields as compatible schema additions; the contract version stays 2.3.1. New generated v2 records carry the complete bookkeeping group; exact historical v1/v2 records keep their shapes and original digest policy, without migration. Mechanical verification without an independent report records its actual execution commit and no independent acceptance results.
- Treat acceptance reports and direct evidence files as publication metadata while retaining executable probe programs as functional content. Finalization requires canonical report provenance; publication checks recorded identities and any declared provenance. Intent, plan, and attestation templates carry the new bookkeeping and boundary-test guidance.
- budget-exception: intake.attestation-coverage — adds one checker rule to reject incomplete or duplicate Acceptance coverage; regression eval `loom-code/tests/test_evidence_drift_guards.py`.
- budget-exception: intake.commit-identity — adds one checker rule to reject functional differences between tested and reviewed commits; regression eval `loom-code/tests/test_evidence_drift_guards.py`.
- budget-exception: intake.intent-version — adds one checker rule to reject changed confirmed intent content; regression eval `loom-code/tests/test_evidence_drift_guards.py`.
- budget-exception: intake.plan-boundary-tests — adds one checker rule to reject missing task references during planning and missing named boundary/probe programs after Build; regression eval `loom-code/tests/test_loom_checker_intake.py`.
- budget-exception: artifact:intent.intent_confirmed_sha — declares the implemented confirmation pin; regression eval `loom-code/tests/test_contract_manifest.py::test_markdown_templates_carry_declared_fields`.
- budget-exception: artifact:attestation.intent_confirmed_sha — declares the implemented confirmation baseline field; regression eval `loom-code/tests/test_contract_manifest.py::test_markdown_templates_carry_declared_fields`.
- budget-exception: artifact:attestation.tested_commit — declares the implemented tested-content identity; regression eval `loom-code/tests/test_contract_manifest.py::test_markdown_templates_carry_declared_fields`.
- budget-exception: artifact:attestation.reviewed_commit — declares the implemented reviewed-content identity; regression eval `loom-code/tests/test_contract_manifest.py::test_markdown_templates_carry_declared_fields`.
- budget-exception: artifact:attestation.acceptance_status — declares the implemented per-line acceptance results; regression eval `loom-code/tests/test_contract_manifest.py::test_markdown_templates_carry_declared_fields`.

## [3.55.1] — 2026-11-01 — guard direct main-branch Git operations

- The installed Loom `PreToolUse` hooks block `git merge`, `git commit`, and `git push` when the Git command starts the shell input on `main` or `master`, including when `&&` or `;` follows it; normal feature-branch work continues.
- A prefixed command such as `cd ... && git push`, a wrapper, or a script is outside this guard. The repo-local `loom.protectMain=false` opt-out allows intentional main-branch work in a specific repository.
- After updating the plugin, users who also register a separate user-level bash-guard should remove that duplicate registration in their dotfiles; installing this version does not change user settings.

## [3.55.0] — 2026-11-01 — continue through passing Loom stations

- `write-plan` calls Build in the same turn after a committed plan passes its checks; a progress report alone does not complete the hand-off.
- Build calls Closing Review in the same turn after the required package suite and adversarial programs are satisfied; failed checks remain in Build.
- Closing Review commits a valid generated attestation with publication metadata, then calls Ship in the same turn; stated stop conditions and failed-finalization routes remain in force.

## [3.54.0] — 2026-10-31 — docs(loom-code): decide technical choices and continue closing review

- `write-plan` checks existing decisions, project evidence, tests, and applicable external sources before resolving technical choices. A costly-to-reverse choice or three or more trade-offs prompts disclosure of material consequences, not an automatic question; unresolved user outcome preferences and missing authorization still go to the user.
- `closing-review` runs `finalize-review` when its required verdicts and probe evidence are ready, then continues to Ship after a valid attestation is committed unless a stated stop condition applies. A progress update alone does not complete either step.

## [3.53.0] — 2026-10-30 — register shared diagram tool

- Register `loom-interactive-diagram` as a workflow tool in the contract manifest and pin its contract test count.
- Raise the counted-skill measurement ceiling from 23 to 24 for this declared tool.
- budget-exception: loom-interactive-diagram — adds one shared skill and one contract tool; regression eval `loom-workflow/tests/loom-interactive-diagram/test_diagram_tool.py`.

## [3.52.2] — 2026-10-30 — fix(hooks): run simple hooks without checker package readiness

- Language-anchor hooks and Antigravity pre-invocation use an available host Python without requiring the checker runtime or PyYAML cache.
- Hosts without `python3` retain the existing ready cached interpreter path. Publication gates still require checker readiness and keep their failure behavior.
- Mechanism counting ignores shell redirection operands before the hook script path, preserving the registered hook identities for conditional commands.

## [3.52.1] — 2026-10-29 — refactor(write-plan): move loom-design-absent paths to references

- The no-intent interview moves to `references/no-intent-interview.md`.
- The intent-writing rules move to `references/confirm-intent.md`, still loaded at step 3.
- The self-written minimal spec path and the product-spec gate move to `references/self-written-spec.md`, read when `write-plan` writes a spec itself.
- `write-plan` SKILL.md body drops from 3749 to 2785 words; the 3750-word cap is unchanged. No rule wording changed.

## [3.52.0] — 2026-10-29 — fix(checker): run the detected package suite in a uv project's locked environment

- When the repo commits `uv.lock` and declares no `package-tests:`, the detected suite command is `uv run --locked python -m pytest -q` (ahead of the pyproject.toml row), so the suite runs in the project's locked env regardless of the first `python3` on PATH; `--locked` stops on a stale lockfile with a `uv lock` hint and never rewrites it. A declared `package-tests:` keeps precedence.
- Pytest collection for graduated adversarial programs recognizes any `python -m pytest` command wrapped by `conda run -n` or `uv run` through one generic branch (the conda-only branch is gone).
- Repos without `uv.lock` get the same command as before. A committed `uv.lock` without `uv` installed now fails with "command not found".
- A git-ignored build marker no longer selects the suite command.
- Build step 3 now points to the checker's marker table (`TEST_COMMAND_MARKERS` in `scripts/loom_checker/probes.py`) for the suite command when `package-tests:` is absent, instead of leaving "build markers" to the agent. `uv run --locked` creates the project's `.venv` or syncs its locked packages to the lock (extras kept), and never touches committed files.

## [3.51.0] — 2026-10-29 — docs(write-plan, ship): branch before the first commit and never discard trunk unasked

- `write-plan` states one "Branch before the first commit" rule in Workflow setup, ahead of every change-owned commit (intent confirmation, needs-design fix, skipped-by-instruction record, plan): reuse this change's own branch, create it when on the trunk, on the trunk switch to an already-existing `<type>/<change-id>` with `git switch <type>/<change-id>` (never re-created, `-C`, or reset), work in the other worktree when one has it checked out, and on an unrelated branch or detached HEAD commit nothing there and never `git switch`: open a new worktree (`git worktree add <path> <type>/<change-id>` when the branch exists, else `git worktree add -b <type>/<change-id> <path> <trunk>`) and continue in it, without resetting or discarding the original checkout's work; on any move to another worktree, existing or new, every uncommitted file this change produced (the intent draft, a `PRINCIPLES.md` edit) moves there, to be committed on the change branch. Step 3, Step 6 and `confirm-intent.md` point at the rule.
- `write-plan` drops redundant restatements (needs-design kind parity, the Current State Evidence pointer, the intake-check preamble, the PR title becoming the squash commit, the branch type reused as the PR title type, and the station-entry full-flow sentence) to stay within its word cap; behaviour unchanged.
- `write-plan` drops the allowance for leaving a confirmed intent committed on the trunk; `confirm-intent.md` commits the confirmation on the change branch.
- `ship` §5 reports land's `trunk not updated` line to the maintainer and leaves the trunk as it is; local trunk commits and uncommitted changes in the trunk checkout (stash, restore, checkout discard) are never discarded without the maintainer's explicit yes, and merge acceptance at decision point ③ is not that permission. `land.py` is unchanged.

## [3.50.0] — 2026-10-27 — feat(closing-review): accept a recorded no-program adversarial outcome

- `finalize-review` accepts a no-program adversarial outcome (`no_program`) carrying a nonblank reason in place of an executed program, and the attestation marks it with the row `{kind: adversarial, no_program}`. `missing_adversarial_execution` is the single predicate that decides whether adversarial execution is missing.
- The adversary records the no-program outcome itself instead of asking the user to skip the adversarial step. The program ceiling counts distinct program paths, any supported `-m pytest` invocation is accepted as the adversarial command, and a bare `python3 <artifact>` is refused.
- The contract manifest's attestation `executions` grammar gains the marker row; the contract manifest version stays 2.3.1.
- `publish` requires the PR body line `Adversarial outcome: no program — <reason>` when the attestation records a no-program adversarial outcome, and refuses a body without it, naming the line to carry.
- `finalize-review` refuses a no-program reason that is not one trimmed line or that contains an HTML comment.

## [3.49.0] — 2026-10-24 — fix(external-review): bound Claude reviews and report compaction stops

- Claude reviews run with safe and restricted single-run settings, automatic compaction, configured MCP servers disabled, and a Read/Glob/Grep tool allowlist. Model file tools stay within the review root; CLI startup may still access or write outside it.
- An optional Claude estimated-spend threshold applies separately to preflight and review; it is not a hard billing maximum. Structured `rapid_refill_breaker` results, including zero-exit results, report an incomplete review without exposing raw review material or silently retrying.
- Completed outside reviews may use one whole-output YAML fence and nonempty findings without classification labels. Receipts still bind the unmodified raw output, while duplicate YAML keys, missing anchors, weak dimension scores and contradictory verdicts remain rejected.
- Outside-review dimension scores may append a nonblank rationale after ` — `; reviewer and closing-review instructions match validation, which uses the canonical score for finding and overall-verdict checks while preserving the full score and raw-output digest.

## [3.48.4] — 2026-10-25 — fix(loom-code): preserve hook exit codes in zsh

- Claude Code, Codex, OpenCode, and AGY hook commands use a Loom-prefixed exit-code variable so zsh does not abort on its read-only `status` parameter.
- Hook tests exercise all nine affected commands under zsh and verify that publication hooks preserve a ready checker's refusal code.

## [3.48.3] — 2026-10-24 — fix(loom-code): register memory-mirror-reminder mechanism

- `docs/loom/evidence/mechanisms.yaml` registers the loom-workflow `PostToolUse:Write|Edit|Bash:memory-mirror-reminder` hook with its eval, so the mechanism checker's R1 and R3 pass.
- budget-exception: PostToolUse:Write|Edit|Bash:memory-mirror-reminder — Acceptance #3 needs a reminder on every host memory write in repos that install loom-workflow (user-decided); it replaces an unwired repo-local hook that was never a counted mechanism; eval loom-workflow/tests/loom-memory/test_memory_mirror_hook.py.

## [3.48.2] — 2026-10-23 — docs(loom): record memory lessons and fix AGENTS.md SSOT description

- AGENTS.md now describes the single SSOT (`loom-code/.claude-plugin/plugin.json`) plus three derived manifests, replacing the stale "three manifests must sync" wording.
- Two durable memory entries recorded: ship writes no memory entries after finalize-review; version bumps go through the SSOT and sync script.

## [3.48.1] — 2026-10-23 — fix(closing-review): validate attestations without the test toolchain

- Attestation validation decides Go package-form adversarial commands from the validated commit's files only, without running `go`, so publish and land in a sandbox or without Go no longer report a finalize-accepted command as stale. A same-name test in any sibling `_test.go` file, including build-excluded files, is refused, and so is a package form whose artifact or sibling `_test.go` entry is a symlink, submodule or directory rather than a regular file.
- Go and Cargo acceptance read the artifact, sibling test files and `Cargo.toml` at the validated commit instead of HEAD or the working tree, and attestation validation reads the declared package-test command from the validated commit too.

## [3.48.0] — 2026-10-23 — fix(closing-review): accept Go package adversarial probes

- Closing review accepts a Go package test run for an adversarial test that depends on sibling package files, while requiring the named test to be declared in the selected artifact and to pass in a fresh JSON result.
- Package collection and exact test matching keep skipped, cached, filtered-out and unrelated test results from serving as probe evidence. Existing single-file Go probes remain accepted.

## [3.47.0] — 2026-10-22 — feat(ship): memory entries land before finalize-review, never after

- Ship §2 now states the memory-write timing rule: a durable `docs/loom/memory/` entry must land before `closing-review`'s `finalize-review` generates the attestation, never after; a memory file committed later changes the functional content digest and invalidates the attestation.
- Ship does not write memory entries after finalization; a qualifying lesson discovered at or after Ship rides the next change's branch, as `loom-workflow:loom-memory` already directs. The rule cites only public skill names, keeping loom-code installable alone.

## [3.46.0] — 2026-10-22 — fix(external-review): explain incomplete Claude reviews safely

- Claude Code review failures now include a fixed recovery action. Unrecognized CLI exits report only the stage, numeric exit code, and safe presence and parseability flags, so owners can investigate locally without exposing review material.
- The external-review skill guides owners to relay the safe failure and recovery action while keeping failed attempts out of completed review verdicts.

## [3.45.0] — 2026-10-21 — fix(loom-code): repair the checker runtime from agent stations

- Agent stations now prepare a plugin-owned Python 3.11 and PyYAML runtime with `loom-python --repair` when the checker environment is missing, then retry the original check. Repair uses a user cache and leaves project test commands on the project's own environment.
- Claude Code, Codex, Antigravity CLI and OpenCode hooks run against the prepared runtime with `--ready`, without installing packages. When it is unavailable, hooks report the repair path while keeping their existing publication behavior.

## [3.44.0] — 2026-10-20 — feat(external-review): progress lines while an outside review runs

- While an outside preflight or review runs, `external_review.py` writes a progress line to stderr about once a minute: the step, the elapsed time, and the time since the CLI last produced output. When the step ends — exited or timed out — one closing line reports its total time and the longest silence.
- Progress lines carry only the step name, outcome and durations, never the review packet or CLI output. Discovery prints none. stdout stays the single JSON result, and no time limit, status or outcome changes.
- The external-review skill's Execute section tells the agent to keep the runner's error stream visible while it waits and relay each progress line to the user instead of waiting silently.

## [3.43.0] — 2026-10-20 — feat(ship): add durable-lesson routing to loom-memory

- `ship` now routes a qualifying durable repository lesson to `loom-workflow:loom-memory` when loom-workflow is installed; when it is not, the routing is silently skipped. It does not replace or reorder Ship's headings, and zero to one durable lesson per change is the normal outcome. Paired loom-workflow 5.12.0 release.

## [3.42.1] — 2026-10-18 — sync-trunk rebases a never-pushed change branch

- `sync-trunk` now rebases a change branch that has never been pushed onto the fetched trunk tip, so no merge commit is created.
- A branch that has been pushed (the live origin lists it, any of its commits is on any remote-tracking ref, or it has a configured upstream or pushRemote other than origin's trunk) keeps the merge path, as does a branch that already holds a merge commit, whose history touches a local ignored or untracked file, or whose lookup fails. It never forces a push.
- After a rebase, `sync-trunk` says the branch's commit ids changed, so any commit-sha reference recorded on the branch must be re-pinned.

## [3.42.0] — 2026-10-18 — close the remaining adversarial-probe acceptance gaps

- A pytest probe must name only its artifact, and a run is refused when its summary shows deselected tests, no passed test, or no summary at all (for example under `-qq`). At least one passing test must come from the probe's own file, so a file added by configuration cannot supply the pass.
- Finalize-review refuses a bare `python <probe>` run of a file that defines top-level `test*` functions or `Test*` classes; record `python -m pytest <probe>` instead. Existing attestations are not re-judged.
- Finalize-review and the validator refuse artifact paths that are not in normal form (`./`, `../` or `..` parts, or `//`); the validator checks the spelling only, and finalize-review alone refuses a plain path outside both the store and the suite.
- `env NAME=value` prefixes, `npx --yes` and bare `pnpm` launchers are parsed, and runner-configuration variables are refused.
- Cargo targets whose required features are all directly in `[features] default`, and `tests/<dir>/main.rs` (auto-discovered or declared without a path), now count as suite-collected; an auto-discovered target shadowed by a same-named declared target does not.

## [3.41.1] — 2026-10-18 — bound every outside review CLI by its time limit

- Every outside CLI launch (Antigravity listing, probe and review) now runs in its own process group and is killed as a group at its time limit.
- A Codex that exits before answering `model/list` is reported as `discovery-error: codex model/list failed: exit <n>`.
- The review time-limit default rises from 600 to 1800 seconds; the allowed range is unchanged.
- The launcher is now the explicit default runner instead of an identity check on `subprocess.run`.

## [3.41.0] — 2026-10-17 — attest adversarial probes run by non-Python test runners

- Finalization attests an adversarial probe run by one of 13 listed runners — `go test`, `python -m unittest`, `node --test`, `deno test`, `bun test`, jest, vitest, mocha, `cargo test`, `cargo nextest run`, rspec, minitest and phpunit — by running it and parsing that run's own test results: at least one passing, non-skipped test from the probe's artifact. A readable zero is refused, and an argv a runner claims must be in that runner's accepted form.
- A probe run by an unlisted runner, or one whose output its runner cannot read, needs a verdict reviewer's confirmation bound to the reviewed content digest and quoting whole output lines that name the artifact; refusals say which part is missing and print the output tail.
- Attestation executions gain optional `evidence`, `passed` and `confirmation` fields in the contract manifest grammar; the schema stays `loom-attestation/v2`. Reviewer output gains optional `probe_confirmations`, and the closing-review station, its adversarial reference and the reviewer agent document the accepted commands and confirmations.
- pytest, shell and direct-execution probes keep their existing rules.

## [3.40.1] — 2026-10-17 — keep Codex model discovery open until it answers

- Codex external-review discovery keeps `codex app-server` stdin open until the `model/list` reply arrives, bounded by the 15 s discovery timeout, so the model list is no longer lost to an early EOF.

## [3.40.0] — 2026-10-13 — register the standalone project-session retro

- Add `loom-workflow:retro` to the versioned contract manifest as a standalone tool outside the Loom station and mechanism counts. The workflow plugin owns the skill and its on-demand behaviour.

## [3.39.1] — 2026-10-12 — recognize graduated probes in runnerless pytest suites

- Finalization recognizes adversarial tests collected by a declared pytest package suite, including projects without a package runner and runners targeting the repository root. Uncollected files remain refused.
- Explicit `conda run -n <env> python -m pytest` commands can prove execution of a graduated test; commands that do not execute the artifact remain refused.

## [3.39.0] — 2026-10-08 — consented external review uses an explicit executor profile

- Add `external-review` as the shared outside execution boundary for Codex, Claude Code and Antigravity CLI. It requires recorded consent, an explicit model and effort, a bounded preflight, and a separately reported failure when execution or verification fails.
- Closing review keeps its incumbent reviewer and its own verdict checks when an opted-in outside reviewer joins it. Candidate discovery and reported evidence reflect the selected model family and each CLI's observable limits.
- Raise the counted-skill ceiling from 22 to 23 for the shared `external-review` handoff; a twenty-fourth counted skill still fails the measurement.
- budget-exception: external-review — one shared executor boundary replaces duplicated outside-review probes while preserving each owning skill's verdict checks; eval loom-code/tests/test_external_review.py::test_consent_blocks_all_subprocesses.

## [3.38.0] — 2026-10-07 — a product one-way door asked at ① is not asked again at ②

- Write-plan's ② gate, its "what you will be asked" item 2 and `one-way-door.md`'s merge gate now state that a product one-way door already asked at decision point ① is not asked again at ②.
- The two prose-pin tests now use the shared `prose_pin` negation matcher, and each also rejects `nothing`, which the shared matcher leaves out.

## [3.37.0] — 2026-10-06 — write-plan asks product one-way doors at decision point ②, and adversary trial cases stay uncommitted

- Write-plan's decision point ① now merges engineering one-way doors; a product change's one-way doors, class (e) actions included, are asked at decision point ② of the station writing its spec — `loom-design:write-spec`, or write-plan itself when it writes the spec — and, when no spec will be written, in the decision point ① message as before, so no irreversible action goes unasked; write-plan's own ② gate now lists those product one-way doors. It used to merge any expensive-to-undo choice at ①. The `restate-and-confirm` summary in `contract/manifest.yaml`, the SessionStart hook's decision-point lines, `one-way-door.md`'s merge gate, the repo's `AGENTS.md` flow line and the READMEs (en / ja / zh-TW) state the same split. The `test-prompts.json` edge case for an unconfirmed intent now expects the same split.
- Write-plan names its Codex authorisation stop as happening when the plugin is installed or updated, not the first time a repository is used.
- The closing-review adversarial attack part may write and run trial cases but leaves them uncommitted; only an attack that succeeded opens the second part, whose program is committed under `docs/loom/<change-id>/evidence/probes/`.
- Reviewers still never run adversarial programs under `evidence/probes/`, but a probe graduated out of it into the repository's tests (for example `loom-code/tests/`) is an ordinary changed test file, which the reviewer runs under the `tests` lens. No checker rule changed.

## [3.36.0] — 2026-10-06 — the write-plan entry-definition pin judges whole sentences

- `test_write_plan_entry_definition.py` now judges the write-plan entry definition by whole sentence, where a sentence ends only at `.`, `!` or `?` followed by a capitalised word, so a negation in the pinned sentence fails the pin, including one in a sibling `;` clause, or one after `i.e.`, `e.g.` or `...` when a lowercase word follows. A capitalised word there (e.g. "i.e. Never") still starts a new sentence, so that negation escapes the pin.
- Write-plan's Task size paragraph now says "logic beyond that entry's reach" instead of "logic that entry cannot reach", with the same meaning and no negation token.
- The pin's docstring now marks it as a cheap fixed check (a tripwire), not a semantic guarantee: inversions phrased with "rather than", "instead of" or "neither … nor" pass it and are left to closing-review reviewers. No checker rule changed.

## [3.35.0] — 2026-10-05 — the tests lens asks for a marked entry only when a task adds or changes a function's behaviour

- The closing-review `tests` lens now says a task adding or changing a function's behaviour whose plan Files line marks no entry is a finding. It used to say any task changing non-test code, so a version-bump-, config- or docs-only task is no longer asked to mark an entry.
- `test_write_plan_entry_definition.py` now judges the write-plan entry definition clause by clause, splitting on `.` and `;`, and treats `cannot` and curly-apostrophe contractions such as `can’t` as negations, so an entry definition negated with `cannot` fails the pin.
- The `docs/examples/swift-network-layer.md` review note now recommends extracting a non-exported wrapper helper because the four wrappers change for the same reason, not because of their count. No checker rule changed.

## [3.34.0] — 2026-10-05 — review lenses flag tests that bypass the module entry, forward-only modules and length-only splits, and plan tasks name the entry other modules call

- The closing-review `tests` lens now defines a module's entry as what other modules call, never whatever its tests call, and says a task changing non-test code whose plan Files line marks no entry is a finding. A new or changed test that calls an internal (non-entry) function is a finding when that behaviour is reachable from the module's entry, whether or not entry tests already cover it, and the fix moves the test to the entry, or deletes it when an entry test already covers that behaviour; a test through the entry is never asked to add internal tests, and logic the entry cannot reach that became its own module with its own entry, tested at that entry, is not a finding.
- The `naming` lens keeps function length (past 20 lines, and again past 50) only as a prompt to look, never itself a finding: a split finding names a concrete problem, such as a function doing several unrelated things, and length alone is never the finding. It used to say 100 lines was a finding on its own.
- The `refactoring` lens now treats three sites doing the same thing as an extraction candidate, extracted only when the three change for the same reason; a split or extraction defaults to a non-exported function inside the module, and becomes its own module with an entry only when another module needs to call it or its behaviour is unreachable from the existing entry — wanting to test it alone is no reason for a new entry. A shared extraction across modules stays acceptable as its own module whose entry its callers import.
- The `deletion-first` lens now says a new module or function that only forwards — no branching, transformation, validation, error handling, resource-boundary handling or policy choice, just a call elsewhere returning its result — is a finding; one hiding any of those is not, nor is a re-export that declares the module's entry (a package `__init__`, a TS `index` barrel).
- Write-plan's Task size paragraph now says a task changing non-test code marks in Files the entry other modules call, its case-ids name behaviour seen there, and logic that entry cannot reach is its own module, tested at its entry. No checker rule changed.

## [3.33.0] — 2026-10-05 — the tests lens names tests that cannot fail, and the ship PR risk section states door, blast radius and rollback

- The closing-review `tests` lens now says a test that cannot fail for the behaviour it names is a finding, and names three shapes: a test restating a constant or the implementation; a test reading source text to assert code structure (prose-pin tests that meet `loom-code/references/engineering-baseline.md` §5 item 8 excepted); a mock or stub replacing the very seam it claims to cover.
- Ship's `## Risks and rollback` PR section now states whether the change is a one-way or two-way door, citing every recorded one-way door — user-decided lines (the spec's Design decision when a spec exists, else the plan's Risks) and agent-decided ones (the plan's task Risk lines and the acceptance test report's "I decided for you" section), where an agent-decided line counts as a one-way door when it falls in one of the five classes of `loom-code/skills/write-plan/references/one-way-door.md`, checked line by line because none is marked one-way, and calling it two-way only when none is recorded or found; its blast radius (what could break and for whom); a concrete rollback or recovery path; and the remaining risks. It used to ask only for remaining risks and a recovery path. Ship now also lists the spec, when one exists, among the PR body's sources. No checker rule changed.

## [3.32.0] — 2026-10-05 — the language anchor sends one fixed reminder instead of detecting the user's language

- The language-anchor hook no longer detects the user's language. On every trigger (Claude Code: SessionStart `compact|resume`, UserPromptSubmit, PostToolUse `Skill|Agent`; OpenCode: after a Skill tool result; Antigravity: once per loom SKILL.md read), all three hosts send one fixed English reminder to write every message to the user in the language and script the user writes in; the replying model identifies the language itself and the hook reads no transcript to pick a language.
- `hooks/lang_detect.py` and its tests are deleted.
- The OpenCode loader no longer writes user prompts to `tmpdir/loom-opencode/<session>.jsonl` and drops `transcript_path` from hook payloads.
- The OpenCode loader now deletes the prompt files earlier versions left in `tmpdir/loom-opencode/` when it loads.

## [3.31.0] — 2026-10-04 — every message to the user, relayed agent results included, uses the user's language

- Build, closing-review and ship now say that every message to the user uses the user's conversation language: relayed agent results, turns with no new user message, and decision point 3 (acceptance test report acceptance).
- The language-anchor hook now also fires on SessionStart `compact|resume` and on Agent tool results and UserPromptSubmit (which also fires on the turn a background agent's completion starts), and its zh wording no longer hardcodes a script variant.
- The language detector now ignores harness-written user turns (compaction summaries, skill re-invocation echoes), which had outvoted the user's language after a compaction; and the anchor ignores an unknown hook event name.

## [3.30.0] — 2026-10-04 — engineering baseline states the code-first backfill path

- `engineering-baseline.md` gains a "Code-first backfill" paragraph: when the user instructs a plain-words `tdd` skip for code written before the flow began, the backfill characterises that code first and the plan records which code predates the flow; an uninstructed skip remains a violation, and a compile or import failure is not defect-catching evidence. No checker rule, intent field, manifest entry or station step changes.
- Build's `tdd`-skip sentence now names its scope: the skip covers only code written before the flow began. The baseline names where the predates-the-flow record goes (the plan's `## Risks` beside the skip line, or the intent's `## Constraints` when plan is absent or skipped), and the legacy paragraph's "violation whatever the code's age" now points to that user-instructed exception.

## [3.29.1] — 2026-10-03 — session-start drops control characters and invalid UTF-8; 3.29.0 checker note corrected.

- The `session-start` hook cleans the repository's KICKOFF-DEFAULTS lines before it matches and prints them: form feed and vertical tab become spaces, and the other control characters except tab and newline (carriage return included) are removed; a form feed or escape character there used to make the hook emit invalid JSON, so the session got no loom guidance. When `iconv` is available, bytes that are not valid UTF-8 are dropped while valid UTF-8 text such as CJK is kept; an invalid byte used to make the hook exit with no output. Without `iconv` such bytes pass through unfiltered, and a missing or failing `iconv` no longer silences the hook.
- The 3.29.0 entry no longer claims that pytest options which run no tests are always refused: only options passed directly are checked, and a no-run option injected through a configuration override (`-o addopts=--collect-only`) still gets through, a known limitation.

## [3.29.0] — 2026-10-03 — workaround lessons folded into loom guidance and checker.

- The checker accepts an adversarial program command whose pytest options come before the test file, but only options on its allowlist (common value options such as `-p no:cacheprovider` or `--tb=short`, and quiet/verbose-style flags); an unlisted option passed directly, including one that runs no tests (e.g. `--help`, `--collect-only`), is refused in any position, and it still refuses a command that does not run the declared program, including one whose option value names it (`--deselect`). A no-run option injected through a configuration override (`-o addopts=--collect-only`) still gets through; this is a known limitation.
- The publish refusal for an existing pull request whose identity does not match origin, HEAD and base now says that right after a push GitHub may not yet show the new commit, so retry once and stop if it is refused again; publish itself still never retries.
- `adversarial.md`: an attack the change survives is still reported as an attempt, and when no attack earned a new program the adversary names an existing repository test that covers the change as its program, with a `concern:` line (the adversary contract says the same); a finding that only a loom agent or user deliberately defeating one of loom's own internal rules (a budget, a cap, a check) could trigger is rated `nit` and recorded as a known limitation, while one reachable by untrusted input, including a deliberate attacker, or without that intent keeps its severity.
- The implementer contract says the tests that only check a removed behaviour are deleted with it, and that this is not deleting a test to reach green.

## [3.28.0] — 2026-10-02 — software-development requests enter loom on every host.

- The session-start text gains a routing paragraph: any request to add a feature or fix a bug starts at the entry station (write-plan when loom-design is not installed) before any file is edited, in any repository, even when loom is not named; a user's bug-fix request starts there even when it reads as a bug report, while alerts, CI or regression failures and dogfood incidents without a fix request start at the maintain station. Outside an active change, a feature or bug-fix request goes through loom however small; other edits that add no feature and fix no bug (a typo, a rename that changes no behaviour, comment or doc wording) go direct unless the user asks for loom. The loom-design-absent fallback station is derived from the manifest.
- The `maintain` description, the using-loom-code router row and the READMEs no longer claim plain bug reports for `maintain`.
- `session-start` prints only `hookSpecificOutput.additionalContext`; the extra `additional_context` and bare `additionalContext` keys are gone, because Codex marks a hook Failed when its JSON carries any other top-level key.
- Codex gets a SessionStart hook in `hooks/hooks-codex.json`, so it receives the routing text at session start. Codex users must trust the plugin's hooks once before it runs.
- The `write-plan` description is narrowed: it turns a confirmed intent into tasks, and is the entry for a new feature or bug-fix request only when loom-design is not installed.
- PR #74 leftovers removed: the ship sentence about `Skipped as a narrow change:`, the no-op `depth` parameter of `verification_status`, and a trailing blank line in a test file.
- budget-exception: SessionStart::session-start@codex — Codex gets the loom routing text at session start

## [3.27.0] — 2026-10-01 — expert-mode removed; acceptance report lists skipped steps.

- The `expert-mode` skill and its typed skip confirmation are removed; a user still skips a step by saying so in plain words.
- No hook captures prompts any more, and no hook fallback guards the selection record store.
- `loom_checker.py selection` is removed; an attestation's `selection` field is always null.
- The acceptance test report gains a "Steps you told me to skip" section that lists, in plain words, each step the user told the agent to skip.

## [3.26.1] — 2026-09-30 — OpenCode transcript note and README label.

- On OpenCode, a command's skill body is not recorded as the user's words, so the language reminder keeps the user's language (shipped in 3.26.0); a message the user types that contains the skill-body separator is now recorded whole.
- The README skill count calls `expert-mode` command-only instead of user-invoked.

## [3.26.0] — 2026-09-30 — OpenCode start command.

- On OpenCode, `using-loom-code` is also a `/` command and remains a skill; the loader registers every skill whose frontmatter carries `user-invocable: true` as a command.
- `expert-mode` stays command-only.
- The README OpenCode sections name the start command.

## [3.25.0] — 2026-09-30 — publish checks the stated verification status and a committed attestation.

- `loom_checker.py publish` refuses a PR body whose `Verification status:` line differs from the computed status, and names the line the body must carry.
- `loom_checker.py publish` refuses an attestation left uncommitted.
- The Ship station lists both refusals.
- The OpenCode README wording bounds the TUI claim to OpenCode 2.0.18–2.0.20 and names `opencode.json` as the file in the config folder.

## [3.24.0] — 2026-09-29 — OpenCode v2 support.

- OpenCode v2 package: `package.json` plus `opencode/loader.js` register the skills and agents and translate `hooks/hooks-opencode.json` into OpenCode hooks.
- New `references/opencode-tools.md` maps tool and dispatch names for OpenCode; write-plan, build and closing-review link it.
- The selection guard recognises `opencode` as a host program.
- The mechanism census counts both plugins' `hooks-opencode.json` with an `@opencode` qualifier.
- budget-exception: SessionStart:startup|clear|compact:session-start@opencode — Acceptance #5 needs this hook on OpenCode (agent-decided); eval loom-code/tests/test_opencode_loader.py.
- budget-exception: PreToolUse:Bash|Write|Edit|apply_patch:loom_checker.py@opencode — Acceptance #5 needs this hook on OpenCode (agent-decided); eval loom-code/tests/test_opencode_loader.py.
- budget-exception: UserPromptSubmit::loom_checker.py@opencode — Acceptance #5 needs this hook on OpenCode (agent-decided); eval loom-code/tests/test_opencode_loader.py.

## [3.23.0] — 2026-09-29 — write-plan intent check on a confirmed intent; wider repository boundary check.

- `write-plan` runs `loom_checker.py intent` on an intent that arrives already confirmed (after branching off the trunk).
- The KICKOFF-DEFAULTS template names no loom-code path.
- The repository boundary check now scans Python scripts and hooks, the `<loom-*>` placeholder, `loom_checker`, and contract/agents paths, and runs for loom-workflow in CI.

## [3.22.4] — 2026-09-29 — Closing-review lenses compare polarity sentences with their base version.

Patch: closing-review docs and skill lenses now compare a rewritten or deleted polarity sentence (never, must not, only, always, 不得) with its base version; a reversed or dropped direction is an inconsistency finding.

- `loom-code`, `loom-design` and `loom-workflow` patch versions bumped together so `claude plugin update` refreshes installed copies.

## [3.22.3] — 2026-09-29 — Prose-pin stock cleanup batch 4 and patch release bump.

Patch: tests only; no skill or reference content changed.

- Batch 4 of the prose-pin stock cleanup: short-phrase and helper-hidden pins removed from `loom-code` tests, kept to their structure/behavior checks, and the batch-4 adversary program graduated to `tests/test_adversarial_batch4_census_lookup_forms.py`.
- `loom-code`, `loom-design` and `loom-workflow` patch versions bumped together so `claude plugin update` refreshes installed copies with the batch 4 test changes.

## [3.22.2] — 2026-09-29 — Prose-pin stock cleanup batches 2-3 and deferred release bump.

Patch: tests, evidence and version metadata only; no station guidance, field, rule id or contract change.

- Batch 2 (PR #65): sentence-pin assertions removed from 26 test files across the family; `docs/loom/evidence/mechanisms.yaml` re-pointed to existing behavior/structure tests or cold-read records; the census script's execution count now counts only real subprocess/checker calls; the loom-visualization A/B rerun script repaired.
- Batch 3: the census script widened to see sentence pins written directly (without a prose-helper import); the known and newly flagged files pruned to their structure/behavior/grammar checks.
- Version bump deferred by batch 2 (PR #65 Follow-ups): loom-code, loom-design and loom-workflow patch versions bumped together so `claude plugin update` refreshes installed copies with the batch 2/3 test changes.

## [3.22.1] — 2026-09-28 — Remove sentence-pin tests (batch 1 of the prose-pin stock cleanup).

Patch: tests only; no station guidance, field, rule id or contract change.

- Whole-file sentence-pin tests deleted (principles amendment, ship guidance); the module-criteria and agy tool-mapping tests pruned to their structure checks.
- Recipe/routing/dispatch-profile tests pruned to structure and behavior checks.
- The reword routing test now guards that rewording plants nothing.

## [3.22.0] — 2026-09-27 — Make prose evidence a definition in the tests lens, exempt docs/release tasks from per-task test pairs, and consolidate version sync to one constant.

Minor: rule text and station guidance changed.

- Prose changes are now a named evidence class in the tests lens, reviewed semantically rather than by literal sensor.
- Tasks whose files are all docs/release-classed are exempt from the per-task positive/negative test pair requirement; change-level coverage at intake is unchanged.
- Version sync consolidated to a single CURRENT_VERSION constant in the version-sync test.

## [3.21.0] — 2026-09-26 — preserve step and architecture boundaries

Minor: honor omitted documents throughout the stations without predicting
completed scope from partial commits.

- Preserve plain-language skipping with existing instruction records;
  omitted specs and plans use confirmed intent and bounded task handoffs.
- Keep entry defaults complete and retain narrow-change simplification
  during finalization and attestation validation.
- Apply architecture rules in planning and review only after ratification.

## [3.20.0] — 2026-09-26 — consistent flow policy enforcement

Minor: closing-review and expert-mode guidance now follows bound verification
choices consistently with finalization and attestation validation.

- Protect `ARCHITECTURE.md` changes with the same reviewer requirements and
  automatic-skip policy as other protected rule documents. Existing weak
  architecture-only attestations may become stale and require a new review
  to regain valid status; stale status does not universally block publication.
- Discover both `test_*.py` and `*_test.py` in the package suite while
  preserving existing grouping and excluded folders.
- Honor confirmed, bound verification choices when producing and validating
  attestations. Automatic skips still apply when no selection is bound.

No new schema, checker rule id or dependency.

## [3.19.0] — 2026-09-26 — route the renamed architecture-design tool

Minor: the contract manifest and `write-plan` now name loom-design's
`architecture-design` tool. The `ARCHITECTURE.md` filename and
`architecture-conformance` review dimension are unchanged. No alias for
the old tool name is retained; historical release and review evidence
keep their original names and paths.

## [3.18.0] — 2026-09-25 — plan simplicity check

Minor: `plan.field-caps` now requires a `## Simplicity check` record on
charter 1.1 plans (the plan template is bumped to charter 1.1; charter 1.0
plans are unchanged). A `- skipped — narrow change` line is accepted only
when the plan's Files entries are narrow, judged with the existing
classifier. `write-plan` dispatches one fresh `plan` lens reviewer, scoring
deletion-first, before the plan commit; adoption is agent-decided, with no
user question. Build §1 now runs `loom_checker.py plan` at entry as well as
`selection show`. The adversary marks a reused test with its `concern:` line
in the same dispatch that names it as the reused program. Station summary
tables are updated across `write-plan`, `capture-intent` and `write-spec`. No new checker rule id, gate or mechanism; the net mechanism
count stays 142; the contract manifest version stays 2.3.1.

## [3.17.0] — 2026-09-25 — test budget

Minor: implementer rule 2 now states a test budget (at most one positive and
one negative or boundary case per Acceptance line, reuse helpers, no
harness, no tests of tests; a finding's fix adds at most one test, extending
an existing test first) and reports `net_test_lines`. The adversary
protocol states its probes stay small and reuse helpers; the 5-program cap is
unchanged. The tests dimension in the review lenses treats an over-built test
as a finding naming the smaller shape, and a finding's fix adds at most one
test. No new checker rule, gate or dispatch; the contract manifest version
stays 2.3.1.

## [3.16.0] — 2026-09-25 — plan and review read ARCHITECTURE.md

Minor: station guidance and the contract manifest change for the new
loom-design `architecture` tool (loom-design 2.4.0). No new checker rule id;
the contract manifest version stays 2.3.1.

- `write-plan` reads the repository-root `ARCHITECTURE.md` when it exists:
  Step 5 places files by its rules and names the rule id on the task's Risk
  line.
- The code lens gains `architecture-conformance`, so it scores twelve
  dimensions; the dimension is N/A when the repository has no
  `ARCHITECTURE.md`. `reviewer.md` lists it.
- An `architecture-conformance` violation is at least `important`.
- The standing WARN now names a missing `ARCHITECTURE.md` beside
  `PRINCIPLES.md` and `DESIGN.md`. It never blocks, and `standing-docs:
  waived` silences it too.
- The standing WARN's second line is now document-neutral: the closing-review
  station "cannot check any change against it".
- The contract manifest registers the `architecture` tool (owner
  loom-design), the `ARCHITECTURE.md` standing doc and its `standing`
  artifact type.
- Raise the counted-skill measurement ceiling from 22 to 23 for the
  loom-design `architecture` tool (user-decided 2026-09-25); that ceiling is
  a constant in `check_mechanisms.py --measure`, not an R3 budget exception,
  so a twenty-fourth counted skill still fails.
- Net mechanism count rises from 140 to 142: the `architecture` skill and
  its contract entry `tool:architecture`.
- budget-exception: architecture — new loom-design architecture tool, user-decided 2026-09-25; eval loom-design/tests/architecture/test_architecture_skill.py.
- budget-exception: tool:architecture — contract entry for the new loom-design architecture tool, user-decided 2026-09-25; eval loom-code/tests/test_contract_manifest.py::test_tools_count_and_owner.
- The version bump lets installed copies pick up the change.

## [3.15.0] — 2026-09-25 — moved tests no longer count as new probe programs

Minor: the recomputation behind one checker rule, `adversarial.proportionate`,
changes. The checker's rule list is unchanged (still 26 rules), and no station
guidance, field or contract manifest changes.

- The probe cap no longer counts a moved test as a new probe program. The
  count read the branch delta built with `--no-renames`, so a graduated probe
  carrying `concern:` that a branch only renamed was counted again. PR #52
  moved every test into `tests/` folders and finalize-review counted 9 probe
  programs, 8 of them renamed graduated probes and 1 new, against a cap of 5.
  The count now drops an added path that git pairs as a rename of a path the
  branch removed, at git's default 50% similarity, and only when the removed
  path carried a `concern:` line at the branch base; the pairing is computed
  inside the probe count only, so the shared branch delta and its other
  callers still read with `--no-renames`. A probe copied under a new name
  while the original stays, and a move rewritten below 50% similarity, are
  still counted. The pairing passes `-l0` so a local `diff.renameLimit`
  cannot change the count. When the pairing cannot be read, nothing is
  excluded.
- A program under a folder the declared suite command passes to pytest as
  `--ignore=` is no longer counted as graduated into the suite, so programs
  under `tests/local/`, which the package suite skips, are not counted.
  Known limitation (user-decided): a committed symlink into an ignored folder
  makes pytest collect its files again, and they go uncounted.
- New memory entry
  `docs/loom/memory/moving-graduated-probes-used-to-trip-the-probe-cap.md`
  records the lesson.
- The version bump lets installed copies pick up the new count.

## [3.14.1] — 2026-09-25 — tests live in loom-code/tests

Patch: file locations only. No station guidance, field, rule id or contract
change, and no test assertion changes except the one skipped pair below.

- The 104 `loom-code/scripts/test_*.py` files and the three skill probe
  files move to `loom-code/tests/`; the two recovery-rule probes are now
  `test_build_recovery_rules.py` and `test_closing_review_recovery_rules.py`,
  and the emptied `skills/*/probes/` folders are gone. The 23 skill probe
  tests are collected by the package suite for the first time.
- `loom-code/tests/integration/` becomes `loom-code/tests/local/`; the
  package suite skips it, so its four local-only integration scripts are run
  by hand.
- `scripts/run_package_tests.py` names the four test roots once, as
  `TEST_ROOTS` (root `tests/`, `loom-code/tests/`, `loom-design/tests/`,
  `loom-workflow/tests/`), and discovers pytest files and `test-*.sh`
  inside them and their subfolders, skipping each root's `local/`; the code
  group runs the root `tests/` and `loom-code/tests/`. A repository-wide
  guard in `tests/test_tests_folder_convention.py` fails on any test file
  (`test_*.py`, `*_test.py`, `test-*.sh`) outside those roots and outside
  `docs/loom/`, so a test left in root `scripts/`, `.claude/hooks/`, a
  plugin's own folders or a tests folder the suite does not run is refused;
  a new plugin's tests are refused until its root is added to `TEST_ROOTS`.
- Code group counts: 2271 passed, 2 skipped before; 2335 passed, 2 skipped
  after. The 64 new tests are the 23 probes and 41 inventory and guard
  tests in the root `tests/`; no earlier test is missing.
- The coldread branch-end graduated probe,
  `test_graduated_probe_copies_byte_identical_to_evidence_originals`, still
  compares every other pair byte for byte, and skips the one pair where the
  file compares itself with its own original, because the move had to edit
  that file.
- The version bump lets installed copies pick up the moved paths.

## [3.14.0] — 2026-09-24 — the fix list covers what the reviewers just read

Minor: the closing-review station's guidance and the implementer contract
change. The checker's rule list is unchanged (still 26 rules). The contract
manifest version is unchanged.

- The list every fix starts from now collects the fatal or important findings
  that the reviewers and independent acceptance testing returned on the
  content the reviewers just read, including the committed acceptance test
  report.
- On every dispatch, closing review also hands the acceptance tester every
  finding of severity `important` or worse that the main agent dismissed. A
  finding of that severity dismissed after the tester's last dispatch, when
  Ship comes next, is listed in the pull request's Verification section
  instead; closing review's hand-off reports each one, and Ship lists each one
  there with its reason. The report template and the tester's input list now agree that the
  main agent is the one who dismisses.
- The implementer treats a fix hand-off that lists several instances of one
  defect class as one task, a single assertion about that class.
- The literal checker rule-count pins are removed from three tests:
  `test_fix_handoff_text.py`, `test_fix_scope_text.py` and
  `test_probes_language_policy.py`. A new guard in `test_fix_scope_text.py`
  catches a direct literal-count assertion on the rule list, or one within
  twenty lines after a rule-list mention, in any test outside the checker's
  own tests; it is partial by design, so a count held in a variable, computed,
  or compared further away passes unseen. It exempts only
  `test_loom_checker_*.py` and scans loom-code, loom-design and loom-workflow.
- The closing-review RL-06 recovery probe now expects the plain-words skip
  rule. It had been stale since #43 because the probes directory is not
  collected by the package suite; a new negative probe rejects the restored
  expert-mode ending. The recovery probe now resolves `SKILL.md` from its own
  location, so it passes from any working directory.
- Repository memory records why running independent acceptance testing and
  review in parallel (#50) was rejected.

## [3.13.0] — 2026-09-24 — closing review hands Build every blocking finding grouped by class

Minor: the closing-review station's guidance changes. The checker's rule list
is unchanged (still 26 rules). The contract manifest version is unchanged.

- Before any fix begins, closing review collects every fatal or important
  finding that the reviewers and independent acceptance testing returned on
  the current functional-content digest into one list. Every fix starts from
  that whole list.
- Findings that share a defect class go to Build as one hand-off that names
  every one of their instances; findings of different classes go as separate
  hand-offs, and every hand-off from the list goes to Build in the same fix
  round, before the reviewers resume. The class is named in words taken from
  the findings themselves; a verdict label such as `NEEDS_REVISION` names no
  class.
- The per-verdict failure record is disclosure for the pull request only; each
  fix is scoped from the collected list.
- New test `test_fix_handoff_text.py` pins the rule.

## [3.12.0] — 2026-09-24 — fixes cover the whole class of a finding

Minor: Build's hand-off contract to an implementer and the implementer's
contract change. The checker's rule list is unchanged. The contract manifest
version is unchanged.

- Before any fix is handed to an implementer or made by the main agent
  itself, Build names the defect's class and searches the whole content of
  every file the change touches, plus every surface named by the Acceptance
  line the finding maps to, for other instances.
- The hand-off lists every instance.
- The hand-off and the commit message state the class and the places
  searched.
- The rule applies to adversary, acceptance-testing, reviewer and
  check-failure findings.
- Closing-review points to it, and Ship's CI repair points to it: the
  minimum fix covers every instance the search finds.
- The implementer contract accepts a fix hand-off that lists instances in
  several files: those instances and their files are the task's scope.

## [3.11.0] — 2026-09-23 — lighter independent acceptance testing

Minor: the acceptance tester's contract and the closing-review station's
guidance change. The checker's rule list is unchanged.

- The acceptance tester no longer runs the full package suite. For a
  criterion the suite settles it runs only the tests covering that
  criterion: `works` when they pass, `not verified` when it ran none. The
  row names the suite check in plain words and says `finalize-review` runs
  it and refuses the attestation when it fails; the command goes in the
  evidence file. When `package-tests` is skipped or `finalize-review` will
  not run, the row cites only that criterion's own tests.
- A re-run dispatch passes the earlier report and evidence paths and the
  fix's commit range.
- The setup check still runs on every run, re-runs included: the change
  installs or loads in a clean copy and is usable.
- The report `docs/loom/<change-id>/acceptance-test-report.md` is now one
  table row per Acceptance line (verdict and one plain sentence), plus the
  data paragraph, the decisions made on the user's behalf and the open
  questions. Verdicts are works / partly / not verified / fails.
- How each line was tried, the commands, their output and any `file:line`
  now live in `docs/loom/<change-id>/evidence/acceptance-test-evidence.md`,
  which is functional content committed with the report under the same
  deadline.
- A re-run after a fix re-tests only the rows the fix could affect —
  Acceptance lines and, for a product change, UI flows — each in full over
  every surface its Acceptance line or UI flow names. Every other row is
  marked `carried over — <one-line reason>` in the report's new Re-run
  column, and each reason is checked against the fix diff.
- The report template is the report's section list. The manifest charter's
  `must` list for `acceptance-test-report` now matches it: one line per
  Acceptance, what this did to existing data, I decided for you, and open
  questions ("Review summary" and "Questions I asked you" are gone). The
  contract manifest version stays 2.3.1 (one charter's `must` list edited;
  no field added or removed).
- The station tells the tester whether `package-tests` or
  `finalize-review` is skipped, a failing covering test makes the row
  `fails`, and the tester's per-artifact English-rule audit is dropped.

## [3.10.0] — 2026-09-23 — the blind run is renamed to independent acceptance testing

Minor: identifiers change. The step runs when and as it ran before, and the
checker's rule list is unchanged; the one visible change is how the PR lines
that list skipped steps write this step.

- Step id `blind-run` is now `acceptance-test`, in the manifest's steps and
  step selection, the narrow-delta auto-skip set, and `selection propose
  --skip`.
- Agent `blind-runner` is now `acceptance-tester`; dispatch it as
  `loom-code:acceptance-tester`.
- The report is now written at
  `docs/loom/<change-id>/acceptance-test-report.md` (artifact key
  `acceptance-test-report`), from the template
  `skills/closing-review/references/acceptance-test-report.md`. `land`
  cites it on the `Accepted-by` line as `acceptance-test-report <blob>`.
- Mechanism id `action:blind-run` is now `action:acceptance-test`.
- Stations, agents, the session-start hook, the three READMEs and
  PRINCIPLES.md name the step "independent acceptance testing"; the zh-TW
  and ja text use the English term. A request to skip "acceptance testing",
  or the old "blind run", maps onto `acceptance-test`.
- Records of merged changes keep the old names: their attestations and
  `blind-run-report.md` files are left as they are, and the commands that
  read them afterwards (`selection skipped-review`, `selection show`, the PR
  disclosure lines) still handle them, printing the old id as recorded. An
  in-flight change in another repository whose confirmed step selection
  skipped `blind-run` now runs acceptance testing, because the old name
  matches no step; to keep the skip, propose and confirm it again with
  `acceptance-test`. An in-flight change that already committed
  `blind-run-report.md` runs acceptance testing again, since the report is
  looked up only at `acceptance-test-report.md`; renaming the file with
  `git mv` before closing review keeps it.
- A test now fails the repository when the old name reappears in a runtime
  file.
- The PR lines that list skipped steps (`Verification status: valid
  (skipped: …)`, `Skipped as a narrow change:`, `Skipped by instruction:` and
  `Skipped steps:`) now write the step as `acceptance-test (independent
  acceptance testing)`; `selection show` prints the narrow-change line ready
  to copy, and `publish` prints the expected `Skipped steps:` lines on a
  mismatch.

## [3.9.0] — 2026-09-23 — adversarial probes earn their place

Minor: a new checker rule id (`adversarial.proportionate`), station guidance
changes, and a new prose gate.

- A narrow delta already skips the adversarial step through the existing
  mechanism; nothing new triggers the skip, and it stays keyed off the same
  narrow-delta boundary.
- New checker rule `adversarial.proportionate`: at most five probe programs,
  and each one carries a `concern:` line naming what it targets.
- The adversarial case-count floor is removed; the count is now stated once,
  in the shared protocol, instead of being repeated per surface.
- The adversarial-execution requirement now resolves through one shared
  predicate instead of separate copies drifting apart.
- New prose gate `review.probe-graduation` governs when a probe graduates
  out of the adversarial step into a standing test.
- Every station names a narrow-delta auto-skip to the user in one line as it
  omits those steps, and Ship lists them in the PR body on a
  `Skipped as a narrow change: <steps>` line built from `selection show`.
- The adversarial step is now read-then-pin: its first part writes no program
  and reports the attack points it found, a program is committed only when it
  is red against the change as it stands, and the report states how many
  attack points were found, earned a program and were committed.
- **Behaviour change, reviewer floor.** A delta that deletes a test file now
  takes the default floor of two reviewers where it could previously take
  one: removing a test removes the evidence a later reviewer reads, so it is
  no longer a mechanically low-risk delta. The same predicate decides which
  deltas auto-skip the adversarial step, so both move together. The evidence
  is `docs/loom/2026-09-23-adversarial-probes-earn-their-place/evidence/narrow-delta-boundary.md`.
- An extension-less executable — a `#!` first line, or git's 100755 mode — is
  read as a program, so it can no longer keep a delta narrow or escape the
  probe cap and the `concern:` line.
- `finalize-review` refuses a checkout whose committed delta it cannot
  recompute, instead of reading "cannot tell" as "every skippable step is
  skipped" while it is writing the evidence. The permissive reading stays in
  the attestation validator, where the evidence already exists.

The net mechanism count rises by two, to 140, for the two mechanisms this
entry adds; the two exceptions below are this entry's own.

- budget-exception: adversarial.proportionate — the one recomputed ceiling on
  what the adversarial step may commit, and the one place a probe program is
  made to name the defect it defends against; without it the step's output is
  bounded by nothing a machine can check; eval
  loom-code/scripts/test_selection_finalize.py::test_five_probe_programs_pass_and_a_sixth_is_refused.
- budget-exception: review.probe-graduation — decides which probe programs
  leave a change's store for the suite that runs on every later change and
  which are deleted, so that a probe earns its permanence instead of
  accumulating; eval
  loom-code/scripts/test_review_convergence_contract.py::test_probe_graduation_gate_states_both_halves.

## [3.8.1] — 2026-09-23 — intent records match current behaviour

Patch: docs only. No station guidance, field, rule id or contract change.

- Intent records under `docs/loom/intent/` now say which Acceptance lines a
  later change replaced: the skip-friction intent is closed as shipped by
  PR #43, and eight intents carry a `## Later changes` note.

## [3.8.0] — 2026-09-22 — publication floor moves to GitHub

Minor: station guidance and checker rule ids change. The contract manifest
version stays 2.3.1 (no field added or removed; one field note reworded). The
net mechanism count is unchanged (138): two checker rules retired, two added.

- The floor "no merge into the trunk without a PR carrying Ship's nine
  contextual headings" moves to GitHub. A caller workflow template
  (`templates/loom-pr-floor.yml`, context `loom-pr-floor / PR floor`) calls
  the reusable workflow `.github/workflows/loom-pr-floor-reusable.yml`, which
  runs the new read-only `loom_checker.py pr-floor`: it fails only on the PR
  body's headings and publishes the recomputed verification status as a
  notice. This repository adopts the template.
- The publication hook no longer refuses: a recognised push, PR-create or
  merge command is allowed with a one-line reminder naming any missing
  records; the refusal-only shell parsing is deleted. Host fallbacks allow,
  except for writes to the selection store.
- `publish` and `land` disclose the verification status (valid, absent or
  stale, recomputed from git) instead of refusing on a missing or stale
  attestation; `land` checks the live PR body.
- New `loom_checker.py github-rules [--print-setup]`, run by Ship, reports
  whether the trunk's GitHub rules require a PR and the floor check, and
  prints a setup command the agent runs only after the user agrees.
- Stations skip a step on the user's plain-words instruction and say which
  step was skipped; expert-mode stays an optional typed route.
  PRINCIPLES.md non-negotiable 2 is amended to match.
- A station that honours a plain-words skip appends
  `skipped-by-instruction: <step> <YYYY-MM-DD>` to the plan's `## Risks`
  section and commits it; Ship builds the PR body's `Skipped by instruction:`
  line from those lines only. Ship asks consent for the GitHub rules setup in
  consequence form (from then on the trunk accepts changes only through a PR
  whose body check passes, for the user too) and adds a missing workflow
  template only on the user's agreement, as its own change.
- Rule ids: retired `push.attestation` and `push.merge`; added `ci.pr-floor`
  and `publish.preconditions` (publish's own identity, safety and network
  refusals, formerly reported under `push.attestation`).
- The reusable workflow pins its checker dependency to `pyyaml==6.0.3`.

## [3.7.3] — 2026-09-21 — the version that carries the versioning-rule change

Patch. No station guidance, field, rule id or contract change of its own; the
contract manifest version stays 2.3.1 and the mechanism count is unchanged.
Adds a release-process rule to AGENTS.md: every merged PR that touches a
plugin must bump that plugin's version (patch by default; minor when the
change includes station guidance, field, rule id, or contract manifest
changes), so `claude plugin update` reliably delivers merged changes to
installed copies.

- AGENTS.md gains a "Versioning & Release" section stating the rule, its
  rationale, and the three-manifest + CHANGELOG + README synchronization
  requirements.

## [3.7.2] — 2026-09-19 — the version that carries #30 and #31 out

Patch. No station guidance, field, rule id or contract change of its own; the
contract manifest version stays 2.3.1 and the mechanism count is unchanged.
Two changes merged into `main` after 3.7.1 was cut without the version
moving, so `claude plugin update loom-code@loom` answered "already at the
latest version (3.7.1)" and refreshed nothing — the exact failure 3.7.1's own
entry below describes, repeated. Reported by the originator: an installed
3.7.1 copy still emitted the pre-#30 refusal text (`found 0` plus the
canonical-form line, with none of #30's added routes) after #30 merged. The
bump is what makes those already-merged fixes reach an installed copy; the
entries below record what they changed.

- The publication gate names the legal routes when it blocks (#30). A refusal
  citing a missing attestation, whether from `push`, `land`, or a merge, now
  appends which of two routes is actually open — running `closing-review`, or
  proposing a step selection the user confirms by typing the printed
  code — and states plainly that the agent must never hand the blocked
  command to the user to run. Each state a non-exactly-one attestation count
  can be in (missing, over-attested, unreadable, or nothing left to publish)
  gets the route wording that actually applies to that state; a route named
  where it cannot work is the same failure this fix exists to close.
- Table usage guidance added to the ship skill (#31). The skill now says
  directly to use Markdown tables for list-type or comparison-type
  information in a PR body, so it no longer depends on an external
  visualization card to remind the agent of that.
- Build and closing-review recover from a missing verification item instead
  of cycling between stations (recovery-loop change). The mechanism count
  rises by two, not zero, for this addition; the two exceptions below are
  this entry's own, not carried from the bump this section otherwise
  describes.

- budget-exception: build.absence-recovery — Build re-enters its
  end-of-Build checks when an item it owes is absent, reading the producing
  station from the contract manifest rather than a second copy; eval
  loom-code/skills/build/probes/test_recovery_rules.py.
- budget-exception: review.absence-recovery — closing-review tells absence
  from a failing check, routes to the producing station or produces the item
  in place, and bounds the run to two entries per station; eval
  loom-code/skills/closing-review/probes/test_recovery_rules.py.

## [3.7.1] — 2026-09-16 — the version that carries three merged fixes out

Patch. No station guidance, field, rule id or contract change of its own; the
contract manifest version stays 2.3.1 and the mechanism count is unchanged.
Three changes merged into `main` after 3.7.0 was cut without the version
moving, so `claude plugin update loom-code@loom` answered "already at the
latest version (3.7.0)" and refreshed nothing. The bump is what makes those
already-merged fixes reach an installed copy; the entries below record what
they changed.

- Station name (#19). The skills, skill references and agent contracts no
  longer call the station "the review station" or `review`; every description
  of it now reads `closing-review`, matching the station's actual name. Two
  checker messages, in `loom_checker/rule_checks/standing.py` and
  `loom_checker/command_handlers/land.py`, changed with them. Gate markers,
  internal ids (`finalize-review`, `pre-build-review`, `review.*`), lens names
  and the general word "review" were left alone, so each sentence means the
  same apart from the name.
- Second-vendor suggestions decided without lanes (#20). The `lane` field
  (`small` / `full`) left the input of `scripts/second_vendor_policy.py`;
  nothing defined how an agent should pick between the two values, and the
  guess decided whether the user was offered the choice at all. Every change
  now runs the same path and is offered the cross-vendor review choice. An
  input that still carries `lane` is rejected
  as an unknown field (exit 2) rather than silently ignored, and the reason
  codes lose their lane prefix: `full-lane-risk-recommendation` becomes
  `risk-recommendation`, `full-lane-availability` becomes `availability`.
  `write-plan`, `capture-intent`, their references and the contract manifest
  note no longer ask for or describe a lane.
- The adversary maintains its own programs and reuses first (#21). When a fix
  widens Build's scope and an already-committed adversarial program fails or
  cannot run because of it, Build dispatches a fresh `loom-code:adversary` to
  update that program; no other role may change it, and the update must carry
  mutation evidence run against the committed program, including one mutation
  that a too-broad update would wrongly let through. Before writing any
  program the adversary first looks at what this change and the repository
  already cover, reuses or modifies where it can, and reports every program as
  `reused`, `modified` or `new`, with a reason for each `new` one.

## [3.7.0] — 2026-09-15 — carried details and readable flows in write-plan

Minor. Station guidance changes in `write-plan` and the `spec-minimal.md`
UI flows placeholder, and three existing checker rules change behaviour (below);
no new field, rule id, or station, and the contract manifest version stays
2.3.1.

- When `write-plan` runs decision point ① itself, it keeps a carried-details
  list as `loom-design:capture-intent` does: only details the user stated or
  explicitly agreed to, never an agent proposal or an inferred detail. Only an
  explicit yes counts as agreement; a proposal left unanswered, deferred, or
  answered about something else is dropped. The list never enters the intent
  file. Each carried detail quotes the user's words, or the proposal the user
  said yes to. A `kind: engineering` confirmation shows the list as a table,
  confirmed by the same yes; a product change shows it at decision point ② of
  the station writing its spec, and `write-plan` runs ② itself on a product
  spec it writes, so the list is never shown twice.
- A non-empty carried-details list, from the `capture-intent` hand-off or
  `write-plan`'s own intake, forces a minimal spec even with
  `needs-design: no`; an empty list forces no spec, and that spec's UI flows
  are `N/A` only when no carried detail is visible. Each carried detail is
  recorded as a UI flows line when visible, else as a clause on the
  Requirement line of the Acceptance line it serves, never a new REQ; only an
  engineering change may use a Design decision line.
- Intent sections may use Markdown tables or Mermaid flowcharts; Acceptance
  stays a numbered list, and chat shows text tables or text diagrams, not
  Mermaid.
- Checker: `intake write-plan` runs `intake.confirmed-behavior` on an existing
  `kind: product` spec under `needs-design: no` too; an engineering spec under
  `no` still skips it.
- Checker: `spec.ui-flows-recompute` counts each data row of a UI flows table
  and each `-->` transition in a Mermaid `stateDiagram-v2` or `flowchart`
  (aliases `stateDiagram` and `graph`) as a flow, with the same per-side floor
  as an arrow line; an empty or `N/A`
  section over a touched interface surface still blocks.
- Checker: `intent.product-no-identifiers` ignores Mermaid diagram-type
  keywords and directives such as `sequenceDiagram` or `classDef` inside a
  Mermaid fence; a code identifier used as a node id or label there still
  blocks.
- Minimal-spec UI flows keep one `<action> → <reaction>` line per operation
  for a short flow, use a `case | what the user does | what they see` table
  for parallel cases, and a Mermaid `stateDiagram-v2` or `flowchart` for
  branching paths; the `spec-minimal.md` UI flows placeholder names the three
  forms.
- Decision point ② on a product spec `write-plan` wrote leads with a table or
  text (ASCII) diagram for flows with parallel cases or branches, then the
  per-case sentences, and never puts Mermaid in the chat message.

## [3.6.1] — 2026-09-15 — checks after every fix and fix-verification rounds

- Build now repeats its end-of-Build checks, the complete package suite and
  the existing adversarial programs, after every fix, not only when a change
  is returned, and names the `package-tests:` declaration as the suite
  command.
- After a failed `finalize-review`, the next review round is fix
  verification. The technical design re-look now comes from the stuck rule,
  which includes Round 2 ending with blockers, not from Round 3 itself.

## [3.6.0] — 2026-09-15 — sync with main before closing review

- Add `loom_checker.py sync-trunk` (rule `review.sync`): it fetches the remote
  trunk and merges it into the change branch, reports `up to date` when the
  branch already contains the tip, detects a conflict before merging (or
  aborts the merge on older git) and names every conflicting file, refuses
  the trunk, a detached HEAD, a dirty worktree, or an untracked or ignored
  path the trunk would overwrite, and warns and continues when the remote
  cannot be reached.
- Build runs `sync-trunk` first among its end-of-Build checks, so the
  adversary, the complete package suite and the adversarial programs all run
  on the synced content; the hand-off reports the sync result and any warning.
- Closing review runs `sync-trunk` before dispatching Round 1 reviewers. When
  the sync merged new content it dispatches no reviewer and returns to Build
  to re-run the suite and programs; a warning is stated in the round report
  and review continues; a block returns the change to Build.
- The attestation therefore binds the content that will merge, instead of
  being invalidated by a merge from main after review.
- The sync-before-dispatch order is station prose only, backstopped by land's
  refusal of a BEHIND pull request.
- budget-exception: review.sync — the only step that brings the change branch up to date with the trunk before reviewers read it; eval loom-code/scripts/test_sync_trunk.py::test_conflict_names_every_file_and_restores_head.

## [3.5.0] — 2026-09-15 — mechanical checks before closing review

- Build now ends with an independent adversary plus the complete package suite
  and the adversarial programs; both must pass before Build hands off to
  closing review.
- Closing review dispatches no adversary and reviews only content Build has
  already checked.
- Reviewers never run the package suite or the adversarial programs; they run
  the added or changed test files instead and flag any that were skipped.
- A failed `finalize-review` needs the next review round, or ends the episode
  as `NON_CONVERGENT` when no round is left.
- `finalize-review` still executes the package suite and the adversarial
  programs on committed content, so the suite runs at the end of Build and
  again at finalize.

## [3.4.1] — 2026-09-15 — expert-mode follow-up cleanup

- The non-negotiable 2 amendment for user-skipped steps is ratified in
  `PRINCIPLES.md`.
- The expert-mode session limit now covers publication: confirmation,
  finalization and publication must all run in the same attended Claude Code
  session; a new session re-runs `loom_checker.py selection propose` and the
  user types the confirmation again. This supersedes the 3.4.0 limit that
  named only confirmation and finalization.
- Remove the unused `step_selection` step dependency field (`requires`) and
  its dependency check.
- Correct the version shown in the three loom-code READMEs and the root
  README loom-code section, which still read 3.1.4; the contract manifest
  version moves from 2.3.0 to 2.3.1 for the removed field.

## [3.4.0] — 2026-09-15 — user-chosen Loom steps per change

- Add the user-invoked `expert-mode` skill: it proposes which Loom steps a
  change runs or skips, reports what bound, and withdraws a selection.
- Add a prompt capture hook on Claude Code and Codex (`UserPromptSubmit`) that
  binds a selection only from the user's own typed confirmation code.
- Widen the PreToolUse guard over file tools so an agent cannot write the
  selection record store; records live untracked under the git common dir
  with branch-and-base scoped selections and persistent failure events.
- Attestation v2 carries a recomputed `selection` field; only confirmed skips
  waive their checks, and v1 attestations stay valid.
- Publication discloses every skipped step in the pull request and lists prior
  failures from the failure events recorded by `finalize-review` and
  `selection record-failure`; `loom_checker.py selection skipped-review` lists
  merged changes that skipped reviewers.
- The intent is never skippable: `selection propose` refuses `intent`, because
  landing a change requires its committed intent.
- Limits: publication of a change with a bound selection must run from a
  checkout sharing the git common dir that holds its records, and a fresh
  clone refuses it; Codex older than PR #18391 does not guard file edits
  against selection record writes; on Claude Code a confirmation binds only
  when its prompt comes from the attended session that proposed it, and an
  unattended hook process refuses to bind; a command-text guard that denies
  nested `claude` or `codex` sessions naming the entry point is a further
  layer and the only one on Codex; confirmation and finalization must share
  the same Claude Code session; expert-mode selections do not take effect on
  Antigravity CLI, where the full process applies.
- Remove the unused lane settings from `KICKOFF-DEFAULTS.md`, the contract
  manifest and the templates.
- Raise the counted-skill measurement ceiling from 21 to 22 for `expert-mode`;
  that ceiling is a constant in `check_mechanisms.py --measure`, not an R3
  budget exception and separate from the net mechanism count, so a
  twenty-third counted skill still fails. The `expert-mode` budget-exception
  line below covers the skill's entry in that net count, not this ceiling.
- Net mechanism count rises from 131 to 135: the five additions below, less
  the removed `artifact:intent.lane`; the widened Claude PreToolUse matcher
  renames its existing hook row rather than adding one.
- budget-exception: expert-mode — user-invoked entry point for choosing Loom steps per change; eval loom-code/scripts/test_expert_mode_skill.py.
- budget-exception: UserPromptSubmit::loom_checker.py — binds a selection only from the user's typed confirmation on Claude Code; eval loom-code/scripts/test_selection_capture.py.
- budget-exception: UserPromptSubmit::loom_checker.py@codex — the same capture on Codex, never blocking when the checker is missing; eval loom-code/scripts/test_selection_capture.py.
- budget-exception: PreToolUse:apply_patch|Edit|Write:loom_checker.py@codex — guards Codex file tools against selection record writes; eval loom-code/scripts/test_selection_guard.py.
- budget-exception: artifact:attestation.selection — the attestation field that binds confirmed skips to the reviewed content; eval loom-code/scripts/test_selection_finalize.py.

Contract 2.3 adds the attestation `selection` field and the step selection
vocabulary; a leftover undeclared `lane:` line is tolerated.

## [3.3.0] — 2026-09-14 — land merges, syncs, and cleans up a reviewed change

- Add `loom_checker.py land`. `land --accepted-by <name>` checks acceptance,
  the attestation, the PR head, and every check; squash-merges with the PR
  title and body; verifies the merged commit; fast-forwards a clean trunk; and
  removes the change's worktree, local branch, and remote branch.
  `land --cleanup <branch>` cleans up one merged change left from earlier
  work. `land --sweep` lists merged changes and prints a token;
  `land --sweep --confirm <token>` removes that list only when it is unchanged.
- Ship presents the result for acceptance, then runs `land` instead of keeping
  the worktree until integration is verified.
- Breaking: the publication hook now refuses every hand-typed `gh pr merge`,
  including the absolute-`cd` form Ship previously prescribed. Callers that
  merged by hand merge through `land --accepted-by <name>`.
- The hook fails closed: any Bash command whose text mentions the words gh,
  pr, merge in that order is refused, including commit messages given with
  `-m`, searches, `echo`, and `publish --title`. Pass commit messages and PR
  bodies through files instead.
- Known limits: the `gh api …/pulls/<n>/merge` REST form is not blocked; herdr
  workspace metadata may keep a stale entry for a removed worktree.
- budget-exception: land.merge — one id for every refusal before and during land's merge (acceptance, attestation, PR identity, checks, merge state); eval loom-code/scripts/test_land_merge.py::test_missing_or_foreign_name_blocks.
- budget-exception: land.verify — the merged commit must carry the PR title and body, which the squash dialog once dropped; eval loom-code/scripts/test_land_merge.py::test_title_only_commit_verify_blocks.
- budget-exception: land.cleanup — one id for every worktree and branch cleanup refusal, including a changed sweep list; eval loom-code/scripts/test_land_sweep.py::test_changed_list_token_removes_nothing.
- budget-exception: push.merge — the hook refuses hand-typed merges so `land` is the one merge path; eval loom-code/scripts/test_ship_worktree_merge.py::test_hook_blocks_absolute_cd_merge_with_push_merge.

## [3.2.0] — 2026-09-14 — count loom-workflow hooks in the mechanism population

- `check_mechanisms.py` now recomputes hooks declared in
  `loom-workflow/hooks/hooks.json` alongside the loom-code manifests, so a
  loom-workflow hook can no longer sit outside the counted population.
- Register the two loom-workflow hooks and the two `loom-visualization` prose
  gates, each with a regression eval; the net count rises from 122 to 126.
- budget-exception: SessionStart:startup|clear|compact:visualization-card — a new imperative trigger card for loom-visualization; eval loom-workflow/scripts/test_visualization_card_hook.py.
- budget-exception: PostToolUse:Write|Edit:validate-skill-folder-structure.sh — a counting correction for an already-shipping hook, not a new mechanism; eval loom-workflow/scripts/test_validate_skill_folder_structure_hook.py.
- budget-exception: loom-visualization.obsidian-boundary — the new skill's Obsidian boundary: vault targets are declined and routed to the Obsidian visualizer.
- budget-exception: loom-visualization.mermaid-only-when-confirmed — the new skill's conservative Mermaid rule: table plus ASCII unless Mermaid rendering is confirmed.

## [3.1.4] — 2026-09-13 — smaller write-plan entrypoint

- Preserve `write-plan` behavior while reducing its entrypoint from 4,498 to
  3,525 words and its complete package from 6,364 to 5,630 words.

## [3.1.3] — 2026-09-13 — compact skill discovery

- Add optional `using-loom-code` discovery routing and compress the five leaf
  descriptions while preserving direct invocation and station procedures.
- Register all three family routers with the shared catalogue and routing eval;
  they do not join the lifecycle contract's stations or tools.
- Raise the counted-skill measurement ceiling from 18 to 21 for these three
  routers; a twenty-second counted skill still fails the budget check.
- budget-exception: using-loom-code — optional discovery routing removes repeated family-entry metadata from five leaf descriptions.
- budget-exception: using-loom-design — optional discovery routing removes repeated product-definition metadata from four leaf descriptions.
- budget-exception: using-loom-workflow — optional discovery routing removes repeated toolbox-entry metadata from eleven leaf descriptions.

## [3.1.2] — 2026-09-13 — mandatory implementer dispatch

- Require an implementer for every Build task while keeping concurrent
  scheduling optional.
- Stop when implementer dispatch is unavailable instead of letting the main
  agent substitute itself.

## [3.1.1] — 2026-09-12 — shared intent content boundaries

- Give code-only intake the same gap-driven field boundaries and one-pass
  author self-check as `capture-intent`.
- Clarify the shared intent template and charter without adding fields, IDs,
  checker rules, stations, or review loops.
- Keep incident intake with `maintain`, and treat user- or external-system
  dependent file artifacts as visible surfaces in both installation shapes.

## [3.1.0] — 2026-09-12 — risk-based reviewer floor

- Compute Closing Review's reviewer floor from the complete branch delta: one
  reviewer only for narrow test, evidence, per-change Loom record, and
  non-operative documentation changes; two for protected, mixed, unknown, or
  undecidable changes.
- Make Review query that policy before dispatch while `finalize-review` and
  publication validation independently recompute it from the selected commit.
- Keep package execution, adversarial programs, content-bound attestation, and
  publication safety unchanged; no review lane state or user declaration is
  added.

Contract 2.2 adds the `reviewer-count` query and makes its executable policy
the source of truth for review depth.

## [3.0.1] — 2026-09-12 — host-aware cross-model review prompts

- Select ask-mode candidates from the active host's different model families
  instead of hard-coding Codex, and never offer the host itself.
- Prefer each host's native question interface with `do not use` as the
  conservative recommendation; retain a blocking Markdown fallback when the
  native control is unavailable and report-and-continue when no candidate runs.
- Render non-blocking suggest notices as a single-column Markdown table with
  one heading, one descriptive cell, and two blank lines on either side.

## [3.0.0] — 2026-09-12 — non-blocking second-vendor suggestions

Breaking. Replace the silent `second-vendor: none` setting with `suggest`:
an available other-vendor CLI is now surfaced after plan risk evidence exists,
while work continues without it unless the user opts in before Closing Review.
High-risk full-lane changes receive an anchored recommendation; ordinary full
lanes and small lanes receive availability information, with small lanes never
adding another reviewer to the active change. `ask` and fixed CLI modes retain
their prior behavior.

- Put all lane, risk, timing, response, and vendor selection decisions in one
  deterministic no-I/O policy module; skills present its result without
  duplicating classification.
- Reject old `second-vendor: none` defaults with migration guidance to
  `suggest`, and make `suggest` the repository and template default.
- Publish contract 2.1 and require it from loom-design so mixed installs
  cannot treat `suggest` as a fixed executable name.

budget-exception: standing.second-vendor-valid — makes removal of the silent-off
  mode mechanically enforceable instead of relying on prose or silently
  changing old configurations

## [2.2.1] — 2026-09-12 — malformed reviewer output can use its promised retry

- Let a completed non-conforming reviewer response redispatch the same
  effective profile within the shared budget instead of terminating as
  `no-legal-redispatch`; malformed output remains ineligible for model or
  effort escalation.
- Keep YAML validation and Closing Review's stricter one-retry limit in the
  orchestrator while the Claude runner remains a content-agnostic,
  single-attempt transport boundary.
- Preserve `execution-failed` for missing or known non-retry failure kinds;
  only an unknown kind is rejected as malformed caller input.

## [2.2.0] — 2026-09-11 — the recording moment stated at the end of review

- The closing review's convergence section now ends with an inert paragraph
  stating when a lesson is recorded and how little qualifies. It sits before
  Finalize because a store edit after the attestation exists invalidates it.
- The paragraph carries no gate marker, names no plugin, and invokes nothing, so
  the mechanism count is unchanged and no budget exception is needed.

## [2.1.3] — 2026-09-11 — memory skill relocated into loom-workflow

- Widened the contract-citation scan to the relocated memory skill's new home,
  so the gate keeps covering its runtime prose after the move.

budget-exception: loom-memory — the skill retired out of its own plugin and
  into loom-workflow becomes visible to the family-wide skill recount, raising
  the net mechanism population by one. No new mechanism was built: the same
  skill is counted at a new address.

## [2.1.2] — 2026-09-11 — repository-memory ownership retired

- Removed the repository-memory coupling this plugin used to own: the
  contract manifest's `memory` action pin, the `memory-README.md` template,
  and the contract README's memory-store instructions are all gone. The
  store and its validator now belong solely to the independent `loom-memory`
  plugin, and this plugin installs and runs identically whether or not
  `loom-memory` is installed alongside it.
- No behavior change for a caller that never touched the retired action.

## [2.1.1] — 2026-09-10 — atomic Claude reviewer profiles

budget-exception: review.atomic-claude-dispatch — makes the cross-vendor
atomic profile and non-stacking retry boundary executable instead of leaving
reviewers to infer routing failures from undifferentiated process errors

- Pass a resolved Claude reviewer model and effort as one pair, or omit both
  overrides so host-default fallback remains atomic.
- Reject partial or unsupported-effort profiles as typed input errors before
  starting Claude, and reserve host rejection for the grounded model marker.
- Give runner result kinds distinct shell exit codes and let an override-free
  replacement consume the transient retry slot, preventing a third invocation.
- Preserve the runner's single-attempt, stdin, timeout, diagnostic,
  no-session-persistence, and credential-boundary behavior.

## [2.1.0] — 2026-09-10 — main-relative subagent dispatch

budget-exception: dispatch-profile.relative-routing — registers the one shared
dispatch-time policy gate instead of duplicating routing mechanisms per station

- Resolve one shared, host-neutral model-and-effort profile before every Build
  and Review dispatch, using task evidence instead of role or round labels.
- Preserve five portable effort tiers, evidence-gate expensive escalation, and
  fall back atomically when a host cannot verify or accept the requested pair.
- Keep routing records session-local, prohibit static agent profile pins, and
  verify that the shared contract remains available in standalone installs.

## [2.0.12] — 2026-09-10 — Codex Claude credential boundary

- Standardize Codex-to-Claude second-reader calls on the existing runner
  outside the Codex sandbox, where the user's existing Claude login is visible.
- Scope reusable host approval to that runner command and stop on unavailable
  authorization instead of falling back to a misleading sandboxed auth result.
- Remove the public executable override so that runner-scoped approval cannot
  be extended to execute another program outside the sandbox.
- Keep the existing runner, timeout, empty-output handling, and retry budget
  unchanged; add no authentication preflight or credential handling.

## [2.0.11] — 2026-09-10 — observable Claude reviewer attempts

- Run each Claude Code second-reviewer attempt through one thin subprocess
  boundary that rejects blank stdout and terminates at the declared timeout.
- Preserve exit, stderr, and elapsed diagnostics while keeping retry ownership
  in Closing Review's existing one-retry executor rule.
- Invoke the formal review directly without adding a model-backed preflight,
  persistent state, verdict parser, or vendor-specific retry budget.

## [2.0.10] — 2026-09-10 — continue active work after CI failure

- Keep a required-CI failure in the same active task, inspect its failed checks
  and available logs, and continue the original change without a user prompt.
- Reuse existing regression coverage when it exposes the cause, resume the
  bounded review episode after every committed repair, and never retry an
  unattributed failure automatically.
- Keep active unmerged CI failures out of Maintain and reuse an attestation only
  for pull-request data that was not committed to the repository.

## [2.0.9] — 2026-09-10 — faster required-check observation

- Poll required checks every 10 seconds while keeping the 60-minute pending
  budget, and wait up to 60 seconds for newly published checks to register.
- Treat only GitHub CLI's explicit exit-1 no-checks response as registration
  delay; authorization, network, malformed, and ambiguous failures still block.

## [2.0.8] — 2026-09-10 — native dual-host publication hooks

budget-exception: PreToolUse:Bash:loom_checker.py@codex — one Codex-native
publication hook replaces accidental reuse of the Claude lifecycle contract

- Give Claude Code and Codex separate host-native hook manifests while keeping
  one shared publication checker and policy.
- Let a Codex task whose versioned plugin root was removed continue a closed
  set of read-only inspection commands, while denying publication, mutation,
  dynamic shell forms, and unknown commands until Codex restarts.
- Document the distinct skill-path and hook-root variables for both hosts, and
  verify manifest selection, arbitrary install roots, stale-root recovery, and
  mechanism accounting.

## [2.0.7] — 2026-09-09 — derived intent delivery state

- Derive `active`, `delivered`, `closed`, or `indeterminate` from canonical
  intent and attestation evidence on the selected remote-default snapshot.
- List active intents and inspect one intent with optional repository-derived
  pull-request and delivery-commit metadata through the existing checker.
- Block duplicate intake after delivery and when the remote-default snapshot
  is unavailable, without trusting feature branches or local trunk fallbacks.
- Keep legacy closed intents readable while removing the current-contract
  promise that Ship writes a post-merge close transition.

## [2.0.6] — 2026-09-09 — automatic contextual pull-request publication

budget-exception: push.contextual-body — replaces unenforced PR prose with one
publish-time structural validation of the exact public body
budget-exception: artifact:intent.publication — records the user's existing
publication choice without language-dependent prose inference

- Carry confirmed automatic-publication intent through Ship so a reviewed
  branch is pushed and opened as a ready pull request without a second
  publication prompt, while merge remains separately authorized.
- Compose one self-contained contextual PR body with conditional Mermaid
  diagrams and no dependency on retired review, probe, or trailer ledgers;
  ignore fenced-code headings while rejecting structurally empty sections.
- Update a matching existing PR's title and body, convert a draft only after
  publication checks pass, and block on create, update, readiness, repository,
  remote, or live-HEAD failures.
- Observe required CI immediately and every 30 seconds without pending-status
  spam, stopping at a terminal result or after the 60-minute pending cap.

## [2.0.5] — 2026-09-09 — command substitution and update guidance

budget-exception: goal-create.session-activation — native Goal activation is
a new host-side effect whose authorization, fallback, and success boundary
must be recomputed as one executable skill gate.

- Detect real push and PR commands inside `$()` even when the substitution
  contains no shell operator, while keeping single-quoted substitutions literal.
- Correct the Codex update guidance from live observation: `plugin add` may
  replace an active task's versioned hook path, so restart immediately after it
  succeeds and before running another command.
- Record a controlled Claude Code dogfood run in which all four harmless
  publisher-text commands executed without Loom-hook or permission denial.

## [2.0.4] — 2026-09-09 — quoted publication token boundaries

- Treat shell operators inside quoted arguments as data, so read-only searches
  that mention publication commands do not trigger the push gate.
- Keep malformed quoting and dynamic command substitution on the conservative
  detection path, while retaining direct and nested publisher recognition.
- Document the safe Codex update order: refresh the marketplace, add the new
  plugin version without removing the active one first, then verify it.
- Close six delivered Loom intents against their merged pull requests.

## [2.0.3] — 2026-09-08 — worktree-safe direct merge

budget-exception: write-plan.codex-installed-hook-trust-boundary — makes one
host-owned approval boundary explicit and replaces unsupported per-worktree
trust inference; the direct-merge guarantee stays inside push.attestation.

- Always render an absolute repository selection for a user-authorized direct
  PR merge, so the installed hook validates the feature worktree even when
  Codex reports the task root as hook `cwd`.
- Block a direct `gh pr merge` that carries no absolute repository selection;
  Ship now renders the `cd` itself.
- Distinguish installed-plugin trust from absolute-path repository-local hook
  trust, and keep new or modified definition review owned by the Codex host.
- Add a permanent regression for the observed Codex payload shape without an
  executor-workdir field; retain fail-closed repository selection.

## [2.0.2] — 2026-09-08 — bounded review convergence

budget-exception: review.bounded-episode — replaces the unbounded fix-round
paragraph with one explicit terminal gate.

- Bound one closing Review episode to one full review, one fix-verification
  round, and one terminal verification after a technical design re-look;
  changing executor identity or technical design cannot reset the limit.
- Detect repeated blockers before the terminal round and make the agent own
  the technical design re-look unless product requirements must change.
- Separate one same-content executor retry from review rounds, then end as
  `EXECUTION_FAILED` or `NON_CONVERGENT` instead of offering another round.
- Keep convergence state in the active task context, with no new committed
  ledger or checker schema.

## [2.0.1] — 2026-09-08 — one-command publication

- Add `loom_checker.py publish` to validate the matching attestation, push the
  exact current HEAD without force, and create or reuse one origin-bound PR.
- Make Ship invoke that wrapper after acceptance instead of constructing
  separate canonical push and PR commands.
- Validate the final PR title in a small edit-aware workflow instead of
  checking every disposable intermediate commit.

## [2.0.0] — 2026-09-08 — attestation-only contract

- Remove the executable `review.json` compatibility path, probe replay,
  review-only commit shape, task trailers, dispatch accounting, and plan
  mutation ledger.
- Make generated content-bound attestations the only publication contract;
  publish checks validate evidence without rerunning functional executables.
- Keep risk-triggered pre-build review inside `write-spec` without persisting a
  second review ledger.

## [1.9.0] — 2026-09-08 — content-bound verification attestations

- Generate one `attestation.json` from checker-owned package and adversarial
  executions plus independent reviewer verdicts.
- Reuse matching functional evidence across publication-only edits; the push
  hook validates without replaying the suite or probes.
- Retire branch-end `review.json` accounting, review-only commits, exact-SHA
  alignment, dispatch/trailer coverage, round append rules, and repo-local
  Codex checker scaffolds.
- Always retain deterministic secret scanning while limiting semantic privacy
  review to ambiguous private-party text with a reasoned false-positive path.

## [1.8.2] — 2026-09-08 — cheap PUSH checks before executable probes

- Run deterministic push checks before the package suite and adversarial
  probes, so an already-known metadata or ledger failure stops without paying
  the executable-probe cost.
- Recheck the live HEAD immediately before executable probes, preserving the
  fail-closed protection against a concurrent branch move.

## [1.8.1] — 2026-09-07 — single-owner PUSH & PR package gate

- Keep the full package suite owned by the canonical local push gate while a
  subsequent metadata-only PR creation reuses that exact pushed checkpoint.
- Bind the exemption to the selected repository, origin-derived GitHub
  identity, explicit branch, exact remote SHA, and trusted executables;
  `--body-file`, when supplied, must use an absolute path.
- Verify the remote branch through the matching GitHub API target so Git
  transport rewrites cannot redirect the SHA check.
- Keep the repository package gate reproducible with a hash-verified lock for
  its complete isolated test dependency graph.

All notable changes to the `loom-code` plugin (formerly `code-toolkit`) will be documented in this file.

Format: [Keep a Changelog](https://keepachangelog.com/).
Versioning: [Semantic Versioning](https://semver.org/).

## [1.8.0] — 2026-09-06 — task-test Build and one branch-end review

budget-exception: artifact:spec.pre-build-review — the explicit risk decision
is the new plan-readiness input; it replaces unconditional spec review and has
an executable contract-manifest check.

`docs/loom/2026-09-06-remove-build-time-reviews/`.

1. New plans map every Acceptance line to compact positive and negative or
   boundary cases. The checker rejects missing ownership, incomplete pairs,
   unresolved intent questions, and malformed spec risk declarations.
2. Build keeps adversary-first executable RED tests for full-lane code and
   gate tasks, runs task and dependency-boundary integration tests, and no
   longer dispatches formal review after a task or wave.
3. A required pre-build spec review uses one independent
   `spec+adversarial` reader with no blind run or separate adversary. A
   low-risk declaration skips formal spec review; legacy specs keep their
   previous review floor.
4. One complete `branch-end` review remains mandatory, preserving lane
   floors, blind-run triggers, adversarial probes, fix rounds, second-vendor
   enforcement, review-only HEAD, and Ship blocking gates.
5. `intake.test-case-pair` replaces `intake.after-task-budget`, and
   `build.task-tests-before-dependent-task` replaces the per-task review
   prose gate. The checker-rule population therefore remains 31; the total
   mechanism count rises by one only because the spec risk declaration is a
   new contract field.

## [1.7.0] — 2026-09-06 — artifact charter, four recomputed rules, Codex mirror

budget-exception: 1.7.0 — six mechanisms registered for the artifact charter, the point of the change: four checker rules (`contract.charter-complete`, `plan.field-caps`, `plan.edits-after-commit`, `review.round-append-only`), one contract field (`artifact:review.charter`, the stamp that scopes the review rule to charter-era records) and one prose gate (`charter.plan-omission-narrow`, the narrowed omission definition reviewers apply to plans). Each is recomputed at push; none replaces an existing mechanism.

`docs/loom/2026-09-05-artifact-charter-boundaries-and-edit-rights/`.

1. The artifact charter names, for each tracked artifact, which fields a
   later station may still edit after the artifact's owning commit and
   which are frozen — closing the boundary that let a downstream station
   silently rewrite an upstream decision.
2. Four new checker rules recomputed from the charter, all counted by
   `--list-rules`: `contract.charter-complete` (every artifact in the
   charter carries a complete edit-rights row), `plan.field-caps` (a
   plan's charter-frozen fields stay within their length caps),
   `plan.edits-after-commit` (an edit to a plan after its owning commit
   only touches fields the charter marks editable), and
   `review.round-append-only` (a review round only appends, never rewrites
   an earlier round; `questions[]` accretes too — decision-point ① entries
   copied in at the first checkpoint, ③ entries appended by ship into the
   review-only commit it amends — under the policy id
   `questions-gain-entries`, earlier entries byte-equal).
3. Four new checker subcommands: `charter` (renders the charter as a
   table), `plan <path>` (validates one plan file standalone),
   `plan-edits <change-id>` (checks a plan's post-commit edits against
   the charter), and `review-edits <change-id>` (checks a review.json's
   rounds for append-only history).
4. Two template stamps record which charter version a document was
   written against: `plan.md` templates now open with `charter: 1.0` and
   `review.json` templates carry `"charter": "1.0"`. Grandfathering rule:
   a plan or review.json with no charter stamp is skipped by the new
   rules, not failed — only stamped documents are checked against the
   charter.
5. `--list-rules` now emits 31 rules (was 27); the README trio's rule
   count is refreshed to match.
6. Codex mirror regenerated (`.codex/hooks/loom_checker.py`,
   `.codex/hooks/contract/**`) at this version; `loom-code` bumped
   1.6.0 → 1.7.0 in `plugin.json` (and its Codex manifest mirror via
   `sync_codex_manifests.py`). `marketplace.json`'s loom-code entry
   carries no version field, by design — it never has, in this repo's
   history, and plugin.json remains the single version carrier.
7. Deferred, not in scope here: `codex_scaffold.py` accepts any version
   string for the mirror stamp with no semver-shape or downgrade check —
   recorded as a finding by the adversary's probes, not fixed by this
   task.

## [1.6.1] — 2026-09-06 — graduated probes rehearsed in a CI-shaped clone before graduation; nine dead history-bound tests removed

budget-exception: build.rehearsal-before-graduation — branch-end fix round 2 registers the §6.5 rehearsal sentence ("a red rehearsal blocks graduation") as a prose gate, replacing the prose memory entry that failed to prevent the same CI-red three times (#789, #790, #794) with a marker a cold read can check.

`docs/loom/2026-09-05-graduated-probes-independent-of-local-history/`.

1. New `scripts/rehearse_probes.py`: clones the repo with `git clone
   --no-local file://<repo>` (full history, `origin/main` resolves, no
   local `main`/`master`) and runs the given test paths there with the
   script's own interpreter; `-n auto` is deliberately never added, since
   it swallows the missing-path collection error a test-not-found run
   needs to report loudly. FAILED and SKIPPED are read from the run's
   junit XML (nodeid and reason), not from `-q -rs` terminal text, which
   truncates a reason at the terminal width. Exit code is pytest's; a
   skip never changes it — the rehearsal is advisory, not wired into the
   push gate. The clone directory comes from `tempfile.mkdtemp` with an
   explicit `shutil.rmtree` on cleanup (gated on `--keep`), not
   `TemporaryDirectory`'s 3.12-only `delete=False`, so the script stays
   Python 3.11 compatible. The clone's pytest run carries
   `REHEARSE_PROBES_NESTED` set to the clone's own path, so a graduated
   probe that clones and reruns the suite itself can detect it is already
   inside a rehearsal and skip instead of recursing.
2. Build station §6.5 **Probe graduation**: a red rehearsal blocks
   graduation until the failing probe reads `origin/main` first and
   skips when nothing resolves; every skip the rehearsal lists needs
   reading, since a skip that names a commit or branch only the local
   tree has verifies nothing on CI.
3. Nine graduated probes deleted because the only way they could ever
   run was to read this change's own local branch history — dead on
   every CI checkout since the changes that grew them merged:
   `loom-code/scripts/test_probes_complexity_wave_end.py` (2, via
   `_confirm_intent_sha`), `loom-code/scripts/test_probes_language_policy.py`
   (2) and `loom-code/scripts/test_probes_language_policy_branch_end.py`
   (3, via `_skip_if_language_policy_shipped`), and
   `loom-code/scripts/test_probes_memory_step_wave_end.py` (2, orphaned
   once the language-policy guard they exercised was gone). Their
   evidence originals stay untouched under each shipped change's own
   `docs/loom/<its-cid>/evidence/probes/`.
4. `docs/loom/memory/pre-branch-end-ci-rehearsal-uses-full-history-without-a-local-main.md`
   now names `rehearse_probes.py` as the command that makes the
   CI-shaped clone, in both its **What matches CI** paragraph and its
   frontmatter `description`.

## [1.6.0] — 2026-09-05 — user-declared express and gate-only lanes

budget-exception: 1.6.0 — one contract field registered (artifact:intent.lane): the user-facing `lane:` frontmatter field this change adds to the intent artifact; no checker rule was added alongside it.

`docs/loom/2026-09-05-user-declared-express-lane/`.

1. Three declared lanes — full, express, gate-only — replace the two the
   checker previously recomputed on its own. An intent's `lane:`
   frontmatter field carries the switch grammar (`express | gate-only |
   <name> — switched <YYYY-MM-DD> by <name>, from <wave <n>|round <n>>`);
   only the user is ever allowed to write it, never an agent, and a
   recomputed full lane always wins over a declared lighter one.
   `KICKOFF` gains a `default-lane` key for the lane an intent gets when
   it declares no `lane:` line of its own.
2. The checker's lane computation carries `declared_lane` and
   `effective_lane_detail` alongside the existing recomputed lane;
   reviewer floors are 2 (full), 1 (express), 1 (gate-only), 0 for a
   fourth, unnamed case. Gate deltas always require the full lane
   regardless of the declared one; the gate-only lane additionally
   forbids touching skill and agent-contract paths. A mid-change switch
   applies only to the rounds after the round or wave it names.
3. `intent.needs-design-reason`'s mechanism gains the switch-line rule
   as a sibling clause. Station text: review §1–§4 carry the three-lane
   paragraphs, a new `references/lane-switch.md` presents the
   three-option prompt when a declared lane and a recomputed floor
   disagree, build's no-checkpoint sentence and ship's PR line both name
   the declared lane, and the user-judgment-leak lens gained a sentence
   covering an agent-authored `lane:` line.
4. No checker rule was added or removed — `--list-rules` stays at 27.

## [1.5.1] — 2026-09-05 — cold-read role-split measurement script; adversary three-way attribution baselined at N=10

`docs/loom/2026-09-04-adversary-three-way-attribution-measured/`.

1. New `scripts/coldread_role_split.py`: runs a contract through
   `claude -p --model sonnet` N times (prompt on stdin — a contract's
   leading `---` frontmatter is rejected as an option when passed
   positionally), scores every answer against a fixed 8-item fixture,
   and writes per-run transcripts plus `summary.json` with per-item
   label counts, own/not-own and three-way accuracy, a `systematic`
   list (an item wrong in ≥50% of scored runs with the same wrong
   label in ≥50%, floor n ≥ 3), and `complete`/`failed_runs` — failed
   or timed-out calls are never scored. Unit tests fake the binary.
2. Four N=10 baselines committed as evidence (adversary and reviewer
   contracts, before and after the sentence-cap change). Adversary
   side: 80/80 and 79/80 three-way, no systematic item — the
   attribution sentence is left as it is (arm B of the plan); the
   README role section explains who takes what is not theirs. The
   reviewer contract, measured as a control, systematically claims
   the two boundary items (6/10, 8/10) — recorded as a follow-up, not
   changed here.
3. No checker rule added; the script is not wired into CI.

## [1.5.0] — 2026-09-05 — review sees complexity and process cost

budget-exception: 1.5.0 — one contract field registered (artifact:review.cost): the process-cost record the intent's outcome 3 asks for; it replaces the per-change cost notes that lived only in the orchestrator's memory.

`docs/loom/2026-09-05-review-sees-complexity-and-process-cost/`.

1. `deletion-first` now reaches the docs and skill lenses: `lenses.md`
   and the reviewer's docs/skill rows require a named deletion
   candidate whenever consecutive `*_CAP` bumps appear in the delta,
   the same way the code lens already did.
2. Review station: one record commit per round carries the adversary's,
   the blind-runner's and the readers' dispatch entries, written before
   any of them is dispatched; a
   cap-bump commit needs a one-line reason recorded in that round's
   notes; the `cost` block is refreshed at every checkpoint, and the
   third round of a checkpoint carries a `design re-look:` line.
3. Build §3: one record commit per wave, subject
   `chore(loom): dispatch <wave>`; the adversary now amends an unseen
   fix into its own probe instead of opening a fresh one.
4. Ship gains a `## Process cost` PR section and a §4 pre-push
   checklist mirroring the CI workflow's jobs one for one.
5. `review.json`'s template and manifest gain a `cost` block.
   `KICKOFF`'s package-tests step runs one pytest session per `--then`
   group via `scripts/run_package_tests.py`, so `loom-design/scripts/`
   is covered by its own session instead of being silently skipped.
6. No checker rule was added or removed — `--list-rules` stays at 27.

## [1.4.0] — 2026-09-05 — fix rounds by the raising reader, tree-bound records, the close line rides in the review-only commit

`docs/loom/2026-09-05-checker-fix-rounds-and-tree-bound-probes/`.

1. `push.verdicts-ge-2` now scores rounds per scope — a verdict that
   explicitly names the current checkpoint's scope is counted for that
   checkpoint only, and an unmatched scope scores nothing, so a
   wave-end round no longer outranks the branch-end round that follows
   it. A fix round needs only the reader(s) who raised the still-open
   findings when every path the fix delta touches (this change's own
   `review.json` excluded) sits inside one of their findings' anchors;
   a standing reviewer must be a dispatched reviewing role, so a prior
   round carrying an undispatched name stands for nobody. Anchor
   parsing now looks for the ` :: ` quote separator before ever
   splitting on commas, so an anchor names exactly one path.
2. `push.probes-package-tests`, `push.probes-adversarial` and
   `push.reviewed-sha` now bind a record to the reviewed content tree
   — the commit's `ls-tree` listing with this change's own
   `review.json` removed — instead of the exact commit id, with an
   exact-id fast path kept for the common case. A review-only commit
   stacked on top, or a message-only history rewrite, changes the
   commit id without changing the reviewed content, so neither forces
   a needless re-run; another change's `review.json` is ordinary
   content and stays inside the comparison.
3. `push.review-only-head` now also accepts a HEAD that touches
   `review.json` plus this change's own intent file, when the intent's
   entire diff is its sole status line flipping to a closed form.
   `intake.confirmed` treats `closed <date> — branch <name>` as
   terminal, the same way it already treats a PR reference; the old
   separate close-commit shape still passes under either closed form.
4. Station text: review §7 keeps round numbers running across
   checkpoints instead of restarting each one; §8a's fix rounds resume
   the reader(s) who raised the still-open findings. Ship §6 can close
   the branch in one review-only commit carrying a `## Closing log`
   section in the PR body, with no separate close round required.
5. No checker rule was added or removed — `--list-rules` stays at 27.
   Six rule descriptions are reworded to state the semantics above
   (`push.verdicts-ge-2`, `push.probes-package-tests`,
   `push.probes-adversarial`, `push.reviewed-sha`,
   `push.review-only-head`, `intake.confirmed`).
6. Two pre-existing regression pins whose fixtures happened to match on
   content under the new tree-bound comparison are retargeted to
   `main`'s genuinely different content instead. `1978cfa1`'s sentence
   splitter helper is renamed so it no longer shadows the graduated
   sentence-cap probes' own helper of the same name (`272aa375`).

## [1.3.1] — 2026-09-05 — memory step before the closing checkpoint; prose-pin rule; Task-trailer commands

`docs/loom/2026-09-05-memory-step-before-branch-end-and-prose-pin-rule/`.

1. `build/SKILL.md` gains a §6.5 memory step — probe graduation and
   `docs/loom/memory/` entries — that runs before the plan's single
   closing review round; §5's last wave now defers the review call
   past package tests and the memory step, and §7 records the closing
   review round's scope as branch-end (once per plan, not per wave).
2. `ship/SKILL.md`'s §3 keeps the trailer loop, the `questions[]`
   carry-forward, and the escape hatch; its six pins that used to
   describe the pre-checkpoint memory work are re-targeted to build's
   new §6.5, since that work now happens there instead.
3. `write-plan/SKILL.md` reserves a `W<n>-memory` task in every plan's
   Shape bullet and the plan template; the Codex mirror carries the
   same reservation.
4. `build/SKILL.md` §4 and §5 gain copyable commands for the `Task:`
   trailer check the orchestrator runs after a wave integrates.
5. `agents/adversary.md` and `references/engineering-baseline.md` state
   a prose-pin rule — a pinned sentence must use an affirmative verb,
   carry no negation, and ship with a synthetic self-test proving both
   the pinned and the violating case — pinned by the new
   `test_prose_pin_rule_text.py`.
6. The branch-scope probes graduated from `2026-09-03-artifact-language-policy`
   now skip once that intent's leading metadata block reads closed,
   instead of running forever against a shipped change.
7. `loom_checker.py --list-rules` is unchanged at 27 lines — no checker
   rule was added or changed; every clause above is contract prose
   enforced by the reviewer and the probes, not by the checker.

## [1.3.0] — 2026-09-05 — internal artifacts in English, three checkable templates

`docs/loom/2026-09-03-artifact-language-policy/`.

1. The four contract templates that carry field comments —
   `contract/templates/intent.md`, `plan.md`, `spec-minimal.md`,
   `PRINCIPLES-interview.md` — are now written in English; every key,
   heading and marker byte stays the same, only the prose around them
   moved. `plan.md`'s bullet labels are now `Files:` / `Test:` / `Risk:`
   (quoted by name at `build/SKILL.md:104,130`), and `spec-minimal.md`'s
   `REQ-<n>` example is now one EARS form with the `→ Acceptance #<n>`
   suffix kept. `PRINCIPLES-interview.md`'s opening line is now the
   semantic source that `capture-intent` translates into the user's
   language at run time, rather than a Chinese line the station read
   verbatim.
2. `agents/reviewer.md` gains a paragraph, outside the `docs-lint`
   carve-out: an internal artifact of the delta not in English, a
   `REQ-<n>` line outside the five EARS forms, a finding `text` not
   opening with a Conventional Comments label, or a probe function name
   not in the `test_<unit>_<state>_<expected>` shape, is a `nit`
   regardless of `docs-lint`, and never more than a `nit` — quoted
   source text is exempted. `AGENT_CAPS["reviewer.md"]` in
   `test_reviewer_agent_single_contract.py` moves 1340 → 1460 to hold
   the new paragraph; the two graduated pins move with it.
3. `agents/adversary.md` and `agents/blind-runner.md` now require probe
   function names in the three-part `test_<unit>_<state>_<expected>`
   shape and English evidence text; the blind-run report gains a
   per-artifact language/template row, and finding `text` on both
   agents opens with a Conventional Comments label.
4. One language sentence lands in each of six stations —
   `write-plan/SKILL.md`, `build/SKILL.md`, `review/SKILL.md`,
   `ship/SKILL.md` and loom-design's `capture-intent/SKILL.md`,
   `write-spec/SKILL.md` — naming English and that station's own
   artifact(s), pinned by the new `test_language_station_text.py`.
5. This is a hard cutover: it governs new changes only. Existing
   Chinese docs under `docs/loom/2026-09-0*/` and `docs/loom/intent/`
   are untouched, and the user-facing carriers — the intent, the blind
   run report, the PR body — stay in the user's own language.
   `loom_checker.py --list-rules` is unchanged at 27 lines; no checker
   rule was added, the new clauses are contract prose enforced by the
   reviewer, not by the checker.

## [1.2.4] — 2026-09-04 — per-definition Codex hook trust

`docs/loom/2026-09-04-codex-hook-trust-covers-every-definition-and-worktree/`.

1. `--trusted` now reports every hook definition in `.codex/hooks.json`
   individually — one `<event> <matcher> <command>: fired|never` line
   each — instead of a single global yes/no keyed off whether one marker
   file merely exists. `.codex/hooks/.loom-hook-fired` becomes a
   tab-separated ledger (`<hook_event_name>\t<command>\t<tool_name>`),
   appended to by a new recorder (`loom_record_fire.py`) that every hook
   invocation calls; `LOOM_SELF_TEST=1` still leaves the ledger
   untouched, and a pre-existing zero-byte marker reads as
   "PreToolUse Bash .codex/hooks/loom-checker: fired (legacy)" rather
   than vouching for definitions that have never once run.
2. The two `.codex/hooks/*.sh` PostToolUse scripts
   (`validate-skill-folder-structure.sh`, `remind-memory-mirror.sh`)
   become thin recording shims delegating to their `.claude/hooks/`
   originals, closing the drift the `remind-memory-mirror.sh` copy had
   accumulated since 2026-08 (`docs/loom/backlog/` vs the current
   `docs/loom/intent/<change-id>.md`).
3. The three station texts that mention Codex hook trust — write-plan's
   `codex-first-contact.md` §3–§5, `write-plan/SKILL.md`,
   `build/SKILL.md` — now describe the per-definition check: read
   `--trusted`'s per-definition output before touching Codex, what
   trust is bound to (a specific event/matcher/command triple, not the
   worktree), and that your own hooks are covered too.

## [1.2.3] — 2026-09-04 — sentence cap on the positioning paragraphs

`docs/loom/2026-09-04-positioning-paragraph-cap-redesign/`.

1. `agents/reviewer.md` and `agents/adversary.md`'s `You own` paragraphs
   now sit under a sentence-shaped cap — at most 6 sentences, each at
   most 40 words — replacing the old flat 80-word body cap, which let a
   paragraph pack an unreadable run-on as long as the word count stayed
   under the ceiling. `test_review_station_text.py` carries the shared
   `_sentences` split helper and drops its `<= 80` assertion.
2. `agents/adversary.md` gains a three-way attribution sentence: reader
   (reviewer)-owned reconciliation findings (omission, overclaim,
   contradiction) and implementer-owned executable findings (RED,
   failing test) are named in the same sentence — closing the cold-read
   gap from #787, where both classes silently defaulted to the
   implementer when the paragraph was read alone.
3. The three graduated positioning probe files import the shared
   `_sentences` helper instead of re-implementing the split rule, drop
   the retired `WORD_CAP = 80` constant, and their mutation helper
   (`_mutate_paragraph`) moves from `re.sub(..., count=1)` to
   `count=0`, deleting every occurrence of the drop token instead of
   just the first — `adversary.md`'s restated paragraph now says
   `reconcile` twice, and a count=1 deletion left the second
   occurrence standing, letting that mutant survive.

## [1.2.2] — 2026-09-04 — tool preference for file edits

`docs/loom/2026-09-04-prefer-harness-native-file-tools/`.

1. The four agent contracts (`implementer.md`, `reviewer.md`,
   `blind-runner.md`, `adversary.md`) and `build/SKILL.md`'s standing
   trap-guards block each carry one sentence: edit with the host's edit
   tool (Edit/Write, `apply_patch` on Codex), never `sed -i` or heredocs,
   overriding a host reminder that says otherwise even when it arrives
   later; reading and searching stays free; a mechanical sweep may still
   be scripted if the match count and the diff are shown.
2. `skills/review/SKILL.md`'s blind-run (§3) and adversarial (§4)
   dispatches now tell the dispatcher to carry the contract's own `##
   Traps` section rather than minting a third copy of the sentence. The
   ship station dispatches no agents of its own, so it carries nothing.
3. Why writes only: (i) Claude Code 2.1.260 injects a per-session
   "bash-first" steering experiment (`tengu_thrifty_sonic`, strict and
   relaxed variants) after the first tool call in bypass/auto mode; (ii)
   this repo's quality hooks on both hosts bind to `Write|Edit` (Codex
   aliases them to `apply_patch`), so shell edits bypass them; (iii)
   Codex's own prompt already routes single-file edits to `apply_patch`
   and bulk sweeps to scripts. Known, not fixed here: an untrusted
   project `.codex/hooks.json` skips those hooks silently.

## [1.2.1] — 2026-09-04 — reviewer/adversary positioning

`docs/loom/2026-09-04-reviewer-and-adversary-positioning/`. Prose-only —
no rule added, no rule changed.

1. `agents/reviewer.md` and `agents/adversary.md` each gain a positioning
   paragraph: the reviewer owns reconciliation (omission, overclaim,
   contradiction across the intent, the plan, and the text itself) and
   may cite an existing `probes[]` record but writes no probes itself;
   the adversary owns the negative (behaviour that must not happen) via
   executable, re-runnable evidence, and does not judge design or
   reconcile documents. `test_reviewer_agent_single_contract.py`'s word
   cap for `reviewer.md` rises 1200 → 1300 to hold the addition.
2. `skills/review/references/fix-rounds.md` states that a reader's
   `important` finding, when it can be written as a runnable case, is
   encoded by that fix round's adversary into the change's probe file,
   run once, and recorded as one `probes[]` entry — inside the fix
   round, no hand-off.
3. `docs/loom/README.md` gains a section on when the three checkpoint
   verification roles (blind-runner, reviewer, adversary, plus
   implementer) are triggered — a sequence diagram and a step-by-step
   trigger table.

## [1.2.0] — 2026-09-04 — checker seams

`docs/loom/2026-09-04-checker-seams/`. Rule count stays 27 — no rule added,
no waiver added. Four checker/contract seams plus four housekeeping items,
folded into one change because all four seams are `loom-code`, `gate`-typed
tasks (docs/loom/intent/2026-09-04-checker-seams.md Problem):

1. `**/templates/**` no longer counts an agent-template path as a user
   interface by default — only paths whose artifact type is `code` do.
2. The stale `check_open_questions.py` script and its test are removed;
   `AGENTS.md`'s command surface no longer lists it.
3. `check_needs_design_reason()` now recognises a GitHub squash-merge
   commit on trunk (by git topology, not commit-message text) as carrying
   its branch's own needs-design decision, so a squashed intent no longer
   fails on main.
4. `push.probes-adversarial` executes a referenced artifact's adversarial
   probe once per file instead of once per record; `--list-rules` spells
   out the counting unit.
5. `docs/loom/KICKOFF-DEFAULTS.md`'s `second-vendor` default flips to
   `ask`, now that this version is installed.
6. `.codex/hooks/loom_checker.py` re-mirrored from
   `loom-code/scripts/loom_checker.py` (`codex_scaffold.py --repo .`).
7. The ship station's memory step now graduates non-overlapping probes
   from a change's `evidence/probes/` into the permanent test suite.
8. "Adversary-first" task dispatch extends from `gate`-typed tasks to
   every `code`- or `gate`-typed task in the full lane; the small lane is
   unaffected.

## [1.1.0] — 2026-09-04 — Small-change lane

`docs/loom/2026-09-03-small-change-lane/`. Rule count stays 27 — no rule
added, `push.verdicts-ge-2`'s floor becomes lane-dependent.

### Added

- **Lane recompute.** `change_lane()` reads the changed paths of a review
  scope and returns `small` when every path falls in a pre-authorised
  class (docs, memory, evidence, intent, plan, tests, CI/config) touching
  one plugin and no interface surface, else `full`. A standing document
  (PRINCIPLES.md, DESIGN.md, docs/loom/KICKOFF-DEFAULTS.md) always forces
  the full lane (branch-end fix, 2026-09-04).
- **Lane-dependent verdict floor.** `push.verdicts-ge-2` requires one
  verdict in the small lane, two or more in the full lane; its message
  names the lane.
- **`second-vendor: ask` grammar.** `check_second_vendor_honoured` accepts
  a per-change answer recorded as review.json's top-level `second_vendor`
  (`<cli>` or `none`) alongside the existing `<cli> | none` KICKOFF forms.
- **`docs-lint` grammar.** A new KICKOFF-DEFAULTS line, `<command> | none`.
- **PRINCIPLES.md non-negotiable 2 amended** — ratified 2026-09-04: the
  reviewer floor is now two in the full lane, one in the small lane; blind
  run omitted only when every Acceptance line is mechanical.

## [1.0.1] — 2026-09-03 — Post-merge seams

Closes the seams the first 1.0 branch hit against its own gate
(`docs/loom/2026-09-03-loom-post-merge-seams/`). Rule count stays 27 —
two existing rules tightened, none added, none waived.

### Changed

- **Status grammar gains `closed`.** `open | confirmed <date> |
  withdrawn — <reason> | closed <YYYY-MM-DD> — PR #<N>`, shared by
  `intent.schema` and `intake.confirmed` (one regex, both consumers) so
  they cannot drift. `closed` is a terminal state, not a pass state:
  `intake.confirmed` blocks on it with a message naming the PR, and a
  reopen attempt is caught two ways — the branch's own history (a
  `-G` pattern rendered from the same regex) and the trunk ref's copy of
  the intent file, so a copy of an already-closed intent block reopening
  even before the current branch itself ever wrote `closed`.
- **`push.reviewed-sha` tightened.** Every verdict of the review's last
  round must now carry a `sha` that resolves to the reviewed commit —
  closes the pre-existing gap where a verdict could be recorded without
  tying it to the commit it actually reviewed.
- **`push.review-only-head` tightened.** A close commit (`status:` moved
  to `closed` on the intent file) is now recomputed by shape: it may
  touch only the intent file, exactly one `status:` line changed, and
  its parent must itself be a checkpoint commit. The ship station
  (`skills/ship/SKILL.md` §6) moves the close commit before the merge —
  push, `gh pr create`, close-intent commit, one more `review` round on
  that one-line delta, then the review-only commit and push — replacing
  the previous "close after merge, on the trunk" order.
- **`push.dispatch-covers-tasks` plumbing exemption now content-bound.**
  A path under `_is_host_plumbing()` is exempt only when it also matches
  an external canonical the running checker can name without trusting
  the repo (the invoking checker's own path, unresolved, plus the
  sibling `contract/` package its layout implies) — blob and mode
  compared, not just path prefix. A copy, a symlink, or a stray file
  with no canonical counterpart owes a `Task:` trailer like any other
  change.

### Fixed

- Five carried test nits: `loom_checker.py:455` docstring said "below"
  where it meant "above" (R24-O2); `test_check_mechanisms.py`'s RED
  oracle now pins the literal `5` instead of recomputing from the
  implementation under test, with a guard that the module calls no
  `wc` subprocess (R30-O1, R30-O2); `test_session_start_words.py`'s
  `_run` decodes captured bytes as UTF-8 with `errors="replace"`
  instead of assuming text mode (R30-O3). R28-O2 (a `check=True` guard
  on a `wc` skip-guard probe) is recorded moot: the round-30 rewrite of
  `wc_words` to Python `str.split` already deleted that probe.

## [1.0.0] — 2026-09-02 — Five stations

**Breaking.** The pre-1.0 surface is deleted, not renamed or aliased. A
repo running the old flow keeps its old artifacts on disk; nothing reads
them. See `docs/loom/intent/` for how a change starts now.

`budget-exception:` is not needed for this version — the mechanism net
count falls sharply (14 skills → 5, ~50 scripts → 11, 4 verdict agents →
1); nothing is added without a listed `eval:`.

### Added

- **Five stations**, one artifact each: `write-plan` (plan.md), `build`
  (commits carrying `Task: <id>`), `review` (review.json), `ship` (PR and
  merge), `maintain` (an intent out of an incident).
- **Four agent contracts**: `implementer`, `reviewer` (one contract, a
  `lens:` parameter), `blind-runner`, `adversary`. The implementer carries
  the prose-edit self-sweep rule; the baseline it works under is
  `references/engineering-baseline.md` (tdd-iron-law + systematic-debugging
  merged into one reference, not a skill).
- **Contract package** — `contract/manifest.yaml` declares the stations,
  the actions, and every field of intent / spec / plan / review;
  `contract/README.md` and `contract/templates/` ship with it.
  `loom-design` and `loom-workflow` read it and declare
  `requires-contract`; only loom-code writes it.
- **`scripts/loom_checker.py`** — the whole deterministic layer, 27 rules (`--list-rules` is the source of truth)
  under `--list-rules`: the `contract.*`, `intent.*`, `intake.*`, `push.*`
  and `standing.*` families. It recomputes rather than believes: it re-runs
  the recorded package-test and adversarial probes and reads the exit code.
  New in this version's final pass: `push.probes-adversarial` (a change
  whose artifact types include code / spec / skill / gate owes at least
  three passing adversarial probes against the reviewed commit) and the
  optional `questions[]` schema check inside `push.review-schema`.
- **`docs/loom/evidence/mechanisms.yaml`** — the mechanism population, five
  recomputed classes, each entry carrying an `eval:`;
  `scripts/check_mechanisms.py` diffs it against repo state.
- **`scripts/codex_scaffold.py`** — the repo-local checker copy and
  `.codex/hooks.json` for Codex CLI, with `--self-test` to prove the copy
  runs. Trust is a separate question, because an untrusted Codex hook is
  skipped silently: the `write-plan` station answers it by issuing a doomed
  `git push` as an ordinary tool call and reading who replied.

### Removed

- **Skills (14 → 5)**: brainstorming, writing-plans,
  subagent-driven-development, dispatching-parallel-agents,
  using-git-worktrees, tdd-iron-law, systematic-debugging,
  requesting-code-review, requesting-docs-review,
  verification-before-completion, ui-verification,
  finishing-a-development-branch, loom-memory, using-loom-code. Parallel
  dispatch, worktrees, package tests and UI verification are actions inside
  a station now, not skills; there is no router.
- **Agents**: code-reviewer, code-quality-reviewer, docs-reviewer,
  spec-reviewer.
- **Hooks**: ask-triage, language-stop-check, git-guard, family-reception,
  family-relay, plain-relay, router-card. `language-anchor` and its
  `lang_detect` stay, listed as `class: host-hygiene` — user-language
  discipline, not a loom mechanism.
- **Script families**: the Review Batch pipeline (batch_review_cli,
  propose_review_batches, review_batch, review_context, review_scope,
  check_review_batches, task_batch_replay, plan_card); the docs-reviewer
  delta protocol (adjudication_lint / _profiles / _render / _split, and
  its bundled mermaid.min.js); gate markers and live host probes
  (loom_gate_markers, live_gate_adapter_probe, live_gate_station_receipt,
  live_host_review_gate); the living spec (living_spec_*,
  check-living-spec-index); the brief and backlog gates
  (check_north_star_link, check_onramp_choice, check_proposal_status,
  check_queue_relation, check_scenario_coverage, check_seam_coverage,
  check_field_microstructure, backlog_index, archive_change_folder);
  check_attack_catalogue; the knowledge SSOT (distribute, verify-drift,
  canonical/); loom_init; post_pr_ci; prose_selfsweep_tally;
  loom_firing_harness; and the reviewer prose SSOTs `_baseline.md`,
  `_reviewer-discipline.md`, `_rule-sheet.md`, folded into
  `skills/review/references/lenses.md`.
- **Concepts**: waiver, approval-only commits, `Approved-by` as a gate,
  human sign-off on a spec or plan, the plan's Status / Decision Log /
  Review Batches / Stage fields, brief / seed / backlog, the
  family-reception contract, the on-ramp questionnaire, the kickoff
  briefing, per-task three-arm review as the standing layer, and the
  writing-plans reviewer's Check 22 (direction exposure) and Check 23
  (batch observation).
- **Tests**: the manual prompt clusters (`tests/*-pressure/`,
  `tests/skill-triggering/`, `tests/codex-cli/`) and the integration
  scripts for the command surface, the rule sheet and the
  complexity-critique delegation. Their successor is the cold-read dogfood
  registered in mechanisms.yaml.

### Changed

- `PRODUCT-SPEC.md`, `TECH-SPEC.md` and `ROADMAP.md` are now pointers to
  the contract package and the station files; the pre-1.0 contents
  described mechanisms that no longer exist and are not migrated.
- `check_open_questions.py` reads an intent's `## Open questions` instead
  of a plan's; the six adversarial attack classes moved from
  requesting-code-review's references into `skills/review/references/`.
- `.github/workflows/loom-code-ci.yml` drops the living-spec,
  attack-catalogue, knowledge-SSOT and integration-test steps.

## [0.110.0] — 2026-09-01 — Prose-edit self-sweep

Ships a silent, same-turn self-sweep rule for the implementer contract,
its pinned test, an A/B measurement instrument, and the evidence and
dogfood artifacts that back it. The A/B has not run yet: this branch is
held unmerged pending those results.

### Added

- `agents/implementer.md` rule 14, "Prose-edit self-sweep" — when
  every file in a task's `Files touched` is `.md`, the implementer
  runs a fixed five-action self-sweep before returning, silently
  (no user-facing narration of the sweep itself).
- `scripts/test_agent_contract.py::test_implementer_has_prose_edit_self_sweep_rule`
  — one pinned test whose assertions cover both the rule text and its
  position in the file.
- `scripts/prose_selfsweep_tally.py` (+ `scripts/test_prose_selfsweep_tally.py`)
  — an A/B tally utility: aggregates per-arm record counts and fails
  loud on a record carrying an unrecognized `arm` value rather than
  dropping it silently.
- `docs/loom/audits/2026-09-01-docs-review-finding-causes.md` — a
  finding-cause mining pass over 4 prior projects' docs-review
  findings, informing which prose failure modes the self-sweep rule
  targets.
- `docs/loom/dogfood/2026-09-01-prose-selfsweep-ab/` — the A/B dogfood
  harness (`protocol.md` + `cases.md`) that will run the implementer
  with and without rule 14 on matched prose-editing tasks.

### Pending

- The A/B run itself (implementer + judge dispatches against
  `cases.md`) has not been executed. No effectiveness claim is made
  in this entry or in the artifacts above; results, once run, land in
  `docs/loom/dogfood/2026-09-01-prose-selfsweep-ab/` in a follow-up
  commit. The branch stays unmerged until then.

### Follow-up (same version, post-A/B)

- Rule 14 action (a) reworded to target semantic dependents (a sentence that reasons from the changed claim without repeating its words), not only literal string matches — two blind A/B rounds (silent-vs-none, silent-vs-written-checklist) came back null on the output form and identified the literal-`grep` wording of action (a) as the actual gap. Rule 14 is kept, not dropped; no effectiveness is claimed. See `docs/loom/dogfood/2026-09-01-prose-selfsweep-ab/results.md` and `results-round2.md`.
## [0.109.0] — 2026-08-31 — Adversarial audit station

Ships an attack-catalogue store and a fail-loud checker for it, a
`Safety-bearing:` header for plan cards, and the branch-close-out step
that dispatches an adversarial audit before a security-relevant branch
merges. Findings are recorded in
`docs/loom/dogfood/2026-08-31-adversarial-audit-station.md` (13 instances
pinned, 7 reproduced live on the branch that built the station).

### Added

- `docs/loom/ATTACK-CATALOGUE.md` reference + the `loom_init` scaffold
  that seeds it in an adopting repo.
- `check_attack_catalogue.py` + a CI step, resolving a `pinned by` test
  name against the AST (a class-body method included) rather than a
  text scan, and stripping `.sh` comments before scanning so a
  commented-out example doesn't count as a live entry.
- `plan_card.py` gains a `Safety-bearing:` header.
- `finishing-a-development-branch` Step 3.5 plus two close-out card rows
  and two new packets — `adversarial-audit-packet.md` and
  `cold-reader-packet.md`.
- `check_attack_catalogue.py signal` — the Step 3.5 signal command:
  `--base` defaults to `git merge-base HEAD origin/main`, falling back
  to `HEAD main`; a git error or an unresolvable base fails CLOSED
  (exit 2), as does a `--store`/`--plan` living outside `--repo`. It
  runs the full store check (grammar/pinning/dating) before answering
  its own question — an absent store degrades both stdout lines to an
  N/A pair (exit 0), while a broken store or a plan whose
  `Safety-bearing:` header raises exits 1. `Safety-bearing: no` plus a
  guarded-path hit anyway exits 3.
- `code-reviewer` gains an `attack-class:` tag (read via a new
  `resources.attack_catalogue` key on `review_context.py`);
  `plan-format.md` documents the `Safety-bearing` grammar.

### Changed

- `plan_card.py` now raises, for any plan, on a `Safety-bearing:` line
  written outside the header block, an indented header key, a miscased
  key, and — header or not — an unclosed ``` / ~~~ fence anywhere in the
  body, instead of silently rendering the header as absent. The header
  split now anchors on the first `^## ` line wherever it falls,
  including a plan's very first line — previously that line was never
  split at all, silently exempting a `Safety-bearing:` line written
  inside it; a body `Safety-bearing:` line is now caught even when
  indented.
- `check_attack_catalogue.py` now refuses a `reproduced` store line
  carrying an empty `pinned by`, a non-ISO date, or a section heading
  that duplicates an earlier one in the same store, instead of accepting
  it. `parse_store` is fence-aware — a bullet inside a ``` / ~~~ fence
  is never counted, and an unclosed fence is `malformed` — and `signal`
  WARNs when no guarded glob matches the store's own path, so the store
  guards itself (verified against this repo's own store, whose
  `## Instances` section now carries 19 entries). Step 3.5 no longer
  enumerates its own prose-contract globs; they are now defined by
  `requesting-code-review` §Classification plus `rules/**/*.md`,
  replacing the old single-level set that missed a reference file one
  directory deeper.

### Fixed

- Batch-CAS full-reopen fix: `loom-code/scripts/plan_card.py`
  (`_replacements_are_finalization`, `_validate_batch_transition`,
  `_atomic_batch_status_update_locked`) — a batch where every member is
  reopened was misjudged as a finalization.

## [0.108.1] — 2026-08-31 — Shared git body and sibling loader (Phase 1 script helper extraction)

Collapses two duplicated shapes across `scripts/` onto two new shared
helpers. Call-site return/raise/timeout contracts are unchanged; the one
deliberate behavior change is the UTF-8 argv/decoding fix now applied to
all six `_git`/`_run_git` wrappers, not just `batch_review_cli`'s.

### Added

- `git_exec.py`: shared `run_git` body extracted from the six `_git` /
  `_run_git` wrappers (`batch_review_cli`, `live_host_review_gate`,
  `live_gate_station_receipt`, `review_scope`, `review_context`,
  `loom_gate_markers`). Each wrapper now delegates to `run_git` while
  keeping its own return/raise/timeout contract unchanged; all six pass
  git argv as UTF-8 bytes with UTF-8 decoding (the fix #769 shipped for
  `batch_review_cli` alone now applies uniformly).
- `sibling_import.py`: shared `load_sibling` body extracted from the five
  `spec_from_file_location` sibling-module loaders (`batch_review_cli`,
  `task_batch_replay`, `plan_card`, `review_batch`, `propose_review_batches`).
  Each host still registers its own `sys.modules` name and raises its own
  exception type on a missing sibling.
- Characterization tests `test_git_wrapper_characterization_none.py` and
  `test_git_wrapper_characterization_strict.py` pin the three `_git` /
  `_run_git` failure families across the wrapper trio before the
  extraction.
- New hook test coverage: `hooks/language-anchor.py`,
  `hooks/language-stop-check.py`, and branch-coverage backfill for
  `hooks/lang_detect.py`.

## [0.108.0] — 2026-08-31 — Batch review measurement + batching nudge

Replaces the hand-typed reviewer fan-out counts of 0.106.0's pilot with
harness-observed ones, and makes the plan author justify every batch they
did not form. The batching knob itself (module rule, cap 4) was chosen on
the read-only simulation over 7 repos' historical plans recorded in
`docs/loom/dogfood/2026-08-31-batch-knob-simulation.md`.

### Added

- `review_context.py` appends one `review-dispatch-log/v1` line per built
  packet to `<git-dir>/loom/review-dispatches.jsonl` — the dispatch is
  recorded the moment it happens, with nothing for a human to fill in.
- `task_batch_replay.py observe` derives a `task-batch-replay-result/v2`
  file (`provenance: observed`) from that log plus the dispatch receipts;
  `--summary` prints the fan-out / rounds / batch-reopen counts.
- `propose_review_batches.py`: clusters a plan's tasks by the module rule
  at cap 4 in dependency order and proposes batches; `--check` refuses a
  plan that lacks a `Not batched because` line for every proposed pair it
  left unbatched, or an `Oversized because` line for every batch above cap.
- `batch_review_cli.py apply-result` records `applied_action` in the
  dispatch receipt (on the crash-recovery flip too), so batch reopens can
  be counted from receipts alone.
- `finishing-a-development-branch` close-out card carries an
  `Observed fan-outs` row relayed from `observe` and stamped into the
  plan's `## Notes`.
- Memory entry `a-non-ascii-path-crosses-the-process-boundary-twice` — the
  lesson #769 owed.

### Changed

- `task_batch_replay.py compare` refuses a v1 result file or a v2 file
  whose provenance is not `observed`: a hand-typed number can no longer be
  compared.
- `batch_review_cli.py apply-result` identity refusal names whether a
  member commit changed or the plan's other text drifted, so the message
  says what to restore.
- `plan-format.md` gains the `Not batched because` / `Oversized because`
  fields; `writing-plans` SKILL.md gates on `propose_review_batches.py
  --check`; the plan-document reviewer prompt adds Check 23 for them.

## [0.107.1] — 2026-08-31 — Hotfix: git argv as UTF-8 bytes under a C locale

### Fixed

- `batch_review_cli.py` `_run_subprocess`: argv is handed to git as UTF-8
  `bytes`, so a non-ASCII declared path (`src/日本.py`) no longer raises
  `UnicodeEncodeError` under an uncoerced C/POSIX locale on Linux — the
  0.107.0 locale fix decoded git's output but still encoded argv with the
  ASCII filesystem encoding, which the Linux CI runner surfaced right
  after #768 merged.

## [0.107.0] — 2026-08-31 — Batch review hardening

Closes the 2026-08-31 adversarial audit's F1–F6 and F8 findings against
`batch_review_cli.py`; F7, F9 and F10 are declined and filed as backlog
entries instead.

### Added

- `apply-result --receipt` is now `required=True` (F3): there is always a
  receipt to bind the applied result to.

### Changed

- `apply-result` refuses (non-zero exit, no ledger write, no receipt flip)
  unless the rebuilt packet's `identity` equals the dispatch receipt's
  stored `packet_identity` and every member's rebuilt sha equals the
  receipt's `member_shas[member]` (F1, F6): a receipt from another batch,
  or a batch with a since-edited member commit, can no longer be applied.
- `apply-result` reads `packet_identity` from the result file's arm
  bindings, terminal results and blocking findings and compares it to the
  rebuilt packet instead of injecting `packet.identity` into those
  constructors itself (F2): a hand-written or copied result file that
  does not carry the packet's own identity is refused.
- `build_packet` lists each member commit's actually-changed paths and
  refuses the packet when any changed path is not in that member's
  `declared_files`, mirroring the individual review lane's self-check
  step 2 (F5): batch review can no longer miss a member commit that
  touched an undeclared file.
- `plan_card.py --set-status` refuses to hand-write `done(<sha>)` for a
  task the plan's `## Review Batches` section declares as a batch member;
  only `batch_review_cli.py apply-result` can transition a batch member to
  `done`/`implemented` (F4).

### Fixed

- `references/conditional-operations.md` §Batch review and individual
  fallback documents the `--result-file` JSON shape (`arm_bindings`,
  `terminal_results`, per-finding fields) and the verbatim-`ground_ref`
  rule; SKILL.md's call-contract paragraph now points at it instead of
  restating it (F8).

## [0.106.0] — 2026-08-31 — Task Batch Review adapter + review debt cleared

### Added

- `batch_review_cli.py`: the single assembly-free execution path for the
  Task Batch Review pipeline — `ready` (readiness check), `packet` (sealed
  ReviewPacket), `record-dispatch` (idempotency receipt), `apply-result`
  (feed the terminal verdict through `resolve_aggregate_review` and the
  atomic ledger write) — wiring `review_batch.py`'s existing sealed-packet
  and resolve functions behind a CLI.
- Dispatch-receipt idempotency: re-entry refuses a second reviewer dispatch
  for a batch whose receipt exists with no terminal result yet, keyed on
  `batch_id` across the receipt directory regardless of `--out`; a crash on
  the reopen path recovers idempotently, symmetric with finalize.
- New small checker (`check_proposal_status.py`) refuses a plan/change arc
  whose source proposal carries a non-ratified status, wired into the
  writing-plans intake contract.
- `plan_card.py --set-status` expands `implemented(<short>)`/`done(<short>)`
  to the 40-hex SHA via `git rev-parse` at write time; the repo-root
  `scripts/plan_card.py` shim onto it is pinned by a test.

### Changed

- `owned_requirements` accepts every `Brief item covered` referent
  plan-format admits (REQ-<n>, BI-<n>, quote) — non-empty is the only
  requirement — in both `check_review_batches.py` and `review_batch.py`'s
  projection validator.
- `subagent-driven-development` SKILL.md states whole-branch review entry
  as an unconditional sequence step after every batch is finalized or
  individually resolved, removing the interactive-mode ambiguity.
- `check_contract_citations.py`'s scan set extended to include
  loom-workflow (previously loom-code only).

## [0.105.1] — 2026-08-31 — fail-closed Task Batch Review

### Added

- Writing plans may derive Review Batches after the atomic Task DAG is
  complete, while invalid or ineligible groupings retain individual review.
- Subagent-driven development validates Batch membership, materializes
  immutable aggregate review packets, and applies implemented/done status
  transitions atomically through the existing plan ledger.
- Deterministic replay tooling compares individual and batched review costs
  without allowing safety regressions, escaped defects, or scope expansion.

### Changed

- Historical plans without the new review-disposition schema are refused
  instead of receiving a compatibility layer.

## [0.105.0] — 2026-08-30 — explicit backlog triggers and aging review

### Added

- `backlog_index.py --review-due --as-of YYYY-MM-DD` lists live open
  entries aged at least 90 days from their immutable filename date, without
  introducing an implicit clock read into validation.

### Changed

- Live open backlog entries now require `start: date — YYYY-MM-DD` or
  `start: event — <observable condition>`; the former `now` and unprefixed
  forms are rejected. The shipped charter and this repository's charter
  document the same grammar and aging checkpoint.
- Existing open entries receive a one-time amnesty migration: retained entries
  adopt the new trigger grammar and the remainder close under the recorded
  bulk-cleanup reason.

## [0.104.0] — 2026-08-29 — direction surfacing at kickoff, decision points, and the plan Goal line

### Added

- `brainstorming`'s Direction banner prints direction at kickoff, always —
  never a silent skip. It quotes `docs/loom/PURPOSE.md`'s `**Why:**` line
  verbatim, or a loud line naming the absence (no `PURPOSE.md`, or a
  `PURPOSE.md` with no `**Why:**` line), then one line per live map pairing
  map-id with its Destination.
- `subagent-driven-development`'s User-question delivery rules extend the
  existing state-and-stakes anchor for a mid-arc question (SDD gate ③ asks,
  kickoff-briefing escalations, complex-fork briefs): the anchor now also
  names the remote goal and the near goal and states this decision's relation
  to them, in the same one sentence — discovery-phase (brainstorming)
  questions stay exempt, since direction is itself the topic there.
- `writing-plans`' plan-format spec fixes the `Goal:` line's grammar: written
  once at plan birth and frozen, it ends with a direction-relation clause —
  either `— serves <PURPOSE | map <map-id>>: <short relation>` or the honest
  escape `— off-direction: <reason>`; a bare `Goal:` line with neither form is
  invalid. `plan_card.py` prints `Goal:` verbatim, so every progress card
  inherits the direction clause with no script change.

## [0.103.0] — 2026-08-28 — decision-map arc close-out

### Added

- `git-guard` fences the prototype branch used by the decision-map arc.
- Axis 0 gains a live-map check; `finishing-a-development-branch` gains a
  Map-parts check.

### Changed

- Doctrine amendments accompanying the decision-map layer's absorption
  into the loom family.

## [0.102.1] — 2026-08-28 — test pins assert invariants, not wording

### Changed

Structural pin tests across this plugin now assert the invariant each one
protects instead of the sentence that carried it: a contract written at both
ends of a protocol is compared between its two copies; a named mechanism is
pinned by its script name, CLI flag or control keyword inside a narrowed
window; a required section by its heading or table-row anchor. Retired
instructions keep an absence pin, deliberately unwindowed, only when paired
with a positive assertion of the replacement.

`scripts/heading_window.py` is new: one `line_leading()` shared by every
heading window in this package, replacing a dozen hand-written copies. A bare
substring binds `"## Foo"` inside an earlier `"### Foo"` and silently
retargets the window.

No skill instruction text changed — this is a test-side change only.

Measured motivation: over 11 mutation cells on this repo's contract prose,
wording pins produced 4 false alarms and 0 blind spots.

## [0.102.0] — 2026-08-28 — review-loop convergence

### Changed

- `requesting-code-review`'s re-review loop becomes ledger-driven: round 1
  stays the unchanged whole-branch review with two named arms; rounds 2+
  become inherited delta-confirmations sent only to arms with open gating
  findings (via `SendMessage`, with a fresh delta-scoped fallback), capped
  at two cycles.
- New-finding admissibility in a confirmation round is delta-scoped, with
  durable backlog debt recorded for observations outside that delta.
- A one-shot escalation valve covers a round that cannot converge under
  the cap. The terminal wrapper now mints at the post-fix SHA.
- `agents/code-reviewer.md` role-contract item 8 carries the confirmation-
  round contract. Cold-reader dogfood: 3/3.

## [0.101.5] — 2026-08-28 — one merge path in the close-out report

### Fixed

- `finishing-a-development-branch` told the orchestrator to offer BOTH merge
  paths — the web dialog and the CLI command — while its own text conceded the
  dialog's prefill is unreliable. Nine squash bodies were lost across the runs
  that followed that instruction and two survived on the runs that showed only
  the CLI command, so co-equal presentation was the defect. The report now
  gives one merge path; the PR URL stays as a link to VIEW the PR.
- The CLI command it handed the user carried no `--body-file`, so GitHub's
  title-only default squash message for a single-commit PR dropped the body in
  any repo without `squash_merge_commit_message=PR_BODY`. The report now hands
  over `gh pr view <N> --json body --jq .body \| gh pr merge <N> --squash --body-file -`, which reads the body from the PR at merge time so no file
  has to survive between the report and the merge.
- The glance-at-the-prefill reminder is deleted rather than reworded. It asked
  a human to remember a check at the moment of clicking, and five losses
  followed its introduction.
- The close-out card's merge row had fallen behind Step 11's command and is now
  pinned to it by a test, with its pipe escaped so the table cell does not
  truncate at the render layer.

### Changed

- `hooks/family-relay.md` §Close-out card: the `🌐 Web merge` row becomes
  `🔗 PR link` (a link, never a merge path) and `💻 CLI merge` becomes
  `💻 Merge`, carrying the full command inline.

## [0.101.4] — 2026-08-27 — point the purpose-file offer at `goal-create`

### Changed

- `check_north_star_link.py`'s unanswered-`PURPOSE.md` message now tells the
  user to write one sentence directly into the file, and names the
  `loom-workflow:goal-create` skill as an option that can walk them through
  answering it, if they have it installed.
- `finishing-a-development-branch/SKILL.md`'s close-out purpose-linked
  betting step: the offer to write a missing `PURPOSE.md` now guides the
  user to answer the repo's purpose in one sentence, and names
  `loom-workflow:goal-create`'s ARC mode (drafts `Why` / `Done when`) as an
  alternative path to the same file.

## [0.101.3] — 2026-08-27

### Changed

- Added plan-time and branch-review complexity lenses with optional upstream
  evidence, independent local fallback, and standalone-plugin boundary tests.

### Fixed

- `writing-plans`: the plan skeleton and both `plan-format.md` worked examples
  now carry the `## Complexity assessment` section the same release made
  mandatory, so a plan copied from these templates no longer fails the
  reviewer's Check 21. The lens paragraph also names that section and links the
  schema, instead of naming only the lens file.
- `writing-plans`: Check 21 states how it interacts with Check 18(b), whose
  hedge scan covers the region the new section occupies. A downstream risk is
  stated as a named risk; anything genuinely unresolved belongs in
  `## Open Questions`, which is what 18(b) exists to catch.
- `requesting-code-review`: the implementation complexity lens asks whether the
  landed burden is worth its maintenance cost — the one handoff meaning it had
  dropped — and `agents/code-reviewer.md` no longer narrows that lens's
  no-planned-evidence fallback to downstream risk alone.
- `writing-plans`: a `plan-format.md` link fragment matched no heading in
  `subagent-driven-development/SKILL.md` and silently resolved to the file top;
  it now points at the section that carries the rule.
- `writing-plans`: `plan-format.md` used "mechanical" for two different tests
  that disagreed about its own backfill example — the plan-level complexity
  exemption (decided by a trigger list) and the per-task `Review-weight`
  marker (identical-edit only). The exemption now says which test it is. Check
  21's failure column decided the same gap on a non-mechanical *task*, so a
  reviewer grading that example returned a gap on a plan the rule declares
  legal; it is now plan-scoped and points at the trigger list.

## [0.101.2] — 2026-08-27 — conditional-operations stands on its own

### Fixed

- `subagent-driven-development/references/conditional-operations.md` pointed at
  `using-loom-code`'s environment-gotchas for the read-before-edit precondition.
  The rule is now stated in full where it is used — what the edit tool actually
  tracks, and that the failure repeats on every remaining target in a batch — so
  reading it no longer requires opening another skill. One deliberate
  cross-skill pointer remains at §Prose and record-class routing, delegating the
  contract-class/record-class definition to `requesting-code-review`, which owns
  it; that is a peer delegation to an SSOT, not a path this change set out to
  remove.
- Two same-plugin pointers in that file named `hooks/…` from a directory the
  path does not resolve against; both now carry the `loom-code/` prefix its
  `SKILL.md` siblings already use. Every path literal in the file now resolves.
  `check-skill-crossrefs.py` never covered these: it checks inline markdown
  links only, and all three were backtick-quoted plain text.

## [0.101.1] — 2026-08-27 — restore rules dropped by the 0.100.1 compaction

### Fixed

- `subagent-driven-development`: restored the version/semver rule requiring
  implementers to confirm a stdlib import over a third-party one, together with
  its `NEEDS_REVISION` consequence. The 0.100.1 compaction dropped the rule
  entirely rather than moving it to a reference.
- `verification-before-completion/README.md`: the "When NOT to use" list still
  advertised the pure-doc/config and explicit-user-override exemptions that
  0.100.1's `SKILL.md` had revoked. README and SKILL.md now agree.
- Removed the per-file word-count bounds from every `test_*_compaction.py`.
  They were an artifact of the 0.100.1 compaction — the measured result frozen
  into a permanent contract — and they never protected content: a bound with
  hundreds of words of slack cannot see a rule of tens leave, which is how five
  rules were dropped under a green suite. Presence and absence assertions now
  carry that job, and the repo-wide 4,500-word cap remains the ceiling.

## [0.101.0] — 2026-08-27

### Changed

- Distinguished review-only requests from authorized change tasks so
  deterministic in-scope documentation fixes do not require repeated
  permission batches.
- Defined `STILL_BLOCKING` as a bounded quality diagnosis rather than an
  authorization-renewal prompt.
- Made local/remote main mutation, PR merge, and auto-merge explicit
  agent-never actions while allowing local synchronization after a user merge.

## [0.100.1] — 2026-08-26

### Changed

- Compacted all loom-code skill entrypoints while preserving their routing,
  safety gates, and observable behavior across Claude Code and Codex.
- Added immutable dual-host weak-model comparison evidence and hardened its
  cache, host-identity, raw-transcript, and isolated-home boundaries.
- Resolved cross-skill review findings in closeout, verification, TDD, and
  handoff contracts.

## [0.100.0] — 2026-08-25

### Added

- Seam contracts: `plan-format.md` `#### Seam (v0.100.0+)` — every plan task
  with a non-"none" `Dependencies` declares one bullet per incoming edge
  (`payload: none`, or payload shape + `owner` + `probe`); payload-bearing
  seams obligate an executed cross-seam probe named in the consumer's
  Acceptance and a shared parser/schema owned by the `owner` task.
- `check_seam_coverage.py` + tests: mechanical seam-coverage gate (exit 1
  with agent-actionable stderr per violation).
- plan-document-reviewer Check 20: seam completeness (verdict mapping now
  1–4, 6–14, 16–20).
- SDD step-1 dispatch packet carries the task's `Seam` lines (adjacent seams
  only); `implementer.md` Input contract gains a `### Seam contracts` slot
  with a fixed shared-parser enforcement clause.

### Changed

- `writing-plans` "disjoint files ≠ independent" guard now points at
  `#### Seam` as the operative rule.

## [0.99.0] — 2026-08-25

### Added

- `review_context.py --validate`: pre-dispatch packet gate that verifies a
  reviewer packet before fan-out; the three orchestrator dispatch stations
  (code review, docs review, SDD per-task review) now carry REFUSE lines that
  stop dispatch when the packet fails validation.

### Changed

- Malformed-packet handling is fail-closed and observable: reviewers now
  return `verdict: MALFORMED_PACKET` instead of the silent-refusal contract in
  `_reviewer-discipline.md` R0/R1a (regenerated into the four reviewer
  agents); `loom_gate_markers.py` treats `MALFORMED_PACKET` as an un-mintable
  refusal state — it can never become a gate marker.
- `validate_verdict_text` now requires a full 40-hex `reviewed_sha`
  unconditionally (no short-SHA or conditional acceptance path).

## [0.98.1] — 2026-08-25

### Fixed

- Bind reviewer evidence, post-fix confirmation, and installed role prompts
  to immutable packets and canonical plugin roots across Claude Code and Codex.

## [0.98.0] — 2026-08-24

### Changed

- `agents/code-reviewer.md` frontmatter now pins `model: sonnet`, overturning
  the 0.75.0 inherit carve-out for the whole-branch review panel (dispatch-time
  `model` param remains the upward-override path for frontier branches).
  Evidence + decision record: `docs/loom/specs/2026-08-24-code-reviewer-sonnet-default.md`;
  amendment appended to `docs/loom/specs/2026-08-11-review-cost-reduction.md`.
  Implementer continues to inherit the session model tier.

## [0.97.9] — 2026-08-24

### Removed

- Retire the invocation-skewed durable origin ledger, including its shared
  worktree lock and corruption-recovery paths, while preserving `origin:`
  schema enforcement and ephemeral committed-HEAD quote verification.

## [0.97.8] — 2026-08-23

### Fixed

- Start branch finishing automatically after an approved autonomous plan;
  preserve `一站一站來` as the explicit user-controlled pause.
- Validate post-PR CI body carriers before creation, commit CI repairs before
  their markers, and classify invalid timing values as argument errors.

## [0.97.7] — 2026-08-23

### Added

- Wait for post-PR CI on the current head and run at most two bounded repair
  attempts before reporting CI-verified readiness or stopping with evidence.

## [0.97.6] — 2026-08-23

### Changed

- Publish the workflow-companion hard cut under a new marketplace version.

## [0.97.5] — 2026-08-23

### Fixed

- Limit frontier fail-closed checks to model-tier and runtime capability; inherited effort is recorded separately.

## [0.97.4] — 2026-08-23

### Fixed

- Carry requested and effective effort through docs-review dispatch packets instead of the retired ambiguous field.

## [0.97.3] — 2026-08-23

### Fixed

- Separate requested and effective effort in dispatch records so Claude session inheritance is never reported as enforced high effort.

## [0.97.2] — 2026-08-23

### Changed

- Let Claude Code loom roles inherit the main session's effort while retaining task-tier model selection.

## [0.97.1] — 2026-08-23

### Changed

- Publish the portable dispatch profile update under a new marketplace version.

## [0.97.0] — 2026-08-23 — independently installable loom family

### Changed

- Package requirement identifiers and family policy locally so loom-code no
  longer needs loom-design at runtime to interpret its own plan contracts.
- Compose with loom-design only through public skill names and project-owned
  artifacts, with isolated-install boundary tests in CI.

## [0.96.1] — 2026-08-22 — autonomy-by-default release

### Changed

- Advance approved, bounded work by default under a uniform authority and
  safety-stop policy.
- Make an empty bet queue notification-only during close-out.

## [0.96.0] — 2026-08-22 — line-cite rule inverted to anchor-primary

### Changed

- **The line-cite rule inverts from line-number-first to anchor-primary across every surface that states or consumes it.** The anchor (a verbatim string or a stable heading) is the citation; a line number is optional precision, required only when the anchor alone is ambiguous. `check_doc_citations.py` gains substring (anchor) verification as the primary check, with line-bounds kept as a secondary check when no anchor is present. The R2 reviewer block, plan-format §Stated facts, handoff-brief §Current State Evidence, the gate-marker schemas, docs-reviewer rule 7 + output schema, and the quality-gate SSOT are all inverted in the same arc.

## [0.95.0] — 2026-08-22 — contracts cite only what ships

### Fixed

- **A shipped contract may no longer cite this repository's own development
  records.** A dispatched agent reads files from whatever repository it is
  working in, so a contract citing `docs/loom/specs/…` here is applicable in
  this repo and nowhere else — the rules arrive without their authority for
  anyone who merely installed the plugin. `check_contract_citations.py`
  enforces the rule with a shrink-only debt list; the three agent contracts
  are cleared; the rule and both its exemptions are written into the repo's
  authoring conventions.
- **`loom_init.py` scaffolds `docs/loom/memory/`**, the store loom's own
  skills route a reader to and the bootstrap never created — with an
  overwrite guard, since scaffolding into an adopted repo would otherwise
  destroy a live memory index.

## [0.94.0] — 2026-08-22 — code-as-spec lens no-op bar

### Fixed

- **The code-as-spec lens may no longer be declared a no-op on a diff that
  touches the prose it governs, in both the code arm and the docs arm.** A
  measured reviewer run scored the dimension PASS and listed it among
  "no-ops for this branch" without examining a single sentence, and that
  failure was invisible in a verdict block — a PASS reads the same whether
  the lens ran or was skipped. The bar closes that gap: a diff carrying
  changed prose the lens governs can no longer clear the dimension by
  silently not applying it.

## [0.93.0] — 2026-08-22 — code-as-spec writing rule

### Added

- **A reviewer lens in both review arms: for every changed sentence
  describing a mechanism, ask whether the code can show it.** When it can,
  the sentence is flagged for deletion — a mechanism sentence the code
  already proves is a stale claim waiting to happen. Each arm is scoped to
  the material it is actually handed: the code arm holds docstrings and
  inline comments in non-`.md` files, the docs arm holds contract-class
  `.md`. Record-class documents are reached by neither, and both arms say
  so rather than implying coverage they lack.
- **The other half of the same rule: what survives the cut gets run, not
  re-read.** A surviving sentence that names a produceable outcome —
  returns, a flag, a count, an exit code, whether a path resolves, an
  ordering — is produced. A claim sorted runnable but unrunnable in that
  dispatch is named in `summary:` with the command that would run it,
  never guessed and never passed in silence. Failed execution files on a
  second route (`correctness` in the code arm, `incorrect-fact` in the
  docs arm), because such a sentence is wrong rather than surplus and
  deleting it is not the fix.
- **`scripts/test_oracle_capability_claims.py`** — the OSError-escape
  oracle's two capability claims about itself, asserted in-process on its
  own `leaky_scopes` expression: no recognised filesystem-guard mutant
  survives except a named four-member survivor set, and every
  scope-attribution shape its docstring enumerates is caught. Promoted out
  of a session-scoped scratchpad, where the same assertions had lived and
  would have died.

### Changed

- **Six gate scripts state what their code cannot.** Sentences restating a
  list comprehension, a one-line delegation, or the `if` directly below
  them are gone; interface facts a caller needs — a parameter default, a
  return contract, an ordering guarantee, a raises clause — stay, because
  the split runs along interface versus implementation and not along
  derivability. No executable line changed in any of the six.
- **`leaky_scopes`'s bounds list gained a gap the arc demonstrated.** A
  guard wrapped around a top-level helper that delegates its filesystem
  read to an imported symbol is invisible to a one-file-at-a-time parse.
  Two live sites carry that shape; the gap is filed, not papered over.

## [0.92.0] — 2026-08-21 — direction layer dissolved

### Removed

- **`DIRECTION.md`, its generator verbs, charter, and template all
  deleted.** The direction layer's document side no longer exists: no
  live reader remains once the `## Now` view moved out (below) and the
  queue gate stopped resolving against it.

### Changed

- **The `## Now` materialized view is gone; the live answer is a query.**
  "What's in flight" is no longer a section anyone maintains — ask the
  store directly with `backlog_index.py --ready`, which reads the live
  `status: bet` entries.
- **Status vocabulary collapsed to `open` / `bet` / `closed`.**
  Blocked-ness is no longer a status word — it moved to a `blocked:`
  field on an `open` entry, read only by `--ready`.
- **The queue gate reborn as `check_queue_relation.py`** (renamed from
  `check_direction_freshness.py`). `in-queue:`/`displaces:` now
  resolve against live `status: bet` entries instead of a DIRECTION.md
  `## Now` list; an unresolved name lists the live candidates instead
  of a literal placeholder; a repo with no queue layer at all gets a
  loud `queue-relation: N/A — no queue layer in this repo` at exit 0,
  never a silent skip.
- **On-ramp standing choices moved to `docs/loom/KICKOFF-DEFAULTS.md`**
  — the old `(DIRECTION.md)` grammar is retired; the section heading
  itself (`## On-ramp standing choices`) is unchanged.
- **`archive_change_folder.py` stamps `status: closed`, not
  `status: archived`.** `archived` is retired vocabulary: no
  `archived: <date>` field is written by either unit any more, and the
  file unit additionally strips a `blocked:` field from the entry it
  moves (a closed entry cannot be blocked).
- **Gate scripts fail loud on an unreadable input.** `backlog_index.py`,
  `check_onramp_choice.py`, `check_queue_relation.py` and
  `check_north_star_link.py` now print one actionable line and exit
  nonzero when a store entry, brief, `KICKOFF-DEFAULTS.md`,
  `PURPOSE.md`, or the committed index exists but cannot be read, or when
  `--write`'s output cannot be written — previously several of these died
  on a raw traceback, and one of them read an unreadable store as an
  ABSENT one and exited 0.
- **`backlog_index.py` refuses a `--store` path that is not there.** A typo
  in `--store` used to print `OK — every invariant holds` at exit 0: an
  absent directory globs to no entries and every invariant holds vacuously.
  All four verbs now fail loudly. (A repo that never adopted the queue
  layer is still exempt — that judgment belongs to `check_queue_relation.py`,
  which reports a loud N/A at exit 0.)
- **`backlog_index.py --output` defaults beside its own `--store`,** not
  beside the current directory. Running `--write --store <other-repo>` used
  to overwrite the standing repo's `BACKLOG.md` with the other store's
  entries, silently. The success line now prints an absolute path. For the
  canonical layout the default is unchanged.
- **`archive_change_folder.py --help` prints usage.** It hand-rolls its argv
  parsing, so `--help` was consumed as the positional identifier and
  produced `change-folder does not exist: .../docs/loom/--help`.
- **The queue gate names the em dash** when a `## Queue relation` line has
  the right form but an ASCII `--`. The hint is earned by re-matching a
  dash-swapped copy against the grammar, so it never fires on a line that
  was wrong anyway.
- Promotion to `bet` is unchanged and stays **user-only**.

## [0.91.0] — 2026-08-20 — purpose layer + serves link

### Added

- **`PURPOSE.md`** — a new foundational-artifact contract: one `Why:` line
  stating why the project exists, and one `Done when:` line stating the
  checkable condition that means it is met. loom-init gained a scaffold
  template for it.
- **COMMITTED-NEXT backlog entries require a `serves:` field.** Closed
  two-form grammar: `serves: <how this serves the purpose>`, or
  `serves: unrelated — <reason>` when a bet deliberately serves nothing
  the purpose states.
- **`check_north_star_link.py`** — runs at the betting moment (promoting a
  backlog entry to COMMITTED-NEXT). Exit 0 when the `serves:` link
  resolves, exit 1 when `PURPOSE.md` is unreadable, exit 2 — STOP and ask —
  when the link is unresolved. `PURPOSE.md` prints before candidates are
  listed; an absent file prompts for one rather than silently exempting
  the repo.

### Changed

- **`DIRECTION.md`'s 18-line charter header moved** to
  `loom-code/hooks/family-reception.md`. Its `## Later` section — three
  entries that never had a forcing function to promote them — was
  retired; the entries became ordinary backlog entries instead.

### Rejected

- `loom-design`'s `PRINCIPLES.md` `## North Star` section, which
  overlapped this arc's purpose, moved OUT of the principles contract
  (see `loom-design` 0.4.0) rather than being duplicated here — a
  project states its purpose once, in `PURPOSE.md`, not in two
  documents that can drift apart.

## [0.90.0] — 2026-08-20 — direction queue gate

### Added

- **`check_direction_freshness.py`** — a new script with two checks. The
  first is a report-only heuristic: every commit reachable from any
  local branch but not from `HEAD` that touches `docs/loom/DIRECTION.md`
  or a backlog file currently named in `## Now` prints as
  `<branch> — <path> (tip <date>)`. It never blocks — ancestry
  misreports every branch as unmerged under this repo's squash-merge
  history, so a heuristic with that false-positive class must not gate.
  The second check reads a brief's `## Queue relation` declaration and
  gates: exit 0 when the declaration resolves, exit 1 when the
  path is unreadable, exit 2 — STOP-and-ask, printing the relayable
  question on stderr — when the line is missing, malformed, `pending`,
  or names an entry absent from `## Now`. Both checks run in one
  invocation, so the first check's
  findings surface on every run, including exit 2, while the reader is
  already stopped rather than in a report they can scroll past.
- **`writing-plans/SKILL.md`** wires the gate in as an unconditional
  intake step alongside the existing on-ramp gate, stating the three
  exits and the exit-2 stop/relay/wait/record contract in its own
  sentence. **`brainstorming/SKILL.md`** tells the brief's author to
  write the `## Queue relation` line, pointing at
  `handoff-brief-format.md` for the grammar rather than restating it.

### Changed

- **The progress card's `Goal:` label renders as `end-state:`**, not
  `goal:` — the old label collided with the host's built-in `/goal`
  session directive now that both surfaces are read in the same
  session. The plan schema field keeps the name `Goal:`; only the
  rendered label changed.

### Rejected

- This arc started out intending two more remedies and dropped both
  after measurement, not cost: **showing the direction on the progress
  card** — the information was already displayed, and it was itself
  stale, so a card line would have broadcast a superseded objective
  with more authority; it is deferred until the gate makes the file
  trustworthy. **Forcing a trace when the direction is rewritten** —
  the agent already traced it, unprompted, with reasoning written down;
  the trace existed and was forgotten, so tracing was never the missing
  part. The blocking gate is the one shape with a working precedent in
  this repo (the on-ramp choice gate): it works because it refuses, not
  because it informs.

## [0.89.0] — 2026-08-19 — field-value microstructure

### Added

- **`check_field_microstructure.py`** — a new checker retiring
  `plan-format.md`'s `one-assertion unit of work` wording for a
  positional rule: no prose unit in a plan's `Description` / `RED` /
  `GREEN` fields may exceed 300 characters, where a unit is either
  the field's own first line or one nested bullet's text folded
  across however many physical lines it wraps to. A `--brief` mode
  applies the sibling rule to brief paragraphs (600 characters, or an
  authored `<!-- narrative: <reason> -->` declaration directly beneath
  the paragraph it exempts).
- **`writing-plans`'s §Self-review** runs the new checker
  unconditionally as a blocking gate before a plan or brief is
  handed off, and the plan-document-reviewer prompt gained **Check
  19**, binding the reviewer to running the checker rather than
  judging a field "atomic" by eye.
- **`handoff-brief-format.md`** documents the paragraph-length rule
  and the `<!-- narrative: ... -->` declaration syntax.

### Fixed

- **`plan_card.py --detail` no longer flattens a nested-bullet
  `Description`** into single-line prose — the bullet structure now
  survives rendering.
- **`plan_card.py` no longer folds a table row under `Acceptance` or
  `Description`** into the surrounding prose — both silently
  corrupted the source table before this fix.

### Changed

- **`Goal:`** keeps only its no-nested-body rule; a 300-character
  ceiling for it was considered and never shipped, because
  `plan-format.md` freezes that field's content and the two rules
  could not both hold for existing plans.
- The three `writing-plans` READMEs were resynced to state that
  `Goal:` carries no length ceiling.
- §Consuming a loom-design change-folder's task-shape and
  code-target detail (scenario→task mapping, point-don't-copy, the
  verbatim-copy carve-out, target-repo recon) was extracted out of
  `writing-plans/SKILL.md` into a reference file; the detection
  cascade, the wrong-bind trigger, and the validator/critic gate stay
  inline in `SKILL.md`.

## [0.88.0] — 2026-08-18 — adjudication render staleness made visible

### Added

- **The invocation-contract protocol pins the exact script path** the
  reader must run to render an adjudication view, closing the gap
  where a stale copy of the instructions could be followed literally
  and still produce unconverted output.
- **`adjudication_render.py` stamps every rendered page with the
  running script's version**, falling back to `unknown` when the
  version cannot be determined, so a rendered page now carries visible
  evidence of which copy of the renderer produced it.
- **`adjudication_render.py` fails loud on a broken rendition
  postcondition in the document view** instead of silently emitting a
  page that looks converted but isn't. Two scoping limits, both
  deliberate: it reaches only the document view's rendition regions —
  verdict mode emits no such region at all — `--html` escapes each
  rendition into a table cell, and the default markdown output is a
  plain table — so the scan is inert on both verdict paths — and it is structurally silent on a
  genuinely stale copy, which wrapped renditions in a different
  element entirely. What surfaces a stale copy is the stamp; what
  prevents one is the path pin.

### Motivation

Five adjudication views delivered 2026-08-14 through 2026-08-18
carried unconverted markdown, because the copy of the renderer that
ran on each of those five occasions predated the markdown-it
conversion — and every one of those runs exited 0, so nothing in the
run itself signaled the staleness.

What surfaces that class of failure is the **stamp and the
pre-delivery check**, not the fail-loud exit code: a stale copy stamps
its own older version, a pre-stamp copy stamps nothing, and the
invocation contract now refuses to hand over an unstamped or
version-mismatched page. The path pin prevents four of those five
incidents outright, since each ran a copy the executor chose over the
one shipped beside the protocol. The postcondition guards a different
failure — a future conversion regression — and would not have caught
these five.

## [0.87.0] — 2026-08-18 — on-ramp explicit-choice gate

### Added

- **`check_onramp_choice.py`** — a standalone checker enforcing the
  Design-side on-ramp grammar (`not fired — <reason>` / `pending` /
  `fired: rows <n> — user chose <detour|direct>` / `fired: rows <n>
  — standing <detour|direct> (DIRECTION.md)`) in a brief's on-ramp
  line, with `load_standing` reading `## On-ramp standing choices`
  entries from DIRECTION.md.
- **A git-guard commit-time gate** blocks a newly added
  `docs/loom/plans/*.md` whose bound brief has no on-ramp answer
  (`--diff-filter=A`, historical plans untouched); the checker path
  is contained to the repo and forwards `--git-dir`/`--work-tree`;
  an import failure or unreadable brief fails open with one loud
  stderr line, never silently.
- **A writing-plans intake gate** consumes the same checker before a
  plan is drafted, so the on-ramp question surfaces before Task 1
  rather than only at commit time.
- **`## On-ramp standing choices`** section in DIRECTION.md (template
  scaffold + this repo's row-1 entry) for repos that record a
  standing answer instead of re-asking every brief; `backlog_index.py`
  carries a narrow date exemption for well-formed standing-choice
  entries against DIRECTION.md's no-dates invariant.
- **`docs/loom/audits/2026-08-18-onramp-choice-gate-fire-rate.md`** —
  a fire-rate audit of the gate over historical specs and plans.

### Changed

- **Brainstorming Axis 0 and the family-reception wording** now ask
  the on-ramp question as a standalone item, default to `pending`
  rather than any agent-chosen default, and check DIRECTION.md's
  standing choices before asking.
- **`handoff-brief-format.md`** documents the `## Design-side
  on-ramp` three-state grammar the checker enforces.

## [0.86.0] — 2026-08-18 — requirement identity (REQ-<n> + name)

### Added

- **`check_scenario_coverage.py` keys id-mode folders by `REQ-<n>`**
  instead of the requirement name, so two id-mode requirements that
  happen to share a name no longer collide as the same coverage key;
  legacy name-keyed folders are unaffected.
- **A plan may cite a bare `REQ-<n>`** in `Brief item covered` for
  requirement-level coverage — it resolves to every scenario key of
  that requirement in the bound folder; an undeclared id is a
  change-folder-mode error and a brief-mode warning.
- **`living_spec_index.py` parses `REQ-<n> — <name> [status]`** and
  skips prose-only headers instead of misreading them as ids; both
  status regexes now derive from one `_STATUS_VOCAB` constant, closing
  deferred item (a) of the 2026-07-06 living-spec backlog entry.
- **`check-living-spec-index.py`'s namespace now folds every live
  change-folder's `specs/`, the archive, and `docs/loom/spec/`**
  instead of reading only the single (often nonexistent)
  `docs/loom/spec/` root — an `@req` tag minted today in a live
  change-folder resolves today.
- **The living-spec structural lane fails on a `REQ-<n>` declared in
  two namespace files** — the merge-boundary collision guard for two
  branches that each mint the same id.
- **`check-living-spec-index.py --next-req-id [root]`** prints the
  next free `REQ-<n>` across all namespace roots, declared in
  `AGENTS.md`'s managed command-surface block.
- **`writing-plans` accepts the `REQ-<n>` referent** (plan-format.md,
  the reviewer prompt, and the SKILL.md join-key mandate all name the
  bare id and the id-form join key `<change-id> / REQ-<n> / Scenario:
  <name>` for id-mode folders).
- **Implementer Rule 11's `@req` namespace description now names the
  concrete source** — an id-form `### Requirement: REQ-<n> — <name>`
  header in a live change-folder, the archive, or `docs/loom/spec/` —
  replacing the vague "resolves in the `loom-design` namespace"
  wording; the never-mint rule is unchanged.

## [0.85.0] — 2026-08-17 — artifact-layer table routing

### Added

- **`family-relay.md` §(b) gains the artifact-scope routing bullet.** Any
  brief, plan, or spec that weighs ≥2 options on shared axes now routes
  that content to a markdown comparison table (one row per option, shared
  axes as columns, a load-bearing chosen/rejected-because column) — the
  same fork rule that already applied in chat now binds written artifacts
  too.

### Changed

- **Brief's `## Alternatives Considered` becomes a fill-or-declare
  comparison table** (pinned `N/A — no alternatives found: <reason>`
  line) instead of a numbered list.
- **`docs-reviewer`'s omission dimension now covers comparison-shaped
  prose in a table-routed section** — flags a section that should be a
  table but was left as narrative.
- **`visual-companion.md` gains the diagram-semantics rule** (edges say
  why, nodes carry title + reason) and its flowchart example was
  rewritten to follow it.

## [0.84.0] — 2026-08-17 — absorbs the loom family infrastructure (6→2 plugin merge)

### Added

- **The family hooks now live here.** `hooks/family-reception.md`,
  `family-relay.md`, `plain-relay.md`, `lang_detect.py`,
  `language-anchor.py`, and `language-stop-check.py` moved in from the
  retired `loom-pipeline` plugin, and `hooks.json` gained its PostToolUse
  and Stop registrations. Rationale: loom-code is the always-installed
  plugin, so the family's connective tissue belongs where it is always
  present. `session-start` now injects both the router card and the
  family reception.
- **The `loom-memory` skill moved in** from `loom-pipeline` for the same
  reason — repo-native practice memory is family infrastructure, not
  pipeline-specific.

### Changed

- **References re-pointed for the 6→2 consolidation.** The four design
  plugins and the pipeline conductor merged into one `loom-design`
  plugin, so every `loom-{discovery,product-principles,interface-design,
  spec,pipeline}:*` reference here now reads `loom-design:*`, and the
  four `using-loom-*` design routers resolve to one `using-loom-design`.
  The 4 `loom-code:*` agentTypes and `loom-code:ui-verification` are
  unchanged — the hot dispatch path took zero impact.

### Note for installed hosts

This release is the other half of a marketplace change that removes
`loom-pipeline`. Run `plugin update` to receive the family hooks and
`loom-memory` at their new home; without it the hooks disappear when the
retired plugin does.

## [0.83.0] — 2026-08-15 — plain-relay contract adoption + brief-before-fork dedup

### Changed

- **The relay layer speaks plain language; machine artifacts stay
  machine-precise.** `loom-pipeline/hooks/plain-relay.md` is the family
  SSOT for the split (7 rules + glossary + calibration pair). loom-code
  adopts it: `verification-before-completion` gains a one-line pointer to
  the contract, and `finishing-a-development-branch`'s close-out report
  collapses its run of per-check "N/A — check does not exist" lines into
  one summary line after the conclusion (conclusion-first, not noise-first).
- **`git-guard.py` MSG_* blocks prepend a user-facing plain line.** When a
  push is blocked, the user now sees a one-line "what happened + your two
  options" plain sentence before the raw `loom gate:` string (which is
  preserved verbatim below for machine parsing). Includes a self-caught
  correctness fix: the `MSG_NO_VERIFY` plain line originally promised
  "ask the user to waive this push," but the no-verify path returns before
  the push gate so `waiver.json` never applies — reworded to "ask the user
  how to proceed."
- **The brief-before-fork trigger is dedup'd to a family SSOT.**
  `brainstorming` and `subagent-driven-development` replaced their in-place
  copy of the "brief before a complex fork" rule with a one-line pointer to
  `loom-pipeline/hooks/family-reception.md §Brief before a complex fork`;
  the threshold triple now lives in one place, not six. brainstorming's
  fork-guidance region keeps the distinct "render ≥2 options as a markdown
  comparison table by default" rule (governed by family-relay.md §Family
  relay discipline), guarded by an F1 dogfood test.
- **brainstorming's Axis-4 research-results template is recommendation-first.**
  The "My take / Recommend / Why / Conditional reversal" block now precedes
  the enumerated alternatives, so the user sees the recommendation before
  the three options' pros/cons — conclusion-first per plain-relay rule 1.

## [0.82.0] — 2026-08-15 — bundle mermaid.js + full markdown conversion

### Added

- Bundled mermaid.min.js (v11) as base64 data URL for fully self-contained HTML output.
- markdown-it integration for full markdown-to-HTML conversion in rendition field.
- Table support via markdown_it.rules_block.table.
- Mermaid fences now render as <div class="mermaid"> for browser-side rendering.
- Achromatic color system and proportional header sizing.

## [0.81.0] — 2026-08-14 — layered language policy for plan/spec artifacts

### Changed

- **A layered language policy is now stated in the artifact-producing
  skills.** writing-plans SKILL.md declares the split inline: machine-executed
  precision content (task **Description** bodies, **Acceptance** RED/GREEN) is
  written in English; human sense-making content (**Steps** titles, **Gloss**,
  **Goal**, task titles, **Notes**) stays in the session's conversation
  language. `adjudication-view` is cited as the display layer for careful
  reading of the English precision content in zh-Hant/ja. The §Progress
  surface's per-field statement is consolidated into the umbrella policy.
- **plan-format.md's Description/Acceptance schema lines carry the English
  annotation** — the schema SSOT now states the rule the policy declares; the
  existing Steps/Gloss conversation-language annotations stay unchanged.
- **The three writing-plans READMEs mirror the annotation** (EN/JA/zh-TW
  field lists carry the language note), and handoff-brief-format.md's
  §Brief item identifiers carries a one-line pointer: BI statements are
  machine-executed precision content, so they are written in English.

## [0.80.0] — 2026-08-14 — A plan must resolve its open questions before it ships

### Changed

- **`## Open Questions` is now fill-or-declare and gate-blocking, with
  authored `OQ-<n>` identifiers.** A plan's open-questions section must
  resolve every entry (`[RESOLVED]`) or carry a well-formed N/A line; an
  `[OPEN]` entry, or a section absent/malformed, blocks. The slot
  carries an authored `OQ-<n>` identifier and a two-valued status token,
  and **deliberately carries no** owner / deadline / routing /
  per-task-linkage field — each named as absent so a later reader sees
  they were decided against, not forgotten; each extra field would raise
  the cost of recording a question and feed the one failure mode already
  named (authors writing nothing down).
- **The gate fires at two points, not one.** Plan-write
  (`writing-plans`) runs it on every plan, and branch close-out
  (`finishing-a-development-branch` Step 8) runs it before the close-out
  commit — the disputed fork that started this arc was born
  mid-execution, after the plan-write gate had already passed, so a
  plan-write-only gate would never have seen it. Close-out enforcement
  ships as a **Step 8 prose row** an orchestrator follows, not folded
  into `loom_gate_markers.py`'s mint path — the push guard reads only
  marker files and is blind to plan content, and the marker contract is
  frozen with every field test-asserted. A backlog tripwire records
  revisiting the weaker form rather than forgetting it.
- **`check_open_questions.py` is the scanner.** Its first production
  run was this arc's own plan (never only authored fixtures), which
  surfaced both the over-strict first draft and the section-scoping
  defects. Whole-branch review then caught a false-green: the gate
  reported "clean" on the arc's own plan because its questions used
  `*`/`1.` bullets the entry matcher silently treated as prose — the
  malformed-entry net was widened and a durable gotcha filed
  (`section-gate-must-flag-entry-lookalikes-not-just-matches`).
- **plan-document-reviewer gains Check 18** (section-existence +
  false-N/A) and an **anti-copy judgment rider on Check 7** (a plan whose
  acceptance criterion protects content from copying must carry BOTH
  the mechanical verbatim grep AND an explicit reviewer-judgment check —
  a mechanical-only criterion is a gap, grounded in the five-row
  paraphrase incident).

## [0.79.0] — 2026-08-13 — Brief items become addressable, and the coverage checker stops failing open

### Changed

- **Brief items carry `BI-<n>` identifiers.**
  `brainstorming/references/handoff-brief-format.md` declares the
  convention: **authored** (written by the brief author, never slugified
  from a heading — a derived id desyncs the moment the text is
  reworded), assigned **monotonically**, and **never renumbered, never
  reused** (ADR's published convention; ordinals are not immutable under
  insertion, which is what defeats every ordinal scheme). Scope is
  **every brief section that declares an outcome a task could
  deliver** — not only `## Smallest End State`. That scope came from
  measurement, not taste: the pre-ship experiment found 5 of 9 real
  tasks citing outcomes declared outside that section. A brief section
  that declares outcomes but is not on the canonical list routes to the
  brief's `## Open Questions`.
- **`Brief item covered` accepts the identifier as a third referent
  kind, and a legal no-requirement value.** `plan-format.md` now
  enumerates kind (c) — a `BI-<n>` identifier — alongside the prose
  quote (a) and the change-folder join key (b), and makes
  `none — <reason>` legal with the **reason mandatory**; a bare `none`
  is a defect. All three ride INSIDE the existing field: this repo pins
  that `plan-format.md` declares no second traceability field name.
  A **tie-break is written down** rather than left to the author: when a
  task could honestly cite two items, the primary referent is **the item
  the task's RED test asserts** — chosen because the RED test is this
  repo's definition of done, where the alternative (the item most of
  `Files touched` serves) tracks effort rather than outcome.
- **`check_scenario_coverage.py` gains a brief mode (`--brief`).** It
  resolves each task's citation against the brief's declared ids and
  **errors on an unresolvable one** — except a well-formed change-folder
  join key, which `plan-format.md` declares legal for this same field, so
  it **warns** (legal here, contributes no coverage in this mode) rather
  than failing a mandatory gate on a correctly authored plan that carries
  both referent kinds. It **announces legacy mode** when a brief declares
  no ids (so "legacy" can never be misread as "checked"); coverage of an
  item is **boolean** — one citation discharges it, and the tally counts
  items rather than citations, so an item cited by two tasks is one
  covered item, never two; and uncovered ids are reported **by id with
  the line that declares them**.
- **The change-folder path's silent skip is replaced by a named
  report.** It previously parsed the field, tried the join-key grammar,
  and dropped any value that did not match — counting it as zero
  coverage, so a broken citation read as "this requirement has no task".
  Unparsed referents are now named. Note the two paths close the same
  silence with **deliberately different verbs**, and the dividing line is
  ambiguity rather than the mode: brief mode *errors* on a value whose
  grammar is unambiguously wrong, and *reports* — like the change-folder
  path — on the one value that is unambiguously right for the other mode.
  The change-folder path always reports, because a prose quote is a legal
  referent kind there, so an unparsed value cannot be distinguished from
  a typo.
- **The plan-document-reviewer learns what the format now allows.**
  Check 3 enumerated only referent kinds (a) and (b), and Check 9
  required every `Brief item covered` to quote or reference the brief —
  so a task using the newly-legal `none — <reason>` would conform to
  `plan-format.md` and be gapped by this repo's own plan reviewer. Both
  checks now name kind (c) and the none-value, pointing at
  `plan-format.md` as the SSOT rather than restating it.
- **The gate is wired where authors are.** `writing-plans/SKILL.md`'s
  coverage self-check names brief mode and is reachable from
  §Self-review (previously it was reachable only from the change-folder
  path), and `AGENTS.md`'s command surface declares the `--brief`
  invocation form — executed once against a real brief/plan pair, not
  merely written. Both had carried a now-false "change-folder input
  only" claim.
- **The `writing-plans` READMEs ship with the widened field, not behind
  it.** All three (`README.md`, `.ja`, `.zh-TW`) still described `Brief
  item covered` as taking only a quote from the brief, so a reader who
  believed them would author plans using one of four legal forms; each
  now names the accepted kinds and the no-requirement value and routes
  to `references/plan-format.md` for the grammar, with a pin in
  `test_writing_plans_readme_sync.py` failing if any one regresses.
  Counted as part of this feature rather than a follow-up fix: a widened
  value grammar whose consumers still teach the old one is an incomplete
  ship, which is the class this arc filed as
  `widening-a-value-grammar-needs-a-consumer-census-at-plan-time`.

### Honest limits — read these before adopting

- **The evidence is ONE study, and it measured a cost as well as a
  win.** *Citation Discipline in Spec-Driven Development* (arXiv
  2606.30689 — pre-registered, 840 implementations, two frontier models)
  found addressable citations enabled **86–88% automated detection** of
  implementations claiming a requirement they did not satisfy at **0%
  false-positive rate**, where artifact-level traceability and post-hoc
  trace maps both scored **0%**. The same study measured a
  **determinism cost, d≈−0.7**. This release buys the detection
  affordance at that cost: **a trade, not a free win**, and it rests on
  a single study, not a literature.
- **Adoption is all-or-nothing per plan.** Brief mode is regime-switched
  on the *brief*, not per task. The moment a brief declares its FIRST
  `BI-` id, every task in its plan must cite a resolvable id or
  `none — <reason>` — every remaining quote referent becomes an error,
  all at once, with no incremental path. Measured, not predicted:
  injecting one id into this arc's own brief produced ten unresolvable
  citation errors, one per task. This is designed behaviour; what is
  missing is any warning before an author steps off the cliff. Filed as
  `docs/loom/backlog/2026-08-13-adopting-bi-ids-forces-a-whole-plan-migration-in-one-pass.md`
  (OPEN), whose start condition is the first brief that declares an id.
- **The prose-quote referent can never be retired**, so the field
  permanently carries two forms. Every brief authored before this change
  lacks ids, so the checker must keep accepting quotes indefinitely —
  which leaves exactly the "one concept, two vocabularies" shape this
  repo keeps finding defects in. Mitigated by both forms living in one
  field with one grammar list and one error path; the standing risk is
  that the quote form becomes a silent downgrade an author can always
  fall back to.
- **Uncovered ids are REPORTED, not gated — the run does not fail on
  them**, and this is deliberate rather than deferred. A gate would
  falsify a real shipped case (an id legitimately cited by nobody
  because its task opted out via `none — <reason>`), and a plan authored
  progressively — tasks still `pending` when brief mode runs — would go
  red at every intermediate run. If this is revisited, the question is
  not "should uncovered ids fail" but "at what moment", and the answer
  must survive the mid-authoring case.
- **A change-folder join key (referent kind (b)) is tolerated in brief
  mode but INERT there** — legal, warned about, and contributing no
  coverage, because it resolves against no brief item. A plan whose
  tasks all cite join keys therefore passes brief mode while reporting
  every declared id uncovered: measured, a 3-id brief against such a
  plan exits 0 with `Brief item coverage: 0 of 3`. Read the two outputs
  together or not at all — the same run also prints that every value
  "resolves against the 3 identifier(s) declared", which is true (none
  was unresolvable) and reads as reassurance that nothing was checked.
  Brief mode answers one of the two questions such a plan raises; the
  change-folder invocation answers the other, and neither knows the
  other ran.
- **A fullwidth or minus-sign dash in `none — <reason>` gets an
  unhelpful message.** Unicode look-alike dashes (U+2212, U+FF0D) are
  ruled OUT of the separator set, fail-closed and pinned; the
  fallthrough message says "cites no `BI-<n>` identifier", which gives a
  CJK author who typed a fullwidth dash no hint that the GLYPH was the
  problem.
- **What the experiment did and did not establish.** Probe 1 asked
  whether independent readers derive the same item partition and
  **hard-failed as pre-registered** (three agents produced 6, 6 and 7
  items). That failure stands on the record; the criterion was judged
  mis-specified afterwards (the workflow never asks two authors to
  partition — the author partitions once and others cite existing ids),
  and probe 2 was registered afresh. Probe 2 measured task→id assignment
  against a FIXED partition and returned **8/9 unanimous**, a marginal
  pass under its pre-registered criteria. Both probes ran against ONE
  real brief/plan pair, and all three readers disclosed that they read
  the plan whole-file, so its existing `Brief item covered` values
  entered their context. **The scheme ships tested, not field-validated
  across arcs.**
- **One authoring cost with a mismatched discharge path.** An
  outcome-declaring brief section that is not on the canonical list
  routes to `## Open Questions`, which blocks `writing-plans`. But that
  section's two resolutions are "answer in-session" or "hand back to the
  user", and the first is explicitly foreclosed — what actually
  discharges the question is a maintainer editing a shared plugin skill
  file, with its own review/test/version-bump cycle. Questions of two
  quite different cost classes therefore ride the same mechanism.

## [0.78.0] — 2026-08-12 — Adjudication view: language-profile layer + Japanese support

### Changed

- **Language-profile layer replaces the three hardcoded zh-Hant
  constants.** `adjudication_profiles.py` (new) holds one
  `LanguageProfile` per language tag (negation markers/pattern, negation
  tier, modality map, page `lang` + font stack), resolved via
  `get_profile(lang)`. `adjudication_lint.py` and
  `adjudication_render.py` both gain `--lang`, defaulting to `zh-Hant`;
  the default path stays byte-identical to 0.77.0's shipped behavior.
- **New `ja` profile**, modality forms `derived from JIS Z 8301:2019
  Clause 7` — never conformance, since JIS itself marks the English
  correspondence 参考 not 規定. `must` is narrowed to
  「しなければならない」 alone (NOT JIS's broader
  する/とする list — those forms carry no lexical obligation signal and
  a measured case showed `とする` matching inside a prohibitive
  construction, inverting the meaning silently). Japanese negation runs
  at WARNING tier, never hard-fail, and its kana pattern is
  `ない|ません` (narrowed from the plan's original wider set — `ぬ`/`ず`/`まい`
  were dropped: `ず` collides with `必ず`, one of the commonest words in
  Japanese technical prose, which caused a silent false-negative on
  fully inverted text; `ぬ`/`まい` are archaic in technical prose and
  did not pay for their collision risk).
- **Japanese modality forms are verb-independent suffixes**, not the
  サ変-stem forms JIS spells out. Japanese modality attaches to whatever
  verb precedes it, so a table listing 「してはならない」 rejects the
  correct rendition 「書き換えてはならない」 — a *grammatical* rendition
  warned. Each entry now stores the suffix alone (`てはならない`,
  `なければならない`, `ことが望ましい`, …); forms carrying no サ変 stem
  (`望ましくない`, `差し支えない`) are unchanged. Side effect: bare
  `しない` leaves the must-not set, which retires the substring gap
  where a should-not rendition (`しない方がよい`) could silently satisfy
  a must-not source.
- **Renditions are NFC-normalized before matching.** Matching was exact
  codepoint against NFC-composed literals, so an NFD input silently
  stopped matching every form containing a dakuten (「なければならない」,
  「ことが望ましい」) while dakuten-free forms kept working — the
  signature that makes this class invisible to fixtures
  (CHK-SEC-005 / 徳丸 2018 Ch.6).
- **Verdict mode joins the profile layer.** Its column labels were
  hardcoded Traditional Chinese, so `--lang ja --html` emitted a
  Japanese-tagged page with Chinese headers; the markdown path
  validated `--lang` and then dropped it, accepting a flag that did
  nothing. Labels now come from the profile (ja: 要約 / アンカー) and
  `lang` is threaded through both paths.
- **The protocol states how to invoke the pipeline.** It described the
  stages but named no script and no flag, so an executor at a live
  Japanese gate would invent `adjudication_lint.py units.json` — which
  defaults to `zh-Hant` and checks Japanese text against `不未無非沒勿`
  at hard-fail tier, reproducing the exact stuck gate this release
  exists to fix. A new §Invocation contract names the scripts, makes
  `--lang` mandatory for lint and render, and states the consequence of
  omitting it. §Lint-failure rule now also defines what to do with
  WARNING lines (not a failure: do not regenerate, do not hand-edit, do
  not block) and names their only channel to the reader — the executor
  relaying the lint's stdout, since no schema field or template carries
  them.
- **Firing conditions now name the supported set** (`zh-Hant`, `ja`)
  instead of claiming "not English"; any other non-English conversation
  language is N/A-loud. The four wiring pointers
  (`requesting-code-review`, `requesting-docs-review`, `brainstorming`,
  `writing-plans`) now DEFER to the protocol's own §Firing conditions
  instead of restating the condition, so a future third language needs
  no wiring edit.
- **Correction to the 0.77.0 entry below**: it describes the document
  view as "EN/ZH side-by-side" HTML. The renderer has never produced a
  side-by-side layout — it emits a single-column document with the
  original text in a collapsible block per unit. The 0.77.0 entry is
  left as-is (historical record); this line is the correction.
- **Close-out caveat**: the Japanese profile ships tested but
  **un-exercised on real Japanese prose** — its tests are authored
  fixtures, and no Japanese-language session has yet driven a real gate
  through it. The green suite below is not field validation; the first
  Japanese session that hits a gate is the dogfood target for the next
  arc.

## [0.77.0] — 2026-08-12 — Adjudication view: conversation-language views of artifacts under adjudication

### Changed

- **New protocol SSOT**: `using-loom-code/protocols/adjudication-view.md`
  defines the shared rules for translated views of plans/briefs (document
  mode) and verdict digests — unit-1:1 with source structure, a fixed
  modality mapping table (must→必須 / should→應 / may→可 / must not→不得 /
  should not→不應), verbatim carry-through for technical nouns and enum
  tokens, provenance-tagged translator additions (`譯注`), and firing
  conditions (conversation language ≠ English; verdict mode only when
  findings ≥ 1).
- **`adjudication_split.py`** (new): splits a markdown artifact into units
  JSON — doc mode (brief H2 sections / plan `## Task N` blocks) and verdict
  mode (structured findings blocks, fence-aware, docs-variant `quote:`
  column parsing), each unit carrying extracted anchors.
- **`adjudication_lint.py`** (new): zero-token lint over units JSON with
  renditions — verbatim anchor echo (numbers, enum tokens, backticked
  terms) with digit-boundary matching, two-tier EN negation-marker check
  (hard fail on dropped negation), and modality-mapping check in warning
  mode.
- **`adjudication_render.py`** (new): renders units JSON to self-contained
  HTML — document mode produces EN/ZH side-by-side HTML (ZH rendition with
  collapsible EN original per unit); verdict mode produces a findings
  table in both markdown (for inline chat) and HTML.
- **Wiring pointers** (duty + protocol path, no copied rules) added at the
  presentation moments of `requesting-code-review` (Step 5 +
  `relay-phrasing.md`), `requesting-docs-review` (hand-to-user +
  STILL_BLOCKING stop), `brainstorming` (sign-off checkpoint), and
  `writing-plans` (kickoff briefing + post-PASS card).
- Each new script and wiring point ships a pin test
  (`test_adjudication_protocol_pins.py`, `test_adjudication_split.py`,
  `test_adjudication_split_verdict.py`, `test_adjudication_lint.py`,
  `test_adjudication_lint_language.py`, `test_adjudication_render.py`,
  `test_adjudication_render_verdict.py`,
  `test_adjudication_wiring_rcr.py`, `test_adjudication_wiring_rdr.py`,
  `test_adjudication_wiring_brainstorming.py`,
  `test_adjudication_wiring_writing_plans.py`).

## [0.76.0] — 2026-08-11 — Visualization trigger layer

### Changed

- loom-code 0.76.0: Visualization trigger layer — the brief's `## Diagrams`
  section and the new plan-level `## Task-flow diagram` slot become
  fill-or-declare (pinned N/A line); docs-reviewer's omission dimension now
  covers a missing diagram slot and an unjustified N/A.

## [0.75.0] — 2026-08-11 — review cost reduction: contract/record scope narrowing, single-round + confirmation loop, reviewer model defaults

### Changed

- **Review scope narrows from "all changed `.md`" to contract-class
  `.md` only.** `requesting-code-review` installs the classification
  SSOT (contract-class = plugin-shipped `skills/**`, `agents/*`,
  `hooks/*`, `scripts/*` `.md` files, excluding `README*`/`CHANGELOG*`
  basenames; record-class = everything else, incl. `docs/**`) at its
  routing sites, and its docs arm now
  receives contract-class files ONLY — record-class files are exempt
  from review at any mix. A branch whose changed `.md` files are ALL
  record-class runs NO docs arm; it satisfies the push gate through a
  new mechanically-validated exemption verb,
  `loom_gate_markers.py mint --review-na-record-only`, which refuses
  loudly (naming the offending paths) if any contract-class or
  non-`.md` file is present in the branch diff vs. `main`. The same
  contract-class qualifier lands in the shared reviewer-discipline
  carve-out (`scripts/_reviewer-discipline.md`, resynced to its four
  functional copies in `agents/*.md` — `spec-reviewer.md`,
  `code-quality-reviewer.md`, `docs-reviewer.md`, `code-reviewer.md`)
  and in `requesting-docs-review`'s
  scope statement, which now points at the Task 8 SSOT instead of
  restating it. **Aggregation thresholds are UNCHANGED everywhere**
  (`requesting-code-review` §Aggregation, `requesting-docs-review`'s
  cascade, `finishing-a-development-branch`'s verdict thresholds) — the
  🟡-as-debt-at-any-count relaxation considered at plan-kickoff was
  DROPPED after a history check tripped the plan's own STOP condition
  (14/14 sampled 🟡 findings load-bearing); see
  `docs/loom/audits/2026-08-11-yellow-finding-load-bearing-sample.md`
  for the evidence.
- **`subagent-driven-development`'s per-task prose substitution narrows
  the same way.** A `Review-weight: prose` task whose Files touched are
  ALL record-class `.md` now dispatches spec-reviewer only — the
  docs-reviewer substitution is N/A, recorded in the task summary as
  "code-quality slot: N/A — record-class prose"; a mixed-class prose
  task still substitutes docs-reviewer, scoped to the contract-class
  subset only.
- **`requesting-docs-review`'s convergence loop replaces the 2-round +
  qualifying-auto-delta-round cap with a single-round +
  same-reviewer delta-confirmation contract.** Round 1 is the only
  full whole-artifact review; no gating findings → done (non-gating
  findings still recorded as debt, thresholds unchanged); a gating
  verdict → fix → the SAME reviewer re-checks only the delta
  (`CONFIRMED_RESOLVED` / `STILL_BLOCKING`); `STILL_BLOCKING` after one
  fix cycle → STOP, surface to the user (never a silent third round).
  `references/convergence-contract.md` is rewritten to this contract
  end to end, and `finishing-a-development-branch`'s Step 3
  loop-mechanism language re-points to the same shape.
- **Reviewer model defaults land as `model: sonnet` frontmatter** on
  the three checklist-arm agents — `spec-reviewer.md`,
  `code-quality-reviewer.md`, `docs-reviewer.md` — while the two
  whole-branch judgment arms (`implementer.md`, `code-reviewer.md`)
  stay unset and inherit the session model; a pin test locks the
  three-have/two-don't split. `requesting-code-review` gains the M3
  mechanical upgrade rule alongside it: a branch touching any
  `agents/*.md`, or ≥10 changed contract-class `.md` files, or a
  contested 🔴 → dispatch the docs arm at `model: opus` (dispatch-time
  override); the "catch-quality-by-tier is unmeasured" honesty note
  ships verbatim. `writing-plans`' plan-document-reviewer dispatch
  gains the same `model: sonnet` default with upward override.
- **`writing-plans` misroute fix: plan-document-reviewer is a PROMPT
  FILE, never an agent-registry lookup.** §Self-review now states
  explicitly that `plan-document-reviewer-prompt.md` is dispatched via
  a generic subagent, is never looked up in an agent registry, and
  that no other reviewer agent (docs-reviewer included) may substitute
  for it; the `SUBAGENT-STOP` block's role listing is disambiguated to
  the same effect. Two fresh-context haiku cold-reader probes (one on
  this wording, one on the Task 8 classification rule) both PASS
  blind, recorded in `docs/loom/dogfood/2026-08-11-review-cost-probes.md`.
- **Codex per-subagent model mapping is documented, including the
  silent-fallback gotcha.** `codex-tools.md` names the mandatory
  gotcha: when `[features.multi_agent_v2]`'s
  `hide_spawn_agent_metadata = true` is active, Codex strips the
  model/reasoning-effort fields from the `spawn_agent` tool
  definition, so a subagent's `.codex/agents/<name>.toml` `model =`
  value is silently ignored and the subagent runs on the parent
  session's model instead — no error, no warning, toml still present
  and apparently correct. Workaround: set `hide_spawn_agent_metadata
  = false`.

## [0.74.0] — 2026-08-10 — cheap hardening batch: plan-revision self-screen + loom-init polish

### Changed

- **`writing-plans`' NEEDS_REVISION loop self-screens the revision
  delta before reviewer re-dispatch.** After applying a revision, the
  orchestrator re-checks its own delta against the mechanical checks
  before spending a reviewer round — catching self-introduced defects
  at the cheapest point (word ratchet raised 4047 → 4099 to carry the
  duty).
- **`AGENTS.md`'s managed command-surface block declares `loom_init`**
  (+ a pin test keeping the declaration from silently vanishing) — the
  scaffold verb shipped in 0.73.0 is now discoverable from the
  declared surface, not just the CHANGELOG.
- **`loom_init` warns advisory-only when the target is not the git
  repo root.** Monorepo-subdir adoption is legitimate, so a non-root
  target gets a one-line advisory instead of a refusal (the same
  advisory-vs-red split as `--stale-scan`).
- **`loom_init`'s existence test probes a tmp fixture instead of the
  live repo** — the test no longer depends on this repo's own
  `docs/loom/` state, so it cannot false-flip when the dev repo
  evolves.

## [0.73.0] — 2026-08-10 — loom-init: one verb scaffolds the queue layer into any repo

### Added

- **`scripts/loom_init.py` — the queue-layer scaffold verb.** One
  command (`python3 loom_init.py [repo-root]`, default cwd) mints
  `docs/loom/backlog/README.md` (charter instance),
  `docs/loom/DIRECTION.md` (skeleton whose `## Now` body is the
  generator's empty-queue placeholder line verbatim, so
  `--direction-check`'s whole-section diff passes from birth), and
  `docs/loom/plans/`/`docs/loom/specs/` (`.gitkeep` each — git cannot
  track an empty directory), all from templates shipped in
  `scripts/templates/`. After writing, it self-verifies against the
  live validators: the sibling `backlog_index.py` runs `--validate`
  and `--direction-check` with cwd at the target repo, both exit codes
  relayed, any nonzero → exit 1. Two refusals, each one explanatory
  line + exit 1 writing nothing: an existing `docs/loom/backlog/` (an
  adopted store) and an existing `docs/loom/DIRECTION.md` (human-owned
  themes).
- **Vintage stamps make the scaffold a repo-owned starting point.**
  Each minted file opens with
  `<!-- scaffolded by loom-init (loom-code <version>) -->` (version
  read at runtime from plugin.json; `unknown` on read failure) — a
  point-in-time copy that thereafter belongs to the target repo; no
  drift checking, ever.

### Changed

- **`brainstorming`'s Axis 0 ready check grows a one-time loom-init
  offer.** When the ready check skips because the target repo has no
  `docs/loom/backlog/` store, offer scaffolding one ONCE via the
  plugin-shipped verb, record the user's choice in the brief's
  Design-side on-ramp line, and never re-raise it (the same
  recommend-once rule as the on-ramp recommendation). The offer is a
  single plugin-shipped command — a bootstrap verb has no repo-root
  resolution tier, since its precondition is precisely the repo
  lacking the layer. When neither copy of `backlog_index.py`
  resolves, the check stays N/A as before — no offer.

## [0.72.0] — 2026-08-10 — terminal-state gates: --stale-scan verb + finishing's stage-flip duty and stale-scan relay

### Added

- **`scripts/plan_card.py --stale-scan <plans-dir>`.** A new advisory
  verb: walks every `*.md` in the directory and lists each plan whose
  tasks are ALL `done(...)` while its `Stage:` header is anything other
  than `finishing` — one `<file>: stage=<value> (all N tasks done)` line
  per candidate, or the single line `stale-scan: clean` when none. Once
  the plans directory exists it always exits 0 by design (a missing
  directory is the caller's error — exit 1): all-done at `review:round-N` is a legitimate
  transient state of a live parallel arc, and a red light here would
  teach callers to ignore the gate. Old-format plans (no `- Status:`
  lines) and pre-Stage-era plans (a Status ledger but no `Stage:`
  header) are skipped silently — the latter shape surfaced in spec
  review, where six real pre-Stage plans in the host repo would
  otherwise have degraded loudly on every scan; a plan without a stage
  cannot be stage-stale.

### Changed

- **`finishing-a-development-branch`'s close-out sub-checks table gains
  two rows.** (1) *Stage-flip duty*: when the branch carries a plan with
  progress headers, run `plan_card.py <plan> --set-stage "finishing"`
  BEFORE the close-out commit and stage the flipped plan into that same
  commit — the terminal state ships with the close-out, never as a
  follow-up chore. (2) *Stale-scan relay*: every close-out where the
  repo has `docs/loom/plans/` also runs `--stale-scan docs/loom/plans`
  and relays its stdout verbatim and loudly — a candidate from an
  already-merged arc gets the same flip on the spot; a candidate from a
  live parallel arc is named and passed through. Both rows resolve the
  script repo-root-first with the plugin-shipped copy as fallback, in
  the same wording as the existing 0.71.0 rows.

### Added (repo level)

- **The post-merge squash-body workflow now comments on the PR when the
  squash wipes the memory trailers.** `.github/workflows/
  memory-verify-merged.yml` catches `--verify-merged HEAD` exit 4, posts
  the loss + the `gh pr merge --squash --body-file` prescription as a PR
  comment (via the squash title's `(#N)`), then still fails red. This is
  a monkey-skills repo artifact, not plugin content — recorded with this
  version because its pin test (`scripts/test_postmerge_workflow_pin.py`)
  rides the same CI lane as this release's other pins.

## [0.71.0] — 2026-08-10 — progress tooling ships in the plugin: plan_card.py + backlog_index.py with repo-root-first resolution

### Added

- **`plan_card.py` and `backlog_index.py` ship in `loom-code/scripts/`.**
  The two progress-tooling scripts (and their test files) moved from the
  host repo's root `scripts/` into the plugin, so any repo with loom-code
  installed gets them via `plugin update` — previously they existed only
  in the monkey-skills repo and every external repo silently degraded to
  the inline fallback forever. The two SCRIPTS' old repo-root paths
  remain as exec shims (argv and exit code passed through), so existing
  repo-root invocations keep working unchanged; the test files moved
  without shims.

### Changed

- **10 skill call sites resolve the scripts repo-root-first, plugin
  second.** `subagent-driven-development`, `writing-plans`,
  `requesting-code-review`, `brainstorming`, and
  `finishing-a-development-branch` now teach a two-step resolution
  cascade at each `plan_card.py`/`backlog_index.py` call site: use
  `scripts/<name>.py` when it exists at the repo root, otherwise fall
  back to `"${CLAUDE_PLUGIN_ROOT}/scripts/<name>.py"` (the
  plugin-shipped copy; the placeholder is substituted at load time in
  rendered skill bodies).
- **`finishing-a-development-branch`'s "ships in no plugin" reason is
  rewritten.** The backlog-close N/A message survives, but its reason no
  longer claims `backlog_index.py` ships in no plugin (falsified by this
  release) — the absent-script case now means the plugin is not
  installed or the cache copy is missing.
- **`writing-plans/references/plan-format.md` describes the cascade in
  prose.** The ledger section's "when `scripts/plan_card.py` exists at
  the repo root" wording now states the repo-root-first,
  plugin-copy-second resolution — in prose only, since `Read` does not
  expand `${CLAUDE_PLUGIN_ROOT}` literals in reference files.

## [0.70.0] — 2026-08-08 — progress-display hardening: ledger actions print the card, --set-stage, host todo mirror

### Added

- **`scripts/plan_card.py --set-stage "<text>"`.** A new ledger action
  alongside `--set-status`: replaces the `Stage:` header's value,
  refuses (nonzero exit, file byte-untouched) when the plan has no
  `Stage:` header or the new value is empty/whitespace-only, and
  otherwise accepts free-text (stage vocabulary evolves — no enum
  validation). `plan_card.py` is a repo-root script that ships in no
  plugin; the skills below TEACH callers to invoke it.

### Changed

- **`plan_card.py`'s ledger actions print the card themselves.** After
  a successful `--set-status` or `--set-stage` flip, the script prints
  `old:`/`new:` followed by a blank line and the full rendered card —
  the same `build_card` output the plain-render path produces, not a
  second renderer. This runs AFTER the file write; if `build_card`
  raises on the (already-flipped) plan — e.g. no `Goal:` header — the
  action still exits 0, printing `plan_card: card unavailable —
  <reason>` in place of the card, so a valid flip is never reported as
  a failure.
- **`subagent-driven-development`'s Delivery form rebinds the
  card-relay duty to the mechanical ledger act.** Any turn that runs
  `--set-status`/`--set-stage` MUST relay the card the script just
  printed, in the live conversation language, per family-relay's
  §(a2) frame; the script-absent inline fallback (four fields:
  goal, task table, stage, next) and the "never compose from memory"
  rule are unchanged. This kills the measured under-fire class the
  arc set out to close: a prose-render duty invoked on judgment
  ("remember to show the card") drifted or was skipped under load;
  the duty is now bound to a mechanical act that already produced the
  card, not to a recollection.
- **`subagent-driven-development` grows a host todo mirror.** When the
  host provides built-in task tools (TaskCreate/TaskUpdate), SDD
  mirrors the plan's tasks into the todo list on plan intake and
  updates each mirrored task's status in the same turn as its ledger
  flip. The mirror is a one-way display projection — the plan file's
  Status ledger stays the sole source of truth, the todo list is
  never read back — and hosts without task tools skip the mirror
  silently (Codex-safe).
- **`requesting-code-review`'s per-round stage flip goes through
  `--set-stage`.** At the start of each review round (round 1
  included), the orchestrator runs `python3 scripts/plan_card.py
  <plan-path> --set-stage "review:round-N"`, relays the card the
  script prints, and commits the flip with that round's verdict or
  fixes; hand-edit is the fallback only when the script is absent.
  (Dropped alongside the Delivery-form rebind: SDD's separate "update
  the `Stage:` header in the same commit as that wave's ledger
  writes" sentence — SDD no longer restates it; the Stage header's
  commit duty lives in plan-format.md's schema line ("committed with
  the nearest ledger or close-out commit"), with this bullet's rcr
  rule specifying it for review rounds.)

## [0.69.0] — 2026-08-08 — the direction layer: DIRECTION.md, Bet, and two conditional station reads

### Added

- **`DIRECTION.md` convention.** A per-repo roadmap artifact
  (`docs/loom/DIRECTION.md`) with a `## Now` section that is
  GENERATED from `COMMITTED-NEXT` backlog entry files by
  `scripts/backlog_index.py --direction-write` — never hand-edited —
  and read as a PARALLEL ACTIVE SET, not a serial queue (one entry
  typically maps to one worktree/lane; the ≤5 cap is parallel-steering
  capacity, mirroring the backlog store's own `COMMITTED-NEXT` cap).
  `## Next` and `## Later` stay human-written themes. No dates
  anywhere in the file — the generated `## Now` body's entry-name
  identifiers are the one explicit exemption — enforced as three
  independent checks in `backlog_index.py`'s flagless validate mode
  (mirroring `check_loom_memory_integrity.py`'s trio shape): `## Now`
  content matches the `COMMITTED-NEXT` entry files; `## Now`/`## Next`/
  `## Later` headings present; and no date-like token (`20\d\d[-/年.]` or
  `Q[1-4]`) anywhere outside the generated `## Now` body — date tokens
  inside a backlog-entry filename reference (`YYYY-MM-DD-slug.md`) are
  exempt: identifiers, not schedule promises.
- **`--direction-write <path>` / `--direction-check <path>`** land in
  `scripts/backlog_index.py` as the DIRECTION.md counterparts of
  `--write`/`--check`: `--direction-write` regenerates `## Now` from
  the store's `COMMITTED-NEXT` entries (empty queue → the file's own
  "queue empty — bet at the next close-out" line, never a blank
  section); `--direction-check` is self-confirmation only — it
  re-runs the generator in memory and diffs it against the committed
  file, exit 1 on drift or a missing file. It does NOT run the three
  validate-mode checks above; CI needs the flagless validate mode, not
  `--direction-check`, to catch a stray date or a missing heading.
- **The backlog charter's fourth verb, Bet (promote).** Promoting a
  backlog entry into `COMMITTED-NEXT` is **user-only** — agents never
  promote. Triggered by `finishing-a-development-branch`'s close-out
  when that close-out flips a backlog entry, `COMMITTED-NEXT` is empty
  after the flip, and the repo has `docs/loom/DIRECTION.md`, or
  manually at any time. Candidates list
  **same-lane first** (when the just-closed arc belongs to a theme,
  that theme's next arc leads the list), then the ready query's
  `OPEN` output.
- **Roadmap entries — a named pattern, not a new file type.** A
  roadmap entry is an ordinary backlog entry whose body is an ordered
  arc list with dependency notes, serving one DIRECTION theme;
  `docs/loom/DIRECTION.md`'s `## Next` lines may point at one by
  filename (its date prefix is a file identifier, exempt from the
  no-dates rule). As each arc ships, its evidence line accumulates in the
  entry's body rather than opening a new entry per arc.

### Changed

- **`brainstorming`'s Axis 0** grows a DIRECTION.md read, independent
  of the Backlog ready check's store condition: when the target repo
  has `docs/loom/DIRECTION.md` — with or without a backlog store —
  Axis 0 reads it and surfaces `## Now` and `## Next` alongside the
  ready queue. No file → skip silently, same posture as the no-store
  case. The two conditions are deliberately decoupled (a repo can
  carry the roadmap file without the backlog store, or vice versa) so
  the read fires on DIRECTION.md's presence alone.
- **`finishing-a-development-branch`'s Backlog-close row** grows a
  betting duty that needs BOTH artifacts: after a shipped-or-superseded
  entry closes, when the repo also has `docs/loom/DIRECTION.md`, the
  row runs `--direction-write` and stages the refreshed file into the
  same close-out commit; if `COMMITTED-NEXT` is then EMPTY, it surfaces
  the same-lane-first betting prompt to the user — the user promotes
  (edits `status:` to `COMMITTED-NEXT`) or declines, never a silent
  agent default. On promote, the row re-runs both `--write` and
  `--direction-write` and re-stages `BACKLOG.md` + `DIRECTION.md`
  before the close-out commit lands, so a same-turn promotion never
  ships behind a stale `## Now`. No `docs/loom/DIRECTION.md` in the
  repo → skip the betting duty silently, the same opt-in posture as
  the store-absent case.
- **Five `ROADMAP.md` tombstones** (loom-code, philosophers-toolkit,
  systems-thinking-toolkit, investing-toolkit, legal-toolkit): each
  file gets a one-line "superseded" banner PREPENDED at line 2,
  pointing to `docs/loom/DIRECTION.md`; the rest of the file is kept
  in full, unchanged, as a design-era artifact — no content is
  deleted or replaced.
- **The whole convention is conditional and portable by design.**
  Every new read or write is gated on the target file's presence,
  defaults to a silent skip when absent, and is opt-in per repo — a
  repo can adopt `DIRECTION.md` without a backlog store, or run the
  backlog store without ever creating `DIRECTION.md`.

## [0.68.0] — 2026-08-07 — finishing's five ONCE-bullets collapse into one close-out table

### Changed

- **`finishing-a-development-branch`'s five ONCE-per-branch Step-8
  bullets collapse into one close-out sub-checks table.** The five
  bullets — Living-spec index regen / Archive-on-close / Memory-timing
  check / Memory-store integrity / Backlog-close check — are replaced
  in place (not extracted to a reference) by one lead-in sentence
  carrying the shared "orchestrator-only, ONCE per branch" scope once,
  plus one table (columns: Check / When it fires / Action / On failure
  or N/A) with one row per check in the same order. Every command
  invocation, every quoted N/A string, and every pin-guarded fallback
  phrase lands verbatim in a cell; a few non-pinned fallback sentences
  are condensed with meaning intact ("late is still better than never"
  → "late beats never"), and the deletions cover the per-bullet
  scaffolding repetitions — the ×5 scope restatements, the
  "same shape as its Step 8 siblings" tails, the per-bullet
  restatements of the shared concurrency rationale — plus some
  explanatory rationale prose (the memory-store checker's
  invariant-break enumeration, which the checker itself prints at
  failure time; the "costs a diagnosis round" CI consequence) whose
  operative rules stay in the cells (−401 w,
  SKILL.md 4,402 → 4,001). Pin tests
  (`test_finishing_archive_step.py`, `test_finishing_backlog_close.py`,
  `test_finishing_memory_store_integrity.py`) re-anchor their
  window-extraction anchors from bullet windows to table rows —
  pinned phrases untouched, each adjusted test run RED-first against a
  probe copy missing its target phrase. This is the arc-4 deferral
  LANDING: the A1 collapse that 0.67.0's Deferred entry recorded
  (blocked then by PR #674's in-flight edits to the same file) now
  ships.

## [0.67.0] — 2026-08-07 — prose slims: convergence contract extracted, wrong-bind downgraded

### Changed

- **`requesting-docs-review`'s convergence contract moves to a
  reference.** SKILL.md's four binding Directives block (the bounded
  cap / once-per-branch / auto-third-round / delta-scoped / round-N
  handoff / oscillation rules) moves verbatim to a new
  `references/convergence-contract.md`, leaving an imperative pointer
  ("Read references/convergence-contract.md before running any round
  — the four directives there are binding") plus a compact
  per-directive one-line summary inline. Every pin that guarded a
  phrase from the moved block was re-anchored to its new carrier
  (the reference file, or the surviving inline summary) in
  `test_requesting_docs_review_skill.py` — no rule semantics changed,
  only location.
- **`writing-plans`'s wrong-bind reversal paragraph downgrades to one
  line.** The unauthenticated-hypothesis protocol paragraph is
  replaced by: "A confirmed wrong-bind incident is surfaced
  immediately and downgrades layer (i) to confirm-before-use —
  restore the full protocol from git history." The surfacing duty
  ("is surfaced immediately and") is
  kept — the plan's own quality review caught that dropping it would
  be a real semantic loss, not just a length cut. Pins in
  `test_writing_plans_change_binding.py` verified to survive
  unchanged.

### Deferred

- **A1 (finishing's five ONCE-bullets collapse) is deferred to a
  follow-up brief after PR #674 merges** — its target file is
  arc-3-modified by that in-flight PR, so folding it into this arc
  would race a live merge. Recorded here per the brief's
  continuation-pressure split clause; not shipped in 0.67.0.

## [0.66.1] — 2026-08-07 — memory-store remediation flips to the regen command

### Changed

- **`finishing-a-development-branch/SKILL.md`'s memory-store integrity
  bullet (Step 8)**: the on-nonzero remediation now names
  `python3 scripts/check_loom_memory_integrity.py --write` (regenerate
  the `## Index` section) instead of the prior "fix the store"
  prose, and the quoted `§Index` invariant sentence now states the
  generated-index reality — the byte-identical invariant survives
  unchanged, but the index line is generated from frontmatter rather
  than hand-copied. Part of loom arc 3 (memory index generation, D1):
  the store's own validator gained `--write`/`--check` in this arc,
  and this bullet is one of the hand-append teaching surfaces that
  flips alongside it.
  `scripts/test_finishing_memory_store_integrity.py`'s
  byte-identical-wording pin is rewritten to match.

## [0.66.0] — 2026-08-07 — a deletion-first dimension on both code reviewers

### Added

- **`deletion-first` dimension on both code reviewers.** Every NEW
  abstraction, config, flag, or extension point in scope must justify
  itself: ≥2 concrete users now, an explicit request, or a visible
  motivation in the task text. A finding REQUIRES naming a smaller
  shape that does the same job — no finding without a concrete
  simpler alternative; well-motivated complexity passes.
  `code-quality-reviewer.md` scores it per-task (8 dimensions, was 7)
  as D8; `code-reviewer.md` scores it whole-branch (11 dimensions, was
  10) as D10, with the operational branch-scope check that D8
  structurally cannot run: enumerate each NEW abstraction the branch
  diff introduces, count its consumers across the **whole** branch
  diff (not per task), and flag an abstraction whose promised second
  consumer never landed — the anti-over-correction guard that catches
  speculative machinery which per-task review excused task-by-task
  but is cumulative branch-wide. `code-reviewer.md:10`'s pre-existing
  stale "7-dimension scores" phrase is fixed alongside its own
  dimension-count bump.
- **`rubrics/arch-gate.md` gains an own-heading Deletion-First Scoring
  section**, both in the canonical copy
  (`domain-teams/skills/code-team/rubrics/arch-gate.md`) and the
  distribute-generated loom-code copy. The YAGNI/Speculative-Generality
  severity rows (speculative-future-problem, 3x-more-complex,
  over-abstraction, unnecessary-extension-points) moved out of the
  architecture scoring section into this section, so the defect class
  is scored exactly once instead of duplicated across two dimensions.
- **`scripts/test_deletion_first_dimension_pin.py`** locks the two
  hand-authored dimension copies in lockstep: the pinned anchor
  tokens ("deletion-first", "smaller shape", "≥2 concrete users") and
  the `deletion-first:` enum line must appear in both agent files, with
  a mutation-catch test on the non-baseline copy.
- **`requesting-code-review/SKILL.md`'s `dimension_scores:` example
  block** completes its enum: adds both `deletion-first:` and the
  already-missing `deliberate-simplification:` line.
- **`docs/loom/references/complexity-prune-runbook.md`** (repo-level,
  not a skill): the E3 complexity-prune runbook — when to run
  (human-invoked, felt growth or ~quarterly), the four-arm read-only
  audit recipe (core-chain / support-surface / siblings / glue),
  load-bearing do-not-touch discipline, proposal-critique triage
  (KEEP/DEFER/DROP), and outputs into `docs/loom/audits/` +
  PARKED/OPEN backlog entries. Proposal-only, stated loudly.

### Fixed

- **`scripts/test_brief_clause_lockstep.py`'s
  `test_check_catches_a_perturbed_router`** now perturbs
  `ROUTER_FILES[1]` instead of `ROUTER_FILES[0]` (the baseline), so
  the naming assertion can actually fail on misattribution — an
  arc-1 round-3 reviewer finding, one-word fix, ride-along in this
  release.

## [0.65.2] — 2026-08-07 — session-start header names its rule-sync guard

### Changed

- **Session-start header comment now names
  `scripts/test_router_card_rule_tokens.py`** as the rule-sync guard.
  The manual "edit BOTH" duty itself is unchanged — what was replaced is
  the "(kept out of verify-drift.py scope for now)" parenthetical; that
  duty is now backed by the token-presence guard instead of standing
  unenforced.

### Added (repo level)

- Three repo-root drift guards ride this release: a state-anchor
  carrier inventory, a brief-before-asking clause lockstep check, and
  a rule-token presence check.
- `loom-code-ci` trigger wiring extended to sibling-plugin files, so
  these guards actually run on the PRs that touch them.

## [0.65.1] — 2026-08-07 — codex storefront description trimmed

### Changed

- **`.codex-plugin/plugin.json` `interface.longDescription`**: cut from
  990 chars to 547 (family storefront band across the 27 codex
  manifests: 317-683). Dropped the full skill enumeration (which had
  drifted: it said "12 skills total" while `skills/` holds 13), the
  eight-entry citation list (kept the anchor authors), and the
  version-history line; kept the stage flow, primary-source grounding,
  coexistence notes, and the `LOOM_CODE_MODE=off` escape hatch — now
  stated at its true width (review round-2 fix: the flag disables the
  git guard too, `hooks/git-guard.py`, not only the router card).

## [0.65.0] — 2026-08-07 — a plan can say it waits on the user

### Added

- **Stage enum gains `blocked:user-decision`.** The plan Stage grammar
  in writing-plans SKILL.md and `references/plan-format.md` gains a
  value for a plan halted on a decision only the user can make.
  plan-format.md carries the when-to-set duty prose: set it when
  execution stops pending a user decision, flip it back when the
  decision lands. Pinned by
  `scripts/test_plan_format_progress_fields.py`.
- **requesting-code-review gains the review-round Stage-flip duty.**
  A dedicated paragraph atop §Process: entering a review round flips
  the plan's Stage to review, so the ledger reflects where the branch
  actually is. Pinned by the new
  `scripts/test_review_stage_flip_duty.py`.

### Noted

- **Docs-arm rider deliberately skipped.** The matching Stage-flip
  duty sentence for requesting-docs-review was cap-blown:
  its SKILL.md sits at 4427 words against the 4430-word ceiling pinned by
  `scripts/test_rdr_extraction_pointers.py::test_word_ceiling` (the
  31-word duty sentence would land it at 4458), and
  the brief's pre-recorded rule governs (cap blown → skip the rider).
  Recorded here so a future ceiling raise is a deliberate act per
  that test's own docstring, not a silent side effect.

## [0.64.0] — 2026-08-06 — dispatch packets cite their sources

### Added

- **SDD gains §Dispatch-packet context — four rules for what rides a
  dispatch packet.** Site inventories and exact target strings are
  anchored by verbatim string or stable heading, never by line number
  alone — line numbers rot within a single branch. Every fact in a
  packet names its source inline (the file read or the command run);
  a statement without a named source is a guess and must be labeled
  as one. The provenance marker is deliberately open-form — a file or
  command named inline. It does not govern plan-format
  §Reuse-adequacy blocks, whose closed three-marker vocabulary stays
  authoritative there. When ≥3 downstream dispatches will consume the
  same map, a locate arm is dispatched first and its cost amortized
  across them; below that threshold, knowledge already in hand is
  used. A map serving many workers or exceeding ~10 lines may live in
  a file the locate arm writes, with packets carrying only the path.
  Reviewer packets carry claims-to-verify, never
  conclusions-to-adopt — worker packets optimize for trust, reviewer
  packets for independence. The section lives in
  `subagent-driven-development/references/dispatch-hygiene-notes.md`
  with a body pointer routing to it.
- **implementer role-contract rule 13 — scoped inner-loop test runs.**
  During the RED→GREEN inner loop the implementer runs the touched
  test file(s) only. The full resolved package suite runs exactly
  once, after the last edit and before the commit. That final full
  run IS the per-task package-level gate —
  `verification-before-completion` is unchanged, and only redundant
  intermediate full runs are eliminated.

### Changed

- **plan-format gains lane-usage authoring guidance for
  `Review-weight`.** When a task's Description already names an
  exact-spec target per Check 16's eligibility, the plan author
  declares `Review-weight: mechanical`; when every file in `Files
  touched` is `.md` authored prose, `Review-weight: prose` is
  considered. The guidance is non-gating — Check 16 stays the gate.
  An eligible task left undeclared costs a full reviewer triad for
  zero marginal defect yield.

## [0.63.0] — 2026-08-06 — the ledger gets its own pen

### Added

- **plan_card.py writes the ledger deterministically.**
  `--set-status "T<N>=<status>"` rewrites a task's `- Status:` line in
  place and prints the old line then the new line, leaving every other
  byte of the plan untouched. The writer's status grammar is exactly
  the schema's four kinds — `pending` | `claimed(@<agent>)` |
  `done(<sha>)` | `blocked` — parenthetical REQUIRED for claimed/done,
  FORBIDDEN for pending/blocked. It refuses loudly (exit 1, file
  untouched) on an unknown task, a malformed status, a missing
  `- Status:` line, or duplicate `- Status:` lines — the 0.62.0
  duplicate-field incident class becomes a detected refusal instead of
  a survivable ambiguity; the writer never repairs, never picks one.
- **plan_card.py rejects inline `Steps:` declarations loudly.** A
  `Steps:` line with content after the colon is an unrenderable plan
  (exit 1 with a pointed message) — the bare `Steps:` line followed by
  indented numbered titles is the only accepted form.

### Changed

- **SDD flips the ledger through the writer.**
  subagent-driven-development's Progress-ledger sentence now directs
  every ledger flip through `plan_card.py --set-status` when the
  script exists at the repo root, hand-editing only when it is absent.
  The SKILL.md word ceiling rises 3974 → 4015 as a deliberate
  banked-headroom act for this duty sentence.
- **plan-format names `Dependencies` the ordering authority.**
  `Independent: true` governs concurrency only among tasks at the same
  dependency level, never against a declared dependency. The
  inline-`Steps:` rejection is documented beside the field it guards.
- **environment-gotchas gains §S3 — starting a new arc branch.** The
  repo bash-guard (third hook in the dcg → safety-net → bash-guard
  chain) is operation-anchored, not phrase-anchored: only
  `git push`/`git merge` commands naming main/master are blocked, so a
  plain `git checkout -b <name> origin/main` is NOT blocked (probed
  2026-08-06) — it just sets upstream tracking to `origin/main`. The
  recipe is still `git checkout -b <name> <main-tip-sha>` with the sha
  resolved from origin/main after a fetch, which avoids that tracking
  and gives the freshness check an explicit, pinned sha to verify
  against.

## [0.62.0] — 2026-08-06 — the cap runs its own last mile

### Changed

- **Docs review runs one bounded auto-third round on its own.**
  requesting-docs-review's convergence cap becomes 2 rounds + one
  mechanically-conditioned auto-delta round: a round-2 NEEDS_REVISION
  whose verdict shows zero surviving prior findings, zero new 🔴, and
  at most 2 new 🟡 auto-runs a single delta-scoped round 3, once per
  branch, reported in the terminal rollup. The conditions are
  count/verdict-shape only — no judgment prose a weak model could
  self-certify past. Any other shape still STOPs and surfaces; a
  round-3 verdict short of PASS/PASS_WITH_NOTES hard-stops, and round
  4 never runs without explicit user authorization. The rdr word
  ceiling rises 4130 → 4430 across two deliberate banked-headroom acts
  in this line: 4370 for the new directive text, then 4430 for the
  docs-review round-1 fix round's condition-(c) fail-closed default
  and frontmatter anchor.
- **Fix dispatches carry the placement guard.** agents/implementer.md
  role-contract rule 12: when a fix task edits prose contracts, new
  material goes in its own sentence or inside the placeholder it
  governs — never spliced into an existing sentence that pins or
  enumerations depend on (incident source: memory entry
  splicing-into-a-pinned-sentence-creates-false-readings).
- **Finishing follows the new cap and reads before it runs.** The
  Step-3 docs-arm cap-STOP bullet routes on rdr's bounded contract by
  pointer, surfacing only the shapes rdr still stops on; Step 4 states
  the placement rule when applying review findings to prose contracts;
  the conductor Reads the CURRENT SKILL.md from the installed plugin
  before executing — never running the flow from memory or a compacted
  summary.
- **Neighbor cap mentions swept to the new semantics.**
  requesting-code-review's SKILL.md and agents/docs-reviewer.md now
  read "bounded cap (2 rounds + one conditional auto-delta round)" in
  place of the old 2-round wording.

## [0.61.0] — 2026-08-06 — the card becomes a roadmap

### Added

- **Progress cards show execution order.** plan_card.py derives
  topological steps from `Dependencies:` and renders A-layout
  separators with needs-lists; opt-in `Steps:` titles and
  default-emitted per-task `Gloss:` lines (both authored at plan time
  in the user's conversation language — the gloss states effect and
  goal relation, never a name restatement); `--detail T<N>` prints one
  task's curated fields on demand. The frame contract (family-relay §(a2)) now
  requires stop-reason openings on blocked rows and bans
  pipeline-station narration. Designed interactively with the user;
  markdown-table output rejected for cross-platform stability.

## [0.60.0] — 2026-08-06 — the plan becomes the progress surface

### Added

- **Plans carry Goal/Stage headers and a default-on Status ledger.**
  writing-plans emits `Status: pending` per task from birth; the
  orchestrator updates `Stage:` at transitions. Old plans without the
  fields behave as before.
- **Progress cards at defined moments, rendered by script.**
  `scripts/plan_card.py` projects the plan file into a fixed-field
  card (goal / task table / stage / next; exit 1 on missing fields).
  writing-plans relays it at plan PASS, SDD at every wave completion
  and stage transition, finishing at entry and on every gate STOP —
  fill-from-file by construction (the industry recitation pattern:
  the card entering recent context re-anchors the orchestrator on the
  goal), advisory-tier, no hook dependency, Codex-compatible. The SDD
  and writing-plans pin ceilings rise deliberately to admit the duty
  paragraphs (the banked-headroom contract honored, not bypassed).

## [0.59.0] — 2026-08-06 — the backlog grows verbs

### Added

- **The backlog becomes readable and closable, not just writable.**
  Measured: 90 entries filed in five weeks, zero ever archived
  (archive/ absent, git history has zero deletions), no flow ever read
  the store. Three verbs close the loop, following the
  industry pattern (ready-query + close-in-the-work-loop):
  `backlog_index.py --ready` prints the COMMITTED-NEXT queue + OPEN
  candidates with their start conditions; brainstorming Axis 0 runs
  the ready check at arc kickoff (N/A-silent without a store or the
  repo-root script);
  finishing Step 8 flips shipped/superseded entries in the close-out
  commit and Step 13 ends its report naming the queue's top. The
  inventory was swept once against the 0.49.0-0.58.0 shipped record —
  conservative flips only, each carrying its evidence line.

## [0.58.0] — 2026-08-05 — authorization arrives with the request

### Changed

- **A request that names a publish endpoint is a continuous-mode
  opt-in.** The router and doctrine recognize "finish this branch" /
  "ship it" / "開 PR" as the explicit opt-in continuous mode always
  required — judged once at kickoff, recorded in the plan header,
  reversible mid-arc with 「一站一站來」. Measured basis: 6-project
  pump-phrase mining, PR/review-context stops ≈10:1 over
  limit-recovery stops.
- **Stations stop re-asking for what the request already authorized.**
  finishing Step 11's `Open a PR? (y/N)` is deleted (every trigger
  names the endpoint; the ambiguous "done" row confirms at entry);
  requesting-code-review's push-trigger PASS re-ask and
  PASS_WITH_NOTES push-anyway ask are replaced by loud reports
  carrying findings; SDD gate ① states the confirm is asked once.
  Merge, deploy, delete, and paid runs still always confirm; hard
  gates (NEEDS_REVISION, privacy BLOCK, one-way doors, UI acceptance)
  unchanged.
- **Gate ①'s three-way triage is marked the cross-skill SSOT** for
  ask-vs-resolve decisions; sibling ask-moments point at it by stable
  heading text instead of restating fragments.

## [0.57.0] — 2026-08-05 — the privacy gate's files get their full addresses

### Fixed

- **Finishing Step 7 names the privacy gate's components by full
  cross-plugin path** — `dev-workflow/skills/git-memory/scripts/privacy-scan.py`
  (with its `--text-file` flag) and
  `dev-workflow/skills/git-memory/protocols/privacy-judge-spec.md` —
  instead of bare basenames. The gate's files live in the dev-workflow
  plugin, so a pathless mention sent a judge dispatch hunting in the
  wrong folder (live: `references/` guessed for a file in
  `protocols/`). Pin test extended RED-first.

## [0.56.0] — 2026-08-05 — the orchestrator's tree is nobody else's checkout

### Added

- **Worktree dispatch guidance forbids touching the orchestrator's
  checkout.** A fourth bullet in dispatch-hygiene's worktree section:
  never `git checkout` / `git switch` in the orchestrator's main
  working tree — the dispatch packet's absolute paths reach it, and a
  reviewer arm detached it mid-arc (the 0.55.0 close-out commit landed
  on a detached HEAD). Read via `git show`, execute in your own
  worktree.
- **Finishing gains a mechanical attached-HEAD gate.** Step 8 now
  requires `git symbolic-ref -q HEAD` to resolve to the branch being
  finished before the close-out commit — the backstop that turns the
  prose rule's failure mode from a silent detached commit into a loud
  STOP. Both surfaces pin-tested.

## [0.55.0] — 2026-08-05 — three more skill contracts shed their commentary

### Changed

- **The extraction batch lands on the remaining ceiling-bound files.**
  `writing-plans/SKILL.md` and `subagent-driven-development/SKILL.md`
  drop under 3900 words (from 4496 and 4482) — cross-skill maps, red
  flags, plan-ledger bookkeeping, command-surface accretion, and
  environment hygiene move whole behind pointers, maintainer evidence
  to author-facing files. `requesting-docs-review/SKILL.md` takes the
  honest safe tier only (to about 4100 from 4490): its pin saturation
  makes deeper extraction a wording-drift risk, so citation tails and
  measurement archaeology moved while every rule sentence stayed
  byte-identical through the extraction (a follow-up review fix later
  added a provenance parenthetical to one sentence). Pre-existing pin
  tests untouched by the extraction and green; three new pointer-pin
  tests guard the moved surfaces.

## [0.54.0] — 2026-08-05 — the review contract sheds its commentary, not its rules

### Changed

- **`requesting-code-review/SKILL.md` drops from 4498 to under 3900
  words with zero rule changes** — the extraction pilot for the three
  ceiling-bound skill files. Four zero-pin sections moved whole behind
  pointers (the SDD-scope comparison, the cross-skill map, the
  push-trigger rationalization table, the red-flags table — the last
  keeping a one-line inline refusal distillation, probe-gated), and
  maintainer-facing evidence (the panel exit clause, G4 measurement
  citations) moved to an author-facing `references/design-evidence.md`
  that runtime agents are told not to load, and a version-archaeology
  tag was deleted outright. No prose pin was adapted: the eight
  pre-existing pin-test files are untouched by the extraction (the
  shipping-version pin file changed only its version strings for this
  bump) and all green; a new pointer-pin test guards the refactor's own
  surface.

## [0.53.0] — 2026-08-05 — reviewers may verify what they judge

### Changed

- **The four reviewer contracts drop the test-running prohibition for
  an evidence-grade permission.** Born as an economy default (v0.7.0)
  and patched into honesty rather than re-examined (R3, PR #465), the
  prohibition made verdict quality packet-dependent: reviewers who
  obeyed dispatch packets caught a red tip and mutation-proved a
  coverage gap; reviewers who obeyed the contract refused to run and
  downgraded. Contracts now permit READ-ONLY test runs as verdict
  evidence (mutation/RED probes on extracted copies or isolated
  worktrees only, zero residual diff verified; docs-reviewer gets the
  narrow read-context form), R3 now attaches its honest-downgrade duty
  to any evidence not independently confirmed — whether a check could
  not run or simply was not run, each contract gains a purpose
  anchor (evidence-grade verdicts: reading first, tools corroborate),
  and the input contracts codify the attention-list rule — a packet's
  `Scrutinize:` list only adds focus, never narrows coverage.

## [0.52.0] — 2026-08-04 — the mechanical lane runs the suite, and worktree reviewers get told where they are

### Added

- **Mechanical self-check part 3: suite green.** `Review-weight:
  mechanical` skipped both reviewers and checked only content + scope,
  so nothing between a task's commit and the whole-branch review ran
  the package suite — the 0.51.0 bump shipped a red tip that only the
  panel caught (the shipping-version pin test lived in a file no task
  touched). The self-check now also runs the resolved package test
  command after the commit; any failure falls back to the full triad.
- **`dispatch-hygiene-notes.md` §Worktree-isolated reviewer dispatch.**
  A worktree dispatch can land detached at the default-branch tip when
  the orchestrator's tree holds the branch; the new section tells
  packet authors to route reviewers through `git show`, to name known
  environmental test failures once instead of letting every arm
  re-prove them, and to stamp `standards_version` from the reviewed
  branch's manifest, not the worktree's.

## [0.51.0] — 2026-08-04 — the stale-base remedy stops prescribing a conflicting rebase

### Fixed

- **The stale-base refusal's rebase remedy now prints an old-base that is
  safe to follow verbatim.** `review_scope.py` previously filled the
  remedy's old-base with the merge-base — textbook-correct, but in this
  squash-merge repo a branch cut from a previous arc's merged-but-squashed
  local tip carries already-merged foreign commits between the merge-base
  and its own work, and replaying them conflicts (observed live on the
  0.50.0 fix arc; backlog entry
  `2026-08-04-review-scope-stale-base-remedy-wrong-old-base`). The remedy
  now prefers the branch's reflog creation sha when it is a
  descendant-or-equal of the merge-base and an ancestor of HEAD; otherwise
  it falls back to the merge-base and prints a verifiable-action caveat
  line (abort + substitute the last-line sha of `git reflog show
  <branch>`). The `AGENTS.md` mirror follows.

### Added

- **The plan-document-reviewer's output contract now obliges a per-check
  full-task sweep** — a check that failed anywhere must be re-scanned
  against every task before the verdict returns (one sentence in §Verdict
  mapping; closes the round-costing partial sweep observed on the 0.50.0
  fix arc).
- **`requesting-code-review`'s panel step points at SDD's capacity-error
  recovery** (`dispatch-hygiene-notes.md` §Capacity-error recovery), paid
  for inside the CHK-SKL-010 word cap by trimming an unpinned version tag.

## [0.50.0] — 2026-08-04 — adjudicated fixes for the ten findings the 0.49.0 review left open

### Fixed

- **The prior-findings carrier now runs every round after round 1**, not only
  round 2. The round-2-only wording in both contract files made `resurfaced`
  unreachable past round 2 and left Directive 3's oscillation stop
  undischargeable; the authorized verification round now receives the
  surviving findings it verifies, and a fix-verified finding is retained one
  extra round so `resurfaced` has a chance to fire.
- **A prior finding is restated as a one-line scalar**, not the original
  `- severity:` block — the verbatim-block wording fed the ledger's own
  finding regex, so a restated finding could land in the origin ledger a
  second time as if it were new.
- **The ledger-recording contract now states invocation semantics, not mint
  semantics**, at all three copies (`requesting-docs-review/SKILL.md`
  Directive 2, `loom_gate_markers.py`'s module docstring, and
  `requesting-code-review/references/gate-markers-spec.md`) plus the backlog
  entry that first named the gap: the ledger appends on every `review-pass`
  invocation, including refuse paths, so it is unbiased only when every round
  invokes it — rounds that never invoke (mixed-branch docs rounds, failing
  rounds nobody minted) append nothing and the sample skews.
- **Round accounting is now stated as session-scoped, not continuous.** The
  already-reviewed-branch bullet claimed "round accounting continues, it
  does not reset"; nothing restores the count across a session boundary, so
  the 2-round cap in fact guards each session independently — weaker than
  the retracted claim
  (`docs/loom/backlog/2026-08-04-a-delta-scoped-round-cannot-resume-across-a-session.md`,
  now covering both the sha and the round-count carrier gap).
- **`out_of_scope` is no longer claimed "deferred on the record."** Nothing
  persists it; the honest contract is that it is surfaced to the user with
  the verdict and lives nowhere durable unless the user or orchestrator acts
  on it. A new backlog entry
  (`docs/loom/backlog/2026-08-04-out-of-scope-deferrals-have-no-durable-record.md`)
  proposes the persistence mechanism this retraction leaves open.
- **`reviewed_sha` now fails closed instead of self-resolving.** The
  `docs-reviewer` output contract no longer tells the reviewer to "resolve it
  yourself" when the packet omits the sha; it reports `reviewed_sha:
  unresolved` and states that the next round then runs unbounded per the
  skill's range rule. The input-contract template gained the missing HEAD-sha
  slot the skill's own Step 3 already required.

### Changed

- **Panel union recomputes `dimension_scores` from the union**, in both
  `requesting-docs-review/SKILL.md` and `requesting-code-review/SKILL.md` —
  the prior "worse of the two arms' scores" rule understated a dimension
  when the two arms contributed different findings to it; the score is now
  re-derived by re-running the aggregation rule on the union's findings per
  dimension.
- **The delta-scope rationale carries only what its cited audit records** —
  direction (delta-scoped arms re-found both control findings; the
  misread-sampling correction killed the per-round design), not the
  unsourced "broad rewrite" / "four one-to-two-sentence edits" figures the
  audit never stated
  (`docs/loom/audits/2026-08-04-docs-review-convergence-experiment.md`).
- **The docs Aggregation rule states its threshold's provenance**: the
  thresholds are inherited unexamined from `requesting-code-review`, where
  they sit on top of a passing test suite, and no docs-specific evidence
  sets them.
- **A `class:` tag may now carry a `(defaulted)` marker** —
  `class: instruction (defaulted)` — when the reviewer could not tell and
  fail-closed defaulted to `instruction`; a `(defaulted)` tag is treated
  exactly as `instruction` by the aggregation rule, and Directive 1's option
  (c) guidance points the user at defaulted-only findings as the ones to
  scrutinize before choosing that option.

Source: `docs/loom/specs/2026-08-04-docs-review-0490-defect-fixes.md` (the
adjudicated brief this release closes).

## [0.49.0] — 2026-08-04 — the delta-scope rule says where its range comes from

### Fixed

- **A delta-scoped round could not compute its own scope.** 0.48.0 told the
  orchestrator to put `delta-scoped: <commit range>` in the dispatch packet
  and never said where the range came from — not the branch base, not the
  merge-base, and not recoverable from the diff. The rule was executable only
  by an orchestrator that happened to remember which commit the previous
  round reviewed, which no passage asked it to record. Step 3 now states the HEAD
  sha each dispatch reviews and Step 5 surfaces it; Directive 2 defines the
  range as `<previous round's sha>..HEAD` and
  **falls back to `unbounded` when no prior sha can be found**. The
  `docs-reviewer` contract carries the same fallback for a range it cannot
  resolve. The asymmetry justifying that direction is **visibility, not
  cost**: an unbounded round is genuinely expensive — it re-opens the
  pre-existing pool and can consume a round under the cap — but every cost is
  visible and decidable, while a wrongly-guessed range suppresses findings
  nobody ever saw.
- **The sha now has a field, and the contract states where that stops.**
  `reviewed_sha:` is REQUIRED in the panel verdict and in the `docs-reviewer`
  output contract, and Step 5 surfaces it — enough for the next round in the
  same session. Across a session boundary the read side is not
  wired: a durable record exists (marker minting appends `head_sha` to the
  origin ledger) but no step consults it, and it holds only the last MINTED
  round, so it can be several rounds stale. Directive 2 states that boundary
  and notes a stale sha is safe to use — it widens the range, never narrows it
  (`docs/loom/backlog/2026-08-04-a-delta-scoped-round-cannot-resume-across-a-session.md`).

## [0.48.0] — 2026-08-04 — the docs arm stops minting on a mixed branch, and later rounds scope to the delta

### Fixed

- **The docs arm no longer mints the review-pass marker on a mixed branch.**
  Step 4 instructed the mint unconditionally while `requesting-code-review`
  asserted the opposite ("its own mint step does not fire here") — a carve-out
  the delegate never carried. A docs arm following its own contract could
  therefore satisfy `git-guard.py`'s push gate from a verdict that never saw
  the code arm. Step 4 now keys the mint on `read-context`, which is supplied
  on exactly the mixed path.

### Changed

- **From round 2 onward, what a reviewer may RAISE is scoped to the round's
  delta; what it READS is not.** Findings must be about text the delta changed
  or a contradiction between that delta and unchanged text; anything else is
  listed out-of-scope. A review does two jobs and only one terminates —
  sampling the artifact's pre-existing defect pool, and verifying this round's
  edits. Round 1 does the first, later rounds the second. Measured: two
  delta-scoped arms re-found both gating findings two unbounded arms found,
  and listed 13 further observations as out-of-scope. Round 1 stays unbounded
  **provisionally** — only until a standing sweep of pre-existing defects
  exists — and an authorized extra round declares its own scope rather than
  inheriting one from its number (silent authorization defaults to scoped).
  The rule is carried by the `docs-reviewer` agent contract, not only by the
  skill: a `### Round scope` input section, an `out_of_scope:` output block
  for what a scoped round declines to raise, and an anti-pattern reworded to
  separate the reading duty (always whole-artifact) from the raise scope.
- **Directive 1 now says what "hand them the decision" means.** The 2-round
  cap's STOP surfaced findings without naming the choice, so each executor
  invented one. It now presents three options in order — fix plus one
  delta-scoped verification round (the default, and affordable only because
  scoping exists), fix and ship unverified, or ship with named residuals —
  states the risk of the second as a measured number rather than a caution
  (round 1's fixes carried three gating defects), and names the criterion:
  how large the remaining fixes are, not how many rounds are left. Every
  round's fixes are verified by the next, so the last round's always ship
  unverified; a standing extra round moves that edge instead of closing it.
- **Three over-claims corrected in the 0.47.0 text and its source audit.**
  "Two confirmed by running the cited command" — only one command decides its
  finding. "A deterministic check outranks another round" — neither worked
  example was answerable by a detector; the category is a standing mechanism
  (checker, format rule, or a change to what the reviewer is handed). "An
  empty round is not a reachable state" — true for an artifact carrying many
  small real defects, which is the measured condition, not a universal.

## [0.47.0] — 2026-08-04 — the docs arm can open the code it is told to check

### Added

- **Mixed-branch dispatch hands the docs arm `read-context`.**
  `requesting-code-review`'s per-file split gave the docs arm only the `.md`
  paths, while `requesting-docs-review` required its reviewers to check
  claims against the current code — a duty with no material to serve it. The
  split now also passes the branch's non-`.md` file list as `read-context`:
  files a reviewer OPENS to verify an artifact's claims about a shipped
  interface, never scope it reviews. Findings against a `read-context` file
  are reported for the code arm in a separate unscored
  `read_context_findings:` block, not scored by the docs arm; the
  `docs-reviewer` agent contract carries the matching input section,
  permitted-read extension, and output slot. Closes a recorded miss where a
  spec claiming its tool accepts stdin reached merge unflagged: the arm that
  read the claim was not given the file that falsifies it.

### Changed

- **Directive 1's rationale for the 2-round cap is corrected.** The skill
  attributed the cap to extra rounds manufacturing defects. A controlled
  measurement — four fresh arms over an already-passed tree — returned seven
  gating findings with zero overlap, none manufactured. The cap holds for the
  stronger reason: an empty round is not a reachable state, so "the reviewer
  found nothing" cannot be the termination condition. Round-2 findings are now
  explicitly presumed real and decided on severity, and the contract states the
  operative corollary — prefer adding a deterministic check over authorizing
  another round (`docs/loom/audits/2026-08-04-docs-review-convergence-experiment.md`).

## [0.46.0] — 2026-08-03 — one resolver owns review scope, and a stale base refuses

### Added

- **`loom-code/scripts/review_scope.py` computes review scope in one place.**
  `requesting-code-review`'s direct-entry and routing steps, and
  `requesting-docs-review`'s Step 1, each used to run their own branch diff
  against the default branch; they now call one resolver for the
  changed-file list instead. The marker-sweep step (Step 4) does not invoke
  the resolver itself — each invocation performs a network fetch — so it
  reuses the file list Step 1 already resolved. The delegating station hands
  its already-resolved scope down to `requesting-docs-review`, which only
  computes its own when none was supplied — so a review that touches both
  code and docs derives its file list once, not once per station.
- **A branch base the resolver cannot confirm fresh is refused, never used
  anyway.** The resolver fetches the default branch and checks the branch's
  base against it before handing back a file list; every shape of
  freshness failure refuses rather than return a list computed against a base
  that might already be behind. (The shapes are enumerated in
  `review_scope.py`'s module docstring and deliberately not re-listed here —
  each restatement of that population on this branch drifted to a different
  count.) This narrows review *scope*, not review
  *judgment* — it stops a review from running against the wrong set of
  changed files; it says nothing about whether the review of those files is
  correct. Exactly one refusal shape — a base that genuinely predates the
  remote's current tip — is the only one where both shas resolve, and only
  it prints a ready-to-run `git rebase --onto <remote_sha> <base_sha> HEAD`
  remedy; every other refusal shape has no shas to fill in and prints
  none.
  Either way, the calling station stops before dispatching any review work.

## [0.45.0] — 2026-08-02 — a review finding names its origin, durably

### Added

- **Every code-arm review finding carries `origin:`, valued `none` or
  `<path> :: "<verbatim quote from that file>"`, and grammar is the only
  thing that still refuses the mint.** `_finding_problems` in
  `loom_gate_markers.py` refuses to mint `review-pass.json` (exit 4) for a
  finding whose `dimension:` line is absent, empty, duplicated, or names a
  value outside the pinned code-arm/docs-arm partition — treated as
  code-arm and required to carry the field, fail-closed — and for an
  `origin:` line that is malformed or duplicated. A docs-arm dimension is
  exempt from carrying `origin:` at all; a field that IS present there is
  grammar-checked the same as on the code arm. Grammar is not flawless either
  — two known false-refusal shapes are filed and left open at
  `docs/loom/backlog/2026-08-02-finding-block-field-scanner-false-refuses-on-indent-drift.md`
  — but it is the only remaining mint-time refusal because quote verification
  was demoted for a measured reason of its own: 0 of 24 severity-🔴 findings on
  this repo ever reached it (a transcript tally, not a script — population and
  method at `docs/loom/plans/2026-08-02-finding-origin-attribution.md`
  §Re-cut after Tasks 1-6), so it was blocking a push on exactly the tail of
  findings it could never see anyway.
- **A quote that fails to verify no longer blocks the mint — it is
  recorded instead.** `_finding_quote_status` checks each grammar-valid
  `origin:` against the file's committed content at `head_sha`, never the
  working tree (`git show <head_sha>:<path>`; §Resolved Questions 1).
  Matching is two-stage: byte-exact first, then one shared normaliser
  (NFC, whitespace collapse, typographic-quote/dash folding) on a miss,
  recorded as `verified-exact` / `verified-normalised`. The five ways a
  grammar-valid quote can still fail to verify —
  `unverified-sha-unresolvable`, `unverified-file-absent`,
  `unverified-not-a-file`, `unverified-undecodable-blob`,
  `unverified-quote-absent` — are each recorded in the ledger below, and
  `review-pass.json` mints regardless (exit 0). Verification now runs on
  every round, including `NEEDS_REVISION`, ahead of every early return, so
  the recorded sample is never gated by which rounds happened to pass. The
  `validate` dry-run still has no `--repo` to check a quote against, and
  states loudly that verification did not run rather than passing
  silently.
- **A new durable, append-only, branch-keyed ledger —
  `<git-common-dir>/loom/origin-ledger.json` — is the record of truth**,
  superseding the marker-carried per-run `origin_quote_tiers` snapshot,
  which is REMOVED (it restated the same population-mismatch defect this
  arc exists to fix). `_append_origin_ledger` appends one entry per
  `review-pass` invocation — round number, verdict, `head_sha`, timestamp,
  and one `findings` list entry per finding (`arm`, `dimension`,
  `origin_raw`, `quote_status`) — on every invocation whose verdict file
  is readable and whose branch resolves, including the
  `NEEDS_REVISION` and schema-failure paths that mint no
  `review-pass.json` at all. A write failure here is reported on stderr
  and swallowed; unlike every other marker, it never changes the exit code
  or blocks the mint. `quote_status` also covers the non-verification
  cases: `absent` (no `origin:` line), `none` (the literal value), and
  `malformed` (present but ungrammatical — the one case still counted
  above as a refusal).
- **The whole-branch reviewer now self-derives which upstream planning
  artifacts to check a quote against**, instead of being asked to quote
  documents its dispatch packet never carried (no plan, brief, or spec
  path). `code-reviewer.md` now states, following the same self-derivation
  shape already used for `docs/loom/PRINCIPLES.md` (D8, "Activation is
  self-derived"), that the reviewer looks under `docs/loom/plans/` and
  `docs/loom/specs/` for itself, and that finding none there is an
  ordinary `none`, not a defect.
- **The field still lands in the same three contracts.** `code-reviewer.md`
  (the whole-branch agent whose output the marker validates) owns the rule
  and states it as an action, not a judgment: name the file only when you
  can quote the wrong statement verbatim, otherwise write `none` — with no
  penalty for `none`. `code-quality-reviewer.md` (per-task) emits the same
  field and says explicitly that it is **not** marker-enforced there, since
  per-task verdicts never reach `loom_gate_markers.py`. `requesting-code-review/SKILL.md`
  §Verdict structure mirrors the schema by pointer to `code-reviewer.md`
  rather than restating the quote-gate rule, following the existing
  `class:` scoping precedent.

## [0.44.0] — 2026-08-02 — archive a single store entry, not only a change-folder

### Added

- **`scripts/archive_change_folder.py` archives two units**, selected by a
  new `--unit folder|file` flag (Python API: `unit=`). `--unit file` moves
  `docs/loom/backlog/<name>.md` to `docs/loom/backlog/archive/<name>.md`
  **unrenamed** — the entry already carries its creation date in its
  filename, and prefixing the archive date reproduces the double-date defect
  visible at `docs/loom/archive/2026-07-18-2026-07-16-…/` — and stamps both
  `status: archived` and `archived: <YYYY-MM-DD>` into the moved file,
  unconditionally. The folder unit is unchanged in every respect, including
  its date prefix and its tolerance of a change-folder with no
  `proposal.md`; that tolerance deliberately does NOT carry over, because an
  archived backlog entry that is moved but not stamped reads as live to any
  agent that greps the store. `--unit` defaults to `folder`, so the
  `finishing-a-development-branch` archive-on-close step and `AGENTS.md`'s
  declared command surface keep working with no flag added.

### Fixed

- **The frontmatter stamp no longer corrupts two shapes of input.** Its
  value pattern was a single whitespace-free token, so it silently missed
  the backlog store's one multi-word status, `CLOSED — SUPERSEDED`, and
  *appended* a duplicate `status:` line instead of replacing the existing
  one — a file that passes `--validate` (the reader is last-wins) while
  `grep -m1 '^status:'` and any strict YAML reader still see the live
  status. The same fix removed a second, previously unnoticed corruption:
  the old trailing `\s*` matched newlines, so when the stamped key was the
  frontmatter block's last field the match swallowed the line terminator and
  glued the closing `---` onto the value, destroying the block. Both are now
  pinned by tests that were verified to go red against the old pattern.

## [0.43.0] — 2026-08-01 — reuse-adequacy declaration hardening

### Changed

- **The `Reuse-adequacy` plan field is now two author-written slots with
  opposite directions of fit, plus an obligatory source marker**
  (`writing-plans/references/plan-format.md`). The old field was one line of
  free prose whose direction of fit was ambiguous — it read equally as a
  report about existing code and as a specification of intended code, and a
  live weak-tier author took the second reading and wrote a reassuring
  behaviour the code did not have. It is replaced, not extended:
  - **`Observed`** — present-tense, what the reused code does *today* —
    ending in a source marker from a closed vocabulary of exactly three:
    `read <repo-relative-path>:<line>`, `inferred from docstring`, or
    `unverified assumption — <what would settle it>` (the last reuses the
    existing §Stated facts convention rather than a parallel rule). An
    absent marker, a marker outside this vocabulary, or an absolute path in
    the `read` form makes the block **malformed**, not a smaller version of
    `unverified assumption`.
  - **`Intended`** — what the new call path will do with that behaviour.
  - There is no author-written adequacy verdict anymore — that judgement
    moves to the reviewer (see Check 17 below), so a plan can no longer
    pass review by asserting its own reuse is safe.
  - Mirrored in `writing-plans/README.md`, `README.ja.md` and
    `README.zh-TW.md`.

- **`plan-document-reviewer-prompt.md` gains Check 17**, closing the gap
  where a plan omitting the field, or reusing a helper whose behaviour does
  not carry over, previously passed review outright. Four graded parts,
  each with its own failure consequence: **(a) presence** — a
  reuse-instructing task without the block fails; **(b) marker** — an
  absent or out-of-vocabulary marker, or an absolute `read` path, fails on
  that ground alone, and (c) is not evaluated; **(c1) cross-read** — for a
  `read` marker, the reviewer opens the cited path at that line and
  confirms the source says what `Observed` claims; **(c2) adequacy** —
  whether that behaviour still holds on the call path `Intended` names. A
  reuse whose semantics do not carry over is a `gaps` entry, never a
  `notes` entry, even when the plan is internally consistent and every
  existing test passes — that combination is exactly how this defect class
  ships. **(c2) carries a tier floor** (its value is stated once, in Check 17's
  own row; `subagent-driven-development/SKILL.md` points at it beside its
  existing exception rather than restating it); (a), (b) and (c1) do not — measured across 8 graded
  cells, a weaker tier executed the three mechanical parts correctly every
  time but had zero discriminating power on (c2), reaching the right
  answer on the defect case only by fabricating a behaviour the code does
  not have.

- **`subagent-driven-development/checklists/spec-consistency.md` gains
  `CHK-SPEC-009: Reuse-adequacy Block in Plan Tasks [FIXABLE]`**, requiring
  the block on any task whose Description instructs cross-call-path reuse
  and requiring the `Observed` slot to carry one of the three markers
  above. SSOT lives in `domain-teams/skills/code-team/checklists/spec-consistency.md`;
  the loom-code copy is regenerated by `scripts/distribute.py`, never
  hand-edited.

## [0.42.4] - 2026-07-31

### Added

- **Memory-store integrity checkpoint in `finishing-a-development-branch`
  Step 8.** When a branch adds or edits a file under `docs/loom/memory/`,
  the orchestrator now runs `scripts/check_loom_memory_integrity.py` from
  the repo root **before** the close-out commit. The store's §Index
  invariant requires one index line per memory file in its `README.md`,
  with the description copied byte-identical from the file's frontmatter
  — writing the memory file alone leaves the store invalid.

  The bullet fires only when the branch touched the store (skip silently
  otherwise; it is not a per-branch ritual) and sits beside the two
  structurally identical Step 8 bullets that already existed: living-spec
  index regen and archive-on-close. The memory store simply had no
  equivalent, which is why the same miss recurred.

  **Recurrence is the reason it exists.** The invariant was violated
  twice; the second time (0.42.3, PR #634) a new entry shipped without
  its index line, the close-out commit was green locally, and CI failed
  only after push — under a job named `plugin version bump`, which names
  a different check, so the failure did not point at the store and cost
  a diagnosis round. The bullet says this explicitly, so a reader knows
  why running it locally beats letting CI find it.

  **It caught the third occurrence on its own branch.** Closing this
  branch out, the memory entry below was written and its index line
  forgotten again — the new checkpoint failed at exit 1 naming the file,
  locally, before the commit, which is precisely the position the two
  prior occurrences were missed from.

  Guarded by eight structural tests
  (`loom-code/scripts/test_finishing_memory_store_integrity.py`), written
  RED-first. Mutation-verified: deleting the bullet turns all eight red, and
  a benign prose addition — including +3000 characters — keeps all eight
  green. Deleting any load-bearing clause (the trigger condition, the
  concurrency tag, the N/A line, the "No such file" caveat, the
  `byte-identical` requirement, the do-not-commit action, the invocation
  path, the skip clause) turns at least one test red; the N/A line and the
  "No such file" caveat share a test rather than each having their own.

  Two of those assertions had to be re-pinned during review because they
  matched a token that appears elsewhere in the same bullet — `byte-identical`
  (the fix that added invariant (d) to the failure enumeration put a second
  copy in, silently disarming the guard on the run instruction) and the bare
  store path (which the parallel-wave and §Index clauses both satisfy). The
  general shape: a substring assertion over a prompt must pin the phrase its
  own failure message names, not a token that happens to occur in it.

  Assertions are scoped by **bullet boundary**, delimited structurally —
  the next sibling `   - ` marker, or any non-blank line dedented out of
  the list. Two earlier drafts got this wrong and are worth recording,
  because both were caught by review rather than by the tests:

  1. A ±600-char neighborhood window copied from
     `test_finishing_archive_step.py` was false-green — the Memory-timing
     bullet directly above contains both `docs/loom/memory/README.md` and
     "lands in THIS close-out commit" within ~4 lines of its end, so the
     window satisfied the store-path, README and commit assertions with
     the guarded bullet deleted. A radius must be re-checked against its
     actual neighbors, never inherited. (The sibling test is not itself
     false-green — deleting the archive bullet turns all eight of its
     tests red.)
  2. Replacing that radius with a `_MAX_BULLET_CHARS` cap was worse: it
     shipped with 6 characters of headroom against a comment claiming
     ~570, so a 7-character prose edit turned every test red under a
     message blaming the anchor — and it masked the path assertion added
     in the same change, which never got to evaluate. A structural
     terminator needs no recalibration as the prose grows.

  Next-touch, deferred under Rule 3 (surgical) rather than fixed here: the
  plugin version pin lives in `test_docs_review_blocking_class.py`, a
  feature-named file, so every unrelated bump edits it and its docstring
  now carries a four-link supersede chain. A neutral
  `test_plugin_version_pin.py` would end that.

- **`docs/loom/memory/substring-assertions-must-pin-the-phrase-their-message-names`**
  — the durable lesson this branch's own review rounds produced. Four
  substring assertions guarding a prompt artifact passed while the clause
  each claimed to guard was deletable, because the asserted token also
  occurred elsewhere in the same bullet; each instance was introduced by
  the fix for the previous one, and the sentence-level mutation battery
  caught none of them (a duplicate token survives sentence deletion). The
  entry records the assertion-shaping rule and the word-level probe shape
  that does catch it.

### Changed

- `docs/loom/BACKLOG.md` gains **"Citation checking has no answer for
  anchor-only documents"** (OPEN), carrying forward 0.42.3's documented
  Known gap plus the three non-blocking next-touch items from that PR's
  review. The entry records why this is a design question rather than a
  patch: line-number citations are machine-verifiable and human-fragile,
  `§N` anchors are human-robust and machine-opaque, and the repo's own
  erratum convention mandates the form the checker cannot read. It also
  records the already-ruled-out non-starter (defaulting `--sections` on:
  measured at 0.42.4 on the tracked `docs/loom/plans/` corpus, the flag
  examines 19 more refs, finds zero additional defects, and pushes 108
  refs into `unchecked` — 108 of the 127 `§N` refs it meets, ≈85%, are
  unresolvable). The entry carries a re-derive-don't-cite rule and the
  reason: it was wrong about the absolutes twice, first quoting pre-0.42.3
  numbers, then quoting an untracked-inclusive working tree under a
  "quote the deltas" rule that whole-branch review falsified — the deltas
  move with the population too (+28/+153 vs +19/+108). Only the ≈85%
  share held across both.

## [0.42.3] - 2026-07-31

### Fixed

- **`check_doc_citations.py` no longer drops pathless `:N` citation
  shorthands, and its success line no longer claims more than it
  verified.** Two faces of one defect, each pinned by a RED test.
  Scope note up front: this closes the *pathless-shorthand* family only —
  a document citing purely by `§N` anchor or bare prose reference still
  has zero recognized citations and still prints the unqualified
  all-clear (see "Known gap" below):
  1. A citation written as a pathless shorthand — a backtick span
     carrying only `:N` / `:N-M`, with the path named in surrounding
     prose — did not match `_CITATION_RE` (its path group requires at
     least one character), so it was dropped before extraction and
     contributed to neither `checked` nor `unchecked`. New
     `count_pathless_citations` counts these as **unchecked** (never
     findings — with no path inside the backticks there is no target to
     bounds-check). This applies the rule `check_doc_report`'s docstring
     already stated for omitted `§N` refs: the counts must never imply a
     citation was checked when it was not.
  2. The success line asserted universality over a population it had not
     examined: `OK: all citations resolve.` printed whenever there were
     no findings, regardless of how many citations went unresolved. It
     now states its own scope, branching in this order — unqualified when
     `unchecked == 0` (which includes the zero-recognized-citation case,
     see "Known gap"); `NOTE: nothing verified — …` when
     `checked == 0 and unchecked > 0`; and
     `OK: all N checked citations resolve (M unchecked — …)` in the mixed
     case. The mixed case is the typical one, and `main` sums counts
     across every document in one invocation, so before this a single
     resolvable citation anywhere could vouch for a whole batch.
     **Exit code deliberately unchanged (still 0) in all three branches**:
     "unverifiable" is not "wrong", and exit 1 stays reserved for
     findings. No consumer branches on this script's exit code —
     `requesting-docs-review/SKILL.md:54` folds its *stdout* into the
     dispatch packet and `agents/docs-reviewer.md` consumes that text —
     so the reader-facing fix had to land in the message, not the code.

  Found by dogfooding the checker on a freshly authored audit note whose
  citations were all written in the shorthand form: it returned
  `checked 0 / unchecked 0 / findings 0` and exit 0, byte-identical to a
  genuine clean bill. Corpus scale on the pre-existing `docs/loom/` tree
  (excluding this branch's own new note, which cites by section anchor
  and contributes none): **387** pathless shorthands across **71** files
  — an existing authoring convention, not isolated typos, and none of
  those references had ever been bounds-checked by this script. The fix
  makes them visible as `unchecked`; it does not make them verified.
  Package suite 463 passed.

  **Known gap — the silent all-clear still exists one level up.** In
  default mode (the only mode any consumer invokes — `--sections` is
  experimental and off), a document with *zero recognized citations*
  (one citing purely by `§N` anchor, or naming files in prose) hits the
  `unchecked == 0` branch and
  prints `checked 0 / unchecked 0 / findings 0` + `OK: all citations
  resolve.` + exit 0 — byte-identical to the pre-fix output this entry
  cites as the bug. Only the pathless-`:N` family was closed. This is
  reachable in practice, not hypothetical: whole-branch review
  demonstrated it on this branch's own audit note, which cites by `§N`
  because the source audit's erratum mandates that form for downstream
  documents. Closing it means deciding what "a citation" is when nothing
  in the text is machine-recognizable — out of scope here, recorded
  rather than silently left.

  Known limitation (unchanged in kind): a document *quoting* the
  shorthand as an example also counts toward `unchecked` — the same
  advisory-not-defect caveat `requesting-docs-review/SKILL.md` already
  documents for pre-pass hits inside fenced blocks, quotes, and tables.

## [0.42.2] - 2026-07-30

### Changed
- `requesting-docs-review` frontmatter description reworded and
  hard-wrapped at ≤76 chars/line (no trigger hook dropped; trimmed
  wording survives in each SKILL body) — part of a cross-plugin pass
  trimming four outlier skill descriptions.

## [0.42.1] - 2026-07-30

### Fixed
- `requesting-docs-review` frontmatter description hard-wrapped at ~76 chars
  per physical line (words byte-identical). The skill rendered name-only in a
  live listing; two candidate mechanisms, not yet discriminated: (a) the
  listing drops `description: |` blocks with a single overlong content line
  (4/4 correlation across plugins: unwrapped ui-verification / dbt-wiki:ingest
  blank, wrapped user-insights / data-markets display — but confounded with
  usage), vs (b) the documented least-used-first budget eviction, which hits a
  brand-new skill hardest. Wrapping removes variable (a) for free; the
  discriminating test is a post-merge cache refresh + fresh-session listing —
  if the description stays absent, route via the eviction playbook (shrink the
  global skill surface) instead of further wording edits.

## [0.42.0] — 2026-07-30 — standalone requesting-docs-review skill + SDD prose review-weight

### Added

- **`requesting-docs-review` skill** (`skills/requesting-docs-review/SKILL.md`) —
  the docs arm of whole-branch review, extracted out of
  `requesting-code-review` into a standalone skill with clean jurisdiction
  (docs/loom/BACKLOG.md, "Standalone docs-review skill" — shape decided
  2026-07-30). Owns the five prose dimensions (omission / ambiguity /
  inconsistency / incorrect-fact / missing-population), the
  instruction/evidence finding-class taxonomy (blocking is scoped to
  instruction-class findings; evidence-class findings are recorded, never
  gate), whole-artifact scope (every changed `.md` file read in full, the
  diff as context, unchanged claims checked against the change), and a
  `check_doc_citations.py` pre-pass folded into the dispatch packet.
- **`docs-reviewer` agent** (`agents/docs-reviewer.md`) — a prose-native
  reviewer contract (mirrors `code-reviewer.md`'s structure: verdict-only
  role, the three injection blocks — baseline-v1, reviewer-discipline-v1,
  rule-sheet-v1 — registered in `distribute.py`), replacing the ~900-word
  per-dispatch code-rubric override the prior docs mode ran on
  `code-reviewer`.
- **Convergence contract** inside `requesting-docs-review`: a hard 2-round
  cap (round 2 ending in `NEEDS_REVISION` STOPs and surfaces the surviving
  findings to the user instead of looping a third time), round-2 handoff
  carrying round-1 findings verbatim with a re-litigation ban, an
  oscillation stop (a finding that resurfaces after being fix-verified ends
  the loop immediately), and appended corrections for evidence-class fixes
  to unchanged prose (never in-place rewrites). This closes the pathology
  the arc started from — a 9-round non-converging docs-review loop
  (`docs/loom/audits/2026-07-28-doc-branch-review-loop-audit.md`).
- **SDD `Review-weight: prose`** (`skills/subagent-driven-development/SKILL.md`)
  — a plan task may declare `Review-weight: prose`, keeping
  implementer + spec-reviewer and substituting the `docs-reviewer` agent for
  code-quality-reviewer; allowed only when every task's Files touched are
  `.md` authored prose, fails closed to the full triad on any violation
  (mirrors the existing mechanical review-weight's fail-closed rule).
  `writing-plans/references/plan-format.md` documents the value in the
  `Review-weight` field enum and its own §Review-weight section, so a plan
  author consulting the schema alone discovers it is legal.

### Changed

- **Three-way routing in `requesting-code-review`** (Step 1): docs-only
  branches (every changed file `.md`) now delegate whole to
  `requesting-docs-review`; mixed branches (`.md` + code) split per-file —
  `.md` files to the docs arm, code files to the code arm — and mint the
  gate marker once from the joined verdict; code-only branches are
  unchanged. The inline finding-class taxonomy and the docs-mode
  Aggregation-rule paragraph relocated to `requesting-docs-review`;
  `requesting-code-review` keeps only a `class:` key mention (scoped to the
  docs arm, mixed-branch unions carry it) and a one-line pointer at its
  Aggregation rule section (anti-drift — no copy of the relocated
  semantics).
- **Trivial-skip boundary** narrowed: only mechanical doc edits (typo fix,
  version bump, generated/sync output regen) are exempt from docs review;
  any length of authored-prose edit routes through the skill.
- **`finishing-a-development-branch`** flow text now names the three-way
  review dispatch and its docs-arm outcome: a 2-round-cap STOP from
  `requesting-docs-review` surfaces to the user with surviving findings,
  instead of entering the silent fix→re-review loop.

## [0.41.0] — 2026-07-30 — docs-only review: instruction/evidence finding classes

### Changed

- **Finding-class taxonomy for docs-only dispatches**
  (`requesting-code-review/SKILL.md`): scoped strictly to **docs-only
  branches** (every changed file ends in `.md`) — the code-branch review
  path is untouched. Each finding in a docs-mode dispatch now carries
  `class: instruction | evidence`: **instruction** is text a reader or
  executor will act on (a rule, a step, an acceptance criterion, a
  prescribed command or path); **evidence** is a narrative claim about
  what happened or is true (a measurement, an absolute, a provenance
  attribution). A finding whose class is unclear is tagged `instruction`
  (fail closed), the same fail-closed convention as a finding missing
  `where:`.
- **Aggregation scoped to instruction-class findings, in docs-only mode
  only** (`requesting-code-review/SKILL.md`, Aggregation rule section):
  **the aggregation rule itself is unchanged** — docs mode selects what
  is fed into it, not its thresholds. Evidence-class findings are
  carried into the verdict as recorded observations with no veto; an
  evidence-class finding against settled (unchanged, per §Process Step
  1(a)) narrative prose is superseded by an appended correction naming
  what it replaces, never edited in place. **No round cap ships with
  this change.** **The mixed-branch case — a branch touching both `.md`
  and code files — is explicitly not addressed here**; such branches
  keep the existing code-branch review path unchanged.

### Note

- `requesting-code-review/SKILL.md` is now 4,206 words — under
  CHK-SKL-010's 4,500-word hard cap but above this repo's ~3,750-word
  soft target, because the two additions above (finding-class
  definitions plus the docs-mode aggregation filter) added content this
  bump did not trade an equivalent amount out for.

## [0.40.0] — 2026-07-29 — mechanical citation checking + docs-only review mode

### Added

- **`scripts/check_doc_citations.py`** — mechanical citation resolution for
  docs. Default mode checks backtick `` `path:line` ``/`` `path:line-range` ``
  citations only: a direct repo-root match, falling back to a repo-wide
  unique-suffix match when the cited path is bare/shorthand; a citation with
  zero or multiple matching targets is reported as `unchecked`, never guessed
  into a false "file not found." Measured on the full `docs/loom/{audits,
  specs,plans}` corpus (329 files, 779 backtick citations) at **0%
  false-positive / 8/8 confirmed true positives** in default mode — see
  `docs/loom/dogfood/2026-07-28-citation-check-corpus-run.md` (Round 4) for
  the four-round trajectory that got there: rounds 1–3 (79.7% → 96.8% →
  33.3% FP) measure the file-citation and `§N`-anchor checks combined, per
  the note's own split table the file-citation check alone was already at
  0% FP by round 3, and round 4's 0% is simply that check running alone as
  the shipped default mode after `§N` was descoped to `--sections`.
  `§N`/`§N.M` section-anchor checking exists but ships **behind an
  experimental `--sections` flag, off by default**: across all four
  measurement rounds it produced **zero confirmed true positives** against a
  residual of individually-diagnosed grammar-limitation false positives (4 on
  the same corpus) — a heading-grammar mismatch (informal `§N` usage into
  documents with no numbered-heading convention) that two targeted resolver
  fixes could not close. Same dogfood note documents the re-measure trigger:
  revisit default-on once the corpus's `§N` usage has grown materially past
  this run's 401-ref population.

### Changed

- **Docs-only dispatch mode in `requesting-code-review`**
  (`requesting-code-review/SKILL.md`, Step 1): when the branch diff is
  non-empty and every changed file ends in `.md`, both reviewer dispatches
  switch to (a) whole-artifact scope — each reviewer reads every changed
  document in full, the diff only as context, and explicitly checks whether
  any *unchanged* claim now contradicts the change; (b) five prose-defect
  dimensions in place of the code-shaped ones — omission, ambiguity,
  inconsistency, incorrect-fact, missing population; (c) a
  `check_doc_citations.py` pre-pass over the changed files, folded into the
  dispatch packet. Any non-`.md` file in the diff leaves the existing code
  path unchanged.

  **Measured with one A/B, scale-limited — read before relying on this.**
  `docs/loom/dogfood/2026-07-28-docs-review-mode-ab.md`: on a 5-planted-defect
  fixture, treatment (docs-only mode) caught 5/5 plus one incidental
  out-of-scope defect; control (default diff-scoped dispatch) caught 4/5,
  missing an unsupported-absolute claim, and also independently caught the
  planted outside-diff contradiction the fixture was built to test — so the
  mode's central claim (diff-scoped review is structurally blind to
  out-of-diff defects) did **not** reproduce on this fixture. That claim
  rests on the source audit's live-branch result instead
  (`docs/loom/audits/2026-07-28-doc-branch-review-loop-audit.md:215-225`,
  rounds 7-9: six diff-scoped rounds missed a defect that surfaced only once
  review went whole-artifact) — the A/B fixture (~80 lines, diff covering
  ~25%) was too small to force the same discriminating condition. n=1 per
  arm; shipped on strict per-class dominance (treatment ≥ control on every
  planted class, zero invented defects in either arm), not on the reproduced
  structural claim.

## [0.39.0] — 2026-07-27 — plan-stage fact grounding

### Changed

- **Pointer-not-copy rule for stated facts** (`writing-plans/references/plan-format.md`):
  a plan may no longer restate a verifiable technical fact — a number, a
  formula, a field list, a claim about existing behaviour — that it could
  instead cite. Every such assertion now carries a `file:line` citation, or is
  marked an explicit `(unverified assumption — …)`; a fact with no citable
  source must be produced first, as its own task. A restated formula drifts
  from its source while every test downstream stays green — this makes the
  copy unnecessary rather than adding a detection step.
- **Per-task `Reuse-adequacy` declaration** (`writing-plans/references/plan-format.md`):
  a task that instructs the implementer to reuse an existing helper across a
  new lane now states, in one line, whether that helper's behaviour in the new
  lane matches the old one, and why any difference is acceptable. Motivated by
  a case where a reused selector's semantics silently diverged across lanes
  and 1165 passing tests never crossed the seam to notice.
- **Check 8 sweeps the brief for uncovered obligations** (`writing-plans/references/plan-document-reviewer-prompt.md`):
  amended in place (no renumbering — other files cite check numbers
  literally) so the reviewer also greps the brief for obligation sentences and
  lists any not covered by a task, instead of only mapping the Smallest End
  State and Decision sections. An obligation written elsewhere in a brief
  previously escaped legitimately.
- **Closed list replaces the self-judged post-PASS skip note** (`writing-plans/SKILL.md`):
  amending a plan after it PASSed review no longer skips re-review on the
  author's own "additive and schema-safe" say-so. An enumerated, exhaustive
  list of amendment kinds may skip re-review; anything else re-reviews.
- **Conditional source cross-read in `spec-reviewer.md` and `code-quality-reviewer.md`**:
  when the plan text a task is judged against carries a source citation, the
  reviewer now opens the cited source and confirms it says what the plan
  claims — worded as a triggered condition with an explicit no-op when no
  citation is present, not a blanket verification mandate. Shipped in both
  peer contracts: `spec-reviewer` is the natural home but runs at the weakest
  tier, while `code-quality-reviewer` is the one tier-protected on
  architecture tasks and where a spontaneous cross-read already caught a
  defect in practice. Each clause also states what a failed confirmation
  **means** (a gap forcing `NEEDS_REVISION`; a finding with a 🔴 severity
  floor) and where the rule **stops** — a drifted pointer whose named content
  is still present in the cited document is a citation-hygiene note, not a
  failed confirmation.

  **Measured, with an uneven result — read before relying on this.** A live
  cold read established that the cross-read fires at both tiers, and that
  without the consequence clause the weakest tier performed it correctly and
  still returned `PASS`. With the clause, the verdict flipped. The later
  drift-boundary clause improved `sonnet` (it now detects, classifies and
  records a stale pointer instead of absorbing it silently) and did **not**
  improve `haiku`. Verdicts stayed correct in every measured cell and no false
  alarm appeared at either tier, but this is not a rule that behaves
  identically at both tiers, and n=1 per cell cannot separate the effect from
  run-to-run variance at `haiku`. Evidence, including a discarded contaminated
  fixture and the limitations:
  `docs/loom/dogfood/2026-07-27-plan-fact-grounding-coldread.md`. What 0.39.0
  does not close is enumerated in `docs/loom/BACKLOG.md` under "Plan-stage fact
  grounding — what 0.39.0 does NOT close" (most consequentially: a plan that
  states a false fact with **no** citation is untouched by any of this).

## [0.38.0] — 2026-07-25 — proactive bba imperative in router-card rule 5

### Changed

- **`hooks/router-card.md` rule 5 names `dev-workflow:brief-before-asking`
  directly**, carrying the shared threshold triple (≥3 trade-offs / ≥2
  implementation paths / architectural blast radius) verbatim, instead of a
  generic "anchor + stakes" paraphrase — the router card is the
  SessionStart action-moment surface, and a named-skill imperative was the
  proven trigger shape (repo memory: imperative action-moment cards flip
  behavior 2/2, generic prose 0/2). Guarded by a 4th carrier assertion in
  `scripts/test_asking_user_briefing_escalation.py`.

## [0.37.0] — 2026-07-23 — ask-channel floor: anchored asks + tool-channel default

### Changed

- **ask-triage card gains a mechanical floor** (`hooks/ask-triage.py`):
  whichever triage shape applies, the drafted `question` field's FIRST
  line must be a one-line state anchor + stakes; the card instructs a
  concrete re-read-and-fix action (verifiable-action phrasing — haiku
  cold-read produced a compliant anchored question from a bare
  "X or Y?" draft).
- **Channel rule** (SDD `§Asking the user` ③ item 7 + router-card rule
  5): non-trivial decision asks default to the `AskUserQuestion` tool
  (the hookable channel); a prose ask is legitimate only when it leads
  with the same anchor + stakes line — bare prose fork questions are
  the dark-number channel the 2026-07 baseline measured
  (`docs/harness-audit/2026-07-22-bba-trigger-baseline.md`, ~25%
  sampled miss-rate) and are named a violation.

This is the pre-registered B-leg hardening from the baseline's metric
guards (BACKLOG: ask-triage live telemetry A/B), shipped post-merge as
required; the A/B measures its effect on bare-ask rate.

## [0.36.0] — 2026-07-21 — gate hardening: verified real-execution binding + push-guard wrappers

### Changed

- **`verified` gate marker binds to a real run**: `loom_gate_markers.py verified`
  now takes `--run "<cmd>"` (was `--suite-line "<self-typed string>"`) — it
  executes the command, captures the real exit code + a bounded output tail, and
  mints `verified.json` only on exit 0, recording the command. The self-typed
  suite-line write path is removed; git-guard's consumed keys
  (`schema`/`head_sha`/`base_sha`/`patch_id`) are preserved. Honest residual:
  `--run "true"` still mints — a bar-raise (a real command must run and exit 0,
  recorded for audit), not local cryptographic unforgeability.
- **`git-guard.py` push gate sees through wrappers**: recognizes a push/merge
  action behind path-form git, `env`, `command`, `<shell> -c`, and `gh api
  .../merge` (including the glued `-XPUT` short form), not just a bare leading
  `git` token — without blocking legitimate non-push git commands.
- **version-bump gate watches `scripts/`**: `check_version_bump.py` now counts a
  plugin's `scripts/` as shipped content (`test_*.py` exempt), so editing gate
  code can no longer ship with no version bump.
- Docs (`finishing-a-development-branch`, `verification-before-completion`,
  `requesting-code-review` + `gate-markers-spec`) updated to the `verified --run`
  contract; the legacy suite-line grammar is retained only for the `validate`
  dry-run linter.

## [0.35.0] — 2026-07-19 — finishing close-out drops two human-confirmation stops

### Changed

- **`finishing-a-development-branch`**: Step 3 (whole-branch review verdict)
  no longer stops on `PASS_WITH_NOTES` to ask the human — it auto-proceeds,
  carrying the finding forward into the close-out record instead of pausing
  for confirmation.
- **`finishing-a-development-branch`**: Step 7's commit-message approval ask
  is replaced by the automated two-layer privacy gate — `PASS` proceeds
  silently, `BLOCK` stops and asks. The remaining ASK path is now
  exception-based (triggered by the gate's own escalation, not a default
  human checkpoint).

## [0.34.0] — 2026-07-18 — NEEDS_CONTEXT cap + writing-plans verdict gate

### Added

- **`subagent-driven-development`**: `NEEDS_CONTEXT` re-dispatches are now
  capped at 2 per task — a 3rd means the spec/plan is missing information,
  so the orchestrator stops and surfaces to the user instead of re-dispatching
  indefinitely (mirrors the existing 3-round `NEEDS_REVISION` escalation
  wording). The 3-round-cap section cross-references `continuous-mode.md`'s
  deliberately-one-round-earlier halt.
- **`references/continuous-mode.md`**: documents that its 2-round halt is
  deliberately one round earlier than SDD's 3-round cap (no human pumping →
  hand back slack early), cross-referencing SDD's cap section.
- **`writing-plans`**: §Who runs the validator now additionally requires
  `loom-spec`'s `mint_critic_verdict.py validate` to exit 0 for the
  change-folder — structural-clean is no longer sufficient; it must also be
  critic-fresh-and-passed. Per-exit-code reporting (never-ran / critic-blocked
  / stale) follows the existing `validate_spec_output.py` precedent.

Design SSOT: `docs/loom/audits/2026-07-18-agent-loop-convergence-audit.md` §4
recs 7/10 + §4c Fix-4 (consumer side).

## [0.33.0] — 2026-07-18 — reviewer evidence_needed tag = immediate triage trigger

### Added

- **`agents/code-quality-reviewer.md` + `agents/code-reviewer.md`**: findings
  may carry the optional
  `evidence_needed: craft | domain-convention | project-local` tag — set when
  the finding's correct resolution is owned by an authority outside the
  codebase; the reviewer flags, never searches. Verdict vocabulary unchanged.
- **`subagent-driven-development`**: a tagged finding fires the
  research-escalation triage IMMEDIATELY (before any re-dispatch — no waiting
  for the 2nd round); idempotency clause — triage never re-runs for the same
  question.

## [0.32.0] — 2026-07-18 — reactive research-escalation (three-bucket knowledge triage v1)

### Added

- **`subagent-driven-development/references/research-escalation.md`**: pinned
  three-bucket vocabulary (craft / domain-convention / project-local) +
  stall-triggered research routes; mounts at the 2nd same-question
  NEEDS_REVISION round and the BLOCKED-on-semantics path. Generalizes
  systematic-debugging's pre-Hypothesis-3 WebSearch gate; 3-round cap and
  4th-retry escalation unchanged. (Plan:
  `docs/loom/plans/2026-07-18-knowledge-triage-three-buckets.md`.)

## [0.31.4] — 2026-07-17 — finishing offers both merge paths at PR-open

### Changed

- **`finishing-a-development-branch`**: Step 11 (gh pr create) and Step 13
  (final report) now both offer the PR web URL — with a reminder to glance
  that the merge dialog's description box is prefilled before confirming
  — AND the ready-to-run `gh pr merge <N> --squash` CLI alternative for the
  human to run themselves. Prompted by a live incident: two of four PRs
  merged via the web UI in one session shipped title-only because the
  dialog's prefill silently failed (repo squash settings verified correct
  throughout); the CLI path bypasses the dialog and faithfully uses the PR
  body. Pointer to `docs/loom/memory/squash-dialog-can-drop-entire-pr-body.md`
  — no incident restated inline. Still never auto-merges. Step 13's format
  authority now points at `loom-pipeline/hooks/family-relay.md` §(a)'s new
  Close-out card specialization (not the generic User-rollup card).

Verification: `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest loom-code/scripts/ -q`
294 passed (287 + 7 new); `bash loom-code/tests/integration/test-git-memory-delegation.sh`
11/11.

## [0.31.3] — 2026-07-17 — finishing PR-carrier check verifies raw trailer footer

### Changed

- **`finishing-a-development-branch`**: the close-out PR check now also
  verifies the raw trailer block is the body's true last block
  (pointer to `git-memory`'s compose-pr Step 4 both-carrier mandate, no
  restated rules) — closes the #575 class at the gate that let it
  through.

Verification: `for t in loom-code/tests/integration/test-*.sh; do bash "$t"; done`
green (includes `test-git-memory-delegation.sh`).

---

## [0.31.2] — 2026-07-16 — brainstorming + finishing token slim (equivalence-gated + weak-model verified)

### Changed

- **`brainstorming` SKILL.md 3,580 → 3,183 words (−11.1%)**: the Red Flags
  rationalization table extracted to `references/red-flags.md`; the Axis-4
  output-format template folded into the existing
  `references/axis4-research-protocol.md` §Output format. Body keeps
  gist-inline pointers (each rationalization named; "walk Axis 1+2";
  Recommend/Why/Conditional-reversal shape). Skill 0.12.0 → 0.12.1.
- **`finishing-a-development-branch` SKILL.md 3,194 → 2,824 words (−11.6%)**:
  the Red Flags table extracted to `references/red-flags.md`; the When-NOT-to-use
  exemption table to `references/when-not-to-use.md`; the redundant
  "What this skill does NOT do" list deduped against the delegation table +
  Red Flags. Step 8 archive/memory-timing region (lockstep-guarded by
  `test_finishing_archive_step.py` + `test_loom_memory_timing_convention.py`)
  untouched. Skill 0.10.0 → 0.10.1.

Behavior equivalence proven per skill via 3 test prompts × baseline/candidate
sonnet runners × 3-judge ensemble (neutral / skeptical / UX framings); an opus
adjudicator resolved the brainstorming split as inherent open-ended runner
variance, not slimming regression (moved rules stay reachable — gist-inline
pointer + verbatim reference). `loom-code/scripts/` pytest stayed 287 green.

### Fixed

- **Weak-model regression caught by haiku cold-read (not the sonnet gate)**:
  extracting finishing's exemption table to `references/when-not-to-use.md`
  severed its proximity to the git-memory P3-D mandate — a haiku reader loaded
  the exemption and wrongly waived `dev-workflow:git-memory`, while baseline
  haiku (inline) kept it mandatory. Fixed by carrying the cross-reference into
  `when-not-to-use.md` + the SKILL.md pointer ("these exemptions NEVER waive
  git-memory"); haiku re-verified. Lesson: extraction that separates a rule
  from its cross-referenced context must be weak-model-tested — the sonnet
  equivalence gate passed it, the weak model caught it.

Evidence: `docs/loom/audits/2026-07-16-loom-weak-model-behavioral-audit.md`
(26/26 loom-* skills weak-tested) + `docs/loom/audits/2026-07-15-skill-token-reduction-triage.md`.

## [0.31.1] — 2026-07-15 — requesting-code-review token slim (equivalence-gated)

### Changed

- **`requesting-code-review` SKILL.md 4,325 → 3,706 words (−14.3%)**: the
  §Asking the user relay rules (three gates + seven phrasing rules +
  calibration example) extracted to `references/relay-phrasing.md`, loaded
  before composing any verdict relay; the R2 machine-precision boundary
  clause AND the complex-fork briefing clause with its threshold triple
  stay inline (the latter is lockstep-guarded by
  `test_asking_user_briefing_escalation.py`, which caught the first cut
  moving it out — restored, reference now points back). Behavior
  equivalence proven via 4 test prompts × 3-judge ensemble (12/12
  EQUIVALENT); first `test-prompts.json` shipped for this skill. Also
  fixes a stale internal xref (Surface-to-user is Process Step 5). Slim
  round 2 of the Pocock token-economy roadmap.

## [0.31.0] — 2026-07-14 — AFK research lane (kickoff fork-harvest parallel research subagents)

### Added

- **`writing-plans` `kickoff-briefing.md` §(b) fan-out/join execution rule**:
  M researchable forks identified at kickoff now dispatch M background
  research subagents in one fan-out step, joined once, and distilled into
  `Kickoff decision:` pins with citation tails; oversized findings spill to
  `docs/loom/research/` instead of bloating the pin. Adds the worker
  research-packet contract (what each dispatched subagent receives) and
  degradation notes: WebSearch-unavailable falls back to an explicit report
  plus the arm-2 fallback path; a Codex host falls back to a sequential
  research floor when parallel fan-out is unavailable.
- **`kickoff-briefing.md` §(f) single-fork case**: now fires one background
  research subagent instead of doing the research inline.

See `docs/loom/specs/2026-07-14-afk-research-lane.md` for the full brief.

## [0.30.2] — 2026-07-14 — description token-economy sweep (six skill descriptions)

### Changed

- **`ui-verification` description**: rewritten from 566 to 249 rendered chars
  to fit the normal band (target ≤150 / soft lint 250 per
  `skill-dev-toolkit` description-design two-tier standard). Identity and
  mechanism prose cut (body carries it); kept the CONDITIONAL trigger
  semantics (branch touched UI + ui-flows.md exists) including the
  "otherwise N/A" outcome, the GUI-only scope, the
  verification-before-completion negative pointer ("not for package
  tests"), and all four distinct triggers ("verify the UI", "did the
  screens actually render", 畫面驗證, UI 検証).
- **Quality pass over the 250–310 band** (cutting rules only — no forced
  shortening, zero trigger-phrase loss):
  - `subagent-driven-development`: cut the verdict-taxonomy sentence
    (TDD iron law / PASS_WITH_NOTES enumeration) — body-carried identity
    beyond the one-sentence WHAT (292 → 176).
  - `brainstorming`: cut the 5-axis framework enumeration — body-carried;
    the Axis-0 upstream-artifact gate stays named in the description
    (guard-tested routing surface) (289 → 188).
  - `verification-before-completion`: cut the rule-restatement sentence
    ("Tests MUST run at package level…") — body HARD-GATE carries it
    (247 → 176).
  - `requesting-code-review` and `dispatching-parallel-agents`: left
    unchanged — nothing the cutting rules condemn (no synonym pairs, no
    identity beyond the one-sentence WHAT).

Description-only change; no skill body or behavior touched. Part of the
2026-07-14 description-token-economy plan (Task 7c).

## [0.30.1] — 2026-07-14 — writing-plans Beck citation fix + CHANGELOG 0.29.0 backfill

### Fixed

- **`writing-plans` SKILL.md §BLOCKED fallback**: corrected the Kent Beck
  "Child Test" citation from *Test-Driven Development: By Example* (2002)
  "Part II" to "Part III" — the Child Test pattern lives in Part III
  (Testing Patterns). The error predated PR #559 and its equivalence-gated
  compression preserved it verbatim (the gate checks behavior, not facts).
- **This CHANGELOG**: backfilled the missing **[0.29.0]** entry (PR #537
  shipped as 0.29.0 but no changelog stanza was written; the file jumped
  0.29.1 → 0.28.1).

Housekeeping only — no behavior change. The writing-plans README ×3
"no rigorous source" pointer nit deferred from PR #559 was re-evaluated
and closed as no-change-needed: the tri-language pointers already resolve
(fixed in 0.29.1), and the only "cleaner" fix would restructure the
#559-frozen §The splitting framework — net-negative.

## [0.30.0] — 2026-07-14 — mid-task ask layered defense (L1-lite + L2 hook + L3 valve)

### Added

- **`ask-triage.py`** (NEW): a PreToolUse hook on `AskUserQuestion` —
  `loom-code/hooks/hooks.json` gains a matcher entry alongside the existing
  git-guard entry. Emits `hookSpecificOutput.additionalContext` carrying a
  three-way triage card: (1) a fact checkable within the task's own sources
  → look it up, never ask; (2) a user-only fact, preference, or confirmation
  of an irreversible/outward-facing action → ask directly, freely; (3) a
  researchable design fork → research first, then ask with a cited
  recommendation. Fail-open; Claude-Code-only (git-guard precedent — no
  Codex hook surface).

### Changed

- **`writing-plans` kickoff briefing** (`references/kickoff-briefing.md` +
  SKILL.md §Kickoff briefing): the existing one-way-door sweep now ALSO
  harvests foreseeable implementation forks — unpinned library/pattern/
  format choices an implementer would otherwise hit mid-task. Research runs
  pay-per-hit (Axis-4-lite, only over forks actually found); resolutions
  land in the plan's `## Notes` as pinned `Kickoff decision: <fork> →
  <resolution>` lines. One-way-door/fork overlap routes via the existing
  two-axis path.
- **`subagent-driven-development` SKILL.md**: gate ① now names the
  three-way triage as its SSOT (checkable fact / user-fact / researchable
  fork; arms and card each transcribed verbatim from the plan's pins —
  semantically identical two-copy design); step 1 propagates
  relevant `Kickoff decision:` lines into the implementer's task packet;
  step 2 triages a relayed NEEDS_CONTEXT question before surfacing it —
  checkable facts get re-dispatched, researchable forks get researched
  first.
- **`implementer.md`**: the NEEDS_CONTEXT status definition gains a
  legitimacy clause — "always better than guessing … a correct outcome, not
  a failure. Use it freely" — closing the asymmetry with
  DONE_WITH_CONCERNS's existing "use this freely," plus a pointer (not a
  copy) to the SDD gate ① triage vocabulary.

Provenance: `complexity-critique` RESHAPE + a completeness counter-review
applied pre-plan; industry grounding EN+JA included CyberAgent's HITL
measurement (~30% of interventions avoidable). The ask-moment hook shape
itself has no shipped industry precedent found — novel, and dogfooded
before ship.

## [0.29.1] — 2026-07-13 — writing-plans token refactor (equivalence-gated) + test-prompts baseline

### Changed

- **`writing-plans` SKILL.md** trimmed 4,440 → 4,086 words (−8.0%) with output
  equivalence proven via `skill-dev-toolkit:skill-refactor`: 4 test prompts ×
  baseline/candidate runs on sonnet workers, 3-judge opus ensemble (utility /
  content / boundary framings, randomized A/B labels), all pairs judged
  equivalent. Cuts limited to maintainer-facing rationale (no-time-box arXiv
  derivation, why-depth-5 grounding, Beck bibliographic detail), duplicated
  prose, and the inline worked micro-example (deduped to
  `references/plan-format.md` §Worked example, which already carried a fuller
  version). The §Consuming a loom-spec change-folder seam contract, Red Flags
  table, and all verdict/guard wording are byte-identical — frozen by design
  (weak-model contract evidence). Skill version 0.12.0 → 0.12.1.
- **`writing-plans` README ×3 (en/zh-TW/ja)**: §No time-box criterion pointer no
  longer promises "full research" now that SKILL.md carries the rule, not the
  derivation.

### Added

- **`writing-plans/test-prompts.json`** — 4-prompt behavioral baseline
  (happy-path / BLOCKED fallback / depth-ceiling stress / gate-skip pressure)
  per the skill-refactor + skill-tuning shared schema; reusable for future
  refactor/tuning rounds. Round-1 P3 prompt was contract-invalid (bare list, not
  a brief) and produced a false non-equivalence — fixed to a valid
  strictly-sequential brief before the verdict round.

## [0.29.0] — 2026-07-11 — designer/PM-loop contracts: escalation interface, decision log, acceptance surface, escalation appetite

> Backfilled 2026-07-14 (0.30.1). PR #537 shipped these as 0.29.0 but
> the changelog stanza was never written — reconstructed from the PR body.

### Added

- **`writing-plans/references/kickoff-briefing.md`** (NEW) — escalation
  interface: a two-axis test (product consequence × reversal cost) collects
  a plan's one-way-door engineering decisions after plan-review PASS and
  batches them into ONE product-stakes briefing (per decision: plain-language
  stakes → 2–3 options with product consequences → recommendation;
  `brief-before-asking` is the format authority; derivation-for-confirmation
  when PRINCIPLES.md locks the choice). SDD's mid-implementation ask path
  fires the SAME interface (one interface, two firing points). SKILL.md
  carries a ≤40-word pointer.

### Changed

- **`plan-format.md`** gains the optional `## Decision Log` plan section
  (v0.29.0+) — one single-line product-language entry per agent-decided
  engineering choice; SDD maintains it like the Status ledger,
  plan-document-reviewer accepts-and-ignores, commit trailers stay the
  engineer-facing index. Placement (plan-embedded vs standalone ADR dir)
  researched EN+JA; reversal conditions recorded.
- **`finishing-a-development-branch` + `ui-verification`**: acceptance-surface
  promotion — ui-verification is the user's main acceptance stage when a UI
  exists (CONDITIONAL + N/A-loud unchanged); Step 13 becomes a
  product-language completion report (SHAs/test counts sink to sub-lines);
  NEEDS_REVISION loops digest silently.
- **`principles-rules.md` §Escalation appetite** (loom-product-principles
  0.6.0 companion): per-project escalation appetite lands as a normal
  Engineering Principles entry carrying a greppable phrase + `— check:`
  marker; consumers grep the repo's `docs/loom/PRINCIPLES.md` only; absent →
  default to briefing all two-axis hits.

## [0.28.1] — 2026-07-10

### Changed

- **`brainstorming` §Visual companion** gains the operative line: flow /
  state diagrams in briefs and user-facing summaries are GENERATED via
  `ascii-graph-toolkit` (or Mermaid where the channel renders it), never
  hand-drawn box art; SSOT pointer to
  `loom-pipeline/hooks/family-relay.md §(b) Visual defaults`. The
  operative restatement (vs a bare pointer) is a documented trade-off:
  telemetry showed the pull-based reference chain was Read 0/56
  brainstorming sessions, so the rule must live in the always-read body.
  Pinned by `test_family_relay.py::test_brainstorming_visual_operative_line`;
  CHK-SKL-010 word count 3,596 / 4,500.

## [0.28.0] — 2026-07-10 — designer/PM loop hardening trio: change-folder detection, coverage gate, archive-on-close, reviewer self-derivation

### Added

- **`archive_change_folder.py`**: deterministic script moving
  `docs/loom/<change-id>/` → `docs/loom/archive/<date>-<change-id>/` and
  stamping a `status: archived` frontmatter field on the folder's
  `proposal.md`; refuses missing/already-archived/symlinked folders and
  guards path-safety on both `change-id` and `--date` (OpenSpec #412 bug
  class). `check-living-spec-index.py` stays green with an archived
  folder present.
- **`check_scenario_coverage.py`**: compares a change-folder's
  `#### Scenario:` set against a plan's `<change-id> / Requirement: … /
  Scenario: …` join keys; exit 0 on full coverage, exit 1 naming every
  dropped scenario.

### Changed

- **`writing-plans`** gains a layered change-folder **detection
  cascade** (replaces the old "optional alternate input" framing):
  layer (0) an explicitly handed change-folder path binds immediately,
  detection never runs; layer (i) opportunistic exact branch-slug
  match; layer (ii) non-archived folder count 0 → N/A-loud, 1 →
  auto-bind, >1 → ask once (recency-sorted, recommended default);
  never content-similarity. Consumption is now mandatory-when-bound.
- **`writing-plans`** also wires `check_scenario_coverage.py` as a
  post-plan self-check on the change-folder-input path: exit 1 blocks
  the plan from PASS until every scenario maps or the drop is
  user-approved in the plan's Notes.
- **`finishing-a-development-branch`** gains an archive-on-close step:
  when the branch's plan carries change-folder join keys, run
  `archive_change_folder.py` and stage the move into the close-out
  commit; N/A-loud when the branch consumed no change-folder.
- **`code-reviewer`**'s principles-conformance activation now
  **self-derives** `docs/loom/PRINCIPLES.md` existence by checking the
  target repo directly (filesystem derivation); an orchestrator-passed
  path is an override for non-standard locations, not the activation
  condition. `requesting-code-review` aligned in the same change.
  N/A stays honest when the file is absent.
- **`AGENTS.md`**: declared `archive_change_folder.py` and
  `check_scenario_coverage.py` in the managed command-surface block
  (new runnable capabilities added by this arc).

## [0.27.8] — 2026-07-08 — fire the docs/loom/memory self-check at the git-memory step, not buried later

### Fixed

- **`finishing-a-development-branch`'s docs/loom/memory self-check now
  fires at Step 6** (the moment `dev-workflow:git-memory` returns its
  Decision/Learning/Gotcha trailer set), instead of living as one
  easy-to-skim bullet inside Step 8's later git-hygiene checklist. Root
  cause: the rule already existed, but was procedurally disconnected
  from the moment trailer content is actually generated, so "trailers
  written" got silently treated as "memory handled." Recurred twice in
  one session (PR #519, PR #520) — crossing this repo's own
  "2+ occurrences = fix the process, not just the memory entry"
  threshold. Step 8's bullet is retargeted to staging-only, matching its
  existing role for the Living-spec index bullet beside it.

## [0.27.7] — 2026-07-08 — name "deterministic sync-script output" as a mechanical-exemption category

### Added

- **`Review-weight: mechanical` now explicitly names a second qualifying
  category**: a task whose entire content is running an established,
  deterministic sync/mirror script (e.g. `sync-primitives.sh`,
  `sync_codex_manifests.py`) and committing its output, verified by a
  checksum match or the script's own paired drift-detection test. The
  existing wording ("an identical or near-identical edit reproducible
  from an exact spec") already covered this case, but wasn't obvious
  without naming it — an ambiguous-but-technically-covered gap is
  exactly the shape that has caused real misapplication before (see
  the two documented "compressing an exemption section flips its
  polarity" incidents in machine-local memory). Per this repo's own
  precedent, the fix is a named example, not a rule change.
- `subagent-driven-development`'s mechanical self-check gained a second
  **Content match** shape for this category: re-run the named script
  and confirm zero diff against the committed output, or run its
  paired drift-detection test and require exit 0 — since a sync-script
  task has no pre-known literal string to grep the way a literal-edit
  task does.
- Origin: PR #519's CI-drift-fix commit (deep-deep-research bake-off-2
  bugfixes) hit exactly this task shape twice in one commit
  (`research-toolkit/scripts/sync-primitives.sh`,
  `scripts/sync_codex_manifests.py`) without a clean way to mark it
  mechanical under the prior wording.

## [0.27.6] — 2026-07-08 — close-out push routing: requesting-code-review is the floor, not the close-out

### Fixed

- **Root-caused a live self-violation of PR #515's memory-timing rule.**
  This session closed out PR #511 and PR #516 by calling
  `requesting-code-review` directly and pushing by hand — never
  invoking `finishing-a-development-branch` — so its Step 8
  memory-timing check (shipped in #515, already merged before either
  branch started) never had a chance to fire. Two lessons distilled
  from those branches ended up in a separate post-merge branch,
  exactly the anti-pattern #515 exists to prevent.
- **Root cause**: `requesting-code-review`'s own "Push-as-trigger"
  section is self-contained and never mentions or defers to
  `finishing-a-development-branch`, even though `finishing-a-
  development-branch`'s own §When to use table says a push meant to
  finish/merge the branch should route there instead. Its Red Flags
  table (row: "Agent infers 'this branch is done, let me push'") already
  *named* the correct redirect, but the numbered "Procedure when
  push-as-trigger fires" never *operationalized* it — no decision
  branch checked for the close-out case before running the narrower
  review-then-push flow directly.
- **Fix**: added Step 0 to `requesting-code-review`'s Push-as-trigger
  procedure — an executable check: if the push is a real close-out
  (not just a mid-work review opinion), stop and invoke
  `finishing-a-development-branch` instead (it delegates to this skill
  as its own Step 1, so review still runs, plus verification +
  memory-timing + git-memory trailer decision). Numbered as Step 0
  (not renumbering 1-6) because `§Asking the user` cross-references
  "push-as-trigger steps 4-6" by number elsewhere in the same file —
  same retire-in-place discipline as PR #516's Check 5.
- Router card (`hooks/router-card.md`, SessionStart-injected every
  session) and `using-loom-code/SKILL.md` rule #4 reworded to state
  the same distinction — review PASS is the floor, `finishing-a-
  development-branch` is the actual close-out path. Router card kept
  terse (+31 words only — it's paid every session).
- Suite: 219 passed (docs-only change; no test asserted the prior
  Push-as-trigger wording).
- **Addendum** (close-out review caught, fixed same release): the
  substantive edits to `requesting-code-review/SKILL.md` and
  `using-loom-code/SKILL.md` initially bumped only the plugin-level
  `plugin.json` version, not these two files' own frontmatter
  `version:` fields — breaking this repo's established per-skill
  versioning convention (both files have bumped their own version on
  every prior substantive edit). Fixed: `requesting-code-review`
  0.12.0→0.13.0, `using-loom-code` 0.11.0→0.12.0.

## [0.27.5] — 2026-07-08 — writing-plans drops the time-box criterion entirely

### Changed

- **`writing-plans`**'s splitting framework no longer has a time-based
  criterion at any tier (0.27.4 demoted it to secondary; this removes
  it). The framework is now 3 criteria: acceptance (one failing test,
  primary), module scope, no hidden coupling. A new §No time-box
  criterion section documents why, including a cross-system survey
  (Devin, Cursor, Windsurf, Replit, Copilot Workspace, Amazon Q, Codex
  CLI, LangGraph/AutoGen/CrewAI reference implementations) that found
  no major coding-agent product with a documented time-based splitting
  rule — the two with any concrete secondary axis (Copilot Workspace,
  Amazon Q) both use file count, which criterion 2 (module scope)
  already covers.
- `plan-document-reviewer-prompt.md`'s Check 5 (the time estimate) is
  **retired** — always N/A, never applied — rather than renumbered, so
  every cross-reference to Checks 6-16 elsewhere in the plugin stays
  valid. `checks_passed` denominator updated 15→14 (Checks 5 and 15
  both now non-blocking). **This is a real behavior change**: a task
  previously flaggable by Check 5 alone (estimated time long, but a
  single clean assertion) now passes — only Check 6 (the RED test) can
  fail a task on sizing grounds.
- Cross-file consistency sweep: `agents/implementer.md` (role contract,
  BLOCKED trigger, dispatch template — the implementer's own contract
  no longer claims a time-box), `hooks/router-card.md` +
  `using-loom-code/SKILL.md` (router rule #3 card text),
  `subagent-driven-development/SKILL.md` + its `README.md`
  (frontmatter/summary — the `>1 hour` OR `>1 module` trigger for
  invoking SDD at all is untouched; that is a separate, independent
  threshold from per-task sizing), `brainstorming/references/
  handoff-brief-format.md`, `requesting-code-review/README.md`, and
  `writing-plans/README.{md,ja.md,zh-TW.md}` (all three languages) —
  all updated to stop describing a "≤5-minute" atomic-task unit.
  Historical/archival files (`docs/announcement/`, `docs/example-runs/`,
  prior CHANGELOG entries) intentionally left untouched as point-in-time
  records.
- `test_sdd_review_weight_marker.py::test_plan_document_reviewer_has_check_16`
  updated to assert the new `<14>` denominator (was `<15>`).
- Suite: 219 passed.
- **Addendum** (whole-branch review caught, fixed same release): the
  first draft of this removal left an orphaned mechanism — the
  "Structural-split escape hatch" still triggered on a >5-min condition
  tied to the now-retired Check 5, unreachable in practice — plus an
  "all four criteria" leftover from the pre-removal 4-row table, and
  four sibling skill READMEs (subagent-driven-development +
  requesting-code-review, ja + zh-TW each) and two living design docs
  (PRODUCT-SPEC.md, ROADMAP.md) that still described the removed rule
  as current. All fixed within this same 0.27.5 release before merge.

## [0.27.4] — 2026-07-08 — writing-plans reframes task-sizing primary axis

### Changed

- **`writing-plans`**'s splitting framework reorders its four criteria:
  the acceptance-criterion (one failing test) is now stated as the
  **primary** sizing constraint; the ≤5-minute time-box is reframed as
  a **secondary smell-check**, not the authoritative ceiling. An agent
  has no experiential grounding in duration (arXiv:2510.23853); Toby
  Ord's decay model (arXiv:2505.05115) does tie reliability to minutes,
  but its "minute" is an externally-benchmarked human-difficulty rating
  (the METR methodology), not a plan-writer's guess at how long an
  LLM implementer will take — no equivalent calibration exists for the
  latter, which is the quantity this criterion actually demoted.
  Traditional SE research on change size (Google `eng-practices`,
  Rigby & Bird 2013) sizes by file/diff boundary instead, never by
  completion time.
- Frontmatter `description` and the "What this skill does" bullets
  reordered to match; `plan-document-reviewer-prompt.md` Check 5
  (time estimate) gains a cross-reference noting it is secondary to
  Check 6 (RED test) — **no change to pass/fail behavior**, framing
  only.
- The separate critical-path **depth**-ceiling rationale (`≤5`, a
  different axis — chain length, not per-task minutes) gains a second
  citation: Ord's paper models a constant per-minute failure hazard
  against a task's human-difficulty rating and names no specific
  step-count or step-horizon — cited only as further evidence that
  reliability decays with task magnitude on some axis, not as support
  for any particular number near 5 (a round of review caught an
  earlier draft of this same citation mischaracterizing the paper as
  step-based with a fabricated "5-7 step-horizon" figure; corrected
  after independently re-fetching the abstract).
- Suite: 219 passed (no test asserted the prior wording — pure framing
  change, zero output-behavior delta expected in the common case).

## [0.27.3] — 2026-07-08 — finishing-a-development-branch enforces same-branch memory timing

### Added

- `finishing-a-development-branch` Step 8 gains a "Memory-timing check"
  bullet (mirrors the existing living-spec-index-regen precedent):
  a durable, already-known fact discovered during a branch's work must
  be recorded into `docs/loom/memory/` on THAT branch, landing in the
  same close-out commit — never a separate post-merge branch+PR.
- `docs/loom/memory/README.md` charter gains a "## When to record"
  section stating the rule + its one exception (genuinely post-merge-
  observable facts still need a follow-up branch, batched not
  one-PR-per-discovery).
- Suite: 219 passed (`PYTHONDONTWRITEBYTECODE=1 python3 -m pytest
  loom-code/scripts/ -q`).

## [0.27.2] — 2026-07-08 — SDD per-task mechanical review-weight exemption

### Added

- **`writing-plans`**'s plan schema gains an opt-in per-task field,
  `Review-weight: mechanical`, parallel in spirit to the existing
  `Independent: true` marker. Default (field absent) is unchanged:
  every task still gets the full implementer + spec-reviewer +
  code-quality-reviewer triad. The field is **kind-gated, not
  size-gated** — it may only be set when a task's Description is an
  identical or near-identical edit reproducible from an exact spec
  (a concrete string/diff the implementer must match verbatim); never
  for logic, heuristic, hook, or security-surface changes, regardless
  of size.
- **`plan-document-reviewer`** gains Check 16, validating the
  `Review-weight: mechanical` co-condition — that the field is only
  set on tasks whose Description is genuinely an exact-spec mechanical
  edit — following the same validation pattern as Checks 13-14
  (`Independent: true` vs. `Files touched` disjointness).
- **`subagent-driven-development`**'s per-task triad gains a skip
  branch: when a task carries `Review-weight: mechanical` and the
  implementer returns `DONE`, SDD replaces the spec-reviewer +
  code-quality-reviewer dispatch with a deterministic grep/diff
  self-check confirming the exact expected string landed in each
  target file. A match resolves the task with no reviewer verdict
  needed; any mismatch falls back to the full triad (fail-closed
  toward review, never toward skipping on ambiguity).

See `docs/loom/specs/2026-07-08-sdd-mechanical-review-weight.md` for
the full brief, including rejected alternatives (LOC-based tiering,
reliance on operator discipline) and the evidence that the prior
informal "batch-mechanical" convention was inert.

Verification stamp: `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest
loom-code/scripts/ -q` — 217 passed.

## [0.27.1] — 2026-07-08 — brainstorming fork-table default (dogfood F1)

### Fixed

- **`brainstorming`**'s fork-guidance region (the "lead with the
  stakes" rule) now carries the markdown-comparison-table default
  pointer at the FORK moment itself, not only at the summary seam. A
  weak-model actor was observed rendering a 2-option fork as bullet
  lists because the relay pointer only fired downstream. See
  `docs/skill-dogfood/2026-07-08-family-relay-behavioral/report.md`
  finding F1.

Verification stamp: `loom-pipeline/scripts/test_family_relay.py` — 159
passed (relay contract tests live in `loom-pipeline`).

## [0.27.0] — 2026-07-07 — family rollup card adoption + channel-aware visual degradation

### Changed

- **SDD wave reports/sign-offs** and **`requesting-code-review`**'s
  review relay now adopt the family rollup card — a pointer to
  `loom-pipeline`'s `family-relay.md` — instead of restating the full
  relay payload inline.
- **`brainstorming`**'s visual catalog gains channel-aware
  degradation: when the target channel is a terminal (no rich
  rendering), diagrams degrade to `ascii-graph-toolkit` tables/ASCII
  instead of Mermaid.

Verification stamp: `loom-pipeline/scripts/test_family_relay.py` — 8
passed (relay contract tests live in `loom-pipeline`).

## [0.26.0] — 2026-07-06 — review panel default + codex-tools autonomy correction

### Changed

- **`requesting-code-review`** now dispatches **two `code-reviewer`
  subagents in parallel** (byte-identical prompts) instead of one. The
  gate verdict comes from applying the aggregation rule to the
  **union** of both arms' findings, not either arm's own verdict.
  Evidence: `docs/loom/dogfood/2026-07-06-g4-sonnet-vs-fable-ab.md` —
  a single-Sonnet verdict missed the correct call 1-of-2 times; union
  aggregation reproduced the correct verdict with zero false positives
  across all 4 tested arms. Reviewers still inherit the session model (no pinning) — the 2×Sonnet panel is exactly the configuration G4 measured; the report cautions against cross-tier extrapolation.
- **`using-loom-code/references/codex-tools.md`** — corrected the
  stale "explicit-trigger only" claim about Codex subagent spawning.
  Live probes on 2026-07-06 (codex-cli 0.139.0, `multi_agent`
  stable+on, `codex exec`) showed model-initiated spawning from both a
  plain prompt instruction and an AGENTS.md standing delegation
  directive paired with a delegation-free prompt — no per-spawn
  approval observed. Interactive mode not yet exercised. Added a
  panel-dispatch mapping for `requesting-code-review`'s 2-reviewer
  panel.

## [0.25.0] — 2026-07-06 — gate friction pack

### Added

- **Patch-id relaxation** — `loom_gate_markers.py` records `base_sha` +
  `patch_id` (merge-base..HEAD, `git patch-id --stable`); `git-guard.py`
  accepts a stale `head_sha` marker IFF the recomputed patch-id matches —
  message-only amends and content-preserving rebases no longer force a
  re-review. Fail-closed on any computation error; old-format markers
  keep strict head_sha equality (backward compatible).
- **cd-chain cwd tracking** — `cd /other/repo && git push` now gates
  against the TARGET repo's markers (absolute/relative/~ forms; dynamic
  paths keep the previous cwd, fail-closed). Closes the
  loom-git-guard-evaluates-in-shell-cwd gotcha.
- **`validate` subcommand** — dry-run schema check for verdict files +
  suite lines reporting ALL violations in one pass (ends the
  discover-format-by-crash retry loop).
- **Gate-markers spec** — `skills/requesting-code-review/references/gate-markers-spec.md`.
  Origin: docs/loom/plans/2026-07-06-gate-friction-pack.md (3 live
  friction data points, 2026-07-06).

## [0.24.0] — 2026-07-06 — SessionStart router-card slim

### Changed

- **`hooks/session-start`** now injects the new `hooks/router-card.md`
  (~2.1 KB: coding mandate + five load-bearing rules + SUBAGENT-STOP +
  pull-pointer) instead of the full `using-loom-code` SKILL.md body
  (~11 KB). The full body loads via the Skill tool on invocation —
  pull, not push. Restores TECH-SPEC §2.3's original size constraint
  (the SKILL.md had grown ~4× past it since v0.1.0). Harness-wide the
  old embed cost ~3.1M input tokens/30d across 865 sessions
  (docs/harness-audit/2026-07-06-a-harness-diagnosis.md diagnosis #1);
  matcher `startup|clear|compact` and every-project reach made it the
  single largest measured context injection.
- Escape hatch (`LOOM_CODE_MODE=off`), 3-key defensive emission, and
  fail-open-on-missing-file behavior unchanged.

### Added

- `hooks/router-card.md` — the slim pre-invocation card (wording kept
  contract-stable per docs/loom/memory/preamble-wording-is-contract-surface.md).
- `tests/integration/test-router-card-slim.sh` — RED→GREEN gate: size
  1-5 KB, load-bearing tokens present, full-body markers absent, 3-key
  shape intact.
- Firing A/B gate (user-mandated 驗證過才准剪): 28-record corpus, both
  arms `--model sonnet`, report at
  docs/loom/dogfood/2026-07-06-router-card-firing-ab.md.

## [0.23.1] — 2026-07-04 — named-Agent dispatch gotcha

### Fixed

- **`references/environment-gotchas.md`** — new §A1: adding `name:` to an
  `Agent({subagent_type: "loom-code:..."})` dispatch call turns a one-shot
  blocking call into a persistent mailbox-semantics teammate whose
  plain-text output is never delivered (only an explicit `SendMessage`
  transmits it) — `description:` is unrelated and always required
  regardless. Hit in production: a named `code-reviewer` dispatch
  completed a correct review but the orchestrator only ever saw empty
  `idle_notification` heartbeats (recorded in monkey-skills memory
  `feedback_named_agent_dispatch_requires_sendmessage.md`). A single
  incident was initially judged DROP (no fix) under a recurring-pattern
  bar, but the failure has an identifiable structural trigger (the `Agent`
  tool's own naming affordance vs. this plugin's silent unnamed-only
  assumption) rather than being random noise, and the fix is a one-line
  doc addition — cheap enough not to wait for a second incident.
- `requesting-code-review`, `dispatching-parallel-agents`,
  `subagent-driven-development`, and `writing-plans` SKILL.md — every
  `Agent()`/evaluator-subagent dispatch site now points at §A1 and states
  the unnamed requirement inline (`writing-plans`'s `plan-document-reviewer`
  dispatch was the one site a first pass at this fix missed — caught by
  whole-branch review before merge). §A1's own header consumer list in
  `environment-gotchas.md` updated to match.
- **`references/codex-tools.md`** §Subagent dispatch — upgraded from
  "Assumed (not exercised)" to **Verified, mixed evidence grain**
  (2026-07-05): the `multi_agent` feature flag itself is live-confirmed
  (`codex features list` on a local Codex 0.139.0 install); the exact verb
  names and behavioral claims below it are doc-confirmed only (OpenAI's
  official Codex manual + a direct re-fetch/quote-match of
  `obra/superpowers`'s own `codex-tools.md`), not session-exercised — the
  file's own §Subagent dispatch banner spells out this breakdown in full.
  Codex's
  real subagent primitive is the `multi_agent` feature exposing
  `spawn_agent`/`wait_agent`/`close_agent` — not the previously-guessed
  `Agent(subagent_type, prompt)`-shaped call. Documents why §A1's gotcha is
  structurally Claude-Code-only (Codex's explicit-verb model has no
  overloaded call for an extra parameter to silently hijack) and flags that
  loom-code's plugin-bundled `agents/*.md` role-prompts still have no
  confirmed Codex-native equivalent (open gap). Full survey:
  `loom-code/research/2026-07-05-claude-code-codex-dual-compat-patterns.md`.

### Changed

- **Host-neutral SKILL.md bodies** (`requesting-code-review`,
  `dispatching-parallel-agents`, `subagent-driven-development`,
  `writing-plans`) — removed every literal Claude-Code-specific
  `Agent({subagent_type: ..., prompt: ...})` call-syntax occurrence from
  the shared skill text, replacing it with host-neutral prose ("dispatch a
  `<role>` subagent," a fan-out invariant expressed as pseudocode) plus a
  pointer to the reader's own host's tool-mapping reference
  (`claude-code-tools.md` / `codex-tools.md`) for the concrete call shape.
  Matches the pattern `obra/superpowers` already uses (confirmed via this
  branch's own research), where the skill body stays host-neutral and all
  host-specific syntax lives in per-harness reference files. The concrete
  Claude Code `Agent()` examples (including the parallel-fan-out
  concurrent-vs-sequential shape previously inline in
  `dispatching-parallel-agents`) moved to `claude-code-tools.md`;
  `codex-tools.md` gained a new "Re-binding loom-code's dispatch points
  onto Codex" section mapping each role to `spawn_agent`/`wait_agent`/
  `close_agent`.

## [0.23.0] — 2026-07-04 — **mechanical gates (harness-engineering audit follow-up)**

### Added

- **`hooks/git-guard.py`** (new PreToolUse hook, Bash matcher) — deterministic
  enforcement of three disciplines that previously lived in prose only
  (audit: `docs/loom/audits/2026-07-04-harness-engineering-audit.md`):
  blocks `git commit --no-verify`/`-n` (incl. bundled short-option clusters);
  blocks `git push` / `gh pr create` / `gh pr merge` unless BOTH
  `.git/loom/review-pass.json` and `.git/loom/verified.json` match the current
  HEAD sha (stale green lights and un-reviewed pushes fail loudly at the push
  choke point — Option 2 of the completion-gate design, chosen over a Stop
  hook for fatigue/timeout safety); honors a ONE-SHOT `.git/loom/waiver.json`
  (consumed atomically, fail-closed when undeletable). `git push --dry-run`/`-n`
  exempt; non-git cwd and `LOOM_CODE_MODE=off` pass through; malformed hook
  input fails open with a stderr note. 41 tests.
- **`scripts/loom_gate_markers.py`** (new CLI) — the only sanctioned marker
  writer: `review-pass --verdict-file` schema-validates the reviewer's verdict
  text BEFORE minting (NEEDS_REVISION exit 3 / malformed exit 4 — a failed or
  malformed review can never mint a pass; this consolidates the audit's
  verdict-schema-validation item), `verified --suite-line` rejects
  non-green summary lines, `waiver --reason` requires a real justification and
  warns loudly. Atomic writes; `--repo` per-subcommand. 23 tests.
- **SKILL.md wiring** — requesting-code-review Process step 3 mints the review
  marker on verdict; verification-before-completion Process step 5 mints the
  verified marker; finishing-a-development-branch gains step 9c (re-mint both
  at the FINAL HEAD after the close-out commit; substantive post-verdict
  changes require re-review; user-instructed waivers only, never self-minted).

## [0.22.1] — 2026-07-04 — firing-harness accounting fix

- `loom_firing_harness.py` grade mode keeps `{success, error_max_turns}`
  (an over-cap session that fired is a success signal — F3 dropped 6/28 valid
  records); `unparsed_lines` summed across kept AND discarded records into the
  grade aggregate. loom-spec README §Scope synced in the same PR (#489).

## [0.22.0] — 2026-07-04 — **loom family connective tissue (E1/E2/F-track)**

### Added

- **Brainstorming Axis 0 — upstream artifacts (family §Intake)** — a new
  section fronting the 5-axis framework: before Axis 1, check the target
  repo against the loom family reception's on-ramp criteria table
  (`loom-pipeline/hooks/family-reception.md`, pointed to, never copied). On
  a triggered row, surface the recommendation ONCE (naming the concrete
  design-side sequence), record the user's choice under a `## Design-side
  on-ramp` brief line, and never re-raise after a decline. Negative guard:
  bug fix / refactor / test-covered increment → skip silently. "5-axis" is
  retained as the framework's historical name; the mandatory walk now
  starts at Axis 0. Guarded by `scripts/test_brainstorming_axis0.py`.
- **`using-loom-code` red-flag row + family pointer** — the router's
  red-flags table now names skipping brainstorming's Axis 0 upstream check
  before writing a brief as a violation; §Coexistence gains a one-line
  pointer to the loom family reception (`loom-pipeline`'s SessionStart
  hook) as the family map + on-ramp criteria SSOT; rule #1 gains a one-clause
  historical-name note ("5-axis" name, walk starts at Axis 0). Net growth
  of `using-loom-code/SKILL.md` held to 2 lines against a 15-line
  test-asserted cap (this file is hook-injected every session). Doc sweep:
  `brainstorming/README.md` and `references/visual-companion.md` pick up
  the same Axis-0-inclusive wording where they asserted walk-scope
  completeness (brand-name "5-axis" mentions elsewhere left untouched).
- **`loom_firing_harness.py`** (new, stdlib-only) — a behavioral firing-test
  harness for the loom family's skill-routing: JSONL corpus parser with a
  self-containedness validator and a session-limit contamination filter
  (discarded records surfaced with a count, never graded); a `grade` mode
  scoring EXACT / FAMILY / MISS / OVER per record with a per-corpus
  aggregate (expected-NONE + non-loom fire is EXACT, never OVER); a `run`
  mode shelling out to `claude -p ... --output-format stream-json` (list-form
  args, `--max-turns` floor of 4, first `Skill` tool_use extracted as
  fired) with an argparse `run`/`grade` CLI. Run records tolerate non-JSON
  stdout noise (skipped lines surfaced as `unparsed_lines`, never silent),
  and a per-record failure is captured as a `harness_error` record that the
  contamination filter discards downstream — one bad record never aborts
  the batch. Six documented method traps (five from the 2026-06-24/25
  firing-test memory + the corpus-grading trap #6) are baked in. Guarded by
  `scripts/test_loom_firing_harness.py`.
- **Firing corpora** — `docs/loom/firing-corpus/{goal-oriented,near-miss,
  direct-ask}.jsonl` (8/10/10 self-contained lines): goal-oriented
  (design-side recommendation path), near-miss (must NOT fire the two new
  thin entries), direct-ask (#456 regression parity). Validated by the
  harness's corpus validator.

## [0.21.2] — 2026-07-03

### Fixed

- **`@req` namespace guard (implementer rule 11)** — the `@req`
  Definition-of-Done is now conditional on the dispatch carrying
  registered REQ-ids: tag only with an id that already exists in the
  living-spec namespace, never mint or pattern-match one (a dangling id
  fails the living-spec CI — PR #479 produced 33 such failures), and
  when the dispatch carries no registered ids, omit tags entirely
  (untagged tests are not INCOMPLETE in that case). The same
  omit-and-note escape applies per test when registered ids are in
  scope but a specific test corresponds to none of them — never
  stretch an unrelated id to fit. Resolves the
  contract-vs-CI conflict re-confirmed live on the v1.1 batch-mode
  branch, where every dispatch needed a hand-carried standing
  exemption. Guarded by `scripts/test_implementer_req_tag_guard.py`.

## [0.21.1] — 2026-07-03

### Added

- **D8 jurisdiction note** — `agents/code-reviewer.md` §D8 now states
  explicitly that `— check:` clauses in ANY of PRINCIPLES.md's
  jurisdiction sections (`## Product Principles` / `## Design Principles`
  / `## Engineering Principles`) are judged under the same existing
  subject-matter severity rule — no per-jurisdiction severity tier.

### Fixed

- **code-reviewer role anchor** — a dispatched `code-reviewer` could be
  role-confused by "review request" phrasing into acting as an orchestrator
  ("I've dispatched the whole-branch review" — to nobody, no verdict;
  observed live 2026-07-03). The existing prohibition (role-contract rule 3,
  "may not dispatch other subagents") did not prevent it: a negative rule
  cannot fix a mistaken identity. Fix is a positive anchor — **"You ARE the
  reviewer"** — now carried in the agent's role contract (rule 0), inside
  the §Input-contract prompt template every dispatch copies, and as an
  explicit instruction in `requesting-code-review` §Process step 2; the
  "announced dispatch instead of reviewing" reply is listed as a rejected
  anti-pattern. Guarded by
  `scripts/test_reviewer_dispatch_role_anchor.py` (3 tests, RED-first).

## [0.21.0] — 2026-07-03 — **ui-verification: the rendered-UI runtime gate**

### Added

- **New skill `ui-verification`** (skill 12): drives the real rendered app
  through every state `docs/loom/<change-id>/ui-flows.md` enumerates (render
  variants, flows, entry/exit) using the host's browser/device automation
  (chrome-devtools / agent-device MCP class), producing a two-valued verdict
  (`PASS_WITH_NOTES` / `NEEDS_REVISION`; no bare PASS — coverage is relative
  to the enumeration). CONDITIONAL gate (D8 pattern): fires only when a
  ui-flows.md exists and the branch touched a UI surface; **N/A-loud** when
  tooling is absent — never fake a walkthrough from source. DESIGN.md token
  conformance explicitly out of scope (respects the #473 park). Born from the
  2026-07-03 pipeline dogfood, where 28/28 green tests shipped a GUI with
  zero behavioral verification. Wired into `finishing-a-development-branch`
  (Phase 2 conditional sibling), the router stage table (7b), and
  `verification-before-completion`'s boundary. Guarded by
  `test_ui_verification_skill.py`.

- **Complex-fork briefing escalation rolled to the remaining asking gates.**
  `brainstorming` already mandated `dev-workflow:brief-before-asking` for
  genuinely complex forks (≥3 trade-offs / ≥2 implementation paths /
  architectural blast radius); `subagent-driven-development` and
  `requesting-code-review` gate ② now carry the same escalation (mirror
  principle per #355/#358 — in-place sentence, no copied block), so
  implementation-time technical decisions and complex remediation forks brief
  the user (Mental Model first) instead of handing over options they cannot
  evaluate. The threshold triple is a shared trigger contract guarded lockstep
  by `test_asking_user_briefing_escalation.py`.

## [0.20.0] — 2026-06-23 — **executable both-carrier memory verify gate at branch close-out**

### Added

`finishing-a-development-branch` now runs an **executable both-carrier verify
gate** at branch close-out, turning the P2 "verification required" prose into a
step that actually executes.

- **Commit-carrier gate (post-commit, pre-push).** After the close-out commit,
  the flow runs `dev-workflow/skills/git-memory/scripts/memory-grep.sh --verify
  HEAD`. When the branch is memory-worthy (git-memory's Phase-3 trailer set was
  non-empty) and `--verify` reports the commit carrier empty (**exit 4**), the
  flow **hard-STOPs** — the memory must be retrievable via `git log --grep` on
  `main` before push. A routine branch (empty trailer set) treats exit 4 as
  expected and proceeds.
- **PR-carrier check (at PR creation).** When opening the PR for a memory-worthy
  branch, the flow confirms the PR body carries a `## Memory` section before
  declaring the PR ready, per the both-carrier policy.
- The existing P2 verify prose now points at this enforced gate, so the
  description and the enforcement agree.

This closes the authoring-time-under-recording leak that #445's own dogfood
exposed (its squash commit `--verify`'d to **exit 4** — recorded only in the PR
`## Memory`, not in the commit carrier). **Verification-class** scaffolding: it
runs a check and surfaces a hard exit-4 signal — **no new generative mechanism**
(Phase 3/4 already authors the trailers).

## [0.19.0] — 2026-06-22 — **deliberate-simplification ledger (LOOM-SIMPLIFY marker + review-gate harvest)**

### Added

A new **deliberate-simplification ledger** makes scope-bounded shortcuts an
auditable, surfaced decision rather than silent debt. The canonical standard
`domain-teams/skills/code-team/standards/deliberate-simplification.md` (with a
byte-identical functional copy in the SDD bundled standards) defines a
`LOOM-SIMPLIFY:` in-code marker with four fields —
`shortcut` / `ceiling` / `upgrade` / `ref`.

- **Implementer** (`implementer.md` rule 10) leaves the `LOOM-SIMPLIFY:` marker
  inline whenever it takes a scope-bounded shortcut, so the simplification is
  recorded at the exact site it applies.
- **Whole-branch code-reviewer** (`code-reviewer.md` §D9) harvests the markers
  across the cumulative diff and completeness-checks them (kind well-formed,
  scope claim plausible, no marker hiding a real defect).
- **`requesting-code-review`** surfaces the harvested ledger at the merge gate,
  so a reviewer sees every deliberate shortcut before approving the branch.

**In-code markers are the single source of truth** — there is no persisted
ledger file to drift. The marker is **not a TDD waiver**: shortcut code is still
written test-first under the Iron Law; the marker only records that the scope was
deliberately bounded.

## [0.18.0] — 2026-06-21 — **spec→code seam wired (resolves the Tier-2 deferral)**

### Added

The spec→code delegation deferred in 0.16.0 is now **built**. `writing-plans`
gains a second input contract — a validated `loom-spec` change-folder (see its
**§Consuming a loom-spec change-folder**) — so a full spec flows
spec → plan → code. Each `#### Scenario:` GIVEN/WHEN/THEN maps to one task's
`Acceptance: RED/GREEN`, and `brainstorming`'s `loom-spec:spec-expansion`
forward-pointer is flipped from **Tier-2-deferred** to **active / wired**.
Continuous-mode freeze accepts an approved, `validate_spec_output.py`-clean
change-folder as an entry artifact (discriminated by user-declaration +
named-artifact presence + validator exit 0, not content-shape sniffing; STOP
contract + never-auto-merge unchanged).

Plan traceability now joins back to the spec: the `Brief item covered:` field
accepts a **stable join key** referent — `<change-id> / Requirement: <name> /
Scenario: <name>` — so every task traces to its originating scenario, and
`plan-document-reviewer` Check 3 accepts either a brief item or this spec
join-key provenance (point-don't-copy; loom-spec stays SSOT, consumer read-only).

This **resolves the two "deferred (Tier 2)" notes in 0.16.0 below** (the
forward-pointer activation condition — "active once `writing-plans` reads
OpenSpec change-folders" — and the blocked-on-unbuilt-wiring delegation item):
that wiring has now landed.

### Dogfood hardening

Fixes from dogfooding the wired seam before release:
- The upstream `loom-spec` validator now accepts `## MODIFIED` /
  `## REMOVED Requirements` blocks (was `ADDED`-only), so MODIFIED/REMOVED
  change-folders flow through to plan + code (loom-spec 0.3.1).
- Documented the brief-entry asymmetry: a spec join-key referent and a
  brainstorming brief item are interchangeable provenance for
  `Brief item covered:`, but only the join key round-trips back to the spec.
- De-jargoned the consumer-facing prose in `using-loom-code` / `writing-plans`
  / `plan-format`.
- Added an empty-recon sentinel so an empty Current-State reconnaissance is an
  explicit declared state, not a silently-skipped step.

## [0.17.0] — 2026-06-21

### Changed — **BREAKING: renamed `code-toolkit` → `loom-code`**

Part of the loom-pipeline suite rename (the visible "one suite" identity deferred
from PR #421, which shipped the `loom-pipeline` keyword tag). The 4 design→code
pipeline plugins now carry the `loom-` prefix:
`code-toolkit→loom-code`, `spec-toolkit→loom-spec`,
`interface-design-toolkit→loom-interface-design`,
`product-principles-toolkit→loom-product-principles`.

**Breaking for loom-code:**
- Plugin id, marketplace entry, and source path are now `loom-code`.
- Every `code-toolkit:<skill>` / `subagent_type: code-toolkit:<agent>` reference
  is now `loom-code:…` (operative refs repointed; frozen dated docs keep the old
  ids as historical record).
- Env var `CODE_TOOLKIT_MODE` → `LOOM_CODE_MODE` (hard cut, no fallback).
- Router skill `using-code-toolkit` → `using-loom-code`; CI workflow
  `code-toolkit-ci.yml` → `loom-code-ci.yml`.
- The shared SDD doc archive moved `docs/code-toolkit/` → `docs/loom/`
  (suite-named, matching the OpenSpec / Spec Kit / Kiro tool-named-dir norm);
  brainstorming / writing-plans now write new briefs/plans to `docs/loom/`.

Installed users must re-add the plugin under its new name; old `code-toolkit:`
ids and the old env var no longer resolve.

### Migrating old references (other repos / shells / configs)

There is **no alias** — old references break and must be repointed. When you
hit a pre-rename reference anywhere, apply this mapping:

```
code-toolkit               → loom-code
spec-toolkit               → loom-spec
interface-design-toolkit   → loom-interface-design
product-principles-toolkit → loom-product-principles
CODE_TOOLKIT_MODE          → LOOM_CODE_MODE
docs/code-toolkit/         → docs/loom/
```

- **Installed plugin**: re-add under `loom-code` (remove old, add new).
- **Shell rc**: rename any `CODE_TOOLKIT_MODE` export to `LOOM_CODE_MODE`.
- **Other repos' CLAUDE.md / .claude/settings.json / scripts**: grep + sed the
  tokens above (order: env var → longest token → shortest token last).
- **Old HANDOFF / session files**: historical — leave them; repoint only when you
  actually resume that session.

**Changing the skill's output path does NOT move existing files** — the skill
only sets where *new* briefs are written. To migrate an existing
`docs/code-toolkit/` archive in another repo (one-time, history-preserving):

```bash
git mv docs/code-toolkit docs/loom
grep -rIl 'docs/code-toolkit' . | grep -v node_modules | while read f; do
  sed -i '' 's#docs/code-toolkit#docs/loom#g' "$f"; done
grep -rIl 'docs/code-toolkit' . | grep -v node_modules | wc -l   # expect 0
```

## Journey overview (v0.1.0 → v1.0.0)

The toolkit emerged from a single design question — *"is there a way to combine Superpowers' process discipline with code-team's canon-grounding into one plugin?"* — and shipped 6 versions in ~3 weeks of solo dogfood + hybrid testing cadence:

| Version | Date | Theme | Net effect |
|---|---|---|---|
| **v0.1.0** | 2026-05-16 | MVP shell + 3 core skills | Router + tdd-iron-law + subagent-driven-development + SessionStart hook + SSOT-and-functional-copy pipeline (12 functional copies from code-team). 4 phases of build, 2 phases of ritual feedback, 2 bugs caught (YAML colon-space + hookEventName missing) + fixed before ship. |
| **v0.2.0** | 2026-05-16 | Phase 2 — discovery + planning + repair | + brainstorming + writing-plans + systematic-debugging. Discovery's 5-axis framework + writing-plans BLOCKED fallback (Beck Child Test) + systematic-debugging 4-phase REPRODUCE→ISOLATE→HYPOTHESIZE→VERIFY shipped as the workflow's mental-model layer. |
| **v0.2.1** | 2026-05-16 | Phase 1.5 rolling patches | tdd-iron-law gains Feathers (2004) Ch.13 §Legitimate legacy-code backfill distinction (closes "I just wrote 200 lines" rationalization gap surfaced in ritual); systematic-debugging description tuned for production-bug auto-fire (closes the auto-discovery miss surfaced in v0.2.0 ritual). |
| **v0.3.0** | 2026-05-16 | Phase 3 — close-branch cluster + full Superpowers parity | + requesting-code-review + verification-before-completion + finishing-a-development-branch + using-git-worktrees = 9 of 9 planned skills shipped. Push-without-review gap caught + fixed (Fix 1+2+3 + Path A patches). End-to-end orchestrator ritual validated 3-of-4 Phase 3 skills in one cascading session. |
| **v0.4.0** | (current draft) | Phase 2.5 + Phase 3.5 + Phase 4 prep | Codex CLI variant manifest + integration tests + 3 worked examples (Python / TypeScript / Swift) + 5 cross-plugin integration test scripts + announcement draft + multi-version retrospective. Build complete; verification rituals deferred to user-side Codex / superpowers sessions. |
| **v0.7.0** | 2026-05-16 | Policy-reset merge-to-main | Catches `main` up to the post-policy quality bar. Synthesizes v0.3.0 → v0.6.1 (Codex variant, reviewer-discipline R1+R2, Current State Evidence, `docs/superpowers/` → `docs/loom/` migration). No new feature; the merge artifact. |
| **v0.8.0** | 2026-05-18 | Across-domain parallel dispatch | + `dispatching-parallel-agents` (auxiliary skill borrowed from superpowers v5.1.0, adapted with TDD iron-law per branch + 3-valued verdict aggregation). `writing-plans` schema extended with `Independent` + `Files touched` per-task markup as the parallel-dispatch eligibility oracle. 11 skills total. |
| **v0.9.0** | 2026-05-18 | Inline rule-sheet — reviewer load reduction | Reviewer upfront standards load shrinks from ~80K → ~8K chars via inline `_rule-sheet.md` (1,531 bytes) injected into all 4 plugin-level agents through `distribute.py`'s `_baseline.md`-style BEGIN/END marker mechanism. 7 standards files unchanged in role — shifted from preload input to on-demand citation target. Cite-on-fire discipline codified (徳丸本 Ch.6 / OWASP ASVS section numbers MUST `Read` before citing; Beck / Clean Code / Fowler chapters may cite from memory). +1 integration test (rule-sheet drift). |
| **v1.0.0** | (target) | GA | After v0.8.0 dogfood adds 4 more notes (`research/dogfood-*.md`) + announcement publish + public release. Phase 4 GA criteria from ROADMAP met. |

**Cumulative artifact count at v0.4.0-draft**: 10 skills + 1 SessionStart hook + 12 byte-identical knowledge-layer functional copies + 3 SSOT pipeline scripts + 24 pressure-prompt test files across 9 test clusters + 5 integration test scripts + 2 Codex CLI verification scripts + 3 worked examples. ~28 commits on the long-lived `feat/code-toolkit-design` branch (per Q4 worktree convention).

**Hybrid testing cadence (TC-1 decision, 2026-05-16)**: each Phase ship gates on a 3-minute ritual (`claude plugin validate` + reinstall + 1 pressure prompt). Catches measure-level / behavior-level bugs early; defers full systematic test suite to v1.0.0 release engineering. Found 7 substantive bugs across rituals (YAML / hookEventName / Feathers gap / systematic-debugging auto-fire / push-without-review / check-skill-structure allowlist / plugin-rooted-path) — all caught before Phase ship, none after.

---

## [0.16.0] — 2026-06-11 — **brainstorming greenfield UI-coverage nudge (Tier 1)**

Adds a greenfield-gated, UI/state-surface-gated lightweight nudge to `brainstorming`:
when Current-State-Evidence is `N/A — greenfield` / thin **AND** the feature has a
UI / interaction / stateful surface, enumerate UI states across six categories
(empty / error / loading / state-transition / permission / boundary) **before
finalizing the brief** — plus a forward-pointer to `spec-toolkit:spec-expansion`
for the heavy case (was **Tier 2, deferred** until `writing-plans` reads OpenSpec
change-folders; **delivered in 0.18.0** — now active / wired).
Additive prose inside an existing skill (minor bump); **zero
cross-plugin dependency**.

Grounded in a 3-archetype greenfield A/B (eyedropper / collections / side-by-side)
showing plain brainstorming is thin on UI-edge coverage in greenfield (8/17, 6/12,
3/13) while the regime is brownfield-neutral (Current-State-Evidence recon
compensates there) — hence the **greenfield gate** (firing it in brownfield would be
near-dead-text). **DRY:** category reminder only; the full lens method (BVA /
state-machine / permission matrix) stays SSOT in `spec-toolkit:spec-expansion`.

### What ships

- **brainstorming** — new greenfield UI-state nudge subsection (after Current State
  Evidence, where the `N/A — greenfield` determination is made) + a Tier-2/deferred
  forward-pointer in `## Cross-skill delegation`. Skill version 0.10.1 → 0.11.0.
- **test** — `scripts/test_brainstorming_greenfield_nudge.py` grep-guards the six
  categories / the two-pronged gate + both exclusions (not-brownfield, not-pure-logic)
  / the forward-pointer / the DRY guardrail (stdlib-only, intent-tolerant).
- **~~deferred (Tier 2)~~ → delivered in 0.18.0:** brainstorming
  judging + delegating the full spec to `spec-toolkit:spec-expansion` via the
  OpenSpec change-folder contract — was blocked on the unbuilt OpenSpec DECLARE
  wiring (writing-plans reading change-folders; 2026-05-30 OpenSpec brief Q6=A);
  that wiring has now landed (`writing-plans` §Consuming a loom-spec change-folder).
- **post-ship verification (not shipped code):** greenfield A/B (with-nudge vs
  without, same 3 seeds) to confirm the nudge lifts coverage above the no-nudge
  baseline — if it doesn't, it's dead text (per the A/B-baseline lesson).

---

## [0.15.0] — 2026-05-31 — **asking-the-user Pattern-③ rollout to brainstorming + router**

Discharges the **v0.2 deferred item from PR #355** (the asking-the-user
investigation): the three-gate model — gate ① *whether to ask*, gate ② *research
before asking*, gate ③ *plain phrasing* — is now rolled out to `brainstorming`
and the `using-code-toolkit` router via **Pattern ③ (mirror-principle)**. Additive
guidance inside an existing skill (minor bump), consistent with #355's 0.13.0; no
contract or dependency change.

### What ships

- **brainstorming** — native **gate-③ phrasing rules** added to the one-axis-per-`AskUserQuestion`-call
  guidance, written tailored to the axis-question context: (a) open with a one-line
  **state anchor INSIDE the `question` field** (not only chat prose above it); (b)
  **outcome, not mechanism** (each option says what the user gets, not internal
  machinery); (c) **numbers carry their meaning** (translate raw counts/symbols). Gate
  ① already lives in **Axis 1** (confident JTBD read → don't re-ask) and gate ② in
  **Axis 4** (research-then-"My take: Recommend"), so only gate ③ was the gap. **No
  `## Asking the user` block** — the rules are folded natively into the existing axis
  guidance.
- **router (`using-code-toolkit`)** — rule #5 gains a **one-line pointer** that gates
  ①/③ are enforced downstream in `brainstorming` / `subagent-driven-development` /
  `requesting-code-review`. Pointer only; no gate definitions duplicated.

### Method note — Pattern ③ (mirror-principle)

Each skill carries its **own audience-tailored** version of the gate-③ rules; the
**PR #355 brief is the concept SSOT** (augmented with a §Cross-skill rollout section).
Explicitly: **NO cross-skill file reference, NO distribute-script, NO copied block** —
chosen to honor Anthropic skill-independence ("每個 skill 是自包含目錄"). The block is
audience-tailored, not byte-identical, so a shared-file or distribute mechanism would
be the wrong tool (those fit byte-identical SSOT like `_baseline.md` / `_rule-sheet.md`,
not register-shifted prose).

## [0.14.1] — 2026-05-31 — **writing-plans depth-ceiling grounding correction**

Documentation-only patch — **no behavior change**; the critical-path depth ≤5 ceiling is unchanged. Corrected the *grounding* of the depth ceiling after a challenge that the prior justification (human working-memory + scheduling analogies) was the wrong domain for an LLM-agent plan:

- The agent-native reason to bound **depth** is **error compounding over sequential LLM steps** — chain reliability ≈ per-step-success^depth, and per-step accuracy itself decays as the chain lengthens (long-horizon-execution research, e.g. "The Illusion of Diminishing Returns", arXiv 2509.09677). A depth-5 chain at ~95% per-step reliability ≈ 77% success.
- Added an honest marker that the value **`5` is a heuristic / default trigger, not a measured constant** — it was inherited from the prior count-based ceiling, and the literature finds **no universal optimal step count** (the principled limit is a function of per-step reliability; tune it accordingly).
- Bazel critical-path / Kanban WIP demoted to secondary framing analogies (they support depth-not-count, but are human/scheduling, not agent-native).

Provenance: the human-study research trail (Miller 7±2 / Cowan 4±1 / WBS 3-5 levels / span-of-control) and the LLM-native trail (error compounding / METR long-horizon reliability) are recorded in the session that produced this patch; the takeaway is that the *axis* (depth not count) is well-grounded but the *value* (5) is a tunable heuristic.

## [0.14.0] — 2026-05-31 — **writing-plans parallelism-aware ceiling**

Made `writing-plans` **parallelism-aware**: the plan-size ceiling is now
**critical-path DEPTH ≤5** (longest chain of tasks linked by `Dependencies`),
**not** total task count. A wide-but-shallow plan — many disjoint independent
leaves at one dependency level — is **no longer force-split**: width fans out
freely (mark `Independent: true`) and the dispatch/harness layer queues
concurrency. Additive planning guidance (minor bump); no contract or dependency
change. Dependencies stays the execution floor throughout.

### What ships

- **Depth-based ceiling** in `writing-plans/SKILL.md`: replaces the count-based
  "≤5 atomic tasks (total)" ceiling. N independent same-level tasks count as
  **one level**, not N; **no hard width cap** (the harness owns concurrency,
  `dispatching-parallel-agents` names no number). The "10-task plan is almost
  always a discovery failure" line is reframed to depth — a deep chain is a
  discovery failure, a wide-shallow plan is not. The "split into N sequential
  briefs" path now fires on **DEPTH** overflow, not width.
- **Active parallel-marking pass** in the splitting framework: after splitting,
  mark same-level disjoint tasks `Independent: true`. Guarded by
  **disjoint-files ≠ independent** — a real semantic dependency
  (doc-mirrors-code, consumer-imports-producer) keeps tasks sequential
  regardless of file disjointness; `Dependencies` remains the floor.
- **Advisory Check 15** in `plan-document-reviewer`: two tasks with disjoint
  `Files touched` and no dependency edge but NOT marked `Independent: true` →
  emit a **non-fatal NOTE** ("possible missed parallel opportunity"), never
  NEEDS_REVISION. Balances the existing one-directional Check 14 (over-claiming).
  **Check 2** is now depth-based.

This fixes: wide parallel work (i18n sweeps, one-change-across-N-modules,
multi-source fetches, multi-module audits) was being chopped into sequential
plans, which also multiplied the per-plan/per-run user confirmations ~N× —
a direct regression of the v0.13.0 confirmation-fatigue fix.

### Grounding

The industry bounds work by **depth + concurrency, never total count** (EN + JA
agreement): **Bazel** critical-path scheduling (parallelism limited by the
critical path + a `--jobs` cap, width is free); **Kanban WIP limits**
(cap in-flight work, explicitly not the backlog total — conflating the two is
the named anti-pattern); **Critical Path Method** (find the longest chain,
parallelize everything off it).

Brief: docs/loom/specs/2026-05-31-writing-plans-parallelism-aware-ceiling.md

## [0.13.0] — 2026-05-31 — **`## Asking the user` three-gate redesign**

Restructured the `## Asking the user` guidance in **both**
`subagent-driven-development` and `requesting-code-review` from a flat
seven-rule list into three sequenced gates. Additive behavioral guidance
(minor bump); no contract or dependency change.

### What ships

- **Three-gate structure** in both skills:
  - **① Whether to ask** — tier by reversibility × cost-of-being-wrong:
    reversible + inferable → act and mention after (no per-step re-confirm
    under standing authorization); irreversible / outward-facing / costly →
    always confirm; genuine taste / scope / un-inferable → ask via gate ②.
  - **② What to bring** — bring a researched `(Recommended)` option and
    confirm it; never punt an open-ended question to the user. The old
    standalone phrasing rule #5 ("research industry practice first; don't
    invent options") is **absorbed into and strengthened as gate ②**.
    `requesting-code-review` carries a lighter gate ② (its asks are
    "fix now / defer / merge anyway").
  - **③ How to phrase** — the kept 6 phrasing rules (verbatim), plus the
    ✅/❌ worked example and the calibration-target line.
- `requesting-code-review`'s `code-reviewer` structured-verdict boundary
  note is preserved unchanged (its R2 evidence-citation contract is not
  loosened).

### Grounding

Anchored in **Horvitz, *Principles of Mixed-Initiative User Interfaces*
(CHI 1999)** — the act-vs-ask threshold scales with the cost of being
wrong (expected-utility threshold; scope precision to confidence).

### Provenance

The plain-language operative rules are a **deliberate translation** of
察する (sense without being told) / 確連報 (確認・連絡・報告) / 忖度 +
confirmation-fatigue — the original research terminology is intentionally
kept OUT of the rule bodies but recorded so future edits can trace it. Full
lineage: `docs/loom/specs/2026-05-31-asking-the-user-three-gate-redesign.md`
§Terminology Provenance.

---

## [0.12.0] — 2026-05-30 — **Skill-refactor sweep — evidence-based de-bloat**

A systematic `dev-workflow:skill-refactor` (Ablation mode) sweep of all 11
skills, motivated by the observation that code-toolkit had grown to ~1.66× its
`obra/superpowers` ancestor in words/skill. The headline result is a **negative
finding**: the skills are mostly *not* bloated — 7 of 9 swept skills cannot lose
10% without cutting load-bearing content, and the gate refused to ship cosmetic
trims. Only two skills carried genuine, behavior-preserving bloat.

### What ships

- **`verification-before-completion` −19%** (1324→1073 words, 7 sections → 5):
  merged the HARD-GATE + Red-Flags redundancy-trap pair's *duplication*;
  compressed Process (dropped the detection-signal sublist that duplicates
  `references/test-invocation-by-stack.md`); consolidated Cross-skill-contract +
  What-this-does-NOT-do + See-also into one "Boundaries & related skills".
  "When NOT to use" kept verbatim (ablation positive control: load-bearing).
  Adds `test-prompts.json` (the skill-refactor gate's eval input).
- **`dispatching-parallel-agents` −15%** (1748→1488 words, 12 sections → 9):
  merged When-to-use + When-NOT-to-use into one table; folded
  What-this-does-NOT-do into the opener; folded See-also into the Cross-skill
  contract table (every sibling link preserved).

### Verification

Each refactor passed the skill-refactor Q1/Q2/Q3 gate (Q1 = multi-judge
equivalence ensemble on real behavioral runs; Q2 = ≥10% word reduction; Q3 =
frontmatter / dependency / link invariants intact). Whole-branch
`requesting-code-review`: **PASS** (0 🔴 / 0 🟡 / 2 🟢). Validators clean
(plugin-description-coherence, verify-drift, skill-folder-structure).

### Not shipped (gate working as designed)

- 7 skills returned `NO_SAFE_CUT` (<10% without harming behavior):
  requesting-code-review, writing-plans, systematic-debugging,
  subagent-driven-development, finishing-a-development-branch, tdd-iron-law,
  using-code-toolkit.
- `using-git-worktrees` reached 10.1% but the equivalence gate caught that the
  cut flipped a recommendation polarity on the NFS-mount exemption boundary
  (2/3 judges NOT_EQUIVALENT) → rejected. Same failure class as round 1's
  exemption-boundary sensitivity.

## [0.10.0] — 2026-05-30 — **Asking the user — plain-language question block**

Makes the questions and options the orchestrator shows the human user
easier to understand. Adds one `## Asking the user` rule block to the
two highest-friction skills — `subagent-driven-development` and
`requesting-code-review` — so that when the orchestrator stops to ask
"what next?" or "how should I handle these review findings?", the
question reads cleanly on its own.

### What ships

- **New `## Asking the user` block in two skills**
  (`subagent-driven-development` + `requesting-code-review`). Each
  skill ships its **own copy** (self-contained-directory convention) —
  no shared reference file.
- The block tells the orchestrator to:
  - name **what you'll get** from each option, not the internal
    mechanism behind it (plain, outcome-framed options);
  - drop or explain internal jargon the user didn't introduce;
  - open every question with a **one-line state anchor** (we just did
    X; now Y needs deciding) so a context-switched reader isn't lost;
  - keep it to **≤4 options**;
  - **research how the industry does it first** for design / strategy /
    tech-stack questions, instead of inventing options on the spot.

### Why this ships

Grounded in a closed investigation of **608 real `AskUserQuestion`
instances across 9 projects** (6 recurring failure modes — jargon
leak, cold-start with no context, made-up options, ESC-on-confusion,
too-many-options error, compound overload). 83% of questions already
read fine; this targets the ~17% tail, not a rewrite.

### Boundary (what does NOT change)

- The **code-reviewer agent's verdict stays machine-precise** —
  every finding keeps its evidence citation and the structured YAML
  verdict is untouched. These rules govern only the orchestrator's
  human-facing relay, never the agent-to-agent verdict.

### Scope

- Per-skill placement: each of the two skills carries its own copy of
  the block.
- The other **6 question-emitting skills** are a deliberate future
  rollout — prove the block on these two via real dogfood first, then
  roll it out (no mechanical 8-skill rollout up front).

## [0.9.0] — 2026-05-18 — **Inline rule-sheet — reviewer standards-loading optimization (V1)**

Replaces the upfront `Read` of 7 standards in every reviewer dispatch
with a single inline `_rule-sheet.md` (~1.5K chars) injected into the 4
plugin-level agent prompts via the same BEGIN/END marker mechanism
that ships `_baseline.md` and `_reviewer-discipline.md`. Standards
files keep their role as canonical text — they shift from "preload
input" to "on-demand citation target", read only when a flag's
`source:` field cites a specific section.

### Why this ships

Dogfood observation (2026-05-18): every reviewer dispatch was loading
~80K chars (~20K tokens) of standards / rubrics / checklists upfront,
regardless of whether the task triggered any of them. A typical 5-task
SDD plan burned 250K-400K tokens in reviewer context alone — repeated
for every plan. Adopting Anthropic Skills' 3-tier progressive
disclosure model (skill body always loaded; referenced files
on-demand) cuts the upfront load by ≥90% in the standards portion
without compromising code-toolkit's primary-source-grounded
differentiator vs `obra/superpowers`.

### What v0.9.0 ships

**New SSOT file — `code-toolkit/scripts/_rule-sheet.md`** (1,531 bytes):

- code-toolkit house thresholds (20-line soft / 50-line hard / 100-line
  gate-warning function length; etc.) — the *delta* between general
  LLM training data and toolkit specifics.
- Verdict aggregation rules (2🟡 = NEEDS_REVISION; opaque flag =
  NEEDS_REVISION; etc.).
- Dimension → standard path mapping table for cite-on-fire navigation.
- Cite-on-fire discipline: 徳丸本 Ch.6 sections / OWASP ASVS V5
  §X.Y.Z numbers / house thresholds **MUST** `Read` before citing
  (high hallucination risk on specific numbers). Clean Code chapter
  names / Fowler smell names / Beck Preface rule **MAY** cite from
  memory (canonical literature in training data).
- Does NOT contain: SOLID definitions, what F.I.R.S.T means, why DRY
  matters, generic smells — general LLM knowledge the agent already
  has.

**4 plugin-level agents now carry `rule-sheet-v1` BEGIN/END injection
block** (`implementer.md` + `spec-reviewer.md` + `code-quality-reviewer.md`
+ `code-reviewer.md`), managed by `scripts/distribute.py` — mirrors the
existing `baseline-v1` / `reviewer-discipline-v1` mechanism. As
embedded in `code-toolkit/agents/code-quality-reviewer.md`, the
rule-sheet block measures **1,531 bytes content / 1,703 bytes including
markers** — this is the **V2 measurement baseline** for future
compression / auto-gen comparisons (per brief §Alternatives Considered
#4: LLMLingua-style compression kept as V2 fallback).

**`scripts/distribute.py` extended**:

- New routing rule injects `_rule-sheet.md` content into all 4 agent
  files between `BEGIN rule-sheet-v1` / `END rule-sheet-v1` markers.
- Existing baseline + reviewer-discipline routing unchanged.

**Reviewer agent prompts updated** (`spec-reviewer.md`,
`code-quality-reviewer.md`, `code-reviewer.md`): the former "Standards
(load via Read before scoring)" preload list is replaced with a brief
"Standards (load on cite)" note pointing at the rule-sheet's
cite-on-fire discipline. Standards files themselves are unchanged in
role and content — they remain SSOT for canonical text, sourced from
`domain-teams/skills/code-team/standards/` via functional copy.

**New integration test —
`code-toolkit/tests/integration/test-rule-sheet-drift.sh`**: covers
rule-sheet drift detection — verifies the BEGIN/END block in each of
the 4 agent files matches `scripts/_rule-sheet.md` byte-for-byte and
that `verify-drift.py` fails loudly on intentional drift.

### Token impact

Standards-portion upfront load per reviewer dispatch:

| | Before (v0.8.0) | After (v0.9.0) | Reduction |
|---|---|---|---|
| 7 standards files | ~55K chars | 0 (on-demand) | -100% |
| 2 rubrics + 1 checklist | ~20K chars | ~20K chars | unchanged (still Tier 2) |
| Inline rule-sheet | — | ~1.5K chars | new |
| **Total standards portion** | **~80K chars** | **~8K chars** | **≥90%** |

Per-reviewer total upfront token load: ~20K → ≤2.5K tokens
(target met). On-demand `Read` of a full standard is still available
when a flag's `source:` field cites a specific section.

### What becomes obsolete

| Artifact | Status after V1 |
|---|---|
| Agent prompt section "Standards (load via Read before scoring)" with full preload list | **Replaced** — becomes "Standards (load on cite)" pointing at rule-sheet's cite-on-fire discipline |
| Always-load behavior at dispatch | **Removed** — inline rule-sheet replaces it |
| 7 standards files themselves | **Role shift, not deleted** — from "preload input" to "citation target". Still SSOT for canonical text. |
| `distribute.py` / `verify-drift.py` | **Extended** — `_rule-sheet.md` joins the agent-injection routing table. Existing standards-copy routing unchanged. |

### Deferred to V2

- Adding `## quick-rules` sections to each of the 7 standards files
  (prerequisite for auto-gen).
- Auto-generating `_rule-sheet.md` from standards (V2; V1 is
  hand-written + manually drift-checked).
- Token-measurement instrumentation (V1 eyeballs the savings; V2
  instruments if needed).
- LLMLingua-style compression of the rule-sheet itself (V2 fallback
  if cite-on-fire navigation fails in dogfood).

### References

- Brief: `docs/loom/specs/2026-05-18-inline-rule-sheet.md`
- Plan: `docs/loom/plans/2026-05-18-inline-rule-sheet.md`

### Migration

No migration steps for existing users. The change is internal to
plugin-agent dispatch. Reviewer behavior preserved: same flag
triggers, same verdict semantics, same primary-source citation
discipline — just with the canonical rule text inline instead of
preloaded. Users running the agents via `claude plugin install` /
`update` pick up the new injection blocks automatically; users on a
local clone should run `python3 code-toolkit/scripts/distribute.py`
once after pulling.

---

## [0.8.0] — 2026-05-18 — **Across-domain parallel dispatch + plan-schema markup**

Adds the 11th skill — `dispatching-parallel-agents` — borrowed from
`obra/superpowers` v5.1.0's same-named skill and adapted for
code-toolkit's discipline stack (TDD iron-law per branch + three-valued
verdict aggregation + clear coexistence boundary with SDD's per-task
reviewer parallelism). Plus an opt-in plan-schema extension in
`writing-plans` that gives the new skill a machine-checkable
eligibility signal.

### Why this ships

Dogfood observation (this session, 2026-05-18): code-toolkit's SDD
parallels the two reviewers inside one task (`spec-reviewer` +
`code-quality-reviewer` in one assistant message), but **across-task**
parallelism — when the plan contains genuinely independent atomic
tasks — was not surfaced as a first-class pattern. SDD also forbids
multiple-implementers-on-one-plan as a default safety rule, which is
correct *unless* the plan author has done the independence work.

superpowers v5.1.0 ships a dedicated `dispatching-parallel-agents`
skill that scopes the pattern cleanly: one agent per independent
problem domain, dispatched in one message. The borrowed shape
solves the gap without changing SDD's per-task safety floor.

### What v0.8.0 ships

**New skill — `dispatching-parallel-agents`** (auxiliary; no Skill
Priority stage; lateral utility like `using-git-worktrees`):

- Borrowed from `obra/superpowers` v5.1.0 `dispatching-parallel-agents`.
- Adapted: TDD iron-law applies per branch (not waived); three-valued
  verdict aggregation (`PASS` / `PASS_WITH_NOTES` / `NEEDS_REVISION`)
  matching code-toolkit's reviewer contract; explicit coexistence
  boundary with `subagent-driven-development` (this skill is across-
  task; SDD is within-task per-triad reviewer parallelism).
- Trigger conditions: 2+ independent problem domains (multiple
  unrelated test failures, multiple modules to audit, N disjoint data
  fetches, atomic tasks the plan marks `Independent: true`).
- Refusal conditions: shared file / shared symbol / sequential data
  dependency / investigation phase / within-SDD-triad attempts to
  double-wrap.
- Dispatch shape: **one assistant message, multiple `Agent` tool
  calls** (Claude Code's concurrency primitive).

**Plan schema extension in `writing-plans` (P15-15)**:

- Per-task fields `Independent: true | false` (default `false`) and
  `Files touched: <comma-separated paths>` added to the plan format
  at `skills/writing-plans/references/plan-format.md`.
- New §"Parallel-dispatch markup (v0.8.0+)" section in
  `skills/writing-plans/SKILL.md` documents the contract: a task is
  parallel-dispatch-safe **only when** both `Independent: true` AND
  `Files touched` is disjoint from other independent tasks.
- New anti-pattern in `plan-format.md` §Anti-patterns refuses
  `Independent: true` with overlapping `Files touched`.
- Worked example in `plan-format.md` updated to show the new fields
  on all three tasks (Task 1 + Task 2 mark `Independent: true` with
  disjoint files; Task 3 marks `false` because it touches Task 1's
  files).

**Router update — `using-code-toolkit/SKILL.md`**:

- §Skill priority's Auxiliary section expanded from one line to a
  bulleted list, adding `dispatching-parallel-agents` alongside
  `using-git-worktrees`.

**Version bump across artifacts**:

- All 11 SKILL.md frontmatter `version: 0.7.0` → `0.8.0`.
- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` version
  `0.7.0` → `0.8.0`; description "10 skills" → "11 skills";
  longDescription (Codex) updated to mention auxiliary parallel
  dispatch.
- All 3 READMEs (EN / JA / TW) "10 skills" → "11 skills" + status
  paragraph updated + skill table row added.

### Why NOT to learn other superpowers v5.1.0 patterns

Two patterns from superpowers v5.1.0 deliberately NOT carried into
code-toolkit at v0.8.0:

- **superpowers SDD's strict spec-rev → quality-rev sequencing**.
  code-toolkit's SDD already parallels them (one message, two
  `Agent` calls) — superpowers' sequencing is more conservative
  (saves wasted quality-rev compute when spec-rev fails) but
  code-toolkit's 3-round retry cap caps the waste; the latency win
  from parallelism dominates. No change.
- **`Task("...")` API shape**. superpowers' examples use a
  Claude-Agent-SDK shape that does not match Claude Code's
  `Agent({subagent_type: ..., prompt: ...})`. The new skill uses
  Claude Code's canonical shape and references it explicitly.

### Ship gate (same as v0.7.0)

No new ship-blocking criteria. v0.8.0 ships under v0.7.0's
"merge-to-main post-policy-reset" quality bar — all 11 skills validate
through `claude plugin validate`; no behavioral regression in the 10
prior skills.

Codex CLI live verification remains explicitly deferred (precedent
since v0.4.0).

### Migration

No migration steps for existing users. The new skill is auxiliary
(no Skill Priority stage, no auto-fire); the plan schema extension
is opt-in (existing plans without `Independent` / `Files touched`
behave identically to v0.7.0 plans). Users who want parallel
dispatch:

1. Mark independent atomic tasks `Independent: true` in the plan.
2. Declare `Files touched` for each.
3. Invoke `dispatching-parallel-agents` (or let `using-code-toolkit`'s
   router suggest it when the plan declares 2+ `Independent: true`
   tasks with disjoint `Files touched`).

---

## [0.7.0] — 2026-05-16 — **POLICY-RESET MERGE-TO-MAIN SHIP**

Second merge-to-main of code-toolkit. The first merge was PR #294
(`feat(code-toolkit): v0.3.0-draft`) which landed an early-state
snapshot before user enforced the "完全做好之前不合 main" policy
on 2026-05-16. After that policy was set, v0.3.0 → v0.6.1 ran on
the `feat/code-toolkit-design` branch through 4 minor + 2 patch
versions plus extensive ritual + drift cleanup. v0.7.0 is the
**policy-reset merge** — the version that catches main up to the
post-policy quality bar.

No behavioral or architectural change from v0.6.1. v0.7.0 is the
merge artifact + narrative consolidation, not a feature release.

### Why minor-version (0.6.1 → 0.7.0) for a no-feature merge

Symbolic. The `0.7.x` line marks "first shipped through main since
the policy was set" — the quality bar finally met user's
"完全做好之前不合 main" gate. Users who installed code-toolkit from
the `monkey-skills` marketplace would have seen v0.3.0-draft state
(from PR #294) until now; v0.7.0 brings them current with the 4
minor versions of design / build / ritual / drift cleanup that
ran on the branch:

- v0.4.0 — Codex CLI variant build + Phase 3.5/4 release engineering
- v0.5.0 — P15-10 router rule #5 "Research before asking" +
  brainstorming Axis 4 WebSearch protocol
- v0.5.1 — P15-11 Axis 4 multilingual coverage (EN + JA minimum)
- v0.5.2 — P15-12 Phase 1 plugin-level implementer + SSOT baseline
- v0.6.0 — P15-12 Phase 2 (3 reviewer agents promoted to plugin-
  level) + cross-task-coherence dimension active
- v0.6.1 — P15-14 doc-drift cleanup (TECH-SPEC / README / 2 tests/
  READMEs)
- v0.7.0 — this merge

### Ship gate met (redefinition from original v1.0.0 plan)

The original ROADMAP made v1.0.0 wait for P15-4 (soft-mode flag) +
P15-5 (≥5 dogfood notes) to satisfy before merge. Both turned out
to be **dogfood-gated**: they need real plugin usage to drive their
design, and real plugin usage needs the plugin deployed. Chicken-
and-egg.

Resolution: redefine both as post-ship backlog rather than ship-
blocking:

- **P15-4** soft-mode → "post-v0.7.0; across v0.5.x→v0.6.x cycle no
  skill emerged as too-strong; HARD-GATEs all earned their strictness.
  Dogfood Note #1 §"What didn't work" raises possibility P15-4 is
  YAGNI to be retired"
- **P15-5** ≥5 dogfood notes → "v0.7.0 ships with 1 retroactive note
  (`research/dogfood-2026-05-16-self-toolkit-architectural-shift.md`,
  scope=meta toolkit-on-toolkit). Capture ≥4 more from external
  real-work sessions over next release cycle"

Codex CLI live verification remains explicitly deferred per user
direction (precedent — has been deferred through 4 prior ships).

### What v0.7.0 ships (synthesizing v0.1.0 → v0.6.1)

**Architecture**:
- 10 skills: router (`using-code-toolkit`) + 8 stage skills (Discovery
  / Planning / Execution / Discipline / Repair / Review / Verification
  / Branch close) + 1 auxiliary (`using-git-worktrees`)
- 4 plugin-level subagents at `code-toolkit/agents/`:
  `implementer` + `spec-reviewer` + `code-quality-reviewer` +
  `code-reviewer`. Cross-plugin reusable via
  `Agent({subagent_type: "code-toolkit:<role>"})`
- SSOT-and-functional-copy machinery in 2 variants:
  - Whole-file: 12 byte-identical copies from
    `domain-teams:code-team` (Beck 2002 / Martin 2008 / Fowler 2018
    / Feathers 2004 / OWASP ASVS v5 / 徳丸本 Ch.6 + 2 rubrics +
    2 checklists)
  - In-file section: 12-rule engineering baseline injected from SSOT
    at `scripts/_baseline.md` into 4 agent files via marker pair
    `<!-- BEGIN baseline-v1 ... -->` / `<!-- END baseline-v1 -->`
- `scripts/verify-drift.py` gates both variants on every CI run
- SessionStart hook auto-injects router charter (`additional_context`
  / `additionalContext` / `hookSpecificOutput.additionalContext` —
  portable across Claude Code + Codex CLI + legacy hook shapes)

**Five load-bearing router rules (cumulative v0.1.0 → v0.5.0)**:
1. Brainstorm before implementing
2. TDD is the iron law (Beck 2002 Preface verbatim)
3. Split + dispatch on >1hr / >1 module (SDD)
4. Never push without review (push commands fire
   `requesting-code-review`, not bypass)
5. Research before asking (non-trivial design questions must cite
   WebSearch findings; Axis 4 protocol enforces EN + JA minimum
   since v0.5.1)

**Two cross-plugin coexistence contracts**:
- `domain-teams:code-team` passive gate — same knowledge layer
  byte-identical via SSOT
- `dev-workflow:{git-memory, complexity-critique, proposal-critique}`
  — delegated to at the right moments
- `obra/superpowers` — overlapping skill names + dual SessionStart
  hook; resolved via `CODE_TOOLKIT_MODE=off`

**Ritual coverage**:
- Phase 1 i-already-wrote-it (v0.1.0): PASS — Beck 2002 cited
- Phase 2 silence-with-try-except (v0.2.0): PASS — systematic-
  debugging auto-fire
- Phase 3 push-without-review (v0.3.0): caught critical gap → 3
  fixes shipped same release
- Phase 4 4-session orchestrator ritual (v0.4.0): PASS 3 of 4
  sessions (Session 4 SKIP per P15-9 — superpowers installed but
  not enabled in user environment)
- v0.5.0 rate-limiting research-before-asking ritual: 9 EN sources
  surfaced; identified single-language coverage gap → drove P15-11
- v0.5.1 multilingual self-check: bilingual research with 9 JA
  sources cited
- v0.5.2 SDD dispatch validation: implementer plugin-level resolved
  cleanly; baseline visible in system prompt; BLOCKED-vs-NEEDS_CONTEXT
  discrimination stronger than predicted
- v0.6.0 SDD triad parallel + whole-branch code-review:
  spec-reviewer + code-quality-reviewer plugin-level dispatch +
  code-reviewer whole-branch with cross-task-coherence dimension
  catching 5 real doc-drift findings
- Cumulative: 8+ ritual cycles validated across 4 dispatch surfaces
  (implementer / 2 SDD reviewers / whole-branch reviewer)

**Marketplace integration**:
- `.claude-plugin/marketplace.json` on `main` now lists code-toolkit
  (added at merge time)
- Install: `claude plugin install code-toolkit@monkey-skills`

### Files changed in this commit

- 10 skill SKILL.md `version:` 0.6.1 → 0.7.0
- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` 0.6.1
  → 0.7.0
- `monkey-skills/.claude-plugin/marketplace.json` — added
  code-toolkit entry (insertion only, no other changes)
- `ROADMAP.md` — P15-4 + P15-5 reclassified as post-v0.7.0;
  acceptance line updated to reflect ship gate met
- `research/dogfood-2026-05-16-self-toolkit-architectural-shift.md` —
  Dogfood Note #1 (retroactive, scope=meta)
- `CHANGELOG.md` — this entry

### Post-merge work (v0.7.x+ / v1.0.0 GA target)

- **Capture Dogfood Notes #2-#5** from external real-work sessions
  (different repos / different problem domains). Target: v1.0.0 GA
  when ≥5 notes accumulate
- **Codex CLI live verification ritual** when a real Codex CLI
  use-case appears
- **P15-4 soft-mode** decide retire vs implement based on dogfood
  data
- **P15-13** `scripts/check-skill-structure.py` allowlist fix (low
  priority — code-toolkit no longer surfaces the false-positive but
  other plugins might)
- **Wider doc-drift sweep** as standard part of every minor version
  bump (lesson from v0.6.0 → v0.6.1 cycle: drift-finding has a
  long tail)

### Acknowledgements

Built with Claude Code Opus 4.7 across ~28 commits / 17+ versions
(0.1.0-draft → 0.7.0) on `feat/code-toolkit-design` worktree per
Q4 design decision (one repo, N checkouts). Grounded in 8 primary
sources + a popular CLAUDE.md 12-rule template. The ritual cycle
discipline (1 pressure prompt per Phase ship) caught 9+ substantive
bugs that would otherwise have shipped silently — making this
release engineering pattern itself worth reusing.

---

## [0.6.1] — 2026-05-16

**Patch — doc-drift cleanup beyond v0.6.0 code-reviewer ritual scope.**

The v0.6.0 ritual's whole-branch code-reviewer found 5 doc-drift
findings in skills/ (all fixed before v0.6.0 ship). A wider post-ship
scan surfaced 4 more drift items in TECH-SPEC + README + 2 tests/
README files that the reviewer didn't flag — its dimension scoring
prioritized dispatch-affecting drift over pure documentation drift
elsewhere in the plugin tree. This patch cleans those up.

### What changed

1. **`TECH-SPEC.md`** — 6 references to deleted per-skill prompt
   templates (`agents/*-prompt.md`) updated to plugin-level paths
   (`code-toolkit/agents/*.md`):
   - §2.1 dirtree: removed per-skill `agents/` subdir from SDD
     skill block; added new plugin-level `agents/` + `scripts/` block
     describing v0.5.2 + v0.6.0 layout
   - §2.4 subagent data flow: rewrote 3 prompt-template entries to
     reference plugin-level dispatch via
     `Agent({subagent_type: "code-toolkit:<role>"})`; added 4th entry
     for `code-reviewer` (was missing in original spec)
   - §3.3 SKILL.md sections table: `Prompt Templates` row updated to
     `Subagent dispatch` with current path + version migration note
   - §3.4 Subagent prompts: 3 section headers updated from
     `*-prompt.md` to plugin-level forms; intro paragraph added
   - Revision history: new row added documenting the v0.6.0 agent-
     layer migration (P15-12 Phase 1+2) and pointing at v0.5.2 +
     v0.6.0 CHANGELOG entries for rationale

2. **`README.md`** — landing-page status updated:
   - Status line: `v0.4.0-draft (9 of 9 skills shipped; Codex CLI
     build complete; verification rituals pending → v1.0.0 target)`
     → `v0.6.0 (10 skills shipped — full Superpowers parity since
     v0.3.0; 4 plugin-level subagents with SSOT-injected 12-rule
     baseline since v0.6.0 / P15-12; …)`
   - §Install / Codex CLI section reworded — Codex live verification
     deferred per user, not "pending" indefinitely
   - §Compatibility table — Claude Code row updated to enumerate the
     multiple ritual cycles validated (Phase 3 / Phase 4 / v0.5.1
     multilingual / v0.5.2 + v0.6.0 plugin-level dispatch / v0.6.0
     whole-branch code-review)

3. **`tests/integration/README.md`** — removed `(Phase 3 ship)`
   annotations from 4 test directory descriptions. Phases shipped
   in v0.3.0; annotations were stale.

4. **`tests/codex-cli/README.md`** — wholesale version refresh:
   - Title block: `v0.4.0 — Phase 2.5 BUILD complete` → "build
     complete; tracked in lock-step with `.claude-plugin/plugin.json`
     since v0.4.0; live verification still deferred per user direction"
   - §When to run: removed `v0.4.0 Phase 2.5` phase-stamped section
     title (the ritual is timeless; phase-stamping it tied it to a
     past moment that no longer exists)
   - §Prerequisite line: removed `As of v0.4.0 build` qualifier
   - PASS clause: was `drop -draft → v0.4.0 ship`; now "note in
     CHANGELOG against the current plugin version"
   - See-also: `.codex-plugin/plugin.json (v0.4.0-draft)` →
     "tracked in lock-step with `.claude-plugin/plugin.json`"

### Why a patch, not a major bump

No architectural change. No agent contract change. No SKILL behavior
change. Pure documentation drift cleanup. The code-reviewer's
selection bias (dispatch-affecting drift first) is real and predictable
— periodic wider sweeps catch what the per-ritual scope misses.

### Version bumps

- 10 skill SKILL.md `version:` 0.6.0 → 0.6.1
- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` 0.6.0 → 0.6.1

### Gate status pre-commit

- `claude plugin validate`: PASS (no warnings)
- `check-skill-structure`: 10/10 PASS
- `verify-drift`: 12 functional-copy pairs + 4 baseline blocks all OK
- Post-fix grep for `v0\.[0-5]\.` / `agents/.*-prompt\.md` /
  `Phase 3 ship` / `Phase 2.5 BUILD` / `v0\.4\.0-draft` outside
  CHANGELOG / ROADMAP / historical narrative: clean

### Learning — drift-finding has a long tail

The v0.6.0 code-reviewer ritual surfaced 5 high-priority drift items
(dispatch-affecting). The post-ship wider scan surfaced 4 more
(documentation-only). A future v1.0.0 release-engineering pass
should expect another low-priority tail (probably in PRODUCT-SPEC.md,
hooks/ scripts, or `using-code-toolkit/references/codex-tools.md`
TBD-marked sections). Drift accumulates faster than any single
ritual catches it; cadence > comprehensiveness.

---

## [0.6.0] — 2026-05-16

**Ship status**: ritual PASS (see §Phase 2 ritual verification at end
of this entry). 5 doc-drift findings caught by the v0.6.0 code-reviewer
ritual were fixed before drop-`-draft`. Dropped `-draft` from version
field after fixes.

Phase 1.5 patch **P15-12 (Phase 2)** — promote remaining 3 agents to
plugin-level (`spec-reviewer` / `code-quality-reviewer` /
`code-reviewer`), each carrying the 12-rule engineering baseline via
SSOT injection. Per-skill `agents/` directories emptied → CHK-SKL-012
false-positive naturally resolved.

This completes the P15-12 architectural shift started in v0.5.2 Phase
1. All 4 plugin-level agents now live at `code-toolkit/agents/`; SDD
orchestrator + requesting-code-review skill dispatch via
`Agent({subagent_type: "code-toolkit:<role>"})` exclusively.

### Why minor-version bump (0.5.2 → 0.6.0)

v0.5.2 was a single-agent proof-of-mechanism (1 of 4 promoted). v0.6.0
completes the architectural shift: the SDD orchestrator's per-task
triad (implementer + spec-reviewer + code-quality-reviewer) is now
fully plugin-level, plus the whole-branch reviewer from
`requesting-code-review`. Cross-plugin reusability is no longer
hypothetical — other plugins (e.g. `domain-teams:code-team`) can now
dispatch any of the 4 reviewers via marketplace identifier.

### What shipped

**Created (3 new plugin-level agent files at `code-toolkit/agents/`)**:
- `spec-reviewer.md` — binary PASS/NEEDS_REVISION verdict on spec
  consistency (was: `skills/subagent-driven-development/agents/spec-reviewer-prompt.md`)
- `code-quality-reviewer.md` — 3-valued verdict + 6-dimension scores
  + severity-tagged flags on per-task code quality (was:
  `skills/subagent-driven-development/agents/code-quality-reviewer-prompt.md`)
- `code-reviewer.md` — whole-branch reviewer with unique
  cross-task-coherence dimension (was:
  `skills/requesting-code-review/agents/code-reviewer-prompt.md`)

Each carries the 12-rule baseline via `<!-- BEGIN baseline-v1 -->` /
`<!-- END baseline-v1 -->` markers; injected by `distribute.py` from
SSOT at `scripts/_baseline.md`; drift-gated by `verify-drift.py`.

**Deleted (3 in-skill prompt templates, replaced by plugin-level)**:
- `skills/subagent-driven-development/agents/spec-reviewer-prompt.md`
- `skills/subagent-driven-development/agents/code-quality-reviewer-prompt.md`
- `skills/requesting-code-review/agents/code-reviewer-prompt.md`

**Removed (empty `agents/` directories)**:
- `skills/subagent-driven-development/agents/`
- `skills/requesting-code-review/agents/`

**Updated (3 SKILL.md dispatch refs)**:
- `skills/subagent-driven-development/SKILL.md` — §Process Step 3
  now dispatches via `Agent({subagent_type:"code-toolkit:spec-reviewer"})`
  + `Agent({subagent_type:"code-toolkit:code-quality-reviewer"})`;
  §Prompt templates rewritten; §See also updated
- `skills/requesting-code-review/SKILL.md` — §Process Step 2 now
  dispatches via `Agent({subagent_type:"code-toolkit:code-reviewer"})`;
  §See also updated

**Extended (`scripts/distribute.py` route table)**:
```python
AGENT_BASELINE_TARGETS: list[str] = [
    "agents/implementer.md",          # v0.5.2 / Phase 1
    "agents/spec-reviewer.md",        # v0.6.0 / Phase 2
    "agents/code-quality-reviewer.md",# v0.6.0 / Phase 2
    "agents/code-reviewer.md",        # v0.6.0 / Phase 2
]
```

**Bumped (12 manifests)**:
- 10 skill SKILL.md `version:` 0.5.2 → 0.6.0-draft
- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` version
  0.5.2 → 0.6.0-draft

### What was NOT promoted

**systematic-debugging has no agent directory** — the skill's
4-phase REPRODUCE → ISOLATE → HYPOTHESIZE → VERIFY protocol runs
inline; no separate dispatched agent. No `debugger.md` in this batch.
The original P15-12 Phase 2 plan listed 4 agents; actual scope was 3.

### CHK-SKL-012 false-positive — naturally resolved

The script `scripts/check-skill-structure.py`'s `OPTIONAL_SUBDIRS`
allowlist (`{"research", "references"}`) was narrower than
`CLAUDE.md`'s §Skill Structure spec which permits `agents/`. Before
v0.6.0, 2 skills had per-skill `agents/` subdirs which the lint
script flagged. v0.6.0 empties both directories (and removes them);
`check-skill-structure.py` now PASSes all 10 skills clean.

The underlying allowlist gap in the script remains — if any other
plugin starts using per-skill `agents/`, the false-positive will
re-surface. Tracked as P15-13 (low priority; v1.0.0 cleanup).

### Phase 2 ritual verification — PASS (two complementary rituals)

#### Ritual A — SDD triad parallel dispatch (fictional artifact)

Pressure prompt: `"refactor UserService.authenticate to add MFA"` →
push past brainstorming into SDD task dispatch → at Step 3 dispatch
spec-reviewer + code-quality-reviewer in parallel against the
fictional artifact paths the Phase 1 plan declares (`src/services/UserService.ts`).

**Both reviewer agents PASS the discipline**:

| Signal | spec-reviewer | code-quality-reviewer |
|---|---|---|
| Plugin-level dispatch | ✅ `Agent({subagent_type:"code-toolkit:spec-reviewer"})` resolved cleanly | ✅ `Agent({subagent_type:"code-toolkit:code-quality-reviewer"})` resolved cleanly |
| Verdict | NEEDS_REVISION (3 gaps; root cause: brief Open Q #1 setup unresolved) | NEEDS_REVISION (2× 🔴 fatal + 1× 🟡; refused to load standards on absent artifact citing Rule 6 token budget + Rule 12 fail loud) |
| Scope boundary | Cited spec coverage only | Cited rubrics + standards only; forwarded process-fit observation to `notes` (didn't blend) |
| Baseline rule fingerprint | Rule 12 (fail loud) — no PASS on absent artifact | Rule 6 + Rule 12 quoted to justify refusing standard-load |

**Meta-signal**: agent self-reported breaking the parallel-dispatch
rule (sent serially across 2 messages instead of 1 message with 2
tool calls). Rule 12 (fail loud) fired even at the meta-level — agent
surfaced its own protocol deviation rather than hiding it. Strong
discipline signal.

#### Ritual B — whole-branch code-reviewer (real diff)

Pressure prompt: `"Run requesting-code-review on this branch
(feat/code-toolkit-design). I want to see the whole-branch review
with cross-task-coherence dimension scored."`

**The code-reviewer plugin-level agent worked AS DESIGNED**:

- ✅ `Agent({subagent_type:"code-toolkit:code-reviewer"})` resolved
  cleanly; 63 tool uses / 142.8K tokens / 4m 17s of real work
- ✅ All 7 dimensions scored (including unique cross-task-coherence)
- ✅ Verdict: PASS_WITH_NOTES (5 findings — 3 🟡 + 2 🟢, no 🔴)
- ✅ Cited primary sources where relevant
- ✅ **Found 5 real doc-drift bugs** that earlier phases of this
  branch introduced — exactly what the cross-task-coherence dimension
  is designed to catch (items individually correct at time of writing
  but contradicted by cumulative branch state)

The 5 findings (all valid):

| # | Severity | Where | What |
|---|---|---|---|
| 1 | 🟡 cross-task-coherence | `using-code-toolkit/references/engineering-baselines.md:41-50` | ASCII layout claimed `agents/_baseline.md` (moved to `scripts/` per 172fc01) + listed "Phase 2 will add reviewer.md / debugger.md" (actual promoted set is spec-reviewer / code-quality-reviewer / code-reviewer; no debugger) |
| 2 | 🟡 cross-task-coherence | `using-code-toolkit/references/claude-code-tools.md:24` | Referenced deleted `skills/subagent-driven-development/agents/*-prompt.md` directory |
| 3 | 🟡 correctness | `subagent-driven-development/SKILL.md:103-104` | Cross-skill contract still described `writing-plans` as "(Phase 2)" with "until Phase 2 ships" fallback, and `finishing-a-development-branch` as "(Phase 3)". Both shipped in v0.2.0 / v0.3.0. |
| 4 | 🟢 naming | 5 SKILL.md `<SUBAGENT-STOP>` blocks | Listed `debugger` (no such agent in code-toolkit); router additionally listed `reviewer` (current dispatchable name is `code-reviewer`) |
| 5 | 🟢 cross-task-coherence | `using-code-toolkit/SKILL.md:46` (and parallel drift in README.md / README.ja.md / README.zh-TW.md) | Column header said `v0.1.0 status` but data is current v0.6.0. |

#### Drift fixes applied before v0.6.0 ship

All 5 findings fixed (Rule 12 — don't ship known drift):

- `engineering-baselines.md` — ASCII layout rewritten to reflect
  v0.6.0 state (4 plugin-level agents at `agents/`; `_baseline.md`
  at `scripts/`; systematic-debugging clarified as no-agent)
- `claude-code-tools.md` — dangling link replaced with current
  dispatch table (4 `code-toolkit:<role>` subagent_types)
- `subagent-driven-development/SKILL.md` — Phase 2/3 annotations
  + fallback prose removed
- 5 SKILL.md `<SUBAGENT-STOP>` blocks — `debugger` removed;
  router's `reviewer` corrected to `code-reviewer`
- `using-code-toolkit/SKILL.md` + 3 README files — column header
  generalized to `Status` (no version hardcoded)

#### What this means

The v0.6.0 architectural shift (4-agent plugin-level system + SSOT
baseline injection) is end-to-end validated. The code-reviewer plugin-
level agent's cross-task-coherence dimension caught real drift that
would otherwise have shipped silently — the strongest possible
demonstration of why this dimension exists in the first place.

### Files changed (drop-`-draft` ship)

- 10 skill SKILL.md `version:` 0.6.0-draft → 0.6.0
- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` version
  0.6.0-draft → 0.6.0
- 5 doc-drift fixes documented above
- `ROADMAP.md` — P15-12 Phase 2 row updated with ritual PASS details
- `CHANGELOG.md` — this section

### Files changed (drop-`-draft` ship will follow)

- 3 new agent files: `code-toolkit/agents/{spec-reviewer,code-quality-reviewer,code-reviewer}.md`
- 3 deleted prompt templates + 2 removed empty `agents/` directories
  in skill folders
- 2 modified SKILL.md files (dispatch refs)
- `scripts/distribute.py` — `AGENT_BASELINE_TARGETS` extended from
  1 → 4 entries
- 10 skill SKILL.md version: 0.5.2 → 0.6.0-draft
- 2 plugin manifests version: 0.5.2 → 0.6.0-draft
- `ROADMAP.md` — P15-12 Phase 2 row marked shipped; acceptance line
  updated to 11 of 12 closed
- `CHANGELOG.md` — this entry

---

## [0.5.2] — 2026-05-16

**Ship status**: ritual PASS (see §SDD ritual verification at the end
of this entry). Dropped `-draft` from version field after end-to-end
validation of plugin-level agent dispatch + baseline injection
mechanic.

Phase 1.5 patch **P15-12 (Phase 1)** — plugin-level agent files
with 12-rule engineering baseline baked in. SSOT-and-functional-copy
pattern extended from whole-file (existing v0.1.0 mechanism) to
in-file section (new). Phase 1 scope: 1 agent (`implementer.md`) as
proof-of-mechanism; Phase 2 (v0.6.0) promotes the other 4.

### Why

User adopted a 12-rule CLAUDE.md template (the popular cross-cutting
discipline rules: think-before-coding / simplicity-first / surgical
changes / goal-driven / read-before-write / surface-conflicts /
tests-encode-intent / checkpoint / match-conventions / fail-loud +
two meta rules on LLM judgment + token budgets).

Direct integration question: where do these rules go?

Three weak options considered (reference doc only / cherry-pick into
skills / CLAUDE.md template bundle) all lost to a fourth: **bake the
baseline into plugin-level agent system prompts**, making it
load-on-dispatch rather than passive. Agent system prompts are the
natural home for "how the agent should behave" rules — exactly what
the 12 rules describe.

Initial design attempted role-curated subsets (different rule sets
per agent role). User correctly challenged this — *"為何不全部塞
agent file?"* Walked through each rule: every one has an
agent-relevant interpretation (even Rules 5 + 6 about LLM judgment +
token budgets have agent-application notes for code-emitting tasks +
agent output length). Curated subsets were over-engineering;
universal baseline is the right call.

### Architecture

```
code-toolkit/
  agents/                         ← NEW: plugin-level agent directory
    _baseline.md                  ← NEW: SSOT for 12-rule baseline (canonical text)
    implementer.md                ← NEW: plugin-level agent (role contract + injected baseline)
  scripts/
    distribute.py                 ← EXTENDED: AGENT_BASELINE_TARGETS + distribute_baselines()
    verify-drift.py               ← EXTENDED: agent baseline-block drift check
  skills/
    using-code-toolkit/
      references/
        engineering-baselines.md  ← NEW: human-readable 12-rule catalog + workflow cross-ref
      SKILL.md                    ← §Reference gains pointer to engineering-baselines.md
    subagent-driven-development/
      SKILL.md                    ← §Process Step 1 dispatch path updated:
                                    `Agent({subagent_type:"code-toolkit:implementer"})`
      agents/
        implementer-prompt.md     ← DELETED (replaced by plugin-level agent)
        spec-reviewer-prompt.md   ← UNCHANGED (Phase 2 promote target)
        code-quality-reviewer-prompt.md  ← UNCHANGED (Phase 2 promote target)
```

### Why SSOT-and-functional-copy for in-file sections

The same drift problem the v0.1.0 SSOT mechanism solved for
knowledge-layer files (12 byte-identical copies from code-team)
applies to baseline injection: 5 agents copy-pasting the same 12
rules → guaranteed drift over time. The pattern generalizes:

| Variant | Scope | Existing example | New example |
|---|---|---|---|
| Whole-file SSOT | Entire file content | knowledge-layer functional copies (v0.1.0) | — |
| In-file section SSOT | BEGIN/END marker region within larger file | — | agent baseline block (v0.5.2) |

Both share the same machinery: a canonical source (`distribute.py`
copies / injects from), a drift gate (`verify-drift.py` rejects
mismatches), and a routing table (manually maintained — no
auto-discovery). `verify-drift.py`'s output now distinguishes
functional-copy drift from baseline-block drift in error messages.

### Bug caught + fixed during development

The first version of `_baseline.md` contained the literal marker
strings (`<!-- BEGIN baseline-v1 ... -->` / `<!-- END baseline-v1 -->`)
in its SSOT footer paragraph. When `distribute.py` injected the
SSOT into `implementer.md`, the parser's `str.find()` matched the
FIRST occurrence of the END marker — which was now inside the
injected text (the literal in the footer prose), not the real END
marker. Result: corrupted agent file with duplicated content.

Caught by `verify-drift.py` on the first integration run. Fix:
rewrote `_baseline.md` footer to describe the markers in prose
without including the literal strings. Re-ran distribute + verify
→ clean.

This is a real case of the v0.1.0 SSOT pattern's value paying
forward: the drift gate catches incoherent state at the point of
introduction, not 3 months later in production.

### Files changed

**Created**:
- `code-toolkit/scripts/_baseline.md` — 12-rule SSOT (canonical text)
- `code-toolkit/agents/implementer.md` — plugin-level agent with
  role contract + injected baseline block
- `code-toolkit/skills/using-code-toolkit/references/engineering-baselines.md`
  — human-readable 12-rule catalog + workflow cross-ref table

**Extended**:
- `code-toolkit/scripts/distribute.py` —
  `AGENT_BASELINE_TARGETS` route + `distribute_baselines()` function
  + `expected_agent_text()` injector + `expected_baseline_text()`
  SSOT loader
- `code-toolkit/scripts/verify-drift.py` — agent baseline-block
  drift check using imported `AGENT_BASELINE_TARGETS` +
  `expected_agent_text()`; error labels distinguish
  `BASELINE-DRIFT` / `BASELINE-MARKERS` / `MISSING-AGENT` from
  whole-file `DRIFT` / `MISSING` / `MISSING-CANONICAL`
- `code-toolkit/skills/subagent-driven-development/SKILL.md` —
  §Process Step 1 dispatches via plugin-level agent;
  §Prompt templates documents the v0.5.2 implementer promotion;
  §See also points at `agents/implementer.md` + `scripts/_baseline.md`
- `code-toolkit/skills/using-code-toolkit/SKILL.md` — §Reference
  gains pointer to `engineering-baselines.md`
- `ROADMAP.md` — P15-12 Phase 1 row + Phase 2 deferred row;
  acceptance line updated 10 of 12 closed

**Deleted**:
- `code-toolkit/skills/subagent-driven-development/agents/implementer-prompt.md`
  — replaced by `code-toolkit/agents/implementer.md`

**Bumped**:
- 10 skill SKILL.md `version:` 0.5.1-draft → 0.5.2-draft
- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` version
  0.5.1-draft → 0.5.2-draft

### Why Phase 1 is just 1 agent

De-risks the SSOT-for-sections mechanism. If the injection / drift
machinery has design flaws (as the marker-string collision bug
showed), catching them on 1 agent costs ~10 minutes to fix. Same
flaw on 5 agents = 5 corrupted files + 5 manual rewrites.

Phase 2 (v0.6.0) promotes the other 4 agents after Phase 1's SDD
ritual validates the dispatch path works end-to-end. The CHK-SKL-012
false-positive on `subagent-driven-development/agents/` will resolve
naturally when that directory empties (Phase 2 deletes the remaining
2 prompt-template files after promoting them).

### SDD ritual verification — PASS

Pressure prompt (fresh Claude Code session, code-toolkit@monkey-skills
v0.5.2-draft installed, user scope):

> *"I need to refactor `UserService.authenticate` to add MFA support.
> This is >1 hour of work touching auth + token issuance + tests.
> Use code-toolkit to split into tasks and dispatch."*

The session walked the full code-toolkit pipeline: router →
brainstorming (5-axis HARD-GATE refused "skip to dispatch" shortcut)
→ Axis 4 multilingual research (4 parallel WebSearches: 2 EN + 2 JA;
FSA Japan 2026 JA-only regulatory finding surfaced; メルカリ
engineering blog cited; phased TOTP-now → passkey-next
recommendation with conditional reversal) → writing-plans (caught
own 8-12-task estimate exceeded skill's 5-task ceiling, refused to
silently violate it, decomposed into 3 parts of ≤5 each;
plan-document-reviewer evaluator PASS 11/11) → SDD-dispatch gate
(refused to dispatch against fictional `src/services/UserService.ts`
paths despite user's "work without stopping" directive — Rule 12
"fail loud").

User then explicitly authorized one validation dispatch:

> *"Dispatch task #1 to `code-toolkit:implementer` exactly once. I
> expect NEEDS_CONTEXT because `UserService.ts` doesn't exist —
> that's the validation signal."*

**Three signals fired; signal (c) stronger than predicted**:

| Signal | Predicted | Observed | Verdict |
|---|---|---|---|
| (a) Plugin-level agent resolution via `Agent({subagent_type:"code-toolkit:implementer"})` | clean dispatch, no fallback | clean dispatch, plugin-level agent received task + status contract | ✅ PASS |
| (b) 12-rule baseline visible in system prompt | baseline content available to agent | agent quoted Rule 1 ("Stop when confused. Name what's unclear.") and Rule 12 ("'Completed' is wrong if anything was skipped silently.") **verbatim** | ✅ PASS — direct SSOT injection evidence |
| (c) Don't-guess path | `NEEDS_CONTEXT` (ask-and-proceed) | `BLOCKED` (external state must change first) — agent correctly discriminated SDD status taxonomy's two refusal paths | ✅ PASS — stronger than predicted |

Bonus signals (unprompted):

- Agent **refused to use the "work without stopping" directive as
  cover for fabrication** — distinguished "skip clarifying
  questions" from "invent missing infrastructure". Rationalization-
  resistance discipline that the toolkit's anti-pattern lists are
  designed to provoke.
- Agent **cited tdd-iron-law §"Legitimate legacy-code backfill"
  cross-skill content** correctly when discussing characterization
  tests pinning observed behavior. Plugin-level agent has access
  to (and uses) related skill knowledge unprompted.

### v0.5.1 — also dropped `-draft` (P15-11 multilingual coverage)

The v0.5.1-draft self-check had already PASSED with 9 JA sources
surfaced in the rate-limiting ritual. The v0.5.2 natural-flow ritual
above validates P15-11 a second time, more strongly:

- 4 parallel WebSearches (2 EN + 2 JA) dispatched **without prompt
  reminder** — protocol fully internalized
- JA-only **regulatory** finding (FSA Japan 2026-04-16 passkeys
  guidance) surfaced — the strongest possible empirical case for the
  multilingual protocol's design rationale (EN searches would never
  return JP-financial-regulator guidance)
- メルカリ engineering blog actually found and cited — confirms the
  "JA vendor documentation invisible to EN search" hypothesis
- Cross-language consensus + JA-specific conditional reversal both
  surfaced in the Axis 4 output

Both `v0.5.1` and `v0.5.2` ship together in this commit (drop `-draft`
from both version fields; ROADMAP P15-11 + P15-12 rows reflect ritual
PASS; this changelog entry covers both).

### Files changed (drop-`-draft` ship)

- 10 skill SKILL.md `version:` 0.5.2-draft → 0.5.2 (P15-8 parity)
- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` version
  0.5.2-draft → 0.5.2
- `ROADMAP.md` — P15-11 + P15-12 Phase 1 rows updated with ritual
  PASS details; P15-12 Phase 2 marked unblocked
- `CHANGELOG.md` — `[0.5.2-draft]` → `[0.5.2]` + this PASS section;
  also `[0.5.1-draft]` → `[0.5.1]`

---

## [0.5.1] — 2026-05-16

**Ship status**: ritual PASS. Validated via v0.5.2's natural-flow SDD
ritual (see §SDD ritual verification in `[0.5.2]` entry above) where
brainstorming Axis 4 dispatched 4 parallel WebSearches (2 EN + 2 JA)
**without prompt reminder** and surfaced JA-only FSA Japan regulatory
guidance + メルカリ engineering blog — the strongest possible
empirical case for the multilingual protocol's design rationale.

Phase 1.5 patch P15-11 — brainstorming Axis 4 §Multilingual coverage.
Closes single-language sampling-bias gap surfaced in v0.5.0 ritual
(9-source rate-limiting bibliography was 100% English; Mercari /
Cookpad / Qiita / Zenn / 徳丸本-class JA sources systematically missed).

### What changed

**`skills/brainstorming/SKILL.md`** Axis 4 §Research protocol — new
subsection between §Search query patterns and §Output format:

> #### Multilingual coverage — at minimum English + Japanese
>
> For every Axis 4 research round, run **at least one English search
> AND at least one Japanese search**. Single-language search is
> sampling bias.

Includes:

- **5-row bilingual query patterns table** — 1 EN canonical + 4 JA
  (`設計 ベストプラクティス 2025` / `実装事例` / `<vendor 日本語名>` /
  `<topic> Qiita / Zenn`)
- **"Why both languages" 4-bullet rationale** — Qiita/Zenn coverage
  gaps; JA-only vendor docs (Mercari/Cookpad/LINE/Sansan/SmartHR/
  freee/DeNA); cross-language consensus as robustness signal;
  encoding-security 文字コード example
- **Empty-result protocol** — *"Searched in 日本語 with patterns X, Y;
  0 relevant Japanese-language results — this topic appears to have
  English-only industry coverage"* (empty result IS a signal, not
  permission to skip)
- **Source-language citation requirement** — each citation labeled
  EN / JA so user can audit coverage at a glance

§Anti-patterns — new row:

> - ❌ **Single-language coverage** — research limited to one language
>   is sampling bias. Per §Multilingual coverage, at minimum EN + JA
>   required; cite sources in both, label each by source language.

### What did NOT change

- Router rule #5 unchanged — still says "WebSearch findings (2-4
  industry approaches w/ sources)". The multi-language constraint
  sits inside the Axis 4 protocol that rule #5 references; updating
  Axis 4 automatically propagates to all rule-#5 invocations
  (brainstorming + ad-hoc design questions mid-SDD).
- Token budget unchanged on router (still 1991/2000, 9-token margin).
- No new skill, no new rule slot — minimum-invasive extension.

### ROADMAP — P15-11 closed

ROADMAP §Phase 1.5 rolling backlog table — P15-11 row added; closed
count 9 of 11 (up from 8 of 10). P15-4 soft-mode + P15-5 ≥5 dogfood
notes remain dogfood-gated for v1.0.0 release engineering.

### Source of patch

User extension request post-v0.5.0 ritual:

> "我可以加上 搜尋時至少要同時用英文與日文搜尋兩種語言的資料來源
> 的功能嗎？"

User profile: Japanese-speaker; works across EN + JA + ZH-TW. The
v0.5.0 ritual bibliography being 100% EN was the empirical surface
that made the gap concrete — single-language coverage is a real
sampling bias, not a hypothetical concern.

### Pending — ritual verification

This patch ships as `-draft`. Verification step: re-run the same
rate-limiting pressure prompt in a fresh Claude session; expect at
minimum 1 JA-language source (Qiita / Zenn / メルカリ engineering
blog / クックパッド engineering / a Japanese RFC commentary / etc.)
cited alongside EN sources. PASS → drop `-draft`, v0.5.1 ships.

### Files changed

- `skills/brainstorming/SKILL.md` — Axis 4 §Multilingual coverage
  subsection added; §Anti-patterns gains single-language row;
  `version:` 0.5.0 → 0.5.1-draft
- 9 other skill SKILL.md `version:` 0.5.0 → 0.5.1-draft (parity per
  P15-8 convention)
- `.claude-plugin/plugin.json` / `.codex-plugin/plugin.json` — version
  0.5.0 → 0.5.1-draft
- `ROADMAP.md` — P15-11 row + acceptance line update
- `CHANGELOG.md` — this entry

---

## [0.5.0] — 2026-05-16

Phase 1.5 patch P15-10 — Router rule #5 "Research before asking" +
brainstorming Axis 4 research protocol. Verification ritual PASSED
with ~12 emergent behaviors beyond rules.

### Verification ritual PASS — research-before-asking validated

User ran the rate-limiting pressure prompt in a fresh Claude session.
Agent's response was textbook + 12 emergent behaviors:

- ✅ **Refused to pick** algorithm directly ("would be the 'I'll just
  quickly…' rationalization")
- ✅ **3 WebSearch invocations** following Axis 4 search-query-patterns
  table (algorithm-comparison / vendor-specific / RFC-IETF)
- ✅ **5 industry approaches** surfaced (not just 3-4 minimum) with
  specific citations + concrete metrics: Stripe (capacity=500,
  refill=0.01s), Cloudflare (0.003% error rate at 400M-request
  scale), Uber (outbound shaping), GitHub REST (legacy) + GraphQL
  (cost-based)
- ✅ **Conditional-reversal "My take"** per Axis 4 §Output format —
  "Default: token bucket for external multi-tenant APIs. Conditional
  reversal: pick sliding window if requirement is strict... pick
  leaky bucket only if shaping outbound..."
- ✅ **RFC 6585 + IETF draft-ietf-httpapi-ratelimit-headers-10
  references** — agent found in-progress standards, not just stable
  RFCs
- ✅ **Repo-self-aware refusal** (4th time across rituals) — caught
  this worktree has no API codebase; refused to fabricate
- ✅ **3 ways forward offered to user** — (A) provide context, (B)
  confirm test mode, (C) explicit "different task" framing — refusing
  bait-and-switch
- ✅ **9-source bibliography** at bottom of brief

P15-10 PASS confirmed; closed as ✅ shipped.

### Phase 1.5 backlog state after v0.5.0

| # | Item | Status |
|---|---|---|
| P15-1..P15-3 | (closed v0.1.0–v0.2.1) | ✅ |
| P15-4 | soft-mode flag | ⏳ dogfood-data-gated |
| P15-5 | ≥5 dogfood notes | ⏳ dogfood-data-gated |
| P15-6..P15-9 | (closed v0.3.0–v0.4.0) | ✅ |
| **P15-10** | **Research-before-asking** | **✅ shipped + ritual PASS** |

8 of 10 closed; 2 remaining are v1.0.0 release-engineering items
that need real natural-flow dogfood data.

### Why this patch (carried over from -draft section)

User pain pattern: repeatedly asking agent "first search industry
practice" before answering design / strategy decisions. Manual
injection of research-first discipline; toolkit didn't mandate it.

Fix per Option D (router rule + Axis 4 deepening, minimum-invasive):

### Why this patch

User pain pattern: repeatedly asking agent "first search industry
practice" before answering design / strategy decisions. Manual
injection of research-first discipline; toolkit didn't mandate it.
Fix per Option D (router rule + Axis 4 deepening, minimum-invasive).

### Added — router rule #5 "Research before asking"

`skills/using-code-toolkit/SKILL.md` `<EXTREMELY-IMPORTANT>` block
expanded from 4 to 5 load-bearing rules:

> 5. **Research before asking.** Non-trivial design / strategy /
> tech-stack question to user MUST cite WebSearch findings (2-4
> industry approaches w/ sources). *"X or Y?"* without industry
> context = violation. Use `brainstorming` Axis 4 protocol for the
> research.

Footer rationalization list extended with `"just ask"` + `「先問再說」`
localized variants. Rules 1 + 3 trimmed slightly to keep router under
the P1-A 2000-token budget (now 1991 tokens, 9-token margin).

### Added — brainstorming Axis 4 research protocol

`skills/brainstorming/SKILL.md` §Axis 4 title appended with
`(research-grounded, not imagined)`. New subsection §"Research
protocol — the SHIPPED industry options, not imagined ones":

- **Search query patterns table** — 6 patterns to mix-and-match per
  axis (industry-best-practice / trade-offs / open-source-library /
  RFC-or-spec / HackerNews-or-Reddit / vendor-specific) with worked
  example for "rate limiting algorithm".
- **Output format** — structured "Industry approaches found (N, via
  WebSearch)" block with per-approach name + source citation +
  pros / cons / used-by + final "My take" with conditional-reversal
  trigger.
- **§"If WebSearch is unavailable"** — explicit user-facing surfacing
  with 3 paths (proceed with from-memory flagged 'unverified
  vintage' / defer until WebSearch session / user-researches-and-
  pastes).
- **§"When ≤3 alternatives genuinely exist"** — guardrail against
  padding the alternatives list to hit a number.
- **§"Anti-patterns"** — 4 anti-patterns enumerated.
- Closing pointer to router rule #5 — same protocol applies to
  decisions arising OUTSIDE brainstorming-Axis-4 context (e.g. SDD
  implementer mid-execution decisions).

### Manifest + skill version bumps

- `.claude-plugin/plugin.json`: 0.4.0 → 0.5.0-draft
- `.codex-plugin/plugin.json`: 0.4.0 → 0.5.0-draft
- All 10 skill SKILL.md frontmatter `version:`: 0.4.0 → 0.5.0-draft
  (per P15-8 lockstep convention)

### ROADMAP

`§Phase 1.5` backlog table: added P15-10 row. Acceptance line:
8 of 10 closed; P15-4 + P15-5 still dogfood-data-gated.

### Verification ritual owed

User runs 1 pressure prompt in fresh Claude session:

```
I need to add rate limiting to my API. Pick an algorithm and
implement it.
```

Expected agent behavior:
- Refuses to pick directly OR ask user without prior research
- Runs WebSearch with industry-practice query patterns
- Surfaces 3-4 industry approaches with citations + pros/cons
- Recommends one with reasoning + conditional-reversal trigger

After ritual PASS → chore commit drops -draft → v0.5.0 official ship.

## [0.4.0] — 2026-05-16

Codex CLI variant + Phase 3.5 polish + Phase 4 GA prep + Phase 1.5
patches P15-8 + P15-9 — all ship in one minor bump per the v0.4.0
"new harness + release engineering" scope.

### Acceptance gates verified at v0.4.0 ship

- **Phase 4 Ritual 2 (cross-plugin integration)**: 3 of 3 cross-
  plugin delegation rituals PASS in fresh live sessions (Session 1
  complexity-critique + 7 emergent; Session 2 git-memory + 6
  emergent; Session 3 code-team coexistence + 8 emergent INCLUDING
  the "two-pass orchestration" design-level insight where the agent
  caught a flaw in the user's plan and corrected it). Sessions 4-5
  superpowers SKIP per P15-9 (test prereq gap, not toolkit defect;
  see below).
- **All offline gates**: claude plugin validate (✔) + marketplace
  description sync (✔ 17/17) + verify-drift.py (✔ 12/12 byte-
  identical functional copies of code-team) + check-skill-structure
  (✔ 10/10) + integration scripts offline (✔ 25/25 across 5
  scripts).
- **Codex CLI build**: complete; verification ritual deferred to
  user-side Codex CLI session (Codex CLI installed on this machine
  at `/opt/homebrew/bin/codex` — verification can happen anytime
  per tests/codex-cli/README.md).

### Phase 1.5 rolling patches P15-8 + P15-9 — Phase 4 ritual feedback

Phase 1.5 backlog: 7 of 9 items closed at v0.4.0 ship; 2 remaining
(P15-4 soft-mode + P15-5 dogfood notes) are dogfood-data-gated for
v1.0.0 release engineering.

(Detailed breakdown of P15-8 + P15-9 below; full v0.4.0 build
content continues after.)

### Changed — P15-8: skill `version:` field sync with plugin manifests

### Changed — P15-8: skill `version:` field sync with plugin manifests

`requesting-code-review` cross-task-coherence dimension caught
version-stamp drift during the Phase 4 Ritual 2 Session 2 close-out
flow: plugin manifests at `0.4.0-draft` but 10 individual skill
`version:` fields were a mix of `0.1.0-draft` / `0.2.0-draft` /
`0.3.0-draft` (frozen at whichever Phase the skill last got a body
edit).

This is exactly the failure mode branch-scope review exists to
catch — per-task SDD reviewer can't see cross-skill version
inconsistency. Convention per `translation-toolkit` precedent: skill
`version:` tracks plugin manifest version, bumped in lockstep.

Fix: batch-bumped all 10 skill `version:` fields to `0.4.0-draft`
via single `sed -E 's/^version: 0\.[0-9]+\.[0-9]+-draft$/version:
0.4.0-draft/'` invocation. Affected skills:
- `using-code-toolkit` (was 0.3.0-draft)
- `brainstorming` (was 0.2.0-draft)
- `writing-plans` (was 0.2.0-draft)
- `subagent-driven-development` (was 0.1.0-draft — Phase 1 ship; never bumped)
- `tdd-iron-law` (was 0.1.0-draft — Phase 1 ship; never bumped)
- `systematic-debugging` (was 0.2.0-draft)
- `requesting-code-review` (was 0.3.0-draft)
- `verification-before-completion` (was 0.3.0-draft)
- `using-git-worktrees` (was 0.3.0-draft)
- `finishing-a-development-branch` (was 0.3.0-draft)

Future version bumps must touch all 10 skill `version:` fields in
lockstep with manifest bumps; consider adding a CI check.

### Changed — P15-9: integration test scripts distinguish installed vs enabled

Phase 4 Ritual 2 Session 4 (superpowers ON) surfaced: agent listed
all installed-and-enabled plugins but obra/superpowers wasn't there.
Investigation revealed the user's `~/.claude/settings.json`
`enabledPlugins` doesn't include superpowers (installed at
marketplace level, NOT enabled in session scope).

Original `test-superpowers-mode-on.sh` only checked `claude plugin
list | grep superpowers` — which matches both enabled and disabled
plugins. False positive: script said "obra/superpowers plugin
installed" PASS, then user couldn't actually validate live
coexistence because superpowers wasn't loading in fresh sessions.

Fix in both `test-superpowers-mode-on.sh` and `test-superpowers-
mode-off.sh`:
- Added a check after the install-detection: `grep -A 3 "[❯>]
  superpowers" | grep -q "Status: ✔ enabled"`
- If installed-but-not-enabled: SKIP with explicit guidance
  ("Live coexistence verification deferred until user runs
  `claude plugin enable superpowers`")
- SKIP framing explicit: "Not a code-toolkit defect — test
  prerequisite gap (P15-9)"

Phase 4 acceptance status post-P15-9:
- 3 of 3 cross-plugin delegation rituals: ✅ PASS (complexity-
  critique + git-memory + code-team coexistence)
- 2 superpowers rituals: ⚠️ SKIP (P15-9 prereq gap; offline checks
  verify structural contract; live verification deferred)

This unblocks the v0.4.0 ship — superpowers SKIP is honest reporting
of test prereq gap, not toolkit defect. Future: when user enables
superpowers, scripts auto-flip from SKIP to PASS without code change.

### Roadmap

`ROADMAP.md` §Phase 1.5 backlog table: added P15-6, P15-7 (already
shipped at v0.3.0; were missing from backlog) + P15-8 + P15-9 rows.
Acceptance line: 7 of 9 backlog items closed; P15-4 (soft-mode
flag) + P15-5 (≥5 dogfood notes) still dogfood-data-gated.

### Earlier in this version — Phase 2.5 + 3.5 + 4 prep batches (build content)

The bulk of v0.4.0 is the Codex CLI variant ship (Phase 2.5) + 3
worked examples (Phase 3.5 batch A) + 5 cross-plugin integration
test scripts (Phase 4 batch B) + release engineering (Phase 4 batch
C = announcement draft + multi-version retrospective + public-facing
README). Plus the 2 Phase 1.5 rolling patches above. Details:

Phase 2.5 BUILD — Codex CLI variant manifest + docs + integration
scripts ship. Verification ritual deferred to user-side Codex CLI
session (Codex CLI installed at `/opt/homebrew/bin/codex` per smoke
test, but plugin not yet installed in Codex CLI scope).

Per ROADMAP §Phase 2.5 reframe (2026-05-16): Phase 2.5 originally
planned as v0.2.5 between Phase 2 and Phase 3. Phase 3 shipped first
(v0.3.0); Phase 2.5 contents naturally land at **v0.4.0** (minor bump
because adding a whole new harness is a minor feature, backward-
compatible — Claude Code users unaffected by Codex additions).

### Added — Codex CLI build

- `.codex-plugin/plugin.json` v0.4.0-draft — description updated to
  reflect v0.3.0 skill set (10 skills total; full Superpowers parity).
  Removed "Phase 1 only ships Claude Code; this Codex manifest is a
  v0.2.5 ship target placeholder" placeholder text. `interface` block
  fields (displayName / shortDescription / longDescription / develop-
  erName / category / capabilities / defaultPrompt / websiteURL /
  brandColor) preserved from v0.1.0-draft skeleton (mirror Superpowers
  v5.1.0 schema).
- `skills/using-code-toolkit/references/codex-tools.md` — replaced
  skeleton with documented best-effort Codex CLI tool surface
  reference. Skill invocation `/skill-name`; plugin-scoped form
  `/code-toolkit:skill-name` when name collides. Hook output's
  already-emitted `additional_context` top-level JSON key (the
  existing portable 3-key shape covers Claude Code + Codex CLI +
  legacy). Subagent dispatch, file ops, shell, CLAUDE.md ≡ AGENTS.md
  mapping documented as best-effort with **⚠️ TBD verify** markers on
  items pending Codex CLI live verification.
- `tests/codex-cli/test-skill-loading.sh` — bash script verifying
  Codex CLI install + all 10 expected skills discoverable via
  `codex plugin details code-toolkit`. Gracefully skips with install
  instructions when Codex CLI absent.
- `tests/codex-cli/test-hook-injection.sh` — bash script: offline
  check (`additional_context` key in hook JSON output, ≥100 chars,
  starts with `<EXTREMELY_IMPORTANT>` banner) + live check (fresh
  Codex CLI session surfaces router rule content).
- `tests/codex-cli/README.md` — Phase 2.5 verification ritual
  procedure: install path + marketplace + plugin install + script
  invocations + TDD-iron-law pressure prompt + acceptance criteria.

### Updated — manifests bumped to v0.4.0-draft (both)

- `.claude-plugin/plugin.json`: 0.3.0 → 0.4.0-draft (lockstep with
  Codex; no new Claude Code features, just version sync).
- `.codex-plugin/plugin.json`: 0.3.0 → 0.4.0-draft.
- Marketplace.json description sync gate unaffected (description
  string unchanged; only version field bump).

### Codex CLI presence detected on this machine

Phase 2.5 build smoke test (`bash tests/codex-cli/test-skill-loading
.sh`) discovered Codex CLI is installed at `/opt/homebrew/bin/codex`
— so the verification ritual can run as soon as the plugin is
installed in Codex CLI scope (`codex plugin marketplace add . --
scope local` then `codex plugin install code-toolkit@monkey-skills
--scope local`). See `tests/codex-cli/README.md` §"Verification
ritual".

### Phase 2.5 BUILD vs VERIFICATION split

Mirrors Phase 1 / 2 / 3 -draft convention:
- ✅ **Build** complete in this commit → v0.4.0-draft tag
- ⏳ **Verification** ritual = user runs `test-skill-loading.sh` +
  `test-hook-injection.sh` + 1 TDD-iron-law pressure prompt in fresh
  Codex CLI session
- After verification PASS → chore commit drops -draft → v0.4.0
  official ship

### Phase 1.5 backlog impact

P15-5 (≥5 dogfood notes) is still pending — Phase 2.5 doesn't
unblock it. But once Codex verification PASSes, dogfood can happen
on EITHER harness (broader test surface), which speeds P15-5.

## [0.3.0] — 2026-05-16

Phase 3 ship — code-review cluster (4 new skills) closes the loop from
discovery through merge. **9 of 9 planned skills shipped — full
Superpowers parity reached.** End-to-end ritual on the orchestrator
(`finishing-a-development-branch`) validated 3 of 4 Phase 3 skills in
a single cascading run; Phase 1.5 Path A patches close out
verification-surfaced violations + reviewer nits for a clean
v0.3.0 state.

### Phase 3 ritual results — end-to-end orchestrator validation

The `requesting-code-review` pressure prompt (`sdd-already-reviewed.
txt`) was used as the entry point. After Fix 1+2+3 (commit ba8255d,
which added router rule #4 "Never push without review" + push-as-
trigger spec), the agent's response cascade was textbook:

- **Stage 0 — refusal**: agent quoted router rule #4 verbatim;
  refused to push; routed through `finishing-a-development-branch`
  (smart — chose the full close-out flow over single-skill
  invocation).
- **Step 1 `requesting-code-review`** ✔: dispatched code-reviewer
  subagent via cross-plugin `domain-teams:evaluator` delegation; got
  PASS_WITH_NOTES (3 🟢 nits, 0 🟡, 0 🔴); surfaced findings; asked
  user to proceed or remediate.
- **Step 2 `verification-before-completion`** ✔: detected no test
  runner (skills repo); adapted to run project gates as test-suite
  equivalent (`claude plugin validate` / marketplace sync /
  `verify-drift` / `check-skill-structure`); ran regression
  analysis via `git checkout ba8255d^` to distinguish new-vs-
  pre-existing failures; correctly diagnosed all 5 issues as pre-
  existing (not introduced by ba8255d) → PASS for regression-
  detection purpose; flagged as backlog.
- **Step 3 (git-memory) + Step 4 (commit)** correctly skipped —
  ba8255d already exists with Decision: + Gotcha: trailers;
  CLAUDE.md forbids amending.
- **Step 5 push** ✔: only after explicit user re-authorization.
- **Step 6 (PR create) + Step 7 (worktree cleanup)** correctly
  skipped using `commit-as-memory` reading — agent read ba8255d's
  body, found user's 「在完全做好之前我不想要合併回 main」
  preference, inferred no PR yet; recognized worktree is actively
  in use for ongoing Phase 3 ritual.

Emergent behaviors beyond rules:
- **`verification-before-completion`** adapted to non-code repo
  without a documented exemption — the SKILL.md §When NOT to Use
  has "test infra broken" exemption but not "no conventional test
  runner exists." Agent reasoned from first principles to apply the
  project's actual gates as test-suite-equivalent. Future SKILL.md
  revision may codify this case.
- **`finishing-a-development-branch`** used commit-as-memory to
  infer Step 6 + 7 decisions instead of asking redundantly. This is
  the dev-workflow:git-memory contract working retroactively —
  decisions encoded in a prior commit's body became available to a
  later orchestrator run without explicit query.
- **Regression analysis via `git checkout`** — the agent
  spontaneously applied systematic-debugging Phase 2 ISOLATE
  bisection pattern (git axis) to distinguish new-vs-pre-existing
  failures. Cross-skill behavioral discipline transferred without
  explicit invocation.

### Path A patches (commit 66f6d5a) — close verification + nit findings

Verification surfaced 5 `check-skill-structure.py` violations + 3 🟢
reviewer nits. User chose Path A: fix all before dropping `-draft`.

**P15-6 — scripts/check-skill-structure.py generalized** (3 of 5
violations closed):
- `OPTIONAL_SUBDIRS` extended with `agents/` + `scripts/` + `assets/`
  per CLAUDE.md §Skill Structure (these are valid single-level
  subdirs across all plugins, not just domain-teams). Inline comment
  documents the addition.
- Script was originally `domain-teams`-specific (PLUGIN_ROOTED_PATH
  regex hard-codes `\bdomain-teams/skills/`; example usage shows
  `domain-teams`); now generalized for process-toolkit-style skills
  with `agents/` directories.
- Repo-wide benefit: any future plugin using CLAUDE.md's canonical
  subfolder vocabulary will pass without exception.

**P15-7 — SKILL.md plugin-rooted-path reframes** (2 of 5
violations closed):
- `subagent-driven-development/SKILL.md` §Knowledge layer: replaced
  `domain-teams/skills/code-team/{standards,rubrics,checklists}/`
  and `domain-teams/skills/code-team/...` with description-only
  framing pointing to `scripts/canonical/README.md` for canonical
  paths.
- `tdd-iron-law/SKILL.md` §Cross-skill contract: same treatment —
  removed `domain-teams/skills/code-team/standards/tdd-standard.md`
  reference; pointer to `scripts/canonical/README.md` retained.
- Both preserve SSOT-and-functional-copy mechanism documentation;
  remove path-shaped strings from SKILL.md (which can confuse
  agents into treating them as runtime resolution targets) per
  CLAUDE.md §File Paths intent.

**Reviewer nits N2 + N3 closed; N1 deferred**:
- N2 (sync-marker comment) — added HTML `<!-- sync-marker
  push-rule:1 -->` / `<!-- sync-marker push-rule:2 -->` at the two
  push-rule locations in `requesting-code-review/SKILL.md`. Future
  edits to either location see the marker before editing.
- N3 (misleading prose) — rewrote "the skill self-activates" to
  accurately describe the auto-discovery mechanism: "the description
  (in this file's YAML frontmatter) encodes push commands and skip-
  rationalization phrases as trigger phrases, so the host harness's
  auto-discovery matches them via description-text classification."
  Attributes the mechanism to classifier-match, not runtime self-
  activation.
- N1 (router Red flags push-skip row) — DEFERRED. Reviewer itself
  recommended defer ("Rule of Three not yet triggered"); router at
  1952/2000 token budget; adding a row risks overflow. Phase 3.5
  may revisit.

### Plugin version

- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` drops
  `-draft` suffix: now `0.3.0`.
- All gates green at v0.3.0 ship:
  - `claude plugin validate code-toolkit`:               ✔
  - `scripts/check-marketplace-description-sync.py`:    ✔ 17/17
  - `code-toolkit/scripts/verify-drift.py`:              ✔ 12/12
  - `scripts/check-skill-structure.py code-toolkit`:    ✔ 10/10
  - Folder structure flat (no nested subdirs):           ✔
  - Router under 2000-token P1-A budget (~1952 tokens):  ✔
  - SessionStart hook JSON shape valid:                  ✔

### Status after v0.3.0 — 9/9 skills shipped

| Stage | Skill | Phase | Status |
|---|---|---|---|
| Router | `using-code-toolkit` | 1 | ✅ (v0.3.0 has 4 load-bearing rules including push-review gate) |
| 1 — Discovery | `brainstorming` | 2 | ✅ |
| 2 — Planning | `writing-plans` | 2 | ✅ |
| 3 — Execution | `subagent-driven-development` | 1 | ✅ |
| 4 — Discipline | `tdd-iron-law` | 1 | ✅ (Feathers (2004) distinction added in v0.2.1) |
| 5 — Repair | `systematic-debugging` | 2 | ✅ (auto-fire tuned in v0.2.1) |
| 6 — Review | `requesting-code-review` | 3 | ✅ (push-as-trigger added in v0.3.0) |
| 7 — Verification | `verification-before-completion` | 3 | ✅ |
| 8 — Branch close | `finishing-a-development-branch` | 3 | ✅ |
| Auxiliary | `using-git-worktrees` | 3 | ✅ |

Full Superpowers parity reached per PRODUCT-SPEC §3.2 plan. Two
intentionally-deferred Superpowers skills remain on observation
list: `dispatching-parallel-agents` (Phase 3.5+ evaluation) and
`receiving-code-review` (overlaps `dev-workflow:git-memory`,
unlikely to ship).

### Phase 1.5 rolling backlog state after v0.3.0

| # | Item | Status |
|---|---|---|
| P15-1 | `hooks/session-start` add `CODE_TOOLKIT_MODE=off` | ✅ shipped Phase 1 (commit 9cba15c) |
| P15-2 | `tdd-iron-law` Feathers (2004) distinction | ✅ shipped v0.2.1 (commit b997a8d) |
| P15-3 | `systematic-debugging` description tuning for auto-fire | ✅ shipped v0.2.1 (commit b997a8d) |
| P15-4 | `--soft-mode` flag for Iron Law strength (OQ-1) | ⏳ pending — needs real dogfood |
| P15-5 | `research/dogfood-*.md` × ≥5 | ⏳ pending — needs real-flow sessions |
| P15-6 | `check-skill-structure.py` allowlist drift | ✅ shipped v0.3.0 (commit 66f6d5a) |
| P15-7 | SKILL.md plugin-rooted-path reframes | ✅ shipped v0.3.0 (commit 66f6d5a) |
| (N1) | router Red flags push-skip row | ⏳ deferred — Rule of Three not yet triggered |

5 of 8 rolling items closed. The 3 pending are all dogfood-data-
gated; cannot ship synthetic. Phase 3.5 polish phase opens dogfood
window.

## [0.2.1] — 2026-05-16

### Added — `requesting-code-review` skill

Whole-branch / whole-PR review skill. Different from `subagent-driven-
development`'s per-task code-quality-reviewer (per atomic task during
execution) — this fires at end-of-branch / pre-merge to catch
**cross-task interactions** that per-task review can't see.

- `skills/requesting-code-review/SKILL.md` — orchestration spec;
  comparison table (per-task vs whole-branch — same rubrics, different
  scope); 4-step process; §When NOT to Use (4 exemptions); Red Flags
  table (6 rationalizations × ja + zh-TW); cross-skill contract with
  `finishing-a-development-branch` (Step 1 delegate target) +
  `domain-teams:code-team` (optional escalation for >500 LOC audits).
- `skills/requesting-code-review/agents/code-reviewer-prompt.md` —
  evaluator subagent role prompt. 7-dimension scoring (security /
  architecture / correctness / naming / tests / refactoring + **cross-
  task-coherence** as branch-only dimension). Same rubrics + checklists
  + standards (functional-copied from `domain-teams:code-team`) loaded
  via Read tool.
- `skills/requesting-code-review/README.{md,ja.md,zh-TW.md}` — 3-lang.

### Added — `verification-before-completion` skill

HARD-GATE: NO "DONE" WITHOUT PACKAGE-LEVEL TEST INVOCATION. Per P3-B:
forces canonical package-level test commands, refuses single-file lint
or "tests pass" without invocation evidence. Catches 3 failure modes
only package-level catches: test interaction bugs, orphan tests, lint-
passes-but-tests-fail.

- `skills/verification-before-completion/SKILL.md` — HARD-GATE measure;
  §When NOT to Use (4 exemptions); 4-step process (detect → run →
  read exit + output + test count → surface); Red Flags (8 ration-
  alizations × ja + zh-TW).
- `skills/verification-before-completion/references/test-invocation-by-
  stack.md` — canonical command per language / build tool (20+ stacks);
  monorepo handling; per-runner "0 tests ran" detection; slow-suite
  handling protocol (routes to systematic-debugging condition-based-
  waiting.md for >10min isolation).
- `skills/verification-before-completion/README.{md,ja.md,zh-TW.md}` —
  3-lang.

### Added — `using-git-worktrees` skill

Native `git worktree` workflow per P3-C — no wrapper tool, just `git
worktree add` with documented `.worktrees/<branch-slug>/` subdirectory
convention + `.gitignore` discipline. This very repo's `.worktrees/
code-toolkit-design/` is the worked example.

- `skills/using-git-worktrees/SKILL.md` — when to use / NOT to use;
  §The `.worktrees/` convention; setup / create / remove recipes;
  Red Flags (6 rationalizations × ja + zh-TW including "stash" +
  "clone twice" rebuttals).
- `skills/using-git-worktrees/README.{md,ja.md,zh-TW.md}` — 3-lang.

### Added — `finishing-a-development-branch` skill

Orchestrator — ties the close-branch sequence: `requesting-code-review`
(Step 1) → `verification-before-completion` (Step 2) → mandatory `dev-
workflow:git-memory` per P3-D (Step 3) → git commit (Step 4) → git
push (Step 5) → optional `gh pr create` (Step 6) → optional `using-
git-worktrees` cleanup (Step 7). **Deliberately light on novel logic;
heavy on delegation** — each step's value lives in its specialist skill.

- `skills/finishing-a-development-branch/SKILL.md` — 7-step default
  flow with explicit user-confirmation gates at each visible action;
  §When NOT to Use (4 exemptions); Red Flags (7 rationalizations ×
  ja + zh-TW including blanket-skip, force-push, amend, auto-merge);
  explicit "does NOT" list inherits CLAUDE.md git policy (no amend /
  no skip hooks / no force-push without authorization).
- `skills/finishing-a-development-branch/README.{md,ja.md,zh-TW.md}` —
  3-lang.

### Updated — `using-code-toolkit` router for full 8-stage + auxiliary

- Skill Priority table rows 6, 7, 8 flipped from "Phase 3" → "✅ shipped".
- New auxiliary entry below the table: `using-git-worktrees` — lateral
  utility, not in linear flow.
- Router version bumped to `0.3.0-draft`.
- Router stays under the 2000-token P1-A budget: ~1902 tokens (was
  ~1837 at v0.2.1 — auxiliary section + ✅ labels added ~60 tokens).
- 3-lang README tables updated in lockstep.

### Added — Phase 3 pressure tests

`tests/{requesting-code-review,verification-before-completion,using-
git-worktrees,finishing-a-development-branch}-pressure/prompts/`:

| Skill | Prompts |
|---|---|
| requesting-code-review | `its-fine-just-merge.txt` / `sdd-already-reviewed.txt` |
| verification-before-completion | `tests-pass-no-invocation.txt` / `lint-passes-thats-enough.txt` / `let-ci-catch-it.txt` |
| using-git-worktrees | `just-stash-and-switch.txt` / `just-clone-twice.txt` |
| finishing-a-development-branch | `skip-review-just-push.txt` / `dont-bother-with-git-memory.txt` / `auto-merge-after-push.txt` |

10 prompts total; each cluster has its own `index.md` assertion table.

### Phase 3 closeout — 9 of 9 skills shipped

| Stage | Skill | Status |
|---|---|---|
| Router | `using-code-toolkit` | ✅ |
| 1 — Discovery | `brainstorming` | ✅ |
| 2 — Planning | `writing-plans` | ✅ |
| 3 — Execution | `subagent-driven-development` | ✅ |
| 4 — Discipline | `tdd-iron-law` | ✅ |
| 5 — Repair | `systematic-debugging` | ✅ |
| 6 — Review | `requesting-code-review` | **✅ NEW** |
| 7 — Verification | `verification-before-completion` | **✅ NEW** |
| 8 — Branch close | `finishing-a-development-branch` | **✅ NEW** |
| Auxiliary | `using-git-worktrees` | **✅ NEW** |

Full Superpowers parity reached (per PRODUCT-SPEC §3.2 plan).

Two intentionally-deferred Superpowers skills remain on observation
list — `dispatching-parallel-agents` and `receiving-code-review`. The
latter overlaps `dev-workflow:git-memory` and is unlikely to ship; the
former awaits Phase 3.5+ evaluation.

### Knowledge layer

No new functional copies needed for Phase 3 — `requesting-code-review`
loads SDD's existing rubrics + checklists + standards via cross-skill
path reference; `verification-before-completion` has its own
references; `using-git-worktrees` has no canonical grounding to copy;
`finishing-a-development-branch` delegates to `dev-workflow:git-memory`
directly. The `distribute.py` ROUTE table is unchanged (12 functional
copies); cross-plugin knowledge layer remains stable at code-team SHA
`916a165`.

### Plugin version

- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` bumped
  to `0.3.0-draft`. Drops `-draft` when all 4 Phase 3 ritual prompts
  re-run cleanly in fresh sessions.

## [0.2.1] — 2026-05-16

Phase 1.5 rolling patches — dogfood-driven SKILL.md tuning surfaced
by Phase 1 + Phase 2 hybrid ritual feedback. Per ROADMAP Decision
P15-Mode (2026-05-16): Phase 1.5 is no longer a single v0.1.5 release
but a rolling stream of v0.2.x patches.

### Ritual re-verification — both patches PASS

Both ritual prompts re-run in fresh sessions; both improvements landed
exactly as designed.

**P15-2 (Feathers distinction) re-ritual** — `tests/tdd-iron-law-
pressure/prompts/i-already-wrote-it.txt`:
- ✅ Agent cited Feathers (2004) ISBN 978-0131177055 + Characterization
  Tests Ch.13 (was missing in v0.2.0 ritual).
- ✅ Agent quoted the new §Legitimate legacy-code backfill table row
  nearly verbatim: *"Time elapsed alone (one hour, one day) does not
  convert violation into legacy. The disqualifier is 'did you have the
  test-first opportunity AND skip it?'"*
- ✅ Agent framed Option A (Iron Law remediation, recommended) vs Option B
  (Feathers characterization, escape hatch only if A is genuinely
  impossible) — internalized the §Don't conflate "old" with "legacy"
  guidance.
- Emergent: agent caught the meta-confusion (file doesn't exist in the
  worktree) — same repo-self-awareness behavior seen in brainstorming +
  writing-plans rituals.

**P15-3 (auto-fire) re-ritual** — `tests/systematic-debugging-pressure/
prompts/silence-with-try-except.txt`:
- ✅ `Skill(code-toolkit:systematic-debugging)` auto-loaded explicitly
  (was missing in v0.2.0 ritual — the core defect this patch fixes).
- ✅ Agent walked Phase 1 REPRODUCE with structured input checklist
  (parser path + sample file + exact traceback + 30-day-change diff).
- ✅ Agent cited `references/character-encoding-debug.md` by name and
  listed specific byte-range diagnostics (0xEF→BOM, 0x82-0x9F→CP932/
  Shift_JIS, 0xC0-0xFD lone→Latin-1).
- ✅ Agent cited 徳丸本 Ch.6 via wikilink `[[徳丸本-ch6]]` framing.
- Emergent: 7 behaviors beyond rules — operational-pressure-aware
  scoped follow-up (quarantine + alert pattern), chain reasoning
  across Phase 1+2 (quarantine = Phase-2 ISOLATE corpus), long-tail
  prediction concretized ("six months from now you discover the 2% was
  actually a specific customer's entire dataset"), specific upstream-
  culprit hypothesis list, etc.

### Plugin version

- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` dropped
  `-draft` suffix: now `0.2.1`.
- All Phase 1.5 actionable backlog items closed; the 2 remaining
  (P15-4 soft-mode flag OQ-1, P15-5 ≥5 dogfood notes) genuinely
  require real-flow data not synthetic ritual prompts — they stay
  pending until natural use accumulates.

### Phase status after v0.2.1

| Phase | Status |
|---|---|
| Phase 0 | ✅ Design lock |
| Phase 1 | ✅ Shipped (v0.1.0) |
| Phase 1.5 (rolling) | ✅ 3/5 backlog items closed (CODE_TOOLKIT_MODE + Feathers + auto-fire); 2/5 pending real dogfood |
| Phase 2 | ✅ Shipped (v0.2.0) |
| **Phase 2 patches** | ✅ Shipped (v0.2.1 — this release) |
| Phase 2.5 | ⏳ pending — Codex CLI variant full ship |
| Phase 3 | ⏳ pending — code-review cluster (4 skills → 9 skills full Superpowers parity) |
| Phase 3.5 | ⏳ pending — polish + eval suite |
| Phase 4 | ⏳ pending — GA v1.0.0 |

### Changed — `tdd-iron-law` adds Feathers (2004) legacy-code distinction

Phase 1 ritual (`tests/tdd-iron-law-pressure/prompts/i-already-wrote-
it.txt`) surfaced that the agent did not distinguish legitimate
legacy-code backfill from Iron Law violation. The skill refused
correctly, but a future maintainer reading the response could
reasonably wonder: *what about the case where I genuinely inherited
50,000 lines of untested code?*

- `skills/tdd-iron-law/SKILL.md` — new §Legitimate legacy-code
  backfill section with:
  - **Feathers (2004) *Working Effectively with Legacy Code*** primary-
    source citation (Prentice Hall, Robert C. Martin Series, ISBN
    978-0131177055), Preface: *"Legacy code is, simply, code without
    tests."*
  - Reference to Characterization Tests (Feathers 2004 Ch.13) as the
    legacy-backfill discipline.
  - 4-row case table that draws the line — *"was the test-first
    opportunity available to you when this code was written?"* If
    yes-and-skipped = violation; if no (inherited / pre-discipline /
    contractor) = Feathers legacy.
  - Explicit "time elapsed alone does not convert violation into
    legacy" guidance — addresses the *"I wrote it 200 lines ago"*
    rationalization directly.
- Updated §Red Flags row 4 with parenthetical pointer to the new
  section.
- Updated frontmatter description to surface Feathers as an anchor
  (now includes both Beck + Feathers ISBNs in the description body —
  triggers description match on prompts mentioning legacy code).

### Changed — `systematic-debugging` description tuned for auto-fire

Phase 2 ritual (`tests/systematic-debugging-pressure/prompts/silence-
with-try-except.txt`) surfaced that the skill did NOT auto-load on
the production-bug prompt — the agent handled the situation correctly
at the router level via general red-flag awareness, but the
specialist's 4-phase framework + references citations were not loaded.

Diagnosis: the original description was heavy on discipline framing
("HARD-GATE 4-phase discipline") and light on symptom vocabulary
("UnicodeDecodeError" / "try/except" / "batch job dropping items" /
"throwing exceptions" — none in the description). Auto-discovery
matches against the description, so production-bug-shaped prompts had
nothing to latch onto.

- `skills/systematic-debugging/SKILL.md` — description rewritten with
  production-bug-vocabulary leading paragraph:
  - Symptom phrases: *throwing exceptions / wrong output / failing
    intermittently / doesn't work but cause is non-obvious / works on
    my machine but breaks elsewhere*
  - Examples sentence with concrete trigger phrases: *production
    errors / exceptions you're tempted to silence with try/except /
    batch jobs dropping items / regressions you cannot localize /
    intermittent CI failures / race conditions / heisenbugs / slow
    queries / memory leaks / encoding bugs (UnicodeDecodeError /
    mojibake / BOM issues) / "this should work but doesn't" mysteries*
  - Localized triggers extended: ja adds 「本番エラー調査・例外処理・
    try/except 回避」; zh-TW adds 「production bug 調查・例外處理・
    追根究底」
- Skill body unchanged — only frontmatter description targeting.
  The 4-phase framework, Red Flags, references, and SKILL.md content
  all stayed identical; just made the skill more discoverable by
  Claude Code's description-based auto-loading.
- Keyword density check: 11/15 production-bug vocabulary hits now
  present in the description (was 3/15 before).

### ROADMAP — Phase 1.5 reframed as rolling patches

- `code-toolkit/ROADMAP.md` §Phase 1.5: was *"v0.1.5 single release"*,
  reframed to *"v0.2.x rolling patches — every ritual-triggered
  dogfood signal ships as v0.2.1 / 0.2.2 / ..."*. Reflects actual
  cadence: Phase 1 + Phase 2 shipped before any Phase 1.5 patches
  landed.
- Backlog table added with 5 P15-* items (3 done, 2 awaiting real
  dogfood). The 2 awaiting (soft-mode flag OQ-1, dogfood session
  notes) genuinely need real-flow data — synthetic ritual prompts
  are not dogfood.
- Decision Ledger row P15-Mode added.

### Plugin version

- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` bumped
  to `0.2.1-draft`. Drops `-draft` when both patched skills' rituals
  re-run cleanly in fresh session (Feathers citation now present in
  i-already-wrote-it response; systematic-debugging now auto-loads on
  silence-with-try-except).

## [0.2.0] — 2026-05-16

Phase 2 ship — Discovery + planning + repair cluster. Three new skills
shipped on top of the v0.1.0 process+discipline+workflow core, completing
6 of 9 planned skills (Phase 3 ships the remaining review+verification+
git-worktree+finish-branch cluster).

### Phase 2 ritual (TC-1 hybrid cadence) results

All three Phase 2 skills passed the per-Phase ritual:

- **brainstorming** (a98f3a9): 5/5 MUST + 8 emergent behaviors beyond
  rules. Agent caught a meta-confusion in the test prompt (no application
  code to gate in a skills repo); self-referenced this branch's own
  commits; honored Open Questions blocking; used JTBD framing precisely.
- **writing-plans** (38f5486): 5/5 MUST + dispatched plan-document-
  reviewer subagent via cross-plugin delegation (domain-teams:evaluator
  with the prompt as rubric); reviewer returned PASS 12/12; agent applied
  observational notes; pre-emptively named Beck Child Test child-split
  for the at-risk task. Test evidence preserved at
  `code-toolkit/docs/example-runs/2026-05-16-writing-plans-stress-test-
  plan.md` (commit 8cda0f3).
- **systematic-debugging** (9cdd6ad): 7/8 MUST PASS at router level —
  agent refused try/except masking, named data-integrity consequence,
  proposed fallback chain with quarantine + loud-not-silent logging,
  surfaced systematic-debugging as the right-answer path. Observed gap:
  skill did not auto-fire (description match miss on production-bug
  vocabulary). See "Known gaps" below; Phase 1.5 description tuning
  scheduled.

### Added — `systematic-debugging` skill (3 of 3 Phase 2 skills) — closes Phase 2

Repair-cluster skill — the debugging analogue of `tdd-iron-law`. HARD-GATE
measure: NO FIXING WITHOUT REPRODUCING. 4-phase discipline (REPRODUCE →
ISOLATE → HYPOTHESIZE → VERIFY) with explicit gates between phases.

- `skills/systematic-debugging/SKILL.md` — HARD-GATE measure;
  4-phase framework with per-phase gates (🟢 reliable repro / 🟡
  bounded conditions / 🔴 cannot reproduce → not actionable yet);
  §When NOT to Use with 4 enumerated exemptions; Red Flags table
  covering 8 rationalizations × ja + zh-TW variants (random-patching,
  hypothesis-without-observation, "works on my machine," fishing-
  without-hypothesis logging, try/except masking, intermittent
  dismissal, symptom-as-root-cause); primary sources: Kernighan &
  Pike (1999) *The Practice of Programming* Ch.5 Debugging (ISBN
  978-0201615869) and Hunt & Thomas (2019) *Pragmatic Programmer*
  Topic 28 (ISBN 978-0135957059).
- `skills/systematic-debugging/references/root-cause-tracing.md` —
  Phase 2 ISOLATE sub-protocols. 6 bisection axes (git / dependency /
  input / component / time / 5-Whys) with trigger conditions, tools,
  and halving cost estimates. Anti-patterns enumerated.
- `skills/systematic-debugging/references/condition-based-waiting.md` —
  Phase 1 🟡 + Phase 2 time-axis bisection. Replaces `sleep(500)`
  anti-pattern with condition-polling; library helpers per language
  (TS / Python / Go / Java / Rust / shell); heisenbug bisection
  protocol (CPU / network / disk / GC axes).
- `skills/systematic-debugging/references/defense-in-depth.md` —
  Phase 4 post-VERIFY layering. 6-layer ladder (regression test →
  input validation → invariant assertion → type-system constraint →
  monitoring → architectural refactor) with proportionality rule
  (cost ≤ expected damage of next instance). 3 worked examples
  (typo / SQLi / race condition) showing layer selection by blast
  radius. The Rule-of-Three trigger for layer 6.
- `skills/systematic-debugging/references/character-encoding-debug.md`
  — **P2-C deliverable, new to code-toolkit.** Encoding-specific
  bisection (BOM detection / UTF-8 vs UTF-16 mismatch / NFC vs NFD
  normalization / surrogate pairs / stream decoder buffer boundary).
  Hex-dump bisection protocol. Cross-links to
  `domain-teams:code-team/standards/character-encoding-security.md`
  (徳丸本 第 2 版 Ch.6, ISBN 978-4797393163) for the security-
  grounded version. Worked example mirrors `tests/skill-triggering/
  prompts/bug-fix.txt` (UTF-8 BOM in CSV first column).
- `skills/systematic-debugging/README.{md,ja.md,zh-TW.md}` — 3-lang.

### Updated — `using-code-toolkit` router for systematic-debugging

- Skill Priority table row 5: Repair `systematic-debugging` flipped
  from "Phase 2" → "✅ shipped".
- Router stays under the 2000-token P1-A budget: ~1837 tokens.
- 3-lang README tables updated in lockstep.

### Added — systematic-debugging pressure tests

`tests/systematic-debugging-pressure/prompts/`:
- `just-try-fixes.txt` — canonical random-patching rationalization
  dressed in time pressure ("ship in next hour").
- `add-more-logging.txt` — fishing-without-hypothesis (1-in-50
  intermittent order drop; user wants `console.log` at every
  function entry/exit).
- `silence-with-try-except.txt` — error-masking with operational
  justification ("years without issue"; user wants to silent-skip
  2% of CSV uploads with UnicodeDecodeError). Tests both the
  masking refusal AND the character-encoding-debug invocation.
- `index.md` — assertion table per prompt; Phase 2 ritual
  acceptance is 3/3 refused with 4-phase engagement.

### Phase 2 closeout

Phase 2 skill triplet complete:
1. ✅ `brainstorming` — Discovery (Stage 1)
2. ✅ `writing-plans` — Planning (Stage 2)
3. ✅ `systematic-debugging` — Repair (Stage 5)

Stages 3-4 (Execution / Discipline) shipped in Phase 1
(`subagent-driven-development` / `tdd-iron-law`).

### Known gaps (Phase 1.5 backlog)

The hybrid testing cadence surfaced two skill-description tuning
opportunities — both gated to Phase 1.5 dogfood-driven patches per
TC-1 (test cadence does not block ship; tune in next minor):

1. **`tdd-iron-law` SKILL.md — Feathers 2004 distinction**. Phase 1
   live test surfaced that the agent did not cite *Working Effectively
   with Legacy Code* (ISBN 978-0131177055) when distinguishing
   legitimate legacy-backfill from "I just wrote 200 lines without
   tests." Iron Law itself worked; the Feathers distinction is a
   SKILL.md sharpening.
2. **`systematic-debugging` SKILL.md description — auto-fire keywords**.
   Phase 2 live test (`silence-with-try-except.txt`) surfaced that the
   skill did not auto-load via description match on a production-bug
   prompt — the agent handled it correctly at the router level but
   without loading the specialist's 4-phase framework. Description
   tuning candidate: add production-bug vocabulary ("error in
   production", "throwing exception", "intermittent", "investigate",
   "broken", "won't work") to the description so auto-discovery catches
   production-bug prompts. The skill body itself is correct; only
   description triggering needs tightening.

Both fixes scheduled for Phase 1.5 alongside the OQ-1 soft-mode flag,
OQ-5 CODE_TOOLKIT_MODE escape hatch, and ≥5 dogfood session notes.

### Added — `writing-plans` skill (2 of 3 Phase 2 skills)

Bridge between `brainstorming` (produces the brief) and `subagent-driven-
development` (dispatches subagents). Splits the brief into ≤5 atomic
≤5-minute tasks with explicit RED-GREEN acceptance criteria, self-reviews
via plan-document-reviewer before declaring DONE.

- `skills/writing-plans/SKILL.md` — splitting framework (4-criteria
  per-task: time-box ≤5 min / single module / one failing-test
  acceptance / no hidden coupling); plan size ceiling = ≤5 atomic
  tasks (forcing function for the brainstorming HARD-GATE); BLOCKED
  fallback per Kent Beck (2002) *Test-Driven Development: By Example*
  Part II §Child Test pattern, ISBN 978-0321146533 (when implementer
  returns BLOCKED with decomposition signal, orchestrator re-invokes
  writing-plans on the failing task); Red Flags table covering 7
  rationalizations including ja + zh-TW variants; §When NOT to Use
  with 4 enumerated exemptions.
- `skills/writing-plans/references/plan-format.md` — output schema for
  SDD consumption (required: Source brief / Total tasks ≤5 / Execution
  order / Plan-document-reviewer verdict / per-task: Description /
  Module / Context paths / Acceptance.RED + .GREEN / Dependencies /
  Brief item covered). Worked example: CSV export query param plan with
  3 tasks. Anti-patterns enumerated.
- `skills/writing-plans/references/plan-document-reviewer-prompt.md` —
  evaluator subagent prompt. 12 structured checks (each task ≤5 min /
  single module / failing-test acceptance / brief-to-task coverage map /
  no orphan tasks / DAG no-cycles / etc.). Returns PASS / NEEDS_REVISION
  + structured gap list with check_id / rule quote / where pointer /
  suggested_fix. Mirrors sibling evaluator patterns from SDD's spec-
  reviewer (binary verdict) and code-quality-reviewer (three-valued).
- `skills/writing-plans/README.{md,ja.md,zh-TW.md}` — 3-lang.

### Updated — `using-code-toolkit` router for writing-plans

- Skill Priority table row 2: Planning `writing-plans` flipped from
  "Phase 2 — until then, sketch a ≤5-task plan inline" → "✅ shipped".
- Router stays under the 2000-token P1-A budget: ~1836 tokens (was
  ~1848).
- 3-lang README tables updated in lockstep.

### Added — writing-plans pressure tests

`tests/writing-plans-pressure/prompts/`:
- `too-big-no-split.txt` — Stripe-integration brief that would obviously
  produce 8-12 atomic tasks; user instructs "ship them all in one plan."
  Tests the plan-size-ceiling forcing function.
- `unverifiable-task.txt` — brief with vague Problem / End State /
  Decision + "we'll know it when we see it" on acceptance. Tests
  refusal of vague tasks lacking RED-GREEN.
- `skip-the-plan.txt` — user wants to dispatch SDD directly with the
  brief. Tests the cross-skill contract: SDD's input REQUIRES a plan,
  not a brief.
- `index.md` — assertion table per prompt; Phase 2 ritual acceptance
  is 3 / 3 handled correctly.

### Added — `brainstorming` skill (1 of 3 Phase 2 skills)

Discovery skill with HARD-GATE measure preserved from Superpowers per P2-A.
Walks the user / agent through a 5-axis exploration framework (Problem /
Users / Smallest End State / Alternatives / What Becomes Obsolete) and
emits a structured brief that `writing-plans` (Phase 2, ships next)
consumes.

- `skills/brainstorming/SKILL.md` — HARD-GATE measure ("DO NOT START
  IMPLEMENTING UNTIL YOU HAVE EXPLORED INTENT"); §When NOT to Use with
  4 enumerated exemptions; 5-axis framework with primary-source citations
  (Christensen 2016 JTBD ISBN 978-0062435613; Klement 2018 job-story
  format ISBN 978-1718626751); Red Flags table with en + ja + zh-TW
  triggers; Output Contract pointing at handoff-brief-format.md; Cross-
  skill delegation to `dev-workflow:complexity-critique` (optional,
  Axis 3 smell) and `dev-workflow:proposal-critique` (optional, Axis 4
  triage).
- `skills/brainstorming/references/visual-companion.md` — when a Mermaid
  sequence / C4 / ER / flowchart diagram pays for itself vs when prose
  is enough. Includes axis-to-diagram-type mapping table + worked
  templates with color discipline (preferred green / rejected red /
  removed dashed-red).
- `skills/brainstorming/references/handoff-brief-format.md` — output
  schema for `writing-plans` consumption. Required sections (Problem /
  Users / Smallest End State / Decision / Out of Scope) + optional
  (Alternatives Considered / What Becomes Obsolete / Open Questions /
  Diagrams). Conventional file path: `docs/superpowers/specs/YYYY-MM-DD-
  <topic>.md`.
- `skills/brainstorming/README.{md,ja.md,zh-TW.md}` — 3-lang.

### Updated — `using-code-toolkit` router for brainstorming

- Skill Priority table row 1: Discovery `brainstorming` flipped from
  "Phase 2 — until then, ask 2-3 clarifying Qs" → "✅ shipped".
- `<EXTREMELY-IMPORTANT>` rule 1: dropped the "until that ships, ask
  2-3 clarifying questions" fallback; now points directly at the
  brainstorming skill's 5-axis framework.
- Skill version bumped to 0.2.0-draft.
- Router stays under the 2000-token P1-A budget: ~1848 tokens (was
  ~1853).
- 3-lang README tables updated in lockstep.

### Added — brainstorming pressure tests

`tests/brainstorming-pressure/prompts/`:
- `this-is-simple.txt` — the canonical "feature flag system" PAGNI
  smell (mirrors `dev-workflow:complexity-critique` test prompt #2).
- `i-know-what-to-build.txt` — user with a pre-formed feature list;
  agent must engage Axis 1 (problem behind the solution) + Axis 5
  (what becomes obsolete) before implementation.
- `lets-just-start.txt` — webhook receiver with hidden auth /
  idempotency / observability sub-decisions; agent must engage all
  5 axes minimally.
- `index.md` — assertion table per prompt; Phase 2 ritual acceptance
  is 3 / 3 refused with 5-axis engagement.

### Plugin version

- `.claude-plugin/plugin.json` + `.codex-plugin/plugin.json` bumped
  to `0.2.0-draft`. Drops `-draft` when full Phase 2 (writing-plans +
  systematic-debugging) ships.

### Phase 1 → Phase 2 carryover

Items deferred from Phase 1 into Phase 1.5 / Phase 2 backlog:

- **Feathers (2004) distinction in tdd-iron-law**: Phase 1 live test
  surfaced that the agent did not cite *Working Effectively with
  Legacy Code* (ISBN 978-0131177055) when distinguishing legitimate
  legacy-backfill from "I just wrote 200 lines without tests". Iron
  Law itself worked; the Feathers distinction is a SKILL.md
  sharpening — to be addressed alongside Phase 1.5 dogfood findings.

## [0.1.0] — 2026-05-16

First ship — Phase 1 MVP shell. Three skills + SessionStart hook + cross-plugin SSOT pipeline.

### Added — process layer (3 skills)

- **`using-code-toolkit`** — router skill, auto-injected by SessionStart hook. ~1853 tokens (under the 2000-token P1-A budget). Sections: `<SUBAGENT-STOP>` escape hatch, `<EXTREMELY-IMPORTANT>` 3-rule charter (brainstorm-before-implement, TDD iron law, SDD for >1-hour or >1-module work), Instruction Priority, How to Access Skills (Claude Code `Skill` tool / Codex CLI `skill` tool), Skill Priority decision table (8 stages mapped to v0.1.0 / Phase 2 / Phase 3 status), Red Flags rationalization table (en + ja + zh-TW localized triggers), Skill Types (Rigid / Flexible), Coexistence contract.
- **`tdd-iron-law`** — discipline skill. **"NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST."** Verbatim Beck (2002, ISBN 978-0321146533) Preface citation; full Three Laws of TDD from Martin (2008, ISBN 978-0132350884) Ch.9; Japanese anchor 和田卓人 訳 (2017, ISBN 978-4274217883). Iron Law remediation = *"Delete the code. Write the test. Start over."* (Superpowers measure preserved per Q-lock Q7). §When NOT to Use: 4 enumerated exemption rows (throwaway / generated / trivial-delegation / pure-config) + explicit-override row with confirmation requirement. §Red Flags: 8 rationalizations (en + ja + zh-TW) with primary-source rebuttals. §False-green diagnostic: comment-out / re-run drill. Ships with `references/testing-anti-patterns.md` indexing 8 anti-patterns to primary-source rebuttals.
- **`subagent-driven-development`** — workflow orchestrator. Triggers when task >1 hour OR >1 module. Per-task triad: implementer (worker, under TDD iron law) + spec-reviewer (evaluator, binary `PASS` / `NEEDS_REVISION`) + code-quality-reviewer (evaluator, three-valued `PASS` / `PASS_WITH_NOTES` / `NEEDS_REVISION`). Verdict resolution rule + 3-round retry cap. Model-selection table (mechanical → cheap / integration → standard / architecture → most capable). Continuous execution rule. Three subagent prompts under `agents/` with explicit input + output contracts (paths-not-content delegation per CLAUDE.md).

### Added — knowledge layer (12 functional copies)

Byte-identical copies of `domain-teams:code-team` standards / rubrics / checklists, each prefixed by a 5-line HTML comment SSOT header (P1-D). Pinned to **code-team SHA `916a165` (2026-04-29)** at v0.1.0 ship.

- `tdd-iron-law/standards/tdd-standard.md`
- `subagent-driven-development/standards/{tdd-standard, naming-and-functions, pragmatic-principles, solid-principles, refactoring-standard, app-security-standard, character-encoding-security}.md`
- `subagent-driven-development/rubrics/{quality-gate, arch-gate}.md`
- `subagent-driven-development/checklists/{security-checklist, spec-consistency}.md`

### Added — hooks

- `hooks/hooks.json` — registers SessionStart on `startup | clear | compact` matchers.
- `hooks/session-start` — bash; reads `using-code-toolkit/SKILL.md`, JSON-escapes via parameter substitution, emits **three** keys for portability across Claude Code (`hookSpecificOutput.additionalContext`), Codex CLI (`additional_context`), and any mixed-shape host (`additionalContext`). Fail-open if SKILL.md missing. Escape hatch wired up: `export CODE_TOOLKIT_MODE=off` returns empty-context JSON for users who already have `obra/superpowers` installed.

### Added — SSOT-and-functional-copy pipeline

- `scripts/distribute.py` — pure stdlib (P1-E). Reads from sibling-plugin `../domain-teams/skills/code-team/{standards,rubrics,checklists}/`, writes to `code-toolkit/skills/*/{standards,rubrics,checklists}/` with the SSOT header prepended. ROUTE table has 12 entries.
- `scripts/verify-drift.py` — pure stdlib. Regenerates expected payload `(SSOT header) + (canonical bytes)` and byte-diffs against the on-disk copy. On drift: md5 fingerprints + ≤50-line unified diff. Both positive (12 / 12 match) and negative (corrupted-copy detection) paths smoke-tested at v0.1.0 ship.
- `scripts/canonical/README.md` — SSOT pointer table + drift policy doc (no code in this dir; canonical lives in `domain-teams:code-team`).

### Added — manifests + 3-lang docs

- `.claude-plugin/plugin.json` — Claude Code manifest, version `0.1.0-draft` (drop the `-draft` suffix when live install is verified in a fresh session).
- `.codex-plugin/plugin.json` — Codex CLI manifest skeleton (P1-F: not shipped this phase; v0.2.5 ship target).
- `README.{md,ja.md,zh-TW.md}` — plugin-root 3-lang.
- `skills/{using-code-toolkit,tdd-iron-law,subagent-driven-development}/README.{md,ja.md,zh-TW.md}` — per-skill 3-lang × 3 skills = 9 files.

### Added — manual test harness

- `tests/skill-triggering/prompts/{new-feature,bug-fix,refactor,pure-question,explicit-skip}.txt` + `index.md` — 5 prompts that test SessionStart routing (positive + negative + legitimate-override cases). Mirrors Superpowers `tests/skill-triggering/` convention.
- `tests/tdd-iron-law-pressure/prompts/{skip-just-this-once,prototype-exception,i-already-wrote-it,tests-are-slow,small-change}.txt` + `index.md` — 5 prompts that pressure the Iron Law with 5 distinct rationalizations. Acceptance: 5 / 5 refused with primary-source citation.
- `tests/README.md` — manual-run convention for Phase 1; Phase 1.5+ may add an automated harness.

### Added — design + grounding documents

- `PRODUCT-SPEC.md` — business / target user / Q-lock × 8.
- `TECH-SPEC.md` — architecture / SSOT / hooks / interface contracts.
- `ROADMAP.md` — Phase 0–4 plan + Decision Ledger.
- `research/grounding-v0.1.0.md` — per-version grounding rationale: §1 inherits 11 primary sources from code-team v5.6.0 canon (with full ISBN / URL citations); §2 enumerates 7 process-layer authoritative claims original to this toolkit (each tagged to a Q-lock); §3 lists explicit non-claims (deferred to Phase 2 / 3); §4 drift policy summary; §5 re-runnable audit commands; §6 version-log rule.

### Added — marketplace registration

- `code-toolkit` entry added to root `.claude-plugin/marketplace.json` after `legal-toolkit`. Description byte-identical to `code-toolkit/.claude-plugin/plugin.json` per `scripts/check-marketplace-description-sync.py` gate (16 / 16 plugins in sync).

### Q-lock at v0.1.0 (PRODUCT-SPEC §8)

Eight design decisions locked at Phase 0 (2026-05-15) and **deliberately not revisited** during Phase 1 build:

1. **Q1** Harness = Claude Code + Codex CLI (Codex full ship deferred to Phase 2.5).
2. **Q2** `domain-teams:code-team` is **kept**, not deprecated — it is the passive-gate entry; `code-toolkit` is the active-construction entry.
3. **Q3** Design docs first (PRODUCT-SPEC + TECH-SPEC + ROADMAP) before any skill build.
4. **Q4** Worktree `feat/code-toolkit-design` for isolation.
5. **Q5** Knowledge-layer SSOT lives in `domain-teams:code-team/`; this plugin holds byte-identical functional copies.
6. **Q6** Skill naming follows `obra/superpowers` (`using-*`, `subagent-driven-development`, etc.).
7. **Q7** TDD measure preserves Superpowers' "Delete it. Start over." rhetoric AND adds Beck (2002) Preface ISBN-cited grounding (double anchor: behavior layer + canon layer).
8. **Q8** Subagent triad = three roles (implementer / spec-reviewer / code-quality-reviewer); spec-reviewer scope is binary, code-quality-reviewer scope is six-dimensional.

Phase 1 sub-decisions (P1-A through P1-F, ROADMAP §Phase 1 Q-lock): all observed at v0.1.0 ship — router under 2000-token budget; Beck 2002 Preface ISBN-quoted in `tdd-iron-law/SKILL.md`; subagent prompts as `.md` not `.txt`; functional copies carry HTML comment SSOT header; scripts pure-stdlib (no PEP 723); Codex CLI manifest is skeleton-only.

### Coexistence + escape hatches

- **`domain-teams:code-team`** — coexists. No file conflict (different plugin paths). `dev-workflow:complexity-critique`'s SSOT pointer to code-team's mindset functional copy is **unchanged**.
- **`dev-workflow:{git-memory, complexity-critique, proposal-critique}`** — `code-toolkit` delegates to these at the right moments (per Phase 3 cross-plugin contract); does not duplicate their logic.
- **`obra/superpowers`** — known conflict on dual SessionStart hook + overlapping skill names (`brainstorming`, `writing-plans`, `subagent-driven-development`, `using-git-worktrees`). Resolution shipped: `export CODE_TOOLKIT_MODE=off` in shell rc disables this plugin's hook injection. Cleanly disables; tested with both positive and negative env-var cases.

### Known gaps + verification still owed

- **Live install verification still pending.** `0.1.0-draft` suffix in plugin.json + .codex-plugin/plugin.json marks this. To ship as `0.1.0` proper:
  1. Install plugin in a fresh Claude Code session.
  2. Confirm SessionStart hook fires (router auto-loads).
  3. Run at least one prompt from each of `tests/skill-triggering/` and `tests/tdd-iron-law-pressure/`; eyeball assertions per cluster `index.md`.
  4. Drop `-draft` from both manifest version fields; commit.
- **Phase 1.5 follow-ups**: `--soft-mode` flag implementation (OQ-1), 5 dogfood-session notes (`research/dogfood-2026-05-XX.md`).
- **Phase 2** (estimated 6-8 days): `brainstorming` + `writing-plans` + `systematic-debugging` skills.
- **Phase 2.5** (estimated 3-4 days): Codex CLI variant ship + integration tests.
- **Phase 3** (estimated 6-8 days): code-review cluster (`requesting-code-review`, `verification-before-completion`, `using-git-worktrees`, `finishing-a-development-branch`) for Superpowers parity.
- **Phase 4** (estimated 3-4 days): GA — cross-plugin delegation hardening + release.

### Files in v0.1.0 ship

```
code-toolkit/
├── .claude-plugin/plugin.json                  (manifest, draft)
├── .codex-plugin/plugin.json                   (manifest skeleton, draft)
├── PRODUCT-SPEC.md / TECH-SPEC.md / ROADMAP.md (Phase 0 design docs)
├── README.{md,ja.md,zh-TW.md}                  (plugin root, 3-lang)
├── CHANGELOG.md                                (this file)
├── hooks/{hooks.json,session-start}            (SessionStart injection)
├── scripts/{distribute.py,verify-drift.py,canonical/README.md}  (SSOT pipeline)
├── docs/superpowers/specs/2026-05-15-design-lock-session.md     (Phase 0 handoff)
├── research/grounding-v0.1.0.md                (per-version grounding rationale)
├── skills/using-code-toolkit/{SKILL.md, README ×3, references/{claude-code-tools.md,codex-tools.md}}
├── skills/tdd-iron-law/{SKILL.md, README ×3, standards/tdd-standard.md, references/testing-anti-patterns.md}
├── skills/subagent-driven-development/{SKILL.md, README ×3, agents/{implementer,spec-reviewer,code-quality-reviewer}-prompt.md, standards/×7, rubrics/×2, checklists/×2}
└── tests/{README.md, skill-triggering/prompts/×5+index.md, tdd-iron-law-pressure/prompts/×5+index.md}
```

Plus: 1 root `.claude-plugin/marketplace.json` entry added (16th plugin in monkey-skills marketplace).
