---
title: "Architecture reconnaissance pilot: transcription application"
type: loom-research
status: concluded
created: 2026-11-28
updated: 2026-11-28
tags:
  - loom/research
---

# Architecture reconnaissance pilot: transcription application

## Question and scope

Continue [Matt Pocock deferred decisions](2026-11-28-mattpocock-follow-up.md). Can proactively inspecting a frequently changed module independently of a feature diff surface a concrete maintenance or testability problem, and is that different from the existing Loom standard? The user authorized a read-only pilot and then questioned the representativeness of a skill repository, so the main case moved to an ordinary Go CLI application. No implementation or new skill is authorized.

Evidence conditions: (1) select a hotspot using commit history; (2) trace current call paths and a real prior failure or repeated change; (3) explain a smaller plausible repair and its test surface; (4) compare to existing change-scoped review, without claiming comparative reviewer accuracy from a single investigation.

## Method and rationale

Direct source/history inspection, followed by a small trade study. Upstream method: [improve-codebase-architecture](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/improve-codebase-architecture/SKILL.md), select frequently changed code, examine navigation and interface friction, apply deletion/locality reasoning, and propose a candidate before any redesign. Existing comparator: [code design standard](../../../loom-code/references/code-design-standard.md) §§3–6 and [closing review lenses](../../../loom-code/skills/closing-review/references/lenses.md) (architecture/refactoring/deletion-first). The source review is sequential by the same agent, not a blinded A/B test or independent acceptance test.

## Findings: initial Loom case (secondary)

Loom revision `9250013d8d8d23f743fd013f3d3b84eb3019f3fc`. `git log -100 --format= --name-only` counted nine appearances of `loom-code/scripts/loom_checker/command_handlers/publish.py` among the latest 100 commits, tied with `probes.py` behind the CLI entry (12). Its 1,105 lines combine opening PRs with read-only delivery observation and host Stop handling. [CLI entry](../../../loom-code/scripts/loom_checker.py) L76–77/L572–573 imports two different commands from that module; [publish handler](../../../loom-code/scripts/loom_checker/command_handlers/publish.py) L274–658 contains delivery result, observation and CLI/Stop handling, while L746 onward handles opening PRs. [Land handler](../../../loom-code/scripts/loom_checker/command_handlers/land.py) L6–14 imports shared policies and helpers from publish; [delivery tests](../../../loom-code/tests/test_delivery.py) L9–10 depend on publish and publication test fixtures. This is a plausible boundary improvement (separate read-only delivery from write coordination), not a demonstrated defect caused by file layout. The recorded #160 post-merge guidance incident concerned eligibility and workflow instructions and does not establish that a file split would prevent it. The #170 intent explicitly excluded internal names and [its historical attestation](../2026-11-19-pr-opening-wording/attestation.json) records PASS_WITH_NOTES without findings for the code/doc reviews, not a whole-module health survey.

