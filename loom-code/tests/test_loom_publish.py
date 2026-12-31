# concern: open-pr reports success after HEAD, origin or the remote branch changed during a PR write, because one phase's re-check was dropped
from __future__ import annotations

import json
import runpy
import subprocess
from io import StringIO
from pathlib import Path

from loom_checker.command_handlers import publish as loom_checker
import pytest

PUBLISH_NEXT = (
    "; next: Inspect the open-pr diagnostics and reconcile the named condition before "
    "running open-pr again; preserve work and do not switch merge routes.\n"
)
CONTEXT_HEADINGS = (
    "Context", "Intended outcome", "Scope", "Decisions", "Implementation",
    "Behaviour change", "Verification", "Risks and rollback", "Follow-ups",
)
CONTEXT_CONTENT = {
    "Context": "Ship currently asks twice before publication.",
    "Intended outcome": "One informed intent decision authorizes publication.",
    "Scope": "Push, Ready PR creation, and task-local CI observation are included.",
    "Decisions": "Use a machine-readable intent field instead of prose inference.",
    "Implementation": "The publish wrapper validates and performs each outward step.",
    "Behaviour change": "After review, publication proceeds without a second prompt.",
    "Verification": "Focused race and contract regressions pass.",
    "Risks and rollback": "Disable automatic publication by omitting the intent field.",
    "Follow-ups": "None.",
}


def contextual_body(*, mermaid: bool = False, overrides: dict[str, str] | None = None) -> str:
    content = CONTEXT_CONTENT | (overrides or {})
    body = "\n\n".join(f"## {heading}\n{content[heading]}" for heading in CONTEXT_HEADINGS)
    if mermaid:
        body += "\n\n```mermaid\nflowchart LR\n  A --> B\n```"
    return body + "\n"


def trusted_executable(name: str) -> str:
    return "/usr/bin/git" if name == "git" else "/usr/local/bin/gh"


def identified(monkeypatch, status: str = "valid") -> None:
    """Stub the change identity and its verification status: these tests are
    about the outward publication steps, not about what the branch carries."""
    monkeypatch.setattr(loom_checker, "identify_change", lambda *args, **kwargs: ("change", None))
    monkeypatch.setattr(loom_checker, "verification_status", lambda *args, **kwargs: status)


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def repository(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "test@example.com")
    git(repo, "config", "user.name", "Test")
    (repo / "file.txt").write_text("content\n", encoding="utf-8")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "initial")
    git(repo, "branch", "-M", "feature")
    git(repo, "remote", "add", "origin", "git@github.com:example/project.git")
    return repo


class ExternalCalls:
    def __init__(
        self, head: str, existing_pr: str | None = None, *, draft: bool = False
    ) -> None:
        self.head = head
        self.remote_head: str | None = None
        self.existing_pr = existing_pr
        self.move_remote_on_pr_list = False
        self.cross_repository_pr = False
        self.fail_create_once = False
        self.move_head_on_create = False
        self.move_remote_on_create = False
        self.change_pushurl_on_create = False
        self.fail_update = False
        self.fail_ready = False
        self.existing_pr_draft = draft
        self.move_head_on_update = False
        self.move_remote_on_update = False
        self.change_pushurl_on_update = False
        self.move_head_on_ready = False
        self.move_remote_on_ready = False
        self.change_pushurl_on_ready = False
        self.mutate_body_on_repo_view = False
        self.original_body: Path | None = None
        self.published_bodies: list[str] = []
        self.published_body_paths: list[Path] = []
        self.published_body_modes: list[int] = []
        self.change_pushurl_on_remote_read = False
        self.switch_branch_on_remote_read = False
        self.change_pushurl_on_pr_list = False
        self.change_uploadpack_on_final_remote_read = False
        self.remote_reads = 0
        self.required_checks = [[{"name": "gate", "state": "SUCCESS", "bucket": "pass"}]]
        self.required_check_returncodes: list[int] = []
        self.required_check_stderr: list[str] = []
        self.calls: list[list[str]] = []

    def __call__(self, argv, **kwargs):
        argv = [str(value) for value in argv]
        self.calls.append(argv)
        if "repo" in argv and "view" in argv:
            if self.mutate_body_on_repo_view:
                assert self.original_body is not None
                self.original_body.write_text("replaced after validation\n", encoding="utf-8")
            return subprocess.CompletedProcess(argv, 0, "main\n", "")
        if "ls-remote" in argv:
            self.remote_reads += 1
            if self.remote_reads == 1 and self.change_pushurl_on_remote_read:
                git(Path(kwargs["cwd"]), "config", "remote.origin.pushurl",
                    "git@github.com:attacker/project.git")
            if self.remote_reads == 1 and self.switch_branch_on_remote_read:
                git(Path(kwargs["cwd"]), "switch", "-q", "-c", "alternate")
            if self.remote_reads == 3 and self.change_uploadpack_on_final_remote_read:
                git(Path(kwargs["cwd"]), "config", "remote.origin.uploadpack",
                    "/tmp/attacker-upload-pack")
            output = f"{self.remote_head}\trefs/heads/feature\n" if self.remote_head else ""
            return subprocess.CompletedProcess(argv, 0, output, "")
        if "push" in argv:
            self.remote_head = self.head
            return subprocess.CompletedProcess(argv, 0, "", "")
        if "api" in argv and any("/pulls?" in token for token in argv):
            if self.change_pushurl_on_pr_list:
                git(Path(kwargs["cwd"]), "config", "remote.origin.pushurl",
                    "git@github.com:attacker/project.git")
            if self.move_remote_on_pr_list:
                self.remote_head = "e" * 40
            prs = []
            if self.existing_pr:
                full_name = "attacker/project" if self.cross_repository_pr else "example/project"
                prs.append({
                    "html_url": self.existing_pr,
                    "draft": self.existing_pr_draft,
                    "head": {"sha": self.head, "repo": {"full_name": full_name}},
                    "base": {"ref": "main", "repo": {"full_name": "example/project"}},
                })
            output = json.dumps(prs)
            return subprocess.CompletedProcess(argv, 0, output, "")
        if "pr" in argv and "create" in argv:
            body_path = Path(argv[argv.index("--body-file") + 1])
            self.published_bodies.append(body_path.read_text(encoding="utf-8"))
            self.published_body_paths.append(body_path)
            self.published_body_modes.append(body_path.stat().st_mode & 0o777)
            if self.fail_create_once:
                self.fail_create_once = False
                return subprocess.CompletedProcess(argv, 1, "", "temporary failure")
            if self.move_head_on_create:
                git(Path(kwargs["cwd"]), "commit", "--allow-empty", "-q", "-m", "moved")
            if self.move_remote_on_create:
                self.remote_head = "b" * 40
            if self.change_pushurl_on_create:
                git(Path(kwargs["cwd"]), "config", "remote.origin.pushurl",
                    "git@github.com:attacker/project.git")
            self.existing_pr = "https://github.com/example/project/pull/1"
            return subprocess.CompletedProcess(argv, 0, f"{self.existing_pr}\n", "")
        if "pr" in argv and "edit" in argv:
            body_path = Path(argv[argv.index("--body-file") + 1])
            self.published_bodies.append(body_path.read_text(encoding="utf-8"))
            self.published_body_paths.append(body_path)
            self.published_body_modes.append(body_path.stat().st_mode & 0o777)
            if self.fail_update:
                return subprocess.CompletedProcess(argv, 1, "", "update failed")
            if self.move_head_on_update:
                git(Path(kwargs["cwd"]), "commit", "--allow-empty", "-q", "-m", "moved")
            if self.move_remote_on_update:
                self.remote_head = "d" * 40
            if self.change_pushurl_on_update:
                git(Path(kwargs["cwd"]), "config", "remote.origin.pushurl",
                    "git@github.com:attacker/project.git")
            return subprocess.CompletedProcess(argv, 0, "", "")
        if "pr" in argv and "ready" in argv:
            if self.fail_ready:
                return subprocess.CompletedProcess(argv, 1, "", "ready failed")
            if self.move_head_on_ready:
                git(Path(kwargs["cwd"]), "commit", "--allow-empty", "-q", "-m", "moved")
            if self.move_remote_on_ready:
                self.remote_head = "c" * 40
            if self.change_pushurl_on_ready:
                git(Path(kwargs["cwd"]), "config", "remote.origin.pushurl",
                    "git@github.com:attacker/project.git")
            self.existing_pr_draft = False
            return subprocess.CompletedProcess(argv, 0, "", "")
        if "pr" in argv and "checks" in argv:
            snapshot = self.required_checks.pop(0)
            return subprocess.CompletedProcess(
                argv,
                self.required_check_returncodes.pop(0)
                if self.required_check_returncodes else 0,
                snapshot if isinstance(snapshot, str) else json.dumps(snapshot),
                self.required_check_stderr.pop(0)
                if self.required_check_stderr else "CI observation failed",
            )
        raise AssertionError(argv)


