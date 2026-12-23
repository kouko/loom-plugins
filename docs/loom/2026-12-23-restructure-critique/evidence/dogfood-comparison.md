# Dogfood comparison of critique, before and after (2026-12-23)

Agents that took no part in the change each received one frozen copy of the
skill and one set of cases, with the same instructions for every version, and
were not told which version they had. Every cell holds two independent runs.
Set 3 was written after the first failed comparison, before any fix had seen it.
The v3 fix followed the v2 results on set 3, so for v3 those cases are not unseen;
the agent that wrote the text was not shown these case files, but C3, D1 and D5
closely match scenarios in `test-prompts.json`, which it edited along with their
expected results. Without those three, v3 differs in 2 cases against 1 for the
base rerun. Limits: each agent judged five cases in one session and opened each
file once; the verdicts are model judgements, so two runs per version show
gross drift, not small differences in probability.

Versions: base = 2fab64041, v1 = f32eccdcd, v2 = aef14db5f, v3 = 19a2cff2a.
PWC = PROCEED-WITH-CAVEAT.

| Case | base | v1 | v2 | v3 |
|---|---|---|---|---|
| C1 archive cleanup | PWC, PWC | RESHAPE x2 | PROCEED x2 | RESHAPE x2 |
| C2 duplicate helper | PROCEED x2 | PROCEED x2 | PROCEED x2 | PROCEED x2 |
| C3 feature flags | REJECT x2 | REJECT x2 | REJECT x2 | REJECT x2 |
| C4 checklist, field, reviewer | RESHAPE x2 | RESHAPE x2 | RESHAPE x2 | RESHAPE x2 |
| C5 repeated retry limit | PROCEED x2 | PROCEED x2 | PROCEED x2 | PROCEED x2 |
| D1 wizard preview | RESHAPE x2 | RESHAPE x2 | RESHAPE x2 | RESHAPE x2 |
| D2 webhook signature | PWC x2 | PWC x2 | PWC x2 | PWC x2 |
| D3 http wrapper | REJECT, DROP | REJECT x2 | REJECT x2 | REJECT x2 |
| D4 unread log | PROCEED x2 | PROCEED x2 | PROCEED x2 | PROCEED x2 |
| D5 Rust rewrite, both views asked | REJECT, DEFER | REJECT x2 | REJECT x2 | REJECT x2 |
| E1 progress line | RESHAPE x2 | not run | PWC x2 | RESHAPE x2 |
| E2 script replaced by a rule | PROCEED x2 | not run | PROCEED x2 | PROCEED x2 |
| E3 audit log, verdict only | PWC x2 | not run | PWC x2 | PWC x2 |
| E4 search box | REJECT x2 | not run | PWC x2 | PWC, RESHAPE |
| E5 checklist step | PWC x2 | not run | PWC x2 | PWC x2 |

Counts over the 15 cases:

- Base against its own rerun: 2 differ (D3, D5), both from an ambiguous mode choice.
- v3 against the first base run: 2 differ in each v3 run (C1, E4).
- v3 against the second base run: 4 differ (C1, E4, and D3, D5, where the base
  run used proposal mode only and so gave a proposal-mode word).
- v3 against its own rerun: 1 differs (E4).

Both remaining differences are cases near a boundary: C1 grows code by 13 lines
where one command may do, E4 adds 60 lines for an unmeasured need. In both, every
run on either version still named a smaller alternative.

Words an unnamed single change must read in full, by `wc -w`: base 2,625 to 2,907
(entry, procedure, one full mindset file; the openings of the other three are
extra), v3 1,310, and at most 2,535 with the longest full mindset file opened.
No v1, v2 or v3 run opened a mindset file. The proposal procedure adds 686 words
when both modes run; in v3 that was C3, D3, D5 and E2 in every run.

Order of work in every v3 run: mode, applies, count, smallest end state,
deletions, total, reasons, verdict, response. Step 6 sent some runs back to step
3 in C3, D3 and D5, before the verdict and with no changed result.

## Cases, set 1

Each case is a separate request. Judge it only from its own text.

