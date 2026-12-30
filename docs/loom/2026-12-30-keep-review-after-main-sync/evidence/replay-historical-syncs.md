# Replay of the 51 surveyed trunk syncs

- Measured commit: `3b4dcb2197b93444f11202ba3462f0402bf2e11e`
- Command, from the repository root: `python3 docs/loom/2026-12-30-keep-review-after-main-sync/evidence/replay-historical-syncs.py <clone>`
- `<clone>`: a clone with every pull request head at `refs/pr/<number>`; the script's opening gives the fetch command.
- Exit code 0, 44 seconds on 4 cores.

All 16 syncs where both sides changed the same non-release file are refused at
every compared head, PR 220 included. 21 of the 51 syncs could keep their review
at the merge commit.

An earlier prototype counted 22. The difference is PR 140: its merge commit left
one README mention of loom-code at 3.64.0 although the trunk had moved it to
3.65.0. The prototype accepted that; the module refuses it, and accepts the next
head, where the version was restored.

## Output

```text
PR 299 dae63fb6 none
  merge: reusable
PR 295 79221158 release
  merge: reusable
  next: reusable
PR 289 a8cbe990 real
  merge: refused (1): the change and the trunk both changed loom-workflow/tests/skill-retro/test_prompts_parseable.py
  next: refused (1): the change and the trunk both changed loom-workflow/tests/skill-retro/test_prompts_parseable.py
PR 289 5118861f real
  merge: refused (9): the change and the trunk both changed loom-code/agents/acceptance-tester.md
  next: refused (9): the change and the trunk both changed loom-code/agents/acceptance-tester.md
PR 288 3fddf022 real
  merge: refused (42): the change and the trunk both changed PRINCIPLES.md
  next: refused (43): the change and the trunk both changed PRINCIPLES.md
PR 275 4d8e8b8d real
  merge: refused (1): the change and the trunk both changed loom-code/skills/build/references/implementation.md
  next: refused (1): the change and the trunk both changed loom-code/skills/build/references/implementation.md
PR 269 9e015f38 real
  merge: refused (2): the change and the trunk both changed loom-design/CHANGELOG.md
  next: refused (2): the change and the trunk both changed loom-design/CHANGELOG.md
PR 254 12423508 release
  merge: refused (10): the change and the trunk both changed README.md
  next: refused (11): the change and the trunk both changed README.md
PR 251 ecfe30c1 release
  merge: reusable
  next: reusable
PR 245 2bdec1e9 release
  merge: reusable
  next: reusable
PR 237 654eeda3 release
  merge: reusable
  next: reusable
PR 236 8a39d882 real
  merge: refused (2): the change and the trunk both changed .github/workflows/loom-workflow-ci.yml
  next: refused (2): the change and the trunk both changed .github/workflows/loom-workflow-ci.yml
PR 232 454a56df release
  merge: refused (1): the change and the trunk both changed README.md
  next: refused (11): the change and the trunk both changed README.md
PR 223 2832109f release
  merge: refused (2): the change and the trunk both changed README.md
  next: refused (10): the change and the trunk both changed README.md
PR 222 57dad0f2 real
  merge: refused (12): the change and the trunk both changed README.md
PR 222 e92fe930 release
  merge: reusable
PR 220 6bff840e real
  merge: refused (10): the change and the trunk both changed README.md
  next: refused (15): the change and the trunk both changed README.md
PR 218 46e3b671 release
  merge: refused (2): the change and the trunk both changed loom-code/CHANGELOG.md
  next: refused (10): the change and the trunk both changed README.md
PR 209 ed6be28f release
  merge: reusable
  next: reusable
PR 209 547b3110 release
  merge: reusable
  next: reusable
PR 207 0959dbe0 release
  merge: reusable
  next: refused (2): the change's own content differs from what was reviewed: loom-workflow/CHANGELOG.md
PR 205 3346ee59 release
  merge: refused (1): the change's own content differs from what was reviewed: docs/loom/2026-12-05-shell-probe-suite-paths/plan.md
  next: refused (1): the change's own content differs from what was reviewed: docs/loom/2026-12-05-shell-probe-suite-paths/plan.md
PR 200 15b5990e release
  merge: refused (10): the change and the trunk both changed README.md
  next: refused (10): the change and the trunk both changed README.md
PR 198 0998ddec real
  merge: refused (5): the change and the trunk both changed README.md
  next: refused (5): the change and the trunk both changed README.md
PR 197 04c191b1 real
  merge: refused (2): the change and the trunk both changed loom-workflow/skills/loom-visualization/SKILL.md
  next: refused (13): the change's own content differs from what was reviewed: README.md
PR 177 d2ccaa5b release
  merge: reusable
PR 173 cf7051a7 release
  merge: refused (1): the change and the trunk both changed docs/loom/memory/index.md
  next: refused (1): the change and the trunk both changed docs/loom/memory/index.md
PR 172 42704e22 release
  merge: refused (10): the change and the trunk both changed README.md
PR 172 0efa093d none
  merge: reusable
PR 161 36622c80 release
  merge: refused (1): the change's own content differs from what was reviewed: docs/loom/2026-11-14-research-evidence-acceptance/plan.md
  next: refused (1): the change's own content differs from what was reviewed: docs/loom/2026-11-14-research-evidence-acceptance/plan.md
PR 160 7b10bd75 release
  merge: reusable
  next: refused (1): the change's own content differs from what was reviewed: docs/loom/2026-11-14-post-merge-delivery-guidance/plan.md
PR 160 bd6807ed release
  merge: reusable
  next: refused (1): the change's own content differs from what was reviewed: docs/loom/2026-11-14-post-merge-delivery-guidance/plan.md
PR 158 2c012061 release
  merge: reusable
  next: reusable
PR 153 702fd41e release
  merge: refused (1): the change's own content differs from what was reviewed: docs/loom/2026-11-13-test-addition-value/plan.md
  next: refused (1): the change's own content differs from what was reviewed: docs/loom/2026-11-13-test-addition-value/plan.md
PR 152 bb8f8f48 release
  merge: reusable
  next: reusable
PR 150 0efb5f2e release
  merge: reusable
  next: reusable
PR 146 96a577c8 release
  merge: refused (1): the change and the trunk both changed README.md
  next: refused (1): the change and the trunk both changed README.md
PR 144 b95e28e5 real
  merge: refused (2): the change and the trunk both changed README.md
  next: refused (4): the change and the trunk both changed README.md
PR 140 9013867c release
  merge: refused (1): the change and the trunk both changed README.md
  next: reusable
PR 132 64cb8751 real
  merge: refused (2): the change and the trunk both changed loom-code/skills/write-plan/references/confirm-intent.md
  next: refused (92): the change and the trunk both changed README.md
PR 132 880a0f10 real
  merge: refused (4): the change's own content differs from what was reviewed: docs/loom/2026-11-02-context-preserving-explanations/plan.md
  next: refused (26): the change and the trunk both changed README.md
PR 131 08c92ede real
  merge: refused (1): the change and the trunk both changed loom-design/skills/capture-intent/SKILL.md
  next: refused (1): the change and the trunk both changed loom-design/skills/capture-intent/SKILL.md
PR 124 246e1f1a release
  merge: reusable
  next: refused (3): the change's own content differs from what was reviewed: docs/loom/2026-10-31-prevent-unnecessary-loom-stops/plan.md
PR 124 361571ef release
  merge: reusable
  next: reusable
PR 114 168fc3ba release
  merge: reusable
  next: refused (8): the change's own content differs from what was reviewed: docs/loom/2026-10-24-claude-independent-review-reliability/plan.md
PR 114 ae9ab136 release
  merge: reusable
  next: reusable
PR 113 432c71b0 release
  merge: reusable
  next: reusable
PR 109 6bc2c230 release
  merge: refused (1): the change and the trunk both changed loom-code/CHANGELOG.md
  next: refused (10): the change and the trunk both changed README.md
PR 108 13bd8e52 real
  merge: refused (85): the change and the trunk both changed README.md
  next: refused (87): the change and the trunk both changed README.md
PR 108 85ba8fb2 real
  merge: refused (24): the change and the trunk both changed README.md
  next: refused (52): the change and the trunk both changed README.md
PR 102 23654d5f release
  merge: refused (1): the change and the trunk both changed loom-code/CHANGELOG.md
  next: refused (10): the change and the trunk both changed README.md

syncs replayed: 51
real overlaps refused at every compared head: 16 of 16
PR 220 refused: yes
reusable at the merge: 21 {'none': 2, 'release': 19}
result: as expected
```
