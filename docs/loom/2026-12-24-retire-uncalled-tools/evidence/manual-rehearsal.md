# Manual CI rehearsal, run as the lesson states it

Date: 2026-12-24. Lesson:
`docs/loom/memory/pre-branch-end-ci-rehearsal-uses-full-history-without-a-local-main.md`.
Paths are shortened: `<scratch>` is a temporary directory, `<worktree>` is
the linked worktree of this change.

## Why the steps do not clone and delete

The first draft kept the retired tool's method: `git clone --no-local`,
detach, delete the local `main`. A clone of the source on `main` did create
a local `main`:

```
92a9bd1bc59cccc43ce2f37063d1148e37d9152b commit	refs/heads/main
92a9bd1bc59cccc43ce2f37063d1148e37d9152b commit	refs/remotes/origin/main
```

This machine's command guard blocked both `git update-ref -d` and
`git branch -d`: deleting a branch needs the user's approval. No deletion
was run. The lesson now fetches into an empty repository, which never
creates a local `main`, so there is nothing to delete.

## Commands

Case 1, source is a clone (`src-main`) whose HEAD is on `main`:

```
git init -q rehearse-main
git -C rehearse-main remote add origin file://<scratch>/src-main
git -C rehearse-main fetch -q origin HEAD '+refs/remotes/origin/*:refs/remotes/origin/*'
git -C rehearse-main checkout -q --detach 92a9bd1bc59cccc43ce2f37063d1148e37d9152b
```

Case 2, source is the linked worktree on
`refactor/2026-12-24-retire-uncalled-tools`:

```
git init -q rehearse-worktree
git -C rehearse-worktree remote add origin file://<worktree>
git -C rehearse-worktree fetch -q origin HEAD '+refs/remotes/origin/*:refs/remotes/origin/*'
git -C rehearse-worktree checkout -q --detach 7fbf53b3773c4f247bfdf467d8381aa832fffee2
```

Every fetch and checkout exited 0. `-q` was added only to shorten output.

## Results

| Check | Case 1: on `main` | Case 2: linked worktree |
|---|---|---|
| `git symbolic-ref -q HEAD` | exit 1 (detached) | exit 1 (detached) |
| `git rev-parse HEAD` | `92a9bd1bc` | `7fbf53b37` |
| `git rev-parse --is-shallow-repository` | `false` | `false` |
| `git rev-list --count HEAD`, rehearsal / source | 803 / 803 | 805 / 805 |
| `git rev-parse --verify origin/main` | `92a9bd1bc`, exit 0 | `92a9bd1bc`, exit 0 |
| `git show-ref --verify refs/heads/main` | not a valid ref, exit 128 | not a valid ref, exit 128 |
| `git for-each-ref refs/heads` | empty | empty |

The same test command ran in both repositories:

```
uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest tests/test_memory_ci_only_check_lesson.py -q
```

Both printed `2 passed in 0.01s` and exited 0.

## Source without `origin/main`, in a path with a space

A third source, `<scratch>/spaced src`, held only a branch `topic` and had
`src-main` as its origin. Its rehearsal used `file://<scratch>/spaced%20src`.

1. The same four steps exited 0, but `git rev-parse --verify origin/main`
   failed with exit 128.
2. After `git -C "spaced src" fetch -q origin` and a repeat of the
   rehearsal's fetch, `origin/main` resolved to `92a9bd1bc`, exit 0, and
   `git for-each-ref refs/heads` was still empty.

No test was run in this third repository.
