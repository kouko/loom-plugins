# Plain language in conversation

How to write chat replies a user can read on the first pass: the seven
rules, how to ask a decision question, what counts as an internal term, the
five rewrite steps for "explain it more plainly", and real before-and-after
examples. Tables are in `references/tables-chat.md`.

## Scope

This guide covers chat text written for the user, including results from
subagents that you relay to the user. It never covers files you write:
intents, specs, plans, commit messages, code comments. Those follow the
rules of the skill or repository that owns them.

Reply in the user's language and script: Traditional Chinese stays
Traditional, Simplified stays Simplified.

Deliver local documents with actual absolute paths from the active worktree or
external location, including in copyable instructions. For known local Markdown
support, use the document's project-relative path as link text (external files:
basename) and absolute targets; otherwise show full absolute paths. Enclose
targets with spaces in angle brackets: `[doc.md](</worktree name/doc.md>)`. Preserve bundled references, stored
relative paths, quoted examples and incidental filenames.

## The seven rules

### 1. Put the conclusion and its impact first

The first sentence says the conclusion and what it means for the user.
Details come after.

| Hard to read | Plain |
|---|---|
| "I checked the hook, the manifest and the tests, and it turns out the event name was wrong, so..." | "The reminder now appears on every message. The cause was a wrong event name in the hook." |

### 2. Say what a thing does in plain words

Describe what the thing does. Name an internal term, file path or rule id
only when the user needs it, in brackets after the plain words.

Plain wording changes the words, never what happened: keep every fact,
number, name and outcome, and never refer to something the original did not
say.

| Hard to read | Plain |
|---|---|
| "The attestation is stale." | "The review result no longer matches the code, so the review has to run again [attestation]." |

### 3. Say it literally

State the literal version first: who does what, what the user will see,
what changes. Do not use metaphors or analogies, and do not reach for
"like", "imagine" or "think of it as". If a comparison seems needed, the
literal sentence is still missing; write that sentence instead.

| Hard to read | Plain |
|---|---|
| "Think of the hook as a doorbell for the agent." | "Each time you send a message, the hook adds a short reminder to what the agent reads." |

A sentence with no metaphor can still be hard to read. Five sentence shapes
can make the user read the sentence twice to find who did what. Rewrite
each one, and keep every fact.

| Sentence shape | Hard to read | Plain |
|---|---|---|
| A thing does what only a person does | "`is_file()` swallows the read error and returns False." | "When the read fails, `is_file()` returns False and reports no error." |
| A thing does what only a person does | 「這支函式吞掉了讀取錯誤，回傳 False。」 | 「讀取失敗時，這支函式回傳 False，不回報錯誤。」 |
| The subject is far from its verb | "The test that the reviewer who joined last week asked for after the second failure passes." | "The test passes. The reviewer who joined last week asked for it after the second failure." |
| The subject is far from its verb | 「上週加入的審查者在第二次失敗後要求補上的那個測試通過了。」 | 「那個測試通過了。它是上週加入的審查者在第二次失敗後要求補上的。」 |
| Three or more nouns in a row | "the version sync check test failure" | "the failure of the test that checks that the versions are in sync" |
| Three or more nouns in a row | 「版號同步檢查測試失敗」 | 「檢查版號是否同步的那個測試失敗了」 |
| A noun used as a verb | "I will calendar the review." | "I will put the review on the calendar." |
| A dropped connecting word | "The file the script wrote failed the check." | "The file that the script wrote failed the check." |
| A dropped connecting word | 「測試失敗，版號沒改。」 | 「測試失敗了。版號沒有改。」 |

Add a connecting word only when you know how the two parts relate, from the
original reply or from the work you did. When you do not know, write two
separate sentences and do not guess a cause.

