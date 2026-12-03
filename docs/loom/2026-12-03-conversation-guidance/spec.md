# Common conversation guidance — spec
intent: 2026-12-03-conversation-guidance@c430bb75
pre-build-review: required — the shared conversational skill contract and its per-prompt guidance affect multiple callers and preserve explicit evidence/confirmation boundaries.

## Requirements
REQ-1 — Normal prose entry
  WHEN a Codex user asks a paragraph-only question, Loom shall make its common conversation guidance available through normal registered entry without naming Caveman or pasting the full guide → Acceptance #1
REQ-2 — Necessary context survives
  WHEN replying from supplied context, the guidance shall preserve necessary exact payloads, conditions, prior applicable commitments, role distinctions and verified/unverified boundaries without inventing fresh verification → Acceptance #2
REQ-3 — Concision without ceremony
  WHEN a reply contains dispensable repetition or ceremony, the guidance shall remove it while retaining requested recap, clarification and host-required progress/confirmation → Acceptance #3
REQ-4 — Clarity exceptions
  WHEN a user needs a decision, disambiguation or evidence-limit explanation, the guidance shall use complete understandable explanation and retain consequential options and ordering → Acceptance #4
REQ-5 — Useful visual behavior
  WHERE a table or diagram helps communicate the information, Loom shall retain its existing visual selection, boundaries and verification while allowing unforced paragraph-only replies → Acceptance #5

## Design decision
- agent-decided — Keep the public skill ID and directory loom-visualization, expanding its title/description and entry responsibility to prose and visual communication; existing callers and hook identities need no rename or parallel alias.
- agent-decided — One common policy remains in the existing plain-language reference, with a compact per-prompt reminder and conditional visual procedures; no separate Caveman skill, persistent mode, tracker, proxy or new hook.
- agent-decided — For REQ-1/5, prose loads common guidance without first running client detection/diagram tools; visual replies retain their existing shape/client/render path. Trivial one-line answers may follow the small reminder without loading all references. The ordinary skill catalog and per-prompt carriers must advertise this scope.
- agent-decided — For REQ-2/3, add completeness-before-compression: exact commands/errors/identifiers/units, applicable prior constraints, explicit role categories, verification limits and meaningful changed-advice explanations are not filler. Preserve only what matters to the actual request, not all previous words.
- agent-decided — For REQ-3/4, remove empty openings, unrequested closers and duplicate conclusions; do not equate uncertainty with hedging. Routine factual/status/diagnostic next steps do not require artificial postpone/smaller/combine menus; genuine decisions retain alternatives and consequences. User-specified prose format wins over general visual suggestions.
- agent-decided — Preserve full explanations for ambiguity, confusion, safe ordering, actual decisions and source/verification boundaries; no universal 20-word cap, fragments, Classical Chinese or branded voice.
- agent-decided — Keep the existing full/coexistence card distinction and shared rules identical across cards. ASCII-toolkit coexistence retains its established diagram-trigger partition; no extra runtime state.
- agent-decided — Existing callback/reference tests are coverage contracts, not evidence of model behavior. Reuse them; change expected coverage only for deliberately narrowed forced-menu behavior and broadened prose entry. Actual registered Codex entry and independent response reading provide behavioral evidence.
- user-decided — 2026-12-03 “同意” approves up to 40 response generations using OpenAI/gpt-6.1-sol/low and two same-service masked-reader contexts: 32 historical paired responses plus eight fresh entry/control responses. Only the eight previously approved sanitized contexts may be reused; no raw logs, provenance or unrelated private material is sent. Monetary cost remains unknown; authorization is retained locally, not published with private packets.
- agent-decided — Codex entry acceptance uses an isolated adopter and the actual candidate plugin/skill registration. Record loaded-skill/hook evidence and ordinary user prompts; manual full-guide injection or hook-output-to-user-prompt substitution does not prove REQ-1. Never bypass host hook trust or change global installation; a host trust denial remains incomplete evidence requiring normal host approval.
- agent-decided — Keep all private replay prompts, responses, reviewer quotes and provenance outside staged paths. Publish only protocol, mechanical results and aggregate/category-level validation summaries; do not fabricate evidence if local/private records are unavailable later.
- agent-decided — The contract is station guidance, so loom-workflow takes a minor release through its Claude manifest SSOT, derived-manifest sync, existing release tests and all language READMEs. No loom-code behavior change is planned.

## Alternatives considered
- Add full Caveman beside Loom — duplicates existing policy, adds replay input overhead and does not establish a historical overall quality win.
- Rename the skill and hook now — breaks existing name/path/trust dependencies without being necessary for common prose entry; broaden discovery while keeping identifiers stable.
- Add a separate prose-only skill — creates two common policy owners and does not solve normal-entry selection by itself.
- Require every answer to be shorter — rejects useful necessary explanation and overfits a length metric.
- Treat prompt-injected replay as normal-entry proof — does not exercise registration/loading and cannot satisfy REQ-1.

## Current state evidence
- Forward: loom-workflow/skills/loom-visualization/SKILL.md, description and Step 1, currently advertise shaped visual information; common prose is a reference row.
- Reverse: loom-workflow/hooks/visualization-card, _read_card/main, emits the full/coexist card; hooks/hooks-codex.json registers UserPromptSubmit; rules/AGENTS.md is generated.
- Error: loom-workflow/skills/loom-visualization/assets/trigger-card.md, one-paragraph skip and mandatory how-to menus, leaves prose entry ambiguous and can add unnecessary branches; aggregate limitations are in research/01-adoption-evidence.md.
- Data: loom-workflow/skills/loom-visualization/references/plain-language.md, seven rules and decision examples, already carries common language, impact-first and connective-word requirements.
- Boundary: docs/loom/intent/2026-12-03-conversation-guidance.md, Constraints/Out of scope; visual generators/templates, artifact writing conventions and installed user profiles are not being redesigned.

## UI flows
N/A — engineering skill/guidance change, with no new CLI, screen, API or user mode. Behavioral boundaries are REQ-1 through REQ-5. Ordinary prose, actual decisions, explicit prose-only requests, trivial answers, ambiguity and useful visuals are validation categories, not new product UI states.