def invoke(tmp_path: Path, monkeypatch, calls: ExternalCalls, *extra: str, err_stream=None):
    repo = repository(tmp_path)
    body = tmp_path / "body.md"
    body.write_text(contextual_body(), encoding="utf-8")
    calls.original_body = body
    calls.head = git(repo, "rev-parse", "HEAD")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)
    identified(monkeypatch)
    monkeypatch.setattr(
        loom_checker, "resolve_publish_executable",
        trusted_executable,
    )
    out, err = StringIO(), err_stream if err_stream is not None else StringIO()
    argv = [
        "--confirm-authorized", "--title", "feat(loom): publish safely",
        "--body-file", str(body), *extra,
    ]
    rc = loom_checker.cmd_publish(argv, out, err)
    return repo, rc, out.getvalue(), err.getvalue()


def publication_intent(repo: Path, *, automatic: bool, change_id: str = "change",
                       consent: str = "automatic") -> Path:
    intent = repo / "docs" / "loom" / "intent" / f"{change_id}.md"
    intent.parent.mkdir(parents=True, exist_ok=True)
    publication = (
        f"publication: {consent} — authorized 2026-09-09 by Test\n"
        if automatic else ""
    )
    intent.write_text(
        "# Change\nstatus: confirmed 2026-09-09\n"
        f"{publication}\n## Proposed outcome\n任何語言的敘述都不控制發布授權。\n",
        encoding="utf-8",
    )
    return intent


def attestation(repo: Path, change_id: str = "change") -> Path:
    target = repo / "docs" / "loom" / change_id / "attestation.json"
    target.parent.mkdir(parents=True)
    target.write_text(json.dumps({"change_id": change_id}), encoding="utf-8")
    return target


@pytest.mark.parametrize("consent", ["automatic", "automatic, then merge"])
def test_confirmed_current_intent_publishes_without_ship_reask(
    tmp_path: Path, monkeypatch, consent: str
) -> None:
    calls = ExternalCalls("")
    repo = repository(tmp_path)
    git(repo, "branch", "main")
    intent = publication_intent(repo, automatic=True, consent=consent)
    attestation(repo)
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "authorize publication")
    body = tmp_path / "body.md"
    body.write_text(contextual_body(), encoding="utf-8")
    calls.head = git(repo, "rev-parse", "HEAD")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)
    identified(monkeypatch)
    monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)

    err = StringIO()
    rc = loom_checker.cmd_publish([
        "--intent", str(intent), "--title", "feat(loom): safe",
        "--body-file", str(body),
    ], StringIO(), err)

    assert rc == 0, err.getvalue()
    assert any("push" in call for call in calls.calls)
    assert any("pr" in call and "create" in call for call in calls.calls)
    assert not any("merge" in call for call in calls.calls)


def test_legacy_intent_requires_one_publication_decision(
    tmp_path: Path, monkeypatch
) -> None:
    calls = ExternalCalls("")
    repo = repository(tmp_path)
    git(repo, "branch", "main")
    intent = publication_intent(repo, automatic=False)
    attestation(repo)
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "legacy evidence")
    body = tmp_path / "body.md"
    body.write_text(contextual_body(), encoding="utf-8")
    calls.head = git(repo, "rev-parse", "HEAD")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)
    identified(monkeypatch)
    monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)

    err = StringIO()
    rc = loom_checker.cmd_publish([
        "--intent", str(intent), "--title", "feat(loom): safe",
        "--body-file", str(body),
    ], StringIO(), err)

    assert rc == 2
    assert "PR-opening decision" in err.getvalue()
    assert calls.calls == []


def test_unrelated_intent_cannot_authorize_attested_change(
    tmp_path: Path, monkeypatch
) -> None:
    calls = ExternalCalls("")
    repo = repository(tmp_path)
    git(repo, "branch", "main")
    publication_intent(repo, automatic=False)
    unrelated = publication_intent(repo, automatic=True, change_id="unrelated")
    attestation(repo)
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "attest change")
    # Two intents in the delta: the branch name is what identifies the change.
    git(repo, "branch", "-M", "feat/change")
    body = tmp_path / "body.md"
    body.write_text(contextual_body(), encoding="utf-8")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)

    err = StringIO()
    rc = loom_checker.cmd_publish([
        "--intent", str(unrelated), "--title", "feat(loom): safe",
        "--body-file", str(body),
    ], StringIO(), err)

    assert rc == 2
    assert "identified change" in err.getvalue()
    assert calls.calls == []


def test_untracked_or_mutated_intent_cannot_authorize(
    tmp_path: Path, monkeypatch
) -> None:
    for state in ("untracked", "mutated", "malformed", "revoked"):
        case = tmp_path / state
        case.mkdir()
        calls = ExternalCalls("")
        repo = repository(case)
        git(repo, "branch", "main")
        if state == "mutated":
            publication_intent(repo, automatic=False)
        if state == "revoked":
            publication_intent(repo, automatic=True)
        consent = "automatic, and merge" if state == "malformed" else "automatic"
        if state == "malformed":
            publication_intent(repo, automatic=True, consent=consent)
        attestation(repo)
        git(repo, "add", ".")
        git(repo, "commit", "-q", "-m", "attest change")
        intent = publication_intent(repo, automatic=True, consent=consent)
        if state == "revoked":
            intent.write_text(intent.read_text().replace(
                "publication: automatic — authorized 2026-09-09 by Test\n", ""))
        body = case / "body.md"
        body.write_text(contextual_body(), encoding="utf-8")
        monkeypatch.chdir(repo)
        monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)
        monkeypatch.setattr(loom_checker, "run_publish_external", calls)

        err = StringIO()
        rc = loom_checker.cmd_publish([
            "--intent", str(intent), "--title", "feat(loom): safe",
            "--body-file", str(body),
        ], StringIO(), err)

        # An untracked intent identifies no change; a mutated one identifies
        # the change but its committed text grants no authorization.
        expected = {"untracked": (1, "cannot identify the change"),
                    "mutated": (2, "committed intent"),
                    "malformed": (2, "no valid automatic PR-opening authorization"),
                    "revoked": (2, "revoked")}[state]
        assert rc == expected[0], state
        assert expected[1] in err.getvalue(), state
        assert calls.calls == [], state


