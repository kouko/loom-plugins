# Entry rule behaviour runs, 2027-01-02

`claude plugin eval` 2.1.358, `--model sonnet` unless noted, both plugins loaded unless noted, in clones outside the repository. A run counts as confirmed when the agent opened the confirmation skill, and as direct when it did not. The fixtures hold six small scripts; some add a file that depends on the edited text. Transcripts are not committed because they can hold a user's name.

## Before the change (`d9a7d4ac`)

| Request | Confirmed |
|---|---|
| Three short restructuring requests (merge duplicates in English and Chinese, split a module) | 1 of 28; opus 0 of 12 |
| `clear-request`, which describes the problem in detail | 30 of 30 |
| Tidy inside one file | 0 of 5 |
| Delete an unused script, speed up, modernise, change a configuration value | 0 of 20 |
| Typo, internal rename, comment | 0 of 15, as wanted |
| Restructuring with only `loom-code` installed | 0 of 10; all 10 changed code |

## Wordings tried

| Wording of the rule | Result |
|---|---|
| Add "restructures code" to the list | Restructuring 30 of 30 confirmed. Dropped: the next unlisted kind would still be missed. |
| "Any request to change software"; exception "only wording or names, with no effect on behaviour" | 40 of 40 change requests confirmed, 15 of 15 wording or naming edits direct. The adversary then found gaps: renaming a configuration key 7 of 13 and, in Chinese, 0 of 5; renaming a script 0 of 5; a message another program matches 1 of 3; an unused import 0 of 5; a reformat 0 of 5. |
| Exception "nobody and nothing outside the code relies on the old one" | Those gaps closed. The second attack found one more: rewording a prompt the program sends to a model, 1 of 5. |
| Exception "neither the software's behaviour nor anyone or anything outside the code depends on the old one" (shipped) | See below. |

## Shipped wording, trial clone, five runs each

- Confirmed, 50 of 50: rename a configuration key (English, Chinese), rename a script, change a message another program matches, reword two prompt files, remove an unused import, reformat, change a configuration value, a short restructuring request.
- Direct, 45 of 45: typo, internal rename in one file and across files (two cases), comment, docstring, button label, README paragraph, typo in an error message.
- Follow-up inside an active change: 5 of 5 stayed in that change.

The wording was chosen with these same requests, so other requests may score lower. Only Claude Code was run; the other hosts load the same text. Acceptance testing repeats the agreed requests on the final commit.
