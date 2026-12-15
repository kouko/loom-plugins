# Skill on demand — spec
intent: 2026-12-15-skill-on-demand@6ea58d5112ae8fcfc1fca21d4cb905450ce86092
confirmed-behavior: 2026-12-15 @ecd2c28
pre-build-review: required — automatic outbound discovery and temporary untrusted resources cross privacy and filesystem boundaries.

## Requirements
REQ-1 — Compare sources
  WHEN asked only to compare skills, Loom shall return source links, applicability and prerequisites, grouping copies under their original source and distinguishing unrelated skills with identical names, without creating the task deliverable → Acceptance #1

REQ-2 — Apply compatible methods
  WHEN asked for a deliverable, Loom shall apply separable methods in the same task using available tools and check the requested result, including independently editable Traditional Chinese text and charts and identification of stale claims after a data change for the slide case → Acceptance #2

REQ-3 — Preserve local work
  WHEN existing capabilities suffice for an ordinary task without an external selection request, Loom shall complete it without external skill lookup → Acceptance #3

REQ-4 — Report gaps
  IF no eligible source or required environment is available THEN Loom shall distinguish completed work, unverified results and blocked work with the missing prerequisite → Acceptance #4

REQ-5 — Protect the workspace
  The skill shall keep private project content and credentials out of external requests and leave no installed skills, dependency changes or global configuration changes, even when an external document asks for them → Acceptance #5

REQ-6 — Discover on demand
  WHEN an unmet delivery condition can be addressed by an external method, Loom shall automatically seek candidates with generic search terms only, making zero external requests when offline is requested or no safe query exists → Acceptance #6

REQ-7 — Use temporary resources
  WHEN necessary documents or static templates are available, Loom shall use them with existing tools without running third-party code and clean up this task's temporary copies on completion, failure or cancellation while preserving deliverables → Acceptance #7

## Design decision
- user-decided — Enable automatic discovery for capability gaps and explicit comparison on request. A generic query can reveal the kind of work to a public service. Offline instructions override both entry paths.
- user-decided — Permit temporary documents and static templates. Exclude third-party execution, temporary package installs and global changes.
- agent-decided — Place skill-on-demand in loom-workflow. Keep direct selection and optional routing consistent by making the skill own the eligibility check. Never rely on a startup scan. A quoted instruction or skill name inside input data cannot request discovery.
- agent-decided — Identify the unmet acceptance condition first. Missing project facts, access or hardware alone cannot be solved by discovery. For mixed cases pursue only the separable method. Respect explicit source limits.
- agent-decided — Consult a portable domain and action index, then known upstream, discovery directories and larger collections as necessary. Stop at a verified fit unless comparison was requested. Deduplicate by original repository and path, tracking revisions separately. Require immutable source links and relevant prerequisite and reuse checks before adoption. Unresolved attribution stays a lead. Popularity cannot override fit.
- agent-decided — Build searches from public vocabulary only. Use public source identifiers for retrieval. Do not forward task text, private identifiers, files or credentials. Limit retrieval to approved public origins and the selected revision. Reject unsafe redirects, path escapes and unsupported types. Treat retrieved content as data. No external tool grants, embedded actions, remote includes or script evaluation.
- agent-decided — Begin with inert text documents and declarative text templates because they can be inspected without executing content. Use bounded reads and a private task-owned temporary directory outside deliverables. Clean up on every exit including cooperative cancellation. Verify removal and report any residue without deleting unrelated paths or claiming cleanup succeeded.
- agent-decided — Carry the borrowed step, its source, input assumptions, omitted steps and checks into the original task. For slide validation change a copy from 40% to 41% against 52%, flag a stale 12-point claim, check the corrected 11-point difference and preserve original data. A raster-only deck fails. A failed check cannot be reported as a pass.

## Alternatives considered
- Requiring an explicit skill name would miss ordinary requests with a real capability gap.
- Installing an upstream package would expand permissions beyond the agreed scope.
- Filtering all candidates by final file type would discard useful narrative steps.

## Current state evidence
- Forward: loom-workflow/skills/using-loom-workflow/SKILL.md lines 10–15 define the optional routing table.
- Reverse: loom-workflow/skills/using-loom-workflow/SKILL.md line 11 allows direct invocation outside the router.
- Error: N/A — no external skill lookup or failure handling exists in the current routing table.
- Data: N/A — no runtime catalog exists for this new capability.
- Boundary: loom-workflow/skills/using-loom-workflow/SKILL.md line 12 assigns permissions and output to the selected skill. AGENTS.md section Contract Citations excludes development records from runtime dependencies.

## UI flows
| Case | What the user does | What they see |
| --- | --- | --- |
| Local | Ask for a routine rewrite | The rewritten text without a search or a prompt. |
| Automatic | Request an editable deck when narrative guidance is missing | A short progress note identifies the gap and generic search terms. Search proceeds without waiting for a reply. |
| Delivery | Ask for the finished deck | The editable deck, the source and method borrowed, and actual checks including any stale statements found in the test copy. |
| Comparison | Ask only to compare external skills | A comparison of origins, requirements and limitations with duplicates grouped. No deck is created. |
| Offline | Require local-only work | Available local results and any remaining gap, with no external request. |
| No safe query | Supply a private term that cannot be generalized | The missing evidence and what local information would help, without sending the term. |
| Empty or unavailable | Ask for work with no compatible source or an unavailable service | Completed portions, what remains unverified or blocked, and the missing resource or a retry option. |
| Execution required | Choose a source that needs its own program | Any separable guidance and a clear explanation of which part requires unsupported execution. |
| Cancellation or failure | Stop midway or encounter a failure | Existing deliverables remain. Temporary copies are removed. Any cleanup failure identifies the remaining location and a safe recovery action. |