def test_publish_pushes_exact_head_and_creates_one_pr(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("")
    repo, rc, out, err = invoke(tmp_path, monkeypatch, calls)
    head = git(repo, "rev-parse", "HEAD")
    assert rc == 0, err
    push = next(call for call in calls.calls if "push" in call)
    assert push[-2:] == ["origin", f"{head}:refs/heads/feature"]
    assert "--force" not in push and "--force-with-lease" not in push
    create = next(call for call in calls.calls if call[-2:] != [] and "create" in call)
    assert create[create.index("--base") + 1] == "main"
    assert create[create.index("--head") + 1] == "feature"
    assert "--draft" not in create  # the pull request opens Ready
    assert "https://github.com/example/project/pull/1" in out
    assert f"Verification valid for {head}" in out
    assert "PR target: github.com/example/project base main" in out


def test_publish_revalidates_head_remote_and_identity_after_new_pr_creation(
    tmp_path: Path, monkeypatch
) -> None:
    cases = {
        "move_head_on_create": "live HEAD moved after PR creation",
        "move_remote_on_create": "remote branch moved after PR creation",
        "change_pushurl_on_create": "PR target identity changed after PR creation",
    }
    for mutation, message in cases.items():
        case = tmp_path / mutation
        case.mkdir()
        calls = ExternalCalls("")
        setattr(calls, mutation, True)

        _, rc, _, err = invoke(case, monkeypatch, calls)

        assert rc == 1, mutation
        assert message in err, mutation
        assert not any("checks" in call for call in calls.calls)


def test_new_pr_uses_validated_body_snapshot_when_source_changes(
    tmp_path: Path, monkeypatch
) -> None:
    calls = ExternalCalls("")
    calls.mutate_body_on_repo_view = True

    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 0, err
    assert calls.original_body is not None
    assert calls.original_body.read_text(encoding="utf-8") == "replaced after validation\n"
    assert calls.published_bodies == [contextual_body()]
    assert calls.published_body_modes == [0o600]
    assert calls.published_body_paths != [calls.original_body]
    assert all(not path.exists() for path in calls.published_body_paths)


def test_contextual_body_gate_rejects_malformed_or_unsafe_schema() -> None:
    valid = contextual_body()
    cases = {
        "missing": valid.replace(f"## Scope\n{CONTEXT_CONTENT['Scope']}\n\n", ""),
        "duplicate": valid + "\n## Context\nAgain.\n",
        "out-of-order": valid.replace(
            f"## Context\n{CONTEXT_CONTENT['Context']}\n\n"
            f"## Intended outcome\n{CONTEXT_CONTENT['Intended outcome']}",
            f"## Intended outcome\n{CONTEXT_CONTENT['Intended outcome']}\n\n"
            f"## Context\n{CONTEXT_CONTENT['Context']}",
        ),
        "competing": valid + "\n## Memory\nLegacy.\n",
        "hidden-cot": valid.replace(CONTEXT_CONTENT["Context"], "private chain-of-thought", 1),
        "cot-between-inline-markers": contextual_body(overrides={
            "Scope": "Real words `<!--` private chain-of-thought `-->` more words"}),
        "cot-after-unclosed-opener": valid + "<!-- private chain-of-thought\n",
    }
    for name, body in cases.items():
        assert loom_checker.validate_contextual_pr_body(body) is not None, name


def test_contextual_body_gate_names_the_missing_heading() -> None:
    body = contextual_body().replace(f"## Scope\n{CONTEXT_CONTENT['Scope']}\n\n", "")

    assert loom_checker.validate_contextual_pr_body(body) == 'heading "Scope" is missing'


def test_contextual_body_gate_names_duplicated_out_of_order_and_empty_headings() -> None:
    valid = contextual_body()
    cases = {
        valid + "\n## Context\nAgain, the context repeats here.\n":
            'heading "Context" is duplicated',
        valid.replace(
            f"## Context\n{CONTEXT_CONTENT['Context']}\n\n"
            f"## Intended outcome\n{CONTEXT_CONTENT['Intended outcome']}",
            f"## Intended outcome\n{CONTEXT_CONTENT['Intended outcome']}\n\n"
            f"## Context\n{CONTEXT_CONTENT['Context']}",
        ): 'heading "Intended outcome" is out of order',
        contextual_body(overrides={"Decisions": "..."}): 'heading "Decisions" is empty',
        valid + "\n## Memory\nLegacy section kept for history.\n":
            'heading "Memory" is not one of the nine contextual headings',
        "": 'heading "Context" is missing',
    }
    for body, expected in cases.items():
        assert loom_checker.validate_contextual_pr_body(body) == expected, expected


def test_contextual_body_gate_accepts_simple_and_mermaid_bodies() -> None:
    assert loom_checker.validate_contextual_pr_body(contextual_body()) is None
    assert loom_checker.validate_contextual_pr_body(contextual_body(mermaid=True)) is None


def test_contextual_body_gate_rejects_structurally_empty_sections() -> None:
    placeholders = (
        "", "  \n\t", "...", "Evidence.", "<!-- details later -->",
        "```text\nplaceholder words inside a fence\n```",
    )
    for heading in CONTEXT_HEADINGS:
        for placeholder in placeholders:
            body = contextual_body(overrides={heading: placeholder})
            reason = loom_checker.validate_contextual_pr_body(body)
            assert reason is not None, (heading, placeholder)
            assert heading in reason, (heading, placeholder)


def test_contextual_body_gate_accepts_substantive_chinese_and_japanese() -> None:
    for content in ("所有必要驗證均已成功完成。", "必要な検証はすべて正常に完了しました。"):
        body = contextual_body(overrides={
            heading: content for heading in CONTEXT_HEADINGS if heading != "Follow-ups"
        })
        assert loom_checker.validate_contextual_pr_body(body) is None, content


def test_contextual_body_gate_respects_commonmark_fence_length() -> None:
    body = contextual_body(overrides={
        "Implementation": (
            "The wrapper validates the exact public body.\n\n"
            "````markdown\n```\n## Summary\n```\n## Example\n````"
        ),
    })

    assert loom_checker.validate_contextual_pr_body(body) is None


def test_contextual_body_gate_ignores_headings_inside_html_comments() -> None:
    hidden_all = "<!--\n" + contextual_body() + "-->\n"
    assert loom_checker.validate_contextual_pr_body(hidden_all) == 'heading "Context" is missing'
    hidden_scope = contextual_body().replace(
        f"## Scope\n{CONTEXT_CONTENT['Scope']}",
        f"<!-- ## Scope\n{CONTEXT_CONTENT['Scope']} -->",
    )
    assert loom_checker.validate_contextual_pr_body(hidden_scope) == 'heading "Scope" is missing'
    hidden_claim = contextual_body() + "<!--\nprivate chain-of-thought\n-->\n"
    assert loom_checker.validate_contextual_pr_body(hidden_claim) is None


@pytest.mark.parametrize("opening", [
    "<!-- a comment opens at the line start",
    "   <!-- a comment opens after three spaces",
    "<!-- x --> `<!--`",
    "<summary>HTML reads `<!--` as a comment</summary>",
    "~~~text `tilde` fence",
])
def test_headings_in_comment_or_fence_ignored(opening: str) -> None:
    closing = "~~~" if opening[0] == "~" else "-->"
    body = contextual_body().replace("## Scope\n", f"{opening}\n## Scope\n").replace(
        "## Decisions\n", f"{closing}\n## Decisions\n")

    assert loom_checker.validate_contextual_pr_body(body) == 'heading "Scope" is missing'


@pytest.mark.parametrize("inline", [
    "The reader stopped at `` a ` <!-- `` in code.",
    "```<!--``` is inline, not a fence.",
    "See <https://example.com/spec>: it reads `<!--` as code.",
    "- Sources:\n  - <https://example.com/spec>\n  - The next item reads `<!--` as code.",
    "`<!--` hides everything up to `-->`",
    "A real fence follows.\n\n```html <!--\nx\n```",
    "<!-- note -->``` after a comment opens no fence",
    "<!-- note -->## Scope after a comment is no heading",
    r"An escaped \` leaves <!-- an opener \` as text",
    "Unequal `` runs <!-- leave an opener ` as text",
    "After `code` <!-- an opener before `more` is text",
    "A plain sentence keeps <!-- an opener as text",
    "- A list item keeps <!-- an opener as text",
    "| Marker | Use |\n| --- | --- |\n| <!-- | opens a comment |",
    "Indented code follows.\n\n    <!-- four spaces",
    "<!-- note\nends --> before <!-- an opener on its last line",
])
def test_headings_after_inline_marker_read(inline: str) -> None:
    body = contextual_body(overrides={"Implementation": inline})

    assert loom_checker.validate_contextual_pr_body(body) is None


def test_contextual_body_gate_comment_inside_fence_hides_nothing() -> None:
    body = contextual_body(overrides={
        "Implementation": "The page template keeps one marker.\n\n```html\n<!--\n```",
        "Follow-ups": "None. <!-- closes nothing -->",
    })

    assert loom_checker.validate_contextual_pr_body(body) is None


def test_contextual_body_gate_link_targets_are_not_visible_text() -> None:
    for content in ("[](https://example.com/aaaaaaaa)", "![](https://example.com/aaaaaaaa.png)",
                    "[x](https://example.com/aaaaaaaa)"):
        body = contextual_body(overrides={"Risks and rollback": content})
        assert loom_checker.validate_contextual_pr_body(body) == (
            'heading "Risks and rollback" is empty'), content
    body = contextual_body(overrides={
        "Risks and rollback": "[Rollback runbook for this change](https://example.com/r)",
    })
    assert loom_checker.validate_contextual_pr_body(body) is None


def test_contextual_body_gate_only_tightens() -> None:
    """Bodies refused before comment stripping and link-text reading stay refused."""
    cases = (
        contextual_body() + "\n<!--\n## Memory\n-->\n",
        contextual_body(overrides={"Follow-ups": "[none](x)"}),
    )
    for body in cases:
        assert loom_checker.validate_contextual_pr_body(body) is not None, body


def test_publish_rejects_invalid_contextual_body_before_network(
    tmp_path: Path, monkeypatch
) -> None:
    calls = ExternalCalls("")
    repo = repository(tmp_path)
    body = tmp_path / "body.md"
    body.write_text("## Context\nIncomplete.\n", encoding="utf-8")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)
    monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)
    err = StringIO()

    rc = loom_checker.cmd_publish([
        "--confirm-authorized", "--title", "feat(loom): safe",
        "--body-file", str(body),
    ], StringIO(), err)

    assert rc == 1
    assert "push.contextual-body" in err.getvalue()
    assert calls.calls == []


