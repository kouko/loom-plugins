"""Direct main-branch Git mutation guard in the shared PreToolUse handler."""
# concern: direct main/master Git mutations can pass through the shared shell hook.
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest


CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "loom_checker.py"


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True,
                   capture_output=True, text=True)


def _repo(tmp_path: Path, branch: str = "main") -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", branch)
    _git(repo, "-c", "user.name=T", "-c", "user.email=t@example.com",
         "commit", "-q", "--allow-empty", "-m", "initial")
    return repo


def _hook(cwd: Path, command: str):
    return subprocess.run([sys.executable, str(CHECKER), "push", "--hook"],
                          input=json.dumps({"cwd": str(cwd), "tool_name": "Bash",
                                            "tool_input": {"command": command}}),
                          capture_output=True, text=True, cwd=cwd, timeout=30)


@pytest.mark.parametrize("branch", ["main", "master"])
@pytest.mark.parametrize("command", [
    "git merge feature", "git commit -m change", "git push origin HEAD",
    "git commit -m 'cost $5 | review'", "git commit -m change && echo done",
    "git push origin HEAD; echo done", "true; git commit -m change",
    "cd . && git push origin main", "(cd x) && git commit -m change",
])
def test_direct_git_mutation_denied_on_main_branches(tmp_path, branch, command):
    repo = _repo(tmp_path, branch)
    result = _hook(repo, command)
    assert result.returncode == 2
    assert "main/master" in result.stderr
    assert "feature branch or worktree" in result.stderr
    assert "protectMain=false" not in result.stderr
    assert result.stdout == ""


@pytest.mark.parametrize("command", ["git merge feature", "git commit -m change", "git push origin HEAD",
                                     "FOO=1 git merge --ff-only origin/main"])
def test_feature_branch_allows_git_mutation(tmp_path, command):
    repo = _repo(tmp_path)
    _git(repo, "switch", "-q", "-c", "feature")
    assert _hook(repo, command).returncode == 0


def _pair(tmp_path: Path) -> tuple[Path, Path]:
    """A repo on main and a linked worktree on `feature`; no native hooks."""
    repo = _repo(tmp_path)
    feature = tmp_path / "wt"
    _git(repo, "worktree", "add", "-q", "-b", "feature", str(feature))
    return repo, feature


@pytest.mark.parametrize("command", [
    "cd ../repo && git commit -m change",                 # cd-main-commit-denied
    "cd {repo} && FOO=1 git commit -m change",
    "git -C ../repo merge feature",                       # git-C-main-merge-denied
    "git -c core.pager=cat -C .. -C repo commit -m change",
    "git push origin HEAD:main",                          # feature-push-head-to-main-denied
    "git push origin +HEAD:refs/heads/master", "git push origin main",
    "git push origin --delete main", "echo ok; git push -u origin HEAD:master",
    "git push --all origin", "git push --mirror origin", "git push --branches origin",
    "(cd ../repo && git commit -m change)", "cd missing; cd {repo} && git commit -m change",
    "git push origin HEAD:heads/main", "git switch main && git commit -m change",
    "cd ../repo && git commit -m \"$(cat <<'EOF'\nx\nEOF\n)\"",
    "git push --repo origin main", "git push --repo=origin HEAD:main",
    "(cd {repo} && git merge feature)", "cd -; cd {repo} && git commit -m change",
])
def test_main_spellings_from_feature_worktree_denied(tmp_path, command):
    repo, feature = _pair(tmp_path)
    assert not (repo / ".git" / "hooks" / "pre-commit").exists()  # no-native-hooks-repo-denies
    result = _hook(feature, command.format(repo=repo))
    assert result.returncode == 2, result.stderr
    assert "direct git merge, commit, or push on main/master is blocked" in result.stderr


@pytest.mark.parametrize("command", [
    "cd ../wt && git commit -m change",                   # cd-feature-commit-allowed
    "git -C ../wt commit -m change",                      # git-C-feature-commit-allowed
    "cd ../wt && git push origin HEAD:feature",           # feature-push-to-feature-allowed
    "cd ../wt && git push origin refs/tags/v1",
    "cd missing && git commit -m change",
    "git switch -c fix/x && git commit -am m", "git checkout -b x; git push -u origin HEAD",
    "(cd ../wt && git commit -m change)",
    "git switch feature 2>/dev/null; git commit -m x",
    "git checkout -b fix/x && git commit -am m",
])
def test_feature_targets_from_main_allowed(tmp_path, command):
    repo, _feature = _pair(tmp_path)
    assert _hook(repo, command).returncode == 0


