# Make complex task evidence take precedence over mechanical in dispatch_profile — acceptance test evidence

Tried on 2026-12-30, in a clean copy of the project at 36dbf9403.

Shared clean-worktree command run for all three rows:

```bash
WT=$(mktemp -d) && git worktree add --detach "$WT" 36dbf9403 && (cd "$WT" && uv run --isolated --with-requirements requirements-package-tests.lock pytest loom-code/tests/test_dispatch_profile_resolver.py loom-code/tests/test_dispatch_profile_contract.py loom-code/tests/test_dispatch_fallback_inheritance.py tests/test_skill_capability_boundaries.py -q && sha256sum loom-code/skills/build/references/dispatch-profile.md loom-code/skills/closing-review/references/dispatch-profile.md loom-code/skills/write-plan/references/dispatch-profile.md) && git worktree remove "$WT"
```

Observed output (exit code 0):

```text
Preparing worktree (detached HEAD 36dbf9403)
HEAD is now at 36dbf9403 docs(loom): record openai second-vendor selection for 2026-12-30-dispatch-profile-complex-precedence
........................................................................ [ 29%]
........................................................................ [ 58%]
........................................................................ [ 87%]
..............................                                           [100%]
246 passed in 2.91s
10829588b5bfaf5e6ec426c4779537c0dcc140ef4178ec2bd22e2f0380b23daa  loom-code/skills/build/references/dispatch-profile.md
10829588b5bfaf5e6ec426c4779537c0dcc140ef4178ec2bd22e2f0380b23daa  loom-code/skills/closing-review/references/dispatch-profile.md
10829588b5bfaf5e6ec426c4779537c0dcc140ef4178ec2bd22e2f0380b23daa  loom-code/skills/write-plan/references/dispatch-profile.md
```

Full package suite command (run in `finalize-review`, not by acceptance-tester):
`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

## 1. 在 `loom-code/scripts/dispatch_profile.py` 中，當全部 3 個 `MECHANICAL_FIELDS` 皆為 `true` 且 5 個 `COMPLEX_FIELDS` 中任一個（或多個）同時為 `true` 時，`_classify()` 回傳 `complex`（且 `initial` 路由依 `complex` 規則升階或維持高階，不降階）。
- How I tried it: Ran the shared clean-worktree pytest command above, covering `loom-code/tests/test_dispatch_profile_resolver.py`.
- What came back: `246 passed in 2.91s` (exit code 0).
- Evidence: Shared command output above; tests in `loom-code/tests/test_dispatch_profile_resolver.py`.

## 2. 純 `mechanical`（3 個 `MECHANICAL_FIELDS` 全 `true` 且無任何 `COMPLEX_FIELDS` 為 `true`）、`ordinary`（未滿足上述條件）、無效欄位驗證與不支援 profile 的既有 fallback 行為維持不變。
- How I tried it: Covered by the shared clean-worktree pytest command in section 1 (`loom-code/tests/test_dispatch_profile_resolver.py` and `loom-code/tests/test_dispatch_fallback_inheritance.py`).
- What came back: `246 passed in 2.91s` (exit code 0).
- Evidence: Shared command output in section 1.

## 3. `loom-code/skills/build/references/dispatch-profile.md`、`loom-code/skills/closing-review/references/dispatch-profile.md` 與 `loom-code/skills/write-plan/references/dispatch-profile.md` 三份文件位元組完全一致，均明訂 `complex` 優先於 `mechanical`，且維持 `test_dispatch_profile_contract.py` 所需的清單標記格式。
- How I tried it: Covered by the shared clean-worktree pytest command (`loom-code/tests/test_dispatch_profile_contract.py` and `tests/test_skill_capability_boundaries.py`) and `sha256sum` across all three `dispatch-profile.md` files in section 1.
- What came back: `246 passed in 2.91s` (exit code 0); all three SHA-256 digests matched `10829588b5bfaf5e6ec426c4779537c0dcc140ef4178ec2bd22e2f0380b23daa`.
- Evidence: Shared command output in section 1.