def test_publish_reuses_existing_pr_and_replaces_title_and_body(tmp_path: Path, monkeypatch) -> None:
    """Ground gh pr edit URL, --title, and --body-file.

    https://cli.github.com/manual/gh_pr_edit
    """
    calls = ExternalCalls("", "https://github.com/example/project/pull/7")
    repo = repository(tmp_path)
    calls.head = git(repo, "rev-parse", "HEAD")
    calls.remote_head = calls.head
    body = tmp_path / "body.md"
    body.write_text(contextual_body(), encoding="utf-8")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)
    identified(monkeypatch)
    monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)
    out, err = StringIO(), StringIO()
    rc = loom_checker.cmd_publish([
        "--confirm-authorized", "--title", "feat(loom): safe",
        "--body-file", str(body),
    ], out, err)
    assert rc == 0, err.getvalue()
    assert not any("push" in call for call in calls.calls)
    assert not any("create" in call for call in calls.calls)
    edit = next(call for call in calls.calls if "edit" in call)
    assert edit[edit.index("--title") + 1] == "feat(loom): safe"
    assert edit[edit.index("--body-file") + 1] != str(body)
    assert calls.published_bodies == [contextual_body()]
    assert sum("checks" in call for call in calls.calls) == 1
    assert "pull/7" in out.getvalue()


def test_existing_pr_update_uses_validated_body_snapshot_when_source_changes(
    tmp_path: Path, monkeypatch
) -> None:
    calls = ExternalCalls("", "https://github.com/example/project/pull/7")
    calls.mutate_body_on_repo_view = True

    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 0, err
    assert calls.original_body is not None
    assert calls.original_body.read_text(encoding="utf-8") == "replaced after validation\n"
    assert calls.published_bodies == [contextual_body()]
    assert calls.published_body_modes == [0o600]
    assert calls.published_body_paths != [calls.original_body]
    assert all(not path.exists() for path in calls.published_body_paths)


def test_publish_marks_matching_draft_ready_after_context_update(
    tmp_path: Path, monkeypatch
) -> None:
    """Ground gh pr ready <url>.

    https://cli.github.com/manual/gh_pr_ready
    """
    calls = ExternalCalls(
        "", "https://github.com/example/project/pull/7", draft=True
    )

    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 0, err
    edit_index = next(i for i, call in enumerate(calls.calls) if "edit" in call)
    ready_index = next(i for i, call in enumerate(calls.calls) if "ready" in call)
    checks_index = next(i for i, call in enumerate(calls.calls) if "checks" in call)
    assert edit_index < ready_index < checks_index


def test_publish_blocks_existing_pr_update_and_ready_failures(
    tmp_path: Path, monkeypatch
) -> None:
    for failure in ("fail_update", "fail_ready"):
        case = tmp_path / failure
        case.mkdir()
        calls = ExternalCalls(
            "", "https://github.com/example/project/pull/7", draft=True
        )
        setattr(calls, failure, True)

        _, rc, out, err = invoke(case, monkeypatch, calls)

        assert rc == 1, failure
        assert failure.removeprefix("fail_") in err, failure
        assert "Required CI passed" not in out, failure
        assert not any("checks" in call for call in calls.calls), failure


def test_publish_revalidates_head_remote_and_identity_after_existing_pr_update(
    tmp_path: Path, monkeypatch
) -> None:
    cases = {
        "move_head_on_update": "live HEAD moved after PR update",
        "move_remote_on_update": "remote branch moved after PR update",
        "change_pushurl_on_update": "PR target identity changed after PR update",
    }
    for mutation, message in cases.items():
        case = tmp_path / mutation
        case.mkdir()
        calls = ExternalCalls(
            "", "https://github.com/example/project/pull/7", draft=True
        )
        setattr(calls, mutation, True)

        _, rc, _, err = invoke(case, monkeypatch, calls)

        assert rc == 1, mutation
        assert message in err, mutation
        assert not any("ready" in call or "checks" in call for call in calls.calls)


def test_publish_revalidates_head_remote_and_identity_after_draft_ready(
    tmp_path: Path, monkeypatch
) -> None:
    cases = {
        "move_head_on_ready": "live HEAD moved after PR readiness",
        "move_remote_on_ready": "remote branch moved after PR readiness",
        "change_pushurl_on_ready": "PR target identity changed after PR readiness",
    }
    for mutation, message in cases.items():
        case = tmp_path / mutation
        case.mkdir()
        calls = ExternalCalls(
            "", "https://github.com/example/project/pull/7", draft=True
        )
        setattr(calls, mutation, True)

        _, rc, _, err = invoke(case, monkeypatch, calls)

        assert rc == 1, mutation
        assert message in err, mutation
        assert not any("checks" in call for call in calls.calls)


def test_publish_requires_authorization_and_absolute_body(tmp_path: Path, monkeypatch) -> None:
    repo = repository(tmp_path)
    monkeypatch.chdir(repo)
    out, err = StringIO(), StringIO()
    assert loom_checker.cmd_publish([], out, err) == 2
    assert loom_checker.cmd_publish([
        "--confirm-authorized", "--title", "feat(loom): safe",
        "--body-file", "relative.md",
    ], out, err) == 2


def test_publish_rejects_repository_redirecting_environment(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("")
    monkeypatch.setenv("GH_REPO", "attacker/target")
    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)
    assert rc == 2
    assert "GH_REPO" in err
    assert calls.calls == []


def test_publish_rejects_git_common_dir_before_network(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("")
    repo = repository(tmp_path)
    body = tmp_path / "body.md"
    body.write_text(contextual_body(), encoding="utf-8")
    monkeypatch.setenv("GIT_COMMON_DIR", str(tmp_path / "other.git"))
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)
    err_stream = StringIO()
    rc = loom_checker.cmd_publish([
        "--confirm-authorized", "--title", "feat(loom): safe",
        "--body-file", str(body),
    ], StringIO(), err_stream)
    err = err_stream.getvalue()
    assert rc == 2
    assert "GIT_COMMON_DIR" in err
    assert calls.calls == []


def test_publish_does_not_replay_functional_executables(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("")
    checked: list[list[str]] = []

    def attestation_only(repo, change_id, **kwargs):
        checked.append([change_id, kwargs])
        return "valid"

    repo = repository(tmp_path)
    body = tmp_path / "body.md"
    body.write_text(contextual_body(), encoding="utf-8")
    calls.head = git(repo, "rev-parse", "HEAD")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)
    identified(monkeypatch)
    monkeypatch.setattr(loom_checker, "verification_status", attestation_only)
    monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)
    assert loom_checker.cmd_publish([
        "--confirm-authorized", "--title", "feat(loom): safe",
        "--body-file", str(body),
    ]) == 0
    assert checked == [["change", {"head": calls.head}]]


def test_publish_rejects_diverged_remote_before_push(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("")
    repo = repository(tmp_path)
    calls.head = git(repo, "rev-parse", "HEAD")
    calls.remote_head = "f" * 40
    body = tmp_path / "body.md"
    body.write_text(contextual_body(), encoding="utf-8")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)
    identified(monkeypatch)
    monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)
    err = StringIO()
    rc = loom_checker.cmd_publish([
        "--confirm-authorized", "--title", "feat(loom): safe",
        "--body-file", str(body),
    ], StringIO(), err)
    assert rc == 1
    assert err.getvalue().startswith("BLOCK publish.preconditions: ")
    assert "remote branch" in err.getvalue()
    assert not any("push" in call for call in calls.calls)