@pytest.mark.parametrize("command", [
    "git commit -m \"$(cat <<'EOF'\nfix: a\n\ncd ../repo && git commit is now refused\nEOF\n)\"",
    "git commit -F - <<'EOF'\nfix\ngit push origin main\nEOF",
    "gh pr create --title t --body \"$(cat <<'EOF'\n## Test\ngit push origin HEAD:main\nEOF\n)\"",
    "git commit -m \"$(cat <<'EOF'\nx\ngit push origin HEAD:main\nEOF\n)\"",
])
def test_heredoc_and_substitution_text_not_judged(tmp_path, command):
    _main, feature = _pair(tmp_path)
    assert _hook(feature, command).returncode == 0


def test_opt_out_allows_cd_main_commit(tmp_path):
    repo, feature = _pair(tmp_path)
    _git(repo, "config", "--local", "loom.protectMain", "false")
    assert _hook(feature, "cd ../repo && git commit -m change").returncode == 0


@pytest.mark.parametrize("command", ["bash -c 'git push origin main'",
                                     "sh -c 'cd ../repo && git commit -m change'"])
def test_shell_wrappers_stay_outside_guard(tmp_path, command):
    _main, feature = _pair(tmp_path)
    assert _hook(feature, command).returncode == 0


def test_non_git_and_detached_head_allow_ordinary_command(tmp_path):
    non_git = tmp_path / "plain"
    non_git.mkdir()
    assert _hook(non_git, "ls").returncode == 0
    repo = _repo(tmp_path)
    _git(repo, "checkout", "-q", "--detach")
    assert _hook(repo, "ls").returncode == 0


def test_repo_local_opt_out_allows_main_branch(tmp_path):
    repo = _repo(tmp_path)
    _git(repo, "config", "--local", "loom.protectMain", "false")
    assert _hook(repo, "git commit -m change").returncode == 0
    assert _hook(repo, "FOO=1 git merge --ff-only origin/main").returncode == 0


def test_pr_merge_keeps_reminder_policy_on_main(tmp_path):
    repo = _repo(tmp_path)
    result = _hook(repo, "gh pr merge 12 --squash")
    assert result.returncode == 0
    assert "merging anyway." in result.stderr


@pytest.mark.parametrize("branch", ["main", "master"])
def test_remote_trunk_ff_only_sync(tmp_path, branch):
    repo = _repo(tmp_path, branch)
    _git(repo, "config", "merge.autostash", "true")
    (repo / "untracked").write_text("keep\n")
    published = tmp_path / "published.git"
    _git(repo, "clone", "--bare", str(repo), str(published))
    _git(repo, "remote", "add", "upstream", str(published))
    assert _hook(repo, "git fetch upstream").returncode == 0
    _git(repo, "fetch", "upstream")
    for command in (f"git merge --ff-only upstream/{branch}",
                    f"git merge --no-edit --ff-only refs/remotes/upstream/{branch}",
                    f"cd {repo} && git -c core.pager=cat -C . merge --ff-only upstream/{branch}"):
        result = _hook(tmp_path, command) if command.startswith("cd ") else _hook(repo, command)
        assert result.returncode == 0, (command, result.stderr)


