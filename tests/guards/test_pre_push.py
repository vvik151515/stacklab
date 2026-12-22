"""The pre-push hook's rules for main, exercised by real pushes to a local bare remote.

Each blocked case stops before the visibility check, so no network is used.
The allowed rewrite case continues to the visibility check, which fails here
because the test repository has no `.stacklab/local/repo.json`.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

HOOKS = Path(__file__).resolve().parents[2] / "scripts" / "hooks"
ENGINE = (Path(__file__).resolve().parents[2] / "engine").as_posix()
AT = "@"


def _git(cwd: Path, *args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=False, env={**os.environ, **(env or {})}
    )


@pytest.fixture
def work(tmp_path: Path) -> Path:
    remote = tmp_path / "remote.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    w = tmp_path / "w"
    w.mkdir()
    for args in (
        ("init", "-q", "-b", "main"),
        ("config", "user.name", "Test"),
        ("config", "user.email", "1+test" + AT + "users.noreply.github.com"),
        ("config", "commit.gpgsign", "false"),
        ("remote", "add", "origin", str(remote)),
    ):
        assert _git(w, *args).returncode == 0
    (w / "a.txt").write_text("one\n", encoding="utf-8")
    _git(w, "add", "a.txt")
    _git(w, "commit", "-q", "-m", "first")
    assert _git(w, "push", "-q", "origin", "main").returncode == 0  # before the hook is installed
    target = w / "scripts" / "hooks"
    target.mkdir(parents=True)
    for name in ("pre-push", "_python.sh"):
        text = (HOOKS / name).read_text(encoding="utf-8").replace('"$ROOT/engine"', f'"{ENGINE}"')
        (target / name).write_text(text, encoding="utf-8", newline="\n")
    _git(w, "config", "core.hooksPath", "scripts/hooks")
    return w


def test_direct_push_to_main_is_blocked(work: Path) -> None:
    (work / "a.txt").write_text("two\n", encoding="utf-8")
    _git(work, "commit", "-qam", "second")
    out = _git(work, "push", "origin", "main")
    assert out.returncode != 0
    assert "direct pushes to main are blocked" in out.stderr


def test_deleting_main_is_blocked(work: Path) -> None:
    out = _git(work, "push", "origin", ":main")
    assert out.returncode != 0
    assert "deleting main is not allowed" in out.stderr


def test_rewrite_that_changes_content_is_blocked(work: Path) -> None:
    (work / "a.txt").write_text("changed\n", encoding="utf-8")
    _git(work, "commit", "-q", "-a", "--amend", "-m", "first")
    out = _git(work, "push", "--force", "origin", "main", env={"STACKLAB_HISTORY_REWRITE": "1"})
    assert out.returncode != 0
    assert "direct pushes to main are blocked" in out.stderr


def test_message_only_rewrite_passes_the_main_rule(work: Path) -> None:
    _git(work, "commit", "-q", "--amend", "-m", "first, reworded")
    out = _git(work, "push", "--force", "origin", "main", env={"STACKLAB_HISTORY_REWRITE": "1"})
    assert "approved history rewrite of main" in out.stdout + out.stderr
    # It still has to pass the visibility check, which cannot succeed here.
    assert out.returncode != 0
    assert "visibility could not be verified" in out.stderr


def test_branch_push_is_not_subject_to_the_main_rule(work: Path) -> None:
    _git(work, "switch", "-q", "-c", "feat/x")
    out = _git(work, "push", "origin", "feat/x")
    assert "direct pushes to main" not in out.stderr
    assert "visibility could not be verified" in out.stderr