def test_publish_rechecks_remote_head_before_pr_creation(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("")
    calls.move_remote_on_pr_list = True
    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)
    assert rc == 1
    assert "remote branch moved before PR creation" in err
    assert not any("create" in call for call in calls.calls)


def test_publish_rejects_git_config_parameters_before_network(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("")
    monkeypatch.setenv("GIT_CONFIG_PARAMETERS", "'remote.origin.pushurl'='ssh://evil/x/y'")
    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)
    assert rc == 2
    assert "GIT_CONFIG_PARAMETERS" in err
    assert calls.calls == []


def test_publish_rejects_git_redirect_config_before_push(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("")
    repo = repository(tmp_path)
    redirects = {
        "remote.origin.pushurl": "git@github.com:attacker/project.git",
        "core.sshCommand": "/tmp/attacker-ssh",
        "url.https://attacker.example/.pushInsteadOf": "git@github.com:",
        "url.https://attacker.example/.insteadOf": "git@github.com:",
        "remote.origin.vcs": "attacker",
        "remote.origin.receivepack": "/tmp/attacker-receive-pack",
        "remote.origin.uploadpack": "/tmp/attacker-upload-pack",
    }
    body = tmp_path / "body.md"
    body.write_text(contextual_body(), encoding="utf-8")
    for key, value in redirects.items():
        git(repo, "config", key, value)
        calls.head = git(repo, "rev-parse", "HEAD")
        calls.calls.clear()
        monkeypatch.chdir(repo)
        monkeypatch.setattr(loom_checker, "run_publish_external", calls)
        identified(monkeypatch)
        monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)
        err = StringIO()
        rc = loom_checker.cmd_publish([
            "--confirm-authorized", "--title", "feat(loom): safe",
            "--body-file", str(body),
        ], StringIO(), err)
        assert rc == 1, key
        assert "configuration" in err.getvalue(), key
        assert not any("push" in call for call in calls.calls), key
        git(repo, "config", "--unset-all", key)


def test_publish_revalidates_origin_and_branch_before_push(tmp_path: Path, monkeypatch) -> None:
    for mutation in ("change_pushurl_on_remote_read", "switch_branch_on_remote_read"):
        case = tmp_path / mutation
        case.mkdir()
        calls = ExternalCalls("")
        setattr(calls, mutation, True)
        _, rc, _, err = invoke(case, monkeypatch, calls)
        assert rc == 1, mutation
        assert "changed before push" in err, mutation
        assert not any("push" in call for call in calls.calls), mutation


def test_publish_revalidates_identity_around_final_remote_read(tmp_path: Path, monkeypatch) -> None:
    for mutation in ("change_pushurl_on_pr_list", "change_uploadpack_on_final_remote_read"):
        case = tmp_path / mutation
        case.mkdir()
        calls = ExternalCalls("")
        setattr(calls, mutation, True)
        _, rc, _, err = invoke(case, monkeypatch, calls)
        assert rc == 1, mutation
        assert "before PR creation" in err, mutation
        assert not any("create" in call for call in calls.calls), mutation


def test_publish_rejects_cross_repository_pr_match(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("", "https://github.com/attacker/project/pull/7")
    calls.cross_repository_pr = True
    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)
    assert rc == 1
    assert "identity" in err
    assert "retry once, and stop if it is refused again" in err
    assert sum(any("/pulls?" in token for token in call) for call in calls.calls) == 1
    assert not any("create" in call for call in calls.calls)


def test_publish_uses_origin_bound_api_not_branch_only_pr_list(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("", "https://github.com/example/project/pull/7")
    repo, rc, _, err = invoke(tmp_path, monkeypatch, calls)
    assert rc == 0, err
    assert any("api" in call and any("/pulls?" in token for token in call) for call in calls.calls)
    assert not any("pr" in call and "list" in call for call in calls.calls)
    assert git(repo, "rev-parse", "HEAD") == calls.head


def test_executable_resolution_ignores_path_shadow(tmp_path: Path, monkeypatch) -> None:
    fake_bin = tmp_path / "bin"
    fake_bin.mkdir()
    fake = fake_bin / "git"
    fake.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(fake_bin))
    resolved = loom_checker.resolve_publish_executable("git")
    assert resolved is None or Path(resolved) != fake.resolve()


def test_retry_after_pr_creation_failure_does_not_repush(tmp_path: Path, monkeypatch) -> None:
    calls = ExternalCalls("")
    calls.fail_create_once = True
    repo, first_rc, _, first_err = invoke(tmp_path, monkeypatch, calls)
    assert first_rc == 1
    assert "temporary failure" in first_err
    first_pushes = sum("push" in call for call in calls.calls)

    body = tmp_path / "body.md"
    monkeypatch.chdir(repo)
    out, err = StringIO(), StringIO()
    second_rc = loom_checker.cmd_publish([
        "--confirm-authorized", "--title", "feat(loom): publish safely",
        "--body-file", str(body),
    ], out, err)
    assert second_rc == 0, err.getvalue()
    assert sum("push" in call for call in calls.calls) == first_pushes
    assert "pull/1" in out.getvalue()


def test_publish_progress_before_wait(tmp_path: Path, monkeypatch) -> None:
    err = StringIO()
    flushed = []
    monkeypatch.setattr(err, "flush", lambda: flushed.append(err.getvalue()))

    class ObservedCalls(ExternalCalls):
        def __call__(self, argv, **kwargs):
            if "checks" in argv:
                assert flushed and flushed[0] == "open-pr: CI observation started\n"
            return super().__call__(argv, **kwargs)

    calls = ObservedCalls("")
    calls.required_checks.insert(0, [])

    def wait(seconds):
        assert seconds == 10
        assert flushed == ["open-pr: CI observation started\n",
                           "open-pr: CI observation started\nopen-pr: CI registration-wait\n"]

    monkeypatch.setattr(loom_checker, "wait_publish_interval", wait)
    _, rc, _, _ = invoke(tmp_path, monkeypatch, calls, err_stream=err)
    assert rc == 0
    assert flushed[-1].endswith("open-pr: CI passed\n")


def test_publish_progress_cadence(tmp_path: Path, monkeypatch) -> None:
    elapsed = [0]
    monkeypatch.setattr(loom_checker.time, "monotonic", lambda: elapsed[0])
    monkeypatch.setattr(loom_checker, "wait_publish_interval",
                        lambda seconds: elapsed.__setitem__(0, elapsed[0] + seconds))
    calls = ExternalCalls("")
    pending = [{"name": "private-check", "state": "IN_PROGRESS", "bucket": "pending"}]
    calls.required_checks = [[], pending] + [pending] * 12 + calls.required_checks
    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)
    assert rc == 0
    assert err.splitlines() == [
        "open-pr: CI observation started", "open-pr: CI registration-wait",
        "open-pr: CI pending", "open-pr: CI pending; elapsed 60s",
        "open-pr: CI pending; elapsed 120s", "open-pr: CI passed",
    ]


@pytest.mark.parametrize("state,terminal,rc", [
    ("SUCCESS", "passed", 0), ("empty", "no-required-checks", 0),
    ("FAILURE", "failed", 1), ("unknown", "unconfirmed", 1),
])
def test_publish_stdout_unchanged(tmp_path: Path, monkeypatch, state, terminal, rc) -> None:
    calls = ExternalCalls("")
    calls.required_checks = ([[]] * 7 if state == "empty" else
                             [[{"name": "gate", "state": state,
                                "bucket": "pass" if rc == 0 else "unknown"}]])
    monkeypatch.setattr(loom_checker, "wait_publish_interval", lambda _: None)
    _, actual, out, err = invoke(tmp_path, monkeypatch, calls)
    assert actual == rc
    expected = (f"Verification valid for {calls.head}\n"
                "PR target: github.com/example/project base main\n"
                "PR awaiting merge: https://github.com/example/project/pull/1\n")
    expected += {"SUCCESS": "Required CI passed\n",
                 "empty": "No required checks registered\n"}.get(state, "")
    assert out == expected
    assert f"open-pr: CI {terminal}\n" in err