def test_remote_sync_rejects_unsafe_sources_and_options(tmp_path):
    repo = _repo(tmp_path)
    _git(repo, "remote", "add", "origin", "../published")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    _git(repo, "branch", "feature")
    permitted_prefixes = []
    for prefix in ("FOO=1 ", "GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=merge.autostash GIT_CONFIG_VALUE_0=true ",
                   "HOME=/elsewhere ", "XDG_CONFIG_HOME=/elsewhere ", "PATH=/elsewhere ",
                   "git config branch.main.mergeoptions --squash && ",
                   "export GIT_CONFIG_COUNT=1; ", "setenv HOME /elsewhere; ",
                   "git update-ref refs/remotes/origin/main feature && ",
                   "git symbolic-ref refs/remotes/origin/main refs/heads/feature && ",
                   "git fetch origin feature:refs/remotes/origin/main && ",
                   "git fetch origin > .git/config && "):
        result = _hook(repo, prefix + "git merge --ff-only origin/main")
        if result.returncode != 2:
            permitted_prefixes.append(prefix)
    assert permitted_prefixes == []
    _git(repo, "remote", "add", "other", "../published")
    _git(repo, "config", "remote.other.fetch", "+refs/heads/feature:refs/remotes/origin/main")
    assert _hook(repo, "git fetch other && git merge --ff-only origin/main").returncode == 2
    _git(repo, "config", "remote.--all.url", "../published")
    _git(repo, "config", "remote.--all.fetch", "+refs/heads/*:refs/remotes/--all/*")
    assert _hook(repo, "git fetch --all && git merge --ff-only origin/main").returncode == 2
    for args in ("--ff-only feature", "origin/main", "--ff-only origin/main feature",
                 "--ff-only --no-ff origin/main", "--ff-only --ff origin/main",
                 "--ff-only --squash origin/main", "--ff-only origin/main~0",
                 "--ff-only origin/main^{commit}", "--ff-only --autostash origin/main",
                 "--ff-only", "--ff-only refs/tags/v1", "-- origin/main --ff-only"):
        assert _hook(repo, f"git merge {args}").returncode == 2, args
    published = tmp_path / "published.git"
    _git(repo, "clone", "--bare", str(repo), str(published))
    _git(repo, "switch", "-q", "feature")
    _git(repo, "-c", "user.name=T", "-c", "user.email=t@example.com",
         "commit", "-q", "--allow-empty", "-m", "feature")
    _git(repo, "push", str(published), "feature")
    _git(repo, "switch", "-q", "main")
    _git(published, "tag", "origin/main", "feature")
    _git(repo, "remote", "set-url", "origin", str(published))
    assert _hook(repo, "git fetch origin && git merge --ff-only origin/main").returncode == 2
    assert _hook(repo, "git fetch origin").returncode == 0
    _git(repo, "fetch", "origin")
    assert _hook(repo, "git merge --ff-only origin/main").returncode == 2
    assert _hook(repo, "git merge --ff-only refs/remotes/origin/main").returncode == 0
    _git(repo, "merge", "--ff-only", "refs/remotes/origin/main")
    head = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"])
    assert head == subprocess.check_output(["git", "-C", str(repo), "rev-parse", "refs/remotes/origin/main"])
    assert head != subprocess.check_output(["git", "-C", str(repo), "rev-parse", "refs/tags/origin/main"])
    assert _hook(repo, "git --git-dir=elsewhere merge --ff-only refs/remotes/origin/main").returncode == 2
    assert _hook(repo, "git -c remote.origin.fetch=refs/heads/feature:refs/remotes/origin/main merge --ff-only refs/remotes/origin/main").returncode == 2
    for options in ("--squash", "--autostash", "--no-ff"):
        _git(repo, "config", "branch.main.mergeoptions", options)
        assert _hook(repo, "git merge --ff-only refs/remotes/origin/main").returncode == 2, options
    _git(repo, "config", "--unset", "branch.main.mergeoptions")
    _git(repo, "config", "remote.origin.fetch", "+refs/heads/feature:refs/remotes/origin/main")
    assert _hook(repo, "git merge --ff-only refs/remotes/origin/main").returncode == 2


def test_remote_sync_refuses_implicit_autostash_of_tracked_changes(tmp_path):
    repo = _repo(tmp_path)
    _git(repo, "remote", "add", "origin", "../published")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    _git(repo, "config", "merge.autostash", "true")
    (repo / "tracked").write_text("base\n")
    _git(repo, "add", "tracked")
    assert _hook(repo, "git merge --ff-only origin/main").returncode == 2
    assert _hook(repo, "git merge --ff-only --no-autostash origin/main").returncode == 0


@pytest.mark.parametrize("state", ["clean", "divergent", "obstructed", "tracked-obstructed"])
def test_remote_sync_leaves_worktree_and_history_safety_to_git(tmp_path, state):
    repo = _repo(tmp_path)
    (repo / "tracked").write_text("base\n")
    _git(repo, "add", "tracked")
    _git(repo, "-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-qm", "base")
    _git(repo, "switch", "-qc", "published")
    if state == "tracked-obstructed":
        (repo / "tracked").write_text("published edit\n")
        _git(repo, "add", "tracked")
    (repo / "incoming").write_text("published\n")
    _git(repo, "add", "incoming")
    _git(repo, "-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-qm", "published")
    _git(repo, "remote", "add", "origin", "../published")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    _git(repo, "switch", "-q", "main")
    if state == "divergent":
        _git(repo, "-c", "user.name=T", "-c", "user.email=t@example.com", "commit", "-q", "--allow-empty", "-m", "local")
    (repo / "tracked").write_text("local edit\n")
    (repo / "untracked").write_text("keep\n")
    if state == "obstructed":
        (repo / "incoming").write_text("local obstruction\n")
    _git(repo, "config", "merge.autostash", "true")
    before = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"])
    assert _hook(repo, "git merge --ff-only --no-autostash origin/main").returncode == 0
    assert subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"]) == before
    result = subprocess.run(["git", "-C", str(repo), "merge", "--ff-only", "--no-autostash", "origin/main"], capture_output=True)
    assert (result.returncode != 0) == (state != "clean")
    if result.returncode:
        assert subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"]) == before
    assert subprocess.check_output(["git", "-C", str(repo), "stash", "list"]) == b""
    assert (repo / "tracked").read_text() == "local edit\n"
    assert (repo / "untracked").read_text() == "keep\n"
    if state == "obstructed":
        assert (repo / "incoming").read_text() == "local obstruction\n"
