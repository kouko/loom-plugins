# Replay of the 51 surveyed trunk syncs

- Measured commit: `5ab155a02f0646ef1394aa66ec7d6cbebf37f0c4`
- To run it: save the text under Program outside the repository as `replay-historical-syncs.py`, then run `python3 <saved-path>/replay-historical-syncs.py <clone>` from the repository root.
- `<clone>`: a clone with every pull request head at `refs/pr/<number>`; the script's opening gives the fetch command.
- Exit code 0, 85 seconds on 4 cores.

All 16 syncs where both sides changed the same non-release file are refused at
every compared head, PR 220 included. 18 of the 51 syncs could keep their review
at the merge commit when the sync's first parent stands for the reviewed commit,
as the program does.

That is not the benefit. 44 of the 51 records name the reviewed commit; measured
from it, 11 of those could keep their review. The other seven name none, and the
command refuses such a record. All 16 real overlaps are refused from there too. The program below does
not make this second measurement.

The first version of the module, at `3b4dcb2197b93444f11202ba3462f0402bf2e11e`,
counted 21. The three that are now refused lost nothing at the merge. The stricter
rule does not recognise them, so they cost a complete review:

- PR 124, both syncs: the change's changelog section holds two releases, 3.54.0
  and 3.55.0. Only a section with one release says which version moved, so the
  README's move to 3.55.0 is not recognised as a release.
- PR 209, `ed6be28f`: the change and the trunk made the same version edits in the
  README, but the change did not add those releases to a changelog.

PR 140 stays refused at the merge: that commit left one README mention of
loom-code at 3.64.0 although the trunk had moved it to 3.65.0. The next head,
where the version was restored, is accepted.

## Output

```text
PR 299 dae63fb6 none
  merge: reusable
PR 295 79221158 release
  merge: reusable
  next: reusable
PR 289 a8cbe990 real
  merge: refused (2): the change and the trunk both changed loom-design/tests/spec/test_capture_intent_contract.py
  next: refused (2): the change and the trunk both changed loom-design/tests/spec/test_capture_intent_contract.py
PR 289 5118861f real
  merge: refused (9): the change and the trunk both changed loom-code/agents/acceptance-tester.md
  next: refused (9): the change and the trunk both changed loom-code/agents/acceptance-tester.md
PR 288 3fddf022 real
  merge: refused (58): the change and the trunk both changed PRINCIPLES.md
  next: refused (59): the change and the trunk both changed PRINCIPLES.md
PR 275 4d8e8b8d real
  merge: refused (1): the change and the trunk both changed loom-code/skills/build/references/implementation.md
  next: refused (1): the change and the trunk both changed loom-code/skills/build/references/implementation.md
PR 269 9e015f38 real
  merge: refused (11): the change and the trunk both changed README.md
  next: refused (11): the change and the trunk both changed README.md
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
  merge: refused (9): the change and the trunk both changed README.md
  next: refused (11): the change and the trunk both changed README.md
PR 223 2832109f release
  merge: refused (10): the change and the trunk both changed README.md
  next: refused (10): the change and the trunk both changed README.md
PR 222 57dad0f2 real
  merge: refused (20): the change and the trunk both changed README.md
PR 222 e92fe930 release
  merge: reusable
PR 220 6bff840e real
  merge: refused (14): the change and the trunk both changed README.md
  next: refused (15): the change and the trunk both changed README.md
PR 218 46e3b671 release
  merge: refused (10): the change and the trunk both changed README.md
  next: refused (10): the change and the trunk both changed README.md
PR 209 ed6be28f release
  merge: refused (1): the change and the trunk both changed README.md
  next: refused (1): the change and the trunk both changed README.md
PR 209 547b3110 release
  merge: reusable
  next: reusable
PR 207 0959dbe0 release
  merge: reusable
  next: refused (3): the change and the trunk both changed README.md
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
  merge: refused (19): the change and the trunk both changed README.md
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
  merge: refused (5): the change and the trunk both changed README.md
  next: refused (34): the change and the trunk both changed README.md
PR 131 08c92ede real
  merge: refused (1): the change and the trunk both changed loom-design/skills/capture-intent/SKILL.md
  next: refused (1): the change and the trunk both changed loom-design/skills/capture-intent/SKILL.md
PR 124 246e1f1a release
  merge: refused (1): the change and the trunk both changed README.md
  next: refused (4): the change and the trunk both changed README.md
PR 124 361571ef release
  merge: refused (1): the change and the trunk both changed README.md
  next: refused (1): the change and the trunk both changed README.md
PR 114 168fc3ba release
  merge: reusable
  next: refused (17): the change and the trunk both changed README.md
PR 114 ae9ab136 release
  merge: reusable
  next: reusable
PR 113 432c71b0 release
  merge: reusable
  next: reusable
PR 109 6bc2c230 release
  merge: refused (10): the change and the trunk both changed README.md
  next: refused (10): the change and the trunk both changed README.md
PR 108 13bd8e52 real
  merge: refused (92): the change and the trunk both changed README.md
  next: refused (87): the change and the trunk both changed README.md
PR 108 85ba8fb2 real
  merge: refused (25): the change and the trunk both changed README.md
  next: refused (52): the change and the trunk both changed README.md
PR 102 23654d5f release
  merge: refused (10): the change and the trunk both changed README.md
  next: refused (10): the change and the trunk both changed README.md

syncs replayed: 51
real overlaps refused at every compared head: 16 of 16
PR 220 refused: yes
reusable at the merge: 18 {'none': 2, 'release': 16}
result: as expected
```