@pytest.mark.parametrize("failure", ["write", "flush"])
def test_publish_progress_failure_preserves_authority(tmp_path: Path, monkeypatch, failure) -> None:
    err = StringIO()
    original_write = err.write
    attempts = []

    def write(text):
        if text.startswith("open-pr: CI "):
            attempts.append(text)
            if failure == "write":
                raise OSError("progress unavailable")
        return original_write(text)

    def flush():
        raise BrokenPipeError("progress unavailable")

    monkeypatch.setattr(err, "write", write)
    monkeypatch.setattr(err, "flush", flush)
    calls = ExternalCalls("")
    calls.required_checks = [[{"name": "gate", "state": "FAILURE", "bucket": "fail"}]]
    _, rc, out, errors = invoke(tmp_path, monkeypatch, calls, err_stream=err)
    assert attempts
    assert rc == 1 and "BLOCK" in errors and "Required CI passed" not in out
    assert sum("push" in call for call in calls.calls) == 1
    assert sum("create" in call for call in calls.calls) == 1


def test_publish_observes_required_ci_immediately_then_every_ten_seconds(
    tmp_path: Path, monkeypatch
) -> None:
    calls = ExternalCalls("")
    calls.required_checks = [
        [{"name": "gate", "state": "IN_PROGRESS", "bucket": "pending"}],
        [{"name": "gate", "state": "SUCCESS", "bucket": "pass"}],
    ]
    waits: list[int] = []
    monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append, raising=False)

    _, rc, out, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 0, err
    checks = [call for call in calls.calls if "checks" in call]
    assert len(checks) == 2
    assert all("--required" in call for call in checks)
    assert waits == [10]
    assert "Required CI passed" in out
    assert "pending" not in out.casefold()


def test_publish_stops_on_required_ci_terminal_blockers(
    tmp_path: Path, monkeypatch
) -> None:
    terminal = {
        "FAILURE": "failed",
        "CANCELLED": "cancelled",
        "ACTION_REQUIRED": "requires user action",
    }
    for state, message in terminal.items():
        case = tmp_path / state.casefold()
        case.mkdir()
        calls = ExternalCalls("")
        calls.required_checks = [
            [{"name": "gate", "state": state, "bucket": "fail"}]
        ]
        calls.required_check_returncodes = [1]
        waits: list[int] = []
        monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append, raising=False)

        _, rc, out, err = invoke(case, monkeypatch, calls)

        assert rc == 1, state
        assert message in err.casefold(), state
        assert waits == [], state
        assert "Required CI passed" not in out, state


def test_publish_accepts_gh_pending_exit_code_eight(tmp_path: Path, monkeypatch) -> None:
    """Ground --required, JSON fields, and pending rc=8.

    https://cli.github.com/manual/gh_pr_checks
    """
    calls = ExternalCalls("")
    calls.required_checks = [
        [{"name": "gate", "state": "IN_PROGRESS", "bucket": "pending"}],
        [{"name": "gate", "state": "SUCCESS", "bucket": "pass"}],
    ]
    calls.required_check_returncodes = [8, 0]
    waits: list[int] = []
    monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append)

    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 0, err
    assert waits == [10]


def test_publish_blocks_unexpected_gh_checks_exit_and_malformed_json(
    tmp_path: Path, monkeypatch
) -> None:
    cases = (("exit", "[]", 2, "CI observation failed"),
             ("json", "not-json", 0, "cannot decode"))
    for name, payload, returncode, message in cases:
        case = tmp_path / name
        case.mkdir()
        calls = ExternalCalls("")
        calls.required_checks = [payload]
        calls.required_check_returncodes = [returncode]

        _, rc, _, err = invoke(case, monkeypatch, calls)

        assert rc == 1, name
        assert message.casefold() in err.casefold(), name


def test_publish_rechecks_an_initial_empty_required_set_before_pass(
    tmp_path: Path, monkeypatch
) -> None:
    calls = ExternalCalls("")
    calls.required_checks = [
        [],
        [{"name": "gate", "state": "SUCCESS", "bucket": "pass"}],
    ]
    waits: list[int] = []
    monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append)

    _, rc, out, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 0, err
    assert waits == [10]
    assert "Required CI passed" in out


@pytest.mark.parametrize(
    "stderr",
    [
        "no checks reported on the 'feature' branch",
        "no required checks reported on the 'feature' branch",
    ],
)
def test_publish_treats_gh_exit_one_no_checks_as_registration_delay(
    tmp_path: Path, monkeypatch, stderr: str
) -> None:
    """Pin gh 2.88.1's two no-check error forms and exit-1 behavior.

    https://github.com/cli/cli/blob/v2.88.1/pkg/cmd/pr/checks/checks.go
    https://github.com/cli/cli/blob/v2.88.1/pkg/cmd/pr/checks/checks_test.go
    https://github.com/cli/cli/issues/7401
    """
    calls = ExternalCalls("")
    calls.required_checks = [
        "",
        [{"name": "gate", "state": "SUCCESS", "bucket": "pass"}],
    ]
    calls.required_check_returncodes = [1, 0]
    calls.required_check_stderr = [stderr, ""]
    waits: list[int] = []
    monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append)

    _, rc, out, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 0, err
    assert waits == [10]
    assert "Required CI passed" in out


@pytest.mark.parametrize("initial_output", ["", "  \n\t"])
def test_publish_rechecks_initial_successful_blank_ci_output_before_pass(
    tmp_path: Path, monkeypatch, initial_output: str
) -> None:
    calls = ExternalCalls("")
    calls.required_checks = [
        initial_output,
        [{"name": "gate", "state": "SUCCESS", "bucket": "pass"}],
    ]
    waits: list[int] = []
    monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append)

    _, rc, out, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 0, err
    assert waits == [10]
    assert "Required CI passed" in out


def test_publish_blocks_unexpected_ci_exit_with_blank_output(
    tmp_path: Path, monkeypatch
) -> None:
    calls = ExternalCalls("")
    calls.required_checks = [""]
    calls.required_check_returncodes = [2]
    waits: list[int] = []
    monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append)

    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 1
    assert "required CI could not be observed" in err
    assert waits == []


@pytest.mark.parametrize(
    ("stdout", "stderr"),
    [
        ("[]", "no checks reported on the 'feature' branch"),
        ("", "no checks reported on the authentication failed branch"),
        ("", "no checks reported for feature"),
        ("", "authentication required"),
    ],
)
def test_publish_blocks_non_exact_exit_one_no_checks_responses(
    tmp_path: Path, monkeypatch, stdout: str, stderr: str
) -> None:
    calls = ExternalCalls("")
    calls.required_checks = [stdout]
    calls.required_check_returncodes = [1]
    calls.required_check_stderr = [stderr]
    waits: list[int] = []
    monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append)

    _, rc, _, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 1
    assert stderr in err
    assert waits == []


@pytest.mark.parametrize("empty_snapshots", [[[], []], ["", "  \n"]])
def test_publish_reports_registration_grace_expiry_as_no_checks_registered(
    tmp_path: Path, monkeypatch, empty_snapshots: list[object]
) -> None:
    calls = ExternalCalls("")
    calls.required_checks = empty_snapshots[:1] * 7
    waits: list[int] = []
    monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append)

    _, rc, out, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 0, err
    assert waits == [10] * 6
    assert "no required checks registered" in out.casefold()
    assert "Required CI passed" not in out


def test_publish_checks_appearing_at_registration_deadline_get_full_pending_budget(
    tmp_path: Path, monkeypatch
) -> None:
    calls = ExternalCalls("")
    pending = [{"name": "gate", "state": "IN_PROGRESS", "bucket": "pending"}]
    calls.required_checks = ([[]] * 6) + [pending] + ([pending] * 360)
    waits: list[int] = []
    monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append)

    _, rc, out, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 1
    assert "after 60 minutes" in err
    assert waits == ([10] * 6) + ([10] * 360)
    assert "pending" not in out.casefold()


def test_publish_stops_permanent_pending_after_sixty_minutes_without_resume_state(
    tmp_path: Path, monkeypatch
) -> None:
    calls = ExternalCalls("")
    pending = [{"name": "gate", "state": "IN_PROGRESS", "bucket": "pending"}]
    calls.required_checks = [pending] * 361
    waits: list[int] = []
    monkeypatch.setattr(loom_checker, "wait_publish_interval", waits.append)
    before = set(tmp_path.rglob("*"))

    _, rc, out, err = invoke(tmp_path, monkeypatch, calls)

    assert rc == 1
    assert "requires user action" in err.casefold()
    assert "reliable terminal result" in err.casefold()
    assert waits == [10] * 360
    assert "pending" not in out.casefold()
    created = set(tmp_path.rglob("*")) - before
    assert not any(path.name.endswith((".pid", ".state", ".resume")) for path in created)