Do not conflate the two CI waiting loops: [#135 design](../2026-11-09-git-delivery-enforcement/spec.md) explicitly shares classification while preserving required-only open-pr and all-registered land policy, and delivery observes once. This is counterevidence against merging the loops solely to eliminate duplicated-looking code. Existing design standards could already articulate the coupling issue. The incremental difference is selection of scope, not new architectural criteria.

The initial test command `python3 -m pytest loom-code/tests/test_delivery.py loom-code/tests/test_delivery_stop.py loom-code/tests/test_loom_publish.py loom-code/tests/test_land_merge.py -q` was interrupted after the user redirected the pilot; 21 passed in 86.13 seconds, no full-suite result. No code changed.

## Findings: ordinary application case (primary)

Local repository `/Users/kouko/GitHub/meeting-emo-transcriber`, revision `85c9782c9400921768aa31744384463ec27f32d5`, clean tracked/untracked git status before and after. It is a Go CLI that converts recordings to transcripts and resolves speakers, with separate internal packages and unit tests. Selection: `git log -60 --format= --name-only | sort | uniq -c | sort -nr` returned `cmd/commands/transcribe.go` 14, `internal/diarize/merge.go` 6, `internal/config/config.go` 6. No private recordings or speaker files were accessed.

### Candidate: centralize the speaker-store write policy for a trial run

The command's trial mode is intended for fast threshold tuning. The current source describes it as read-only and prints that wording when discovery is enabled. The public README describes skipping ASR, emotion and output, not an unconditional read-only guarantee; the combination with explicitly requested learning mode therefore needs product clarification before a broader behavioral change.

| Actual history | Observed evidence |
|---|---|
| `2956ca9` | Introduced trial mode in `transcribe.go` (80 lines inserted, 50 deleted). |
| `2d535d3` | Introduced `--no-discover` in CLI and docs. |
| `fbf0b12` | Corrected `discover=false` so unmatched clusters are not persisted; changed command, resolver and two test files. |
| `54e50ca` | Corrected trial mode to explicitly disable discovery; changed CLI only. |

At the inspected revision, [transcribe.go](https://github.com/kouko/meeting-emo-transcriber/blob/85c9782c9400921768aa31744384463ec27f32d5/cmd/commands/transcribe.go#L283-L307) L283 calls `speaker.AutoEnroll` before the trial-mode conditional at L298–306; `learn` is passed unchanged into the resolver. It returns for trial mode only at L353–358. In [enroll.go](https://github.com/kouko/meeting-emo-transcriber/blob/85c9782c9400921768aa31744384463ec27f32d5/internal/speaker/enroll.go#L318-L486) L318 onward, `AutoEnroll` invokes `MergeProfileFiles` before checking for new audio, and L470–486 can update or create a profile. [store.go](https://github.com/kouko/meeting-emo-transcriber/blob/85c9782c9400921768aa31744384463ec27f32d5/internal/speaker/store.go#L161-L235) L161–235 shows that multiple profiles can be merged into a new file and old files removed. This is a conditional source-confirmed write path even if discovery is off. In [merge.go](https://github.com/kouko/meeting-emo-transcriber/blob/85c9782c9400921768aa31744384463ec27f32d5/internal/diarize/merge.go#L213-L218) L213–218, learning mode can persist review samples for a matched cluster independent of discovery; L363 onward writes a directory, wave files and profile. The learning mode flag expressly creates review folders, so its conflict with trial-mode read-only wording is a separate semantic ambiguity, not automatically an unauthorized write bug. No actual customer data or runtime execution was observed.

Architectural friction: matching and persistent changes are combined in the 13-parameter `ResolveSpeakerNames` public function, while the CLI also performs auto-enrollment and decides whether discovery is allowed. A caller wishing to compute matching without modifying data must understand several separate effects, not just an explicit read-only mode. The historical fixes are evidence of repeated scope drift at this boundary. The test [NoDiscover](https://github.com/kouko/meeting-emo-transcriber/blob/85c9782c9400921768aa31744384463ec27f32d5/internal/diarize/merge_test.go#L188-L223) L188–223 directly checks the resolver and `speaker_1` folder, but cannot cover the command's earlier AutoEnroll or learning combination. [AutoEnroll existing test](https://github.com/kouko/meeting-emo-transcriber/blob/85c9782c9400921768aa31744384463ec27f32d5/internal/speaker/enroll_test.go#L142-L212) L142–212 explicitly expects a persisted profile using synthetic temporary data and fakes. No `*_test.go` under `cmd/commands` was found (the related `cmd/nodeps_test.go` checks binary dependency, not trial-mode persistence). No claim that no integration test anywhere exists.

Recommendation: **strong candidate for further investigation**, not yet a refactor prescription. First clarify whether trial mode must prohibit all speaker-store changes, and what should happen when combined with explicit learning. The concrete smallest repair is to consistently derive the write decisions once at the command boundary and guard all relevant effects, preserving normal runs. Test the public command/pipeline with synthetic input, fake expensive model operations and a temporary speaker store; assert both matching result and absence of changed persistent files for a trial run. A deeper matching-and-effects split could make the invariant harder to forget if the minimal repair cannot be tested cleanly or similar policies continue to recur. Do not create a generic orchestration framework or hide real normal-mode responsibilities behind extra wrappers. Existing surface tests should remain.

### Verification limitation

Attempted targeted existing unit tests without network or writing in the application repo:

`GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local GOCACHE=/private/tmp/loom-architecture-pilot-go-cache go test -count=1 -run 'TestAutoEnroll_NewSpeakerMultipleFiles_ExtractsPerFileAndAverages|TestResolveSpeakerNames_NoDiscover_DoesNotCreateSpeakerN' ./internal/speaker ./internal/diarize`

First attempt failed because the default module cache `/Users/kouko/go/pkg/mod` did not exist and creation was denied. Retried with `GOMODCACHE=/private/tmp/loom-architecture-pilot-go-mod`; setup failed because required `go-audio/audio`, `go-audio/wav` and `spf13/viper` modules were not cached, with `module lookup disabled by GOPROXY=off`. Neither test executed. No dependencies were installed. The counterexample is a source-path observation, not a reproduced end-to-end failure.

## Decision impact

| Approach | Observed advantage | Remaining cost/limit |
|---|---|---|
| Ordinary closing review | Existing architecture/test standards are sufficient to describe the problem if the relevant path is included; the historical diff for `54e50ca` could have invited a broader contract check. | Triggered by a scoped change, not a survey of unchanged paths; actual reviewer detection rate unknown. |
| Proactive targeted survey | Hotspot selection and tracing the complete matching/write path surfaced an actionable candidate in a real application even without an active change. | No comparative blinded review, no new runtime evidence; retrospective case and selection bias. |
| New permanent skill or periodic gate | Would provide an explicit user entrypoint. | Premature: no repeated evidence that existing tools cannot perform the survey, adds mechanism/maintenance cost. |

Recommend using the method as an optional read-only activity, inside existing research capability for now. The application is a materially better case for testing module-depth and public-interface claims than a skill repository; Loom's Python code remains a useful secondary case. If a permanent skill is considered later, compare several equivalent app cases against a normal whole-module review using the same source budget, blinded finding adjudication, and counts of actionable confirmed findings, false positives, and effort. This pilot shows practical value of proactive scope, not superiority of the Matt Pocock method or necessity of a new skill.