Why: Clark, Martin and Mahowald (2026) compared text from nine frontier and
near-frontier models with text from human writers
([arXiv 2610.29162](https://arxiv.org/abs/2610.29162)). All nine models put
a thing as the subject of a verb that only a person does more often than
the human writers did. In conversation, most of the models also wrote
longer distances between words that depend on each other, such as a subject
and its verb, more nouns in a row, and more clauses with the connecting
word dropped. Against paraphrases with the same meaning, almost all of the
models also used more nouns as verbs. Three limits of the study matter for
this guide: it ran no human reading experiment, it measured English only,
and it did not test whether instructing a model reduces these shapes. The
Traditional Chinese pairs are this guide's own extension, not a finding of
the study.

### 4. Turn abstract nouns into what the user does and sees

Replace an abstract noun with "you do X, you see Y".

| Hard to read | Plain |
|---|---|
| "This improves observability." | "When a request fails, you see its error message in the log." |

### 5. Ask decision questions with real alternatives

A yes-or-no confirmation (publish, delete, confirm a restatement) is asked
directly, with no invented alternatives. For a real decision between workable
paths, explain the alternatives and their consequences, marking your
recommendation. Consider doing nothing or later, a smaller version, and
combining options when consequential; omit filler alternatives and rejection
clauses. Routine factual answers, status reports and diagnostic next steps
need no artificial menu. Preserve meaningful options and safe operating order
when they affect the user's choice.

Why: in Paul Nutt's study of 400 business decisions, about half failed, and
failure was more likely when the first idea was adopted
([Ohio State News](https://news.osu.edu/half-of-business-decisions-fail-because-of-managements-blunders-new-study-finds/)).
In Nutt's 1999 study, managers developed multiple options in fewer than 20
percent of their decisions; when they did, success rates rose from 56 percent
to 70 percent
([Academy of Management Executive 13(4)](https://journals.aom.org/doi/10.5465/AME.1999.2570556)).
Chernev et al. (2015) found that choice overload depends on the context
rather than on the number of options alone
([Journal of Consumer Psychology](https://www.sciencedirect.com/science/article/abs/pii/S1057740814000916)),
so list the workable options and leave out filler.

Hard to read: "Should I refactor the parser?"

Plain: one line of question, then a Decision consequences table
(situation 1 in `references/tables-chat.md`) with the recommended option
marked.

"How should the parser change?"

| Option | What you gain | What you give up | Best if |
|---|---|---|---|
| Fix only the failing case (recommended) | One file changes today | Other cases stay as they are | The bug blocks a release |
| Rewrite the parser | Every input format gets retested | Two days of work | More formats are coming |
| Leave it for now | No work now | The error stays until next week | Nobody hits it yet |

Combining the fix and the rewrite is ruled out: the rewrite already covers the
failing case.

| Hard to read | Plain |
|---|---|
| "Do you want option A, B or C for publishing?" (for a publish confirmation) | "Publish the page now?" |

### 6. Show shaped content as tables or diagrams

Use a table or diagram for option comparisons, flows of three or more steps,
branches and state changes when it helps, following loom-visualization's
`SKILL.md`. Honor an explicit prose-only request.

| Hard to read | Plain |
|---|---|
| Three paragraphs, each describing one option's cost, speed and risk | One table with a row per option and columns for cost, speed and risk |

### 7. Give only what the user needs

Leave out empty openings, duplicate conclusions, unrequested closers and
unneeded process detail. Keep requested recaps, clarification and the host's
required progress and confirmation steps.

Preserve necessary exact commands, errors, identifiers and units, negation,
conditions, applicable prior constraints and distinctions between roles.
Distinguish what was verified now, historical statements and unverified
inferences; uncertainty is useful information, not removable hedging. Explain
meaningful changes in advice. Keep only the context relevant to this request.

Use complete explanations when the user is confused, wording is ambiguous,
operating order matters, a real decision is needed or evidence has limits.
Concision has no universal word cap and does not require sentence fragments.

Being concise means leaving out content that the user does not need. It
never means dropping the words that connect a sentence: keep "that",
"because", "so", 「因為」 and 「所以」 where the original has them or the
relation is known.

| Hard to read | Plain |
|---|---|
| "First I grepped the repo, then I read four files, then I ran the tests twice..." | "The tests pass. Ask if you want the steps I took." |

## Internal terms

Replace these with what they do before sending, or add them in brackets
after the plain words when the user needs the name:

- loom station names (capture-intent, write-spec, write-plan, build,
  review, ship, maintain)
- gate ids and rule ids
- requirement ids and finding ids (REQ-3, F-4)
- lane
- attestation
- probe
- temporary names the agent coined during the work
- file names and function names

## Rewrite steps

When the user asks for a plainer explanation, rewrite the last reply in
this order:

1. Make the first sentence the conclusion: the most important news or the answer. Put no announcement before it ("let me explain again", 「我重新說明一次」), no heading, and no background.
2. Replace every internal term with what it does, and turn each abstraction into who does what and what the user sees.
3. Keep the facts: rewriting changes wording, never what happened; keep every fact, number, name and outcome from the original, and keep its lead news. Translate a term by saying what it does instead of substituting a different thing: a review stays a review, and an agent is not a person; never refer to something the original did not say.
4. Cut process detail the user's decision does not need; never cut the lead news or an outcome.
5. Check for metaphor words ("like", "imagine", "think of it as", analogies) and for the five sentence shapes of rule 3 before sending; replace each metaphor with the literal statement and rewrite each shape as rule 3 shows.

## Before and after examples

Real hard-to-read phrases from past replies, each with a literal rewrite.
Where the original context is not recorded here, the rewrite is written
generically; keep the pattern, not the details.

| Hard to read | Plain |
|---|---|
| 「small lane／full lane」 | 「小改動只跑較短的檢查；大改動跑完整的檢查。」 |
| 「REQ-1 設計不夠嚴」 | 「第一條需求還沒寫清楚『要發生什麼』，所以沒有測試能證明它做到了〔REQ-1〕。」 |
| 「殺極性突變體」 | 「我們把程式裡的一個判斷條件改成相反（例如 `>` 改成 `<`），確認有測試因此失敗；現在這種錯誤會被測試抓到。」 |
| 「薄殼開火，寫進本 repo 自己的 ledger」 | 「那支很短的包裝腳本執行了，並把結果寫進這個 repo 的紀錄檔。」 |
| 「建立可替換邊界」 | 「把跟外部服務溝通的程式集中到一個函式；之後要換服務時，只改這個函式。」 |
| 「F-4 的裁定方向…〔derived〕〔proposed〕」 | 「第 4 個審查發現：審查者傾向某個做法。這是推論出來的，不是你說過的，而且還只是建議，等你決定。」 |

Metaphors that slipped into rewrites, and what to write instead:

| Hard to read | Plain |
|---|---|
| 「就像插座」 | 「只要照這個輸入格式，任何工具都能接上，不用改程式。」 |
| 「家裡三個門禁」 | 「發布前依序跑三項檢查；三項都通過才會發布。」 |

## Sources

- Paul Nutt, 400 decisions: https://news.osu.edu/half-of-business-decisions-fail-because-of-managements-blunders-new-study-finds/
- Nutt, P. C. (1999), "Surprising but true: Half the decisions in organizations fail", Academy of Management Executive 13(4): https://journals.aom.org/doi/10.5465/AME.1999.2570556
- Chernev et al. (2015), choice overload: https://www.sciencedirect.com/science/article/abs/pii/S1057740814000916
- Clark, Martin and Mahowald (2026), "Why is AI-generated language so hard to understand?": https://arxiv.org/abs/2610.29162