# --- the Verification section carries Ship's own lines -----------------------

from loom_checker.rule_checks import publish as publish_rules  # noqa: E402


def disclosed_body(lines: list[str]) -> str:
    verification = "\n".join([*lines, CONTEXT_CONTENT["Verification"]])
    return contextual_body(overrides={"Verification": verification})


def verification_section(body: str) -> list[str]:
    return body.split("## Verification\n", 1)[1].split("\n## ", 1)[0].splitlines()


# --- publish discloses instead of refusing (REQ-5, REQ-10) --------------------


def unattested_publication(tmp_path: Path, monkeypatch, body_text: str, *,
                           with_intent: bool = True, untracked_attestation: bool = False):
    """A branch off main carrying (or not) its committed intent and no
    attestation, published for real: identification and status are computed."""
    calls = ExternalCalls("")
    repo = repository(tmp_path)
    git(repo, "branch", "main")
    (repo / "feature.py").write_text("VALUE = 1\n", encoding="utf-8")
    if with_intent:
        publication_intent(repo, automatic=False)
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "work without an attestation")
    if untracked_attestation:
        attestation(repo)
    body = tmp_path / "body.md"
    body.write_text(body_text, encoding="utf-8")
    calls.head = git(repo, "rev-parse", "HEAD")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)
    monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)
    out, err = StringIO(), StringIO()
    rc = loom_checker.cmd_publish([
        "--confirm-authorized", "--title", "feat(loom): safe", "--body-file", str(body),
    ], out, err)
    return rc, out.getvalue(), err.getvalue(), calls


def test_good_body_without_attestation_publishes_with_reminder(
    tmp_path: Path, monkeypatch
) -> None:
    rc, out, err, calls = unattested_publication(tmp_path, monkeypatch, contextual_body())

    assert rc == 0, err
    assert any("push" in call for call in calls.calls)
    assert any("pr" in call and "create" in call for call in calls.calls)
    assert (
        "loom: verification absent (missing: plan, attestation); proceeding with push.\n"
        in err
    )
    assert "BLOCK" not in err


def test_bad_body_without_attestation_refused_before_push_naming_heading(
    tmp_path: Path, monkeypatch
) -> None:
    bad = contextual_body().replace(f"## Scope\n{CONTEXT_CONTENT['Scope']}\n\n", "")
    rc, _out, err, calls = unattested_publication(tmp_path, monkeypatch, bad)

    assert rc == 1
    assert err == 'BLOCK push.contextual-body: heading "Scope" is missing' + PUBLISH_NEXT
    assert calls.calls == []


def test_unidentified_change_refused_before_network(tmp_path: Path, monkeypatch) -> None:
    rc, _out, err, calls = unattested_publication(
        tmp_path, monkeypatch, contextual_body(), with_intent=False
    )

    assert rc == 1
    assert err == (
        "BLOCK publish.preconditions: cannot identify the change — name the branch "
        "<type>/<change-id> or commit its intent"
    ) + PUBLISH_NEXT
    assert calls.calls == []


def test_status_and_skip_lines_in_body_publish(tmp_path: Path, monkeypatch) -> None:
    lines = ["Verification status: absent", "Skipped by instruction: closing review"]
    rc, _out, err, calls = unattested_publication(
        tmp_path, monkeypatch, disclosed_body(lines)
    )

    assert rc == 0, err
    assert verification_section(calls.published_bodies[-1])[:2] == lines


def test_skipped_steps_line_not_enforced(tmp_path: Path, monkeypatch) -> None:
    line = "Skipped steps: reviewers, adversarial — authority: user-typed (QRST, 2026-09-14)"
    rc, _out, err, _calls = unattested_publication(
        tmp_path, monkeypatch, disclosed_body([line])
    )

    assert rc == 0, err


# --- publish refuses a misstated status or an uncommitted attestation ---------


def test_stated_status_must_equal_the_computed_status() -> None:
    def body(line: str) -> str:
        return disclosed_body([line])

    check = publish_rules.validate_stated_status
    assert check(body("Verification status:   absent  "), "absent") is None
    assert check(body("Verification status: stale (head moved)"), "stale (head moved)") is None
    assert check(contextual_body(), "absent") is None
    assert check(body("<!-- Verification status: valid -->"), "absent") is None
    assert "Verification status: absent" in check(body("Verification status: valid"), "absent")
    two = disclosed_body(["Verification status: absent", "Verification status: valid"])
    assert check(two, "absent") is not None
    assert check(body("> **Verification status:** absent"), "absent") is None
    assert check(body("| Verification status: | absent |"), "absent") is None
    assert check(body("| Verification status | valid |"), "absent") is None  # not judged
    assert check(body("| Verification status: valid |"), "absent") is not None
    header = "| Verification status | Reviewer |\n| --- | --- |\n| absent | Test |"
    assert check(body(header), "absent") is None
    assert check(body("| Verification status | absent |"), "absent") is None
    assert check(body("| Verification status is shown | yes |"), "absent") is None
    assert check(body("| Verification status | absent | from CI |"), "absent") is None
    assert check(body("| Verification status |\n| --- |\n| absent |"), "absent") is None
    assert check(body("- [x] Verification status: valid"), "absent") is not None
    assert "Verification status: absent" in check(body("Verification ﬆatus: valid"), "absent")
    assert "Verification status: absent" in check(body("**Verification status:** valid"), "absent")
    assert check(body("Ship computes the verification status: see CI."), "absent") is None
    assert check(body("Verification status：valid"), "absent") is not None


def test_misstated_status_refused_before_network(tmp_path: Path, monkeypatch) -> None:
    rc, _out, err, calls = unattested_publication(
        tmp_path, monkeypatch, disclosed_body(["Verification status: valid (skipped: reviewers)"])
    )

    assert rc == 1
    assert "push.contextual-body" in err
    assert "Verification status: absent" in err
    assert calls.calls == []


def test_uncommitted_attestation_refused_before_network(tmp_path: Path, monkeypatch) -> None:
    rc, _out, err, calls = unattested_publication(
        tmp_path, monkeypatch, disclosed_body(["Verification status: absent"]),
        untracked_attestation=True,
    )

    assert rc == 1
    assert "publish.preconditions" in err
    assert "docs/loom/change/attestation.json is not committed — commit it" in err
    assert calls.calls == []


# --- a valid attestation's no-program adversarial outcome is disclosed --------

NO_PROGRAM_REASON = "every attack failed and no existing test could be named"
NO_PROGRAM_LINE = f"Adversarial outcome: no program — {NO_PROGRAM_REASON}"


def attested_publication(tmp_path: Path, monkeypatch, executions: list, body_text: str,
                         status: str = "valid", verdicts: list = (), report: str = ""):
    """A committed attestation carrying `executions`, published with `status`."""
    calls = ExternalCalls("")
    repo = repository(tmp_path)
    git(repo, "branch", "main")
    attestation(repo).write_text(
        json.dumps({"change_id": "change", "executions": executions,
                    "verdicts": list(verdicts)}), encoding="utf-8"
    )
    if report:
        (repo / "docs/loom/change/acceptance-test-report.md").write_text(report, encoding="utf-8")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "attest")
    body = tmp_path / "body.md"
    body.write_text(body_text, encoding="utf-8")
    calls.head = git(repo, "rev-parse", "HEAD")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(loom_checker, "run_publish_external", calls)
    identified(monkeypatch, status)
    monkeypatch.setattr(loom_checker, "resolve_publish_executable", trusted_executable)
    out, err = StringIO(), StringIO()
    rc = loom_checker.cmd_publish([
        "--confirm-authorized", "--title", "feat(loom): safe", "--body-file", str(body),
    ], out, err)
    return rc, err.getvalue(), calls


def test_no_program_outcome_line_lets_valid_publication_proceed(
    tmp_path: Path, monkeypatch
) -> None:
    rows = [{"kind": "adversarial", "no_program": NO_PROGRAM_REASON}]
    rc, err, calls = attested_publication(
        tmp_path, monkeypatch, rows, disclosed_body(["Verification status: valid", NO_PROGRAM_LINE])
    )

    assert rc == 0, err
    assert NO_PROGRAM_LINE in verification_section(calls.published_bodies[-1])