## Program

```python
"""Replay the 51 surveyed trunk syncs through the reuse comparison.

Usage: python replay-historical-syncs.py <clone>

<clone> is any clone of this repository holding every pull request head at
refs/pr/<number>: git fetch origin '+refs/pull/*/head:refs/pr/*'. It is only
read. Each sync merged the trunk into a branch that already carried an
attestation. Two heads are compared: the merge itself, and the parent of the
next commit that writes an attestation, when there is one. Exits 1 when a real
overlap, PR 220 included, would be reused.
"""
from __future__ import annotations

import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "loom-code" / "scripts"))

from loom_checker.trunk_sync import sync_reuse_problems  # noqa: E402

ATTESTATION = re.compile(r"docs/loom/([^/]+)/attestation\.json")

# Pull request, sync commit, and what both sides had changed: `none`, `release`
# (only release files such as changelogs, manifests, READMEs and version tests)
# or `real` (at least one other file).
SYNCS = """\
299 dae63fb6ea9b98a23d745e85631f6afb617cc644 none
295 7922115845cb7337187b4f0c1b85663f085aa783 release
289 a8cbe990db1a8176c0b5d842f1613d8c821065fc real
289 5118861f5bb2eb88a9ee4f96085d9a7ada2f1dfb real
288 3fddf022bcbb43ed858036b736502594582c0fc5 real
275 4d8e8b8d5efe05330394df317966af13185876cb real
269 9e015f382595e4ee604d463e2649990d7542fad9 real
254 12423508520acd464eca2a97a99ea57ecdf7432c release
251 ecfe30c1efac946cc3167c4dee66266042f617be release
245 2bdec1e90db7387274400800a1b0da7687766c2d release
237 654eeda3d1e800dbebcefa96af7d3098bab57523 release
236 8a39d88200aa135f1f2ddf2f8b6cc022a8ab0b21 real
232 454a56df2686d37402563539ac98301c982f71de release
223 2832109fedfef95a392609ecc09fdd93f122144b release
222 57dad0f29a241e81c4a4a80b361898d52ccbf30c real
222 e92fe9306f7964ff5f2a0592694a072a9d928b7e release
220 6bff840e9dc75a2073a957a500d7866b6ebe1355 real
218 46e3b6715af430e7ebb8fbf8b189a80dfea76c2c release
209 ed6be28f4594de77fa6f539f047e9aaf93e9ec28 release
209 547b31104cb0141791a06a26983b15256a89c815 release
207 0959dbe0242586d3a0dfbf99575f29b1b2063619 release
205 3346ee59d16f2b40d81ecd3d94eed05929bdcfb4 release
200 15b5990eaa18780985e94dc6d303b72126800925 release
198 0998ddec52801d72dc1d3b643f2b6550839917e6 real
197 04c191b1d8ccbb63cb58e0507c69d89134348b03 real
177 d2ccaa5bfe616688bd022d509c1e6c4eff303a5d release
173 cf7051a763b0323c82695873f0e1a5d6c693aec1 release
172 42704e22e75f0ff8772b6c012d98a6bae7999729 release
172 0efa093d96d59575ba51927b3908f26fc4b13663 none
161 36622c801faed3d6ae2f7c5ba2cb17b2b629ff73 release
160 7b10bd75bde80934e92e68d0ae4530e38183756a release
160 bd6807edf14c0b4ece7c4a3a0b73568529515964 release
158 2c012061e490742c00abbecb9a5fb887221d9749 release
153 702fd41e8eeabc3d3b8774c8203128c33940eeac release
152 bb8f8f486b1a6802c9ffc693b771b8ef7d7578d6 release
150 0efb5f2e651746509fc5a592f9276e37fc8cdb68 release
146 96a577c8a51ce5a07dda6e508a753b9e295d622b release
144 b95e28e50f1b4dff9e106f114d31eb945de0c45d real
140 9013867c5d90d609c72bf5bf1091745d97945ca4 release
132 64cb8751168b4a4a90fb74d14c944408b7c96123 real
132 880a0f107fbf75c96b6619f31cc5a0a76f496869 real
131 08c92ede3adbdec971fc3397db5e7d196cb3fc7a real
124 246e1f1aad0de2aa1ea82a2206bb8f6e412386e8 release
124 361571ef73b68c1670adfb0a7f6f8592a69084b4 release
114 168fc3ba76bb8dab246b9daa37c465d7151e83ad release
114 ae9ab136d3ee73999ddc7a7f217ac51ae1ff33ea release
113 432c71b0d6ddcdf97260378014ef2991bf3b4e06 release
109 6bc2c230dd986926941b2345fcc28d6468e031ab release
108 13bd8e525d2203d3388dcea627ab7c1aa5170be3 real
108 85ba8fb29cbce86cf20ba96f868fefa9c00be967 real
102 23654d5f82651b0c490f72c0f5d224374e21ad8a release
"""


def git(clone: str, *args: str) -> str:
    """Output of one git command; raises when it fails."""
    return subprocess.run(
        ["git", "-C", clone, *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def attested_ids(names: str) -> list[str]:
    """Change ids whose attestation is among these paths, one path per line."""
    return [match[1] for name in names.splitlines() if (match := ATTESTATION.fullmatch(name))]


def replay(clone: str, case: str) -> tuple[str, str, str, list[list[str]]]:
    """(pull request, sync commit, class, the refusal reasons at each compared head)."""
    number, sync, kind = case.split()
    reviewed, trunk = git(clone, "show", "-s", "--format=%P", sync).split()
    fork = git(clone, "merge-base", reviewed, trunk)
    change_id = attested_ids(git(clone, "diff", "--name-only", fork, reviewed))[-1]
    heads = [sync]
    later = git(clone, "rev-list", "--first-parent", "--reverse", f"{sync}..refs/pr/{number}")
    for commit in later.split():
        written = git(clone, "diff-tree", "--no-commit-id", "--name-only", "-r", commit)
        if attested_ids(written):
            heads.append(git(clone, "rev-parse", f"{commit}^"))
            break
    return number, sync, kind, [
        sync_reuse_problems(Path(clone), reviewed, trunk, head, change_id) for head in heads
    ]


def verdict(problems: list[str]) -> str:
    """One cell: reusable, or how many reasons and the first of them."""
    return f"refused ({len(problems)}): {problems[0]}" if problems else "reusable"


def main(clone: str) -> int:
    """Print one line per sync and the totals; 1 when a real overlap is reused."""
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(partial(replay, clone), SYNCS.splitlines()))
    for number, sync, kind, outcomes in results:
        print(f"PR {number} {sync[:8]} {kind}")
        for name, problems in zip(("merge", "next"), outcomes):
            print(f"  {name}: {verdict(problems)}")
    real = [outcomes for _number, _sync, kind, outcomes in results if kind == "real"]
    refused = [outcomes for outcomes in real if all(outcomes)]
    pr_220 = [outcomes for number, _sync, _kind, outcomes in results if number == "220"]
    reusable = Counter(kind for _n, _s, kind, outcomes in results if not outcomes[0])
    print(f"\nsyncs replayed: {len(results)}")
    print(f"real overlaps refused at every compared head: {len(refused)} of {len(real)}")
    print(f"PR 220 refused: {'yes' if all(map(all, pr_220)) else 'no'}")
    print(f"reusable at the merge: {reusable.total()} {dict(sorted(reusable.items()))}")
    expected = len(results) == 51 and len(refused) == len(real) == 16 and all(map(all, pr_220))
    print("result: " + ("as expected" if expected else "NOT as expected"))
    return 0 if expected else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python replay-historical-syncs.py <clone>")
    sys.exit(main(sys.argv[1]))
```