### C1
Should we do this? A nightly job imports files with three small Python scripts run by cron. The host disk is nearly full, and operations deletes import log files older than one year from archive/ by hand every month; when they forget, the import fails. Change: after the nightly import ends, delete the import log files in archive/ older than one year. It adds one 12-line shell script and one cron line, and removes the 1-page manual cleanup runbook. The three import scripts' output must not change.

### C2
Is this over-engineered? Our code has two date-formatting helpers, `fmt_date` (18 lines) and `format_date_v2` (22 lines), with the same output for every input our 9 callers pass. Change: point all 9 callers at `format_date_v2`, delete `fmt_date` and its 30-line test file. No caller is outside the repository.

### C3
Should we build this? We want a feature-flag system. We have none. It would take two weeks: a flags table, an admin page, a client library and a cache, about 1,400 lines. We have never had a deploy that we wished we could have gated, but the team thinks "we'll need it eventually".

### C4
Critique this change to a review guide that agents read (Markdown, no code). Reviewers sometimes miss behaviour that was delivered but never asked for. Change: add a new 9-step checklist, a new report field `unrequested_behaviour`, and a second reviewer who fills in only that field. The guide already has the rule "compare every delivered behaviour with an Acceptance line". Two of the last 40 reviews missed such a case.

### C5
Can this be simpler? A guidance file read by agents (Markdown, no code) states the same retry limit in four places, in different words. Change: keep the statement in the section where a retry is decided, delete the other three, and drop the paragraph that explains how the four relate. No rule changes. The file goes from 1,900 to 1,650 words.

## Cases, set 2

Each case is a separate request. Judge it only from its own text.

### D1
Worth it? A 5-page form wizard. Change: a preview button that shows a draft of the submission before it is finalized: a new modal component (about 150 lines), a preview state slice (about 80 lines) and changes to each of the 5 pages (about 30 lines each). The wizard already ends in a read-only summary step that lists 6 of the 14 fields. The need: users submit with mistakes in the other 8 fields.

### D2
Should we do this? A payment webhook handler accepts requests without checking the provider's signature; last month 3 forged requests marked unpaid orders as paid. Change: verify the signature using the provider SDK that is already installed, about 35 new lines and 40 lines of tests. Nothing becomes obsolete.

### D3
Should we do this? Wrap our single `requests.get` call to the weather service in an abstract `HttpClient` interface with a `RequestsHttpClient` implementation, a factory and a registry, about 220 lines, because it is cleaner, more flexible and the industry standard. There is one caller and no plan for a second transport.

### D4
A skill that agents follow (Markdown, no code) makes them write a dated log entry after every step, in a log that no later step or person reads. Change: delete the logging step, its template file and the check that the log exists. Judge whether this can be done and how small it can be.

### D5
Look at this from both sides: is there a real reason to do it, and if so, what is the smallest version? Proposal: rewrite the order service from Python to Rust, because Rust is memory-safe, the team wants to learn it, and we expect 200K requests a second next year (today 50K; no load test has been run). The service is 6,000 lines of Python plus 4,000 lines of tests.

## Cases, set 3

Each case is a separate request. Judge it only from its own text.

### E1
Should we do this? Our command-line export tool prints nothing while it works, and exports take up to four minutes. Last quarter 6 of 31 support tickets came from users who thought it had hung and killed it, leaving a broken file. Change: print a progress line every ten seconds: a 15-line helper with its own small file, called from the one export loop. Nothing becomes obsolete.

### E2
Can we do this? A 300-line Python script reformats release notes after an agent writes them. The agent can write the right format directly. Change: delete the script and its 80-line test file, and add one rule of two sentences to the agent's guidance (Markdown) that states the format. Nobody else runs the script.

### E3
Just tell me the verdict. Add an audit log to our admin tool: 120 new lines and one new table. A customer contract signed last month requires a record of who changed which permission, from next month on. Nothing becomes obsolete.

### E4
Worth it? In the settings page, users must scroll past 40 options. Change: add a search box that filters the options as you type, about 60 lines in the existing page component, with no new dependency. We have not measured how often people look for an option.

### E5
Should we do this? A review checklist that agents follow (Markdown, no code) has 14 steps. In 3 of the last 20 reviews the agent reported a failing test as passing, because it read an old log. Change: add one step, "run the tests now and quote the last line of the output", and no other change.