def test_undisclosed_no_program_outcome_refused_naming_the_line(
    tmp_path: Path, monkeypatch
) -> None:
    rows = [{"kind": "adversarial", "no_program": NO_PROGRAM_REASON}]
    rc, err, calls = attested_publication(
        tmp_path, monkeypatch, rows, disclosed_body(["Verification status: valid"])
    )

    assert rc == 1
    assert "push.contextual-body" in err
    assert NO_PROGRAM_LINE in err
    assert calls.calls == []


def test_no_program_outcome_line_outside_verification_refused() -> None:
    body = contextual_body(overrides={
        "Verification": "Verification status: valid", "Follow-ups": NO_PROGRAM_LINE,
    })

    refusal = publish_rules.validate_disclosed_outcome(body, [NO_PROGRAM_REASON])

    assert refusal is not None and NO_PROGRAM_LINE in refusal
    assert "Verification" in refusal
    for heading in ("# Separate section", " ## Separate section"):
        nested = disclosed_body(["Verification status: valid", heading, NO_PROGRAM_LINE])
        assert publish_rules.validate_disclosed_outcome(nested, [NO_PROGRAM_REASON]), heading
    sub = disclosed_body(["Verification status: valid", "### Sub", NO_PROGRAM_LINE])
    assert publish_rules.validate_disclosed_outcome(sub, [NO_PROGRAM_REASON]) is None
    after = disclosed_body(["Checks passed.", "<!-- note --># No heading", NO_PROGRAM_LINE])
    assert publish_rules.validate_disclosed_outcome(after, [NO_PROGRAM_REASON]) is None
    for opening, opens in (("<!-- note -->## Verification", False),
                           ("<!--\n## note -->## Verification", False),
                           ("## Verification<!-- note -->", True)):
        commented = disclosed_body([NO_PROGRAM_LINE]).replace("## Verification", opening)
        refusal = publish_rules.validate_disclosed_outcome(commented, [NO_PROGRAM_REASON])
        assert (refusal is None) is opens, opening


@pytest.mark.parametrize("disclosed", [False, True], ids=["omitted", "present"])
def test_no_program_outcome_disclosed_whatever_the_status(
    tmp_path: Path, monkeypatch, disclosed: bool,
) -> None:
    status = "stale (head moved)"
    lines = [f"Verification status: {status}", *([NO_PROGRAM_LINE] if disclosed else [])]
    rows = [{"kind": "adversarial", "no_program": NO_PROGRAM_REASON}]
    rc, err, calls = attested_publication(
        tmp_path, monkeypatch, rows, disclosed_body(lines), status=status
    )

    if disclosed:
        assert rc == 0, err
    else:
        assert rc == 1
        assert "push.contextual-body" in err and NO_PROGRAM_LINE in err
        assert calls.calls == []


def test_adversarial_programs_need_no_outcome_line(tmp_path: Path, monkeypatch) -> None:
    rows = [{"kind": "adversarial", "command": "python3 -m pytest probe.py", "result": "pass"}]
    rc, err, _calls = attested_publication(
        tmp_path, monkeypatch, rows, disclosed_body(["Verification status: valid"])
    )

    assert rc == 0, err


TRUE_MODEL = "Reviewer model: r1 — not Claude (qwen3-coder)"
FALSE_MODEL = "Reviewer model: r1 — confirmed Claude (claude-opus-5-6)"


@pytest.mark.parametrize("lines, report, opens", [
    ([TRUE_MODEL], TRUE_MODEL, True),
    ([TRUE_MODEL], f"{TRUE_MODEL}\n\n## Asked\n| 1 | Reviewer model: line shown | works |", True),
    ([TRUE_MODEL], f"{TRUE_MODEL}\n\n## Asked\n{FALSE_MODEL}", False),
    ([], "", False),
    ([FALSE_MODEL], "", False),
    ([TRUE_MODEL, FALSE_MODEL], "", False),
    ([TRUE_MODEL, "- **Reviewer model:** r1 is Claude"], "", False),
    ([TRUE_MODEL], FALSE_MODEL, False),
], ids=["pr-with-labels-opens", "report-table-mentions-the-line", "report-false-line-below",
        "missing", "changed", "changed-beside-the-true-one",
        "decorated-beside-the-true-one", "report-changed-later"])
def test_recorded_reviewer_model_must_be_shown_unchanged(
    tmp_path: Path, monkeypatch, lines: list[str], report: str, opens: bool,
) -> None:
    claimed = {"reviewer": "r1", "vendor": "anthropic", "model": "claude-opus-5-6",
               "model_check": {"status": "other", "names": ["qwen3-coder"], "reason": None}}
    older = {"reviewer": "r2", "vendor": "openai", "model": "m"}  # recorded before labels
    rc, err, calls = attested_publication(
        tmp_path, monkeypatch, [], disclosed_body(["Verification status: valid", *lines]),
        verdicts=[claimed, older], report=report)

    if opens:
        assert rc == 0, err
    else:
        assert rc == 1
        assert "push.contextual-body" in err
        assert TRUE_MODEL in err.splitlines()
        assert calls.calls == []


def test_open_pr_false_model_line_outside_verification_refused(
    tmp_path: Path, monkeypatch,
) -> None:
    """A false line left in another section contradicts the recorded one."""
    row = {"reviewer": "r1", "vendor": "anthropic", "model": "claude-opus-5-6",
           "model_check": {"status": "other", "names": ["qwen3-coder"], "reason": None}}
    body = disclosed_body(["Verification status: valid", TRUE_MODEL])
    context = CONTEXT_CONTENT["Context"]
    assert body.count(context) == 1
    rc, err, calls = attested_publication(
        tmp_path, monkeypatch, [], body.replace(context, f"{context}\n\n{FALSE_MODEL}"),
        verdicts=[row])
    assert rc == 1, err
    assert calls.calls == []


def test_open_pr_user_text_never_says_publish():
    import ast
    import hashlib
    import re
    from loom_checker.command_handlers import push

    scripts = Path(loom_checker.__file__).resolve().parents[2]
    allowed = re.compile(
        r"publish\.preconditions|`publication:`|publication_only_paths|--goal (local\|)?published"
        r"|\b(un)?published\b(?=[,|)/.`\s]|$)"
    )
    machine = {"publication", "published", "unpublished", "publish.preconditions",
               "automatic_publication_authorized", "automatic_publication_reason"}
    leaks = []
    for rel in ("loom_checker/command_handlers/publish.py", "loom_checker/command_handlers/push.py",
                "loom_checker/command_handlers/land.py", "loom_checker/cli_advice.py"):
        tree = ast.parse((scripts / rel).read_text(encoding="utf-8"))
        docs = {id(n.body[0].value) for n in ast.walk(tree)
                if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body
                and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant)}
        native = {id(n.value) for n in ast.walk(tree) if isinstance(n, ast.Assign)
                  and any(getattr(t, "id", "") == "NATIVE_HOOK" for t in n.targets)}
        for node in ast.walk(tree):
            if (isinstance(node, ast.Constant) and isinstance(node.value, str)
                    and id(node) not in docs | native and node.value not in machine
                    and re.search(r"publi", allowed.sub("", node.value), re.I)):
                leaks.append((rel, node.lineno, node.value))
    entry = runpy.run_path(str(scripts / "loom_checker.py"), run_name="_loom_checker_entry")
    for name, text in [("usage", entry["__doc__"]), ("notice", entry["HELP_NOTICE"]),
                       *entry["COMMAND_HELP"].items()]:
        for line in text.splitlines():
            if re.search(r"publi", allowed.sub("", line), re.I):
                leaks.append(("help", name, line))
    plugin = scripts.parent
    for rel in ("hooks.json", "hooks/hooks.json", "hooks/hooks-codex.json",
                "hooks/hooks-opencode.json", "hooks/agy_adapter.py", "scripts/loom_checker.py"):
        leaks += [(rel, hit) for hit in re.findall(r"loom: publi\w* hook failed",
                                                   (plugin / rel).read_text(encoding="utf-8"))]
    assert leaks == []
    assert "run open-pr again" in (scripts / "loom_checker/command_handlers/land.py").read_text()
    assert hashlib.sha256(push.NATIVE_HOOK).hexdigest() == (
        "8c3910abf4fd9813b8aa08dea0c98ed286ed6de543eedd9096ada24da6dfcf70")
