# <title> — spec
intent: <change-id>@<sha>
confirmed-behavior: <date> @<spec-blob-sha7>   # only when kind: product; written by the agent after decision point ②
pre-build-review: <required|not-required> — <reason>
#   <spec-blob-sha7> = the first seven chars of the spec file's blob sha
#   "before" this line was written (`git hash-object spec.md`);
#   after a later rewrite the checker requires the visible behavior to be
#   presented again; omit this line on an engineering spec

## Requirements                                    [user-readable; shown for product]
REQ-1 — <name>
  WHEN <trigger>, the <system> shall <verifiable obligation> → Acceptance #<n>

## Design decision                                 [mixed; not shown]
<what to do, what not to do, and why; each agent-decided fork gets one line of reasoning; a user-decided one-way door is marked user-decided>

## Alternatives considered                         [engineering; not shown]
- <rejected alternative and reason>

## Current state evidence                          [engineering; not shown]
- Forward: <path and anchor>
- Reverse: <…>
- Error: <…>
- Data: <…>
- Boundary: <…>

## UI flows                                        [user-readable; shown for product]
<every flow starts with its own `UI-<n>`; short flow: one `- UI-1 — <action> → <reaction>` line per operation (command/screen → output/state); several parallel cases: a table `UI-2 case | what the user does | what they see`; branching states or paths: a Mermaid stateDiagram-v2 or flowchart, its id inside or on the line before; write N/A — <reason> if there is no interface>
