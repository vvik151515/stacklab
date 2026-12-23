"""The visibility guard must only allow a push on positive proof of the recorded visibility."""

from __future__ import annotations

import json
import subprocess
import threading
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any

import pytest

from stacklab.gh import repo_check
from stacklab.gh.repo_check import Expected, _url_points_to, evaluate

EXP = Expected(full_name="owner1/repo1", repo_id=111)
URL = "https://github.com/owner1/repo1.git"


def body(**over: Any) -> dict[str, Any]:
    b: dict[str, Any] = {
        "id": 111,
        "full_name": "owner1/repo1",
        "owner": {"login": "owner1"},
        "private": True,
        "visibility": "private",
    }
    b.update(over)
    return b


def test_private_repo_with_matching_identity_is_allowed() -> None:
    r = evaluate(200, body(), EXP, URL)
    assert r.ok, r.reasons


@pytest.mark.parametrize("status", [401, 403, 404, 500])
def test_non_200_blocks(status: int) -> None:
    r = evaluate(status, None, EXP, URL)
    assert not r.ok
    assert f"HTTP {status}" in r.reasons[0]


def test_404_is_not_treated_as_private() -> None:
    # The core reason for authenticating: 404 is ambiguous.
    assert not evaluate(404, None, EXP, URL).ok


def test_network_error_blocks() -> None:
    assert not evaluate(None, None, EXP, URL).ok


def test_public_repo_blocks() -> None:
    r = evaluate(200, body(private=False, visibility="public"), EXP, URL)
    assert not r.ok
    assert any("private is False" in x for x in r.reasons)
    assert any("visibility is 'public'" in x for x in r.reasons)


PUBLIC = Expected(full_name="owner1/repo1", repo_id=111, visibility="public")


def test_a_repository_recorded_as_public_is_allowed_only_while_it_is_public() -> None:
    assert evaluate(200, body(private=False, visibility="public"), PUBLIC, URL).ok
    r = evaluate(200, body(), PUBLIC, URL)
    assert not r.ok
    assert any("visibility is 'private', expected 'public'" in x for x in r.reasons)
    assert not evaluate(200, body(private=False, visibility="internal"), PUBLIC, URL).ok


def test_a_public_repository_is_still_checked_for_its_identity() -> None:
    public = body(private=False, visibility="public")
    assert not evaluate(200, public | {"id": 222}, PUBLIC, URL).ok
    assert not evaluate(200, public, PUBLIC, "https://github.com/owner1/other.git").ok
    assert not evaluate(404, None, PUBLIC, URL).ok


@pytest.mark.parametrize("field", ["private", "visibility", "id", "full_name", "owner"])
def test_missing_field_blocks(field: str) -> None:
    b = body()
    del b[field]
    assert not evaluate(200, b, EXP, URL).ok


def test_internal_visibility_blocks() -> None:
    assert not evaluate(200, body(visibility="internal"), EXP, URL).ok


def test_private_flag_must_be_real_boolean() -> None:
    assert not evaluate(200, body(private="true"), EXP, URL).ok


def test_different_id_blocks() -> None:
    r = evaluate(200, body(id=222), EXP, URL)
    assert not r.ok
    assert any("recorded id" in x for x in r.reasons)


def test_unrecorded_id_blocks() -> None:
    r = evaluate(200, body(), Expected("owner1/repo1", None), URL)
    assert not r.ok
    assert any("not been recorded" in x for x in r.reasons)


def test_other_repository_name_blocks() -> None:
    assert not evaluate(200, body(full_name="owner1/other"), EXP, URL).ok


def test_push_url_to_other_repo_blocks() -> None:
    assert not evaluate(200, body(), EXP, "https://github.com/owner1/other.git").ok
    assert not evaluate(200, body(), EXP, None).ok


def test_non_object_body_blocks() -> None:
    assert not evaluate(200, ["x"], EXP, URL).ok


@pytest.mark.parametrize(
    "url",
    [
        "https://github.com/owner1/repo1.git",
        "https://github.com/owner1/repo1",
        "https://github.com/Owner1/Repo1/",
        "git@github.com:owner1/repo1.git",
    ],
)
def test_url_matching_accepts_equivalent_forms(url: str) -> None:
    assert _url_points_to(url, "owner1/repo1")


def test_url_matching_rejects_lookalikes() -> None:
    assert not _url_points_to("https://github.com/owner1/repo1-fork.git", "owner1/repo1")
    assert not _url_points_to("https://evil.example/owner1/repo1.git", "owner1/repo1")


def test_missing_identity_file_blocks_cleanly(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from stacklab.gh.repo_check import run

    monkeypatch.delenv("STACKLAB_REPO_CONFIG", raising=False)
    result = run(tmp_path)
    assert not result.ok
    assert "repo.example.json" in result.reasons[0]


def test_identity_file_is_not_tracked() -> None:
    import subprocess

    root = Path(__file__).resolve().parents[2]
    tracked = subprocess.run(["git", "ls-files", ".stacklab"], cwd=root, capture_output=True, text=True, check=True)
    assert tracked.stdout.split() == [".stacklab/repo.example.json"]


# --- the whole check, against a stand-in for GitHub on this machine ---------------------


class GitHub:
    status = 200
    body: Any = None
    asked: list[tuple[str, str | None]]


@pytest.fixture
def github(monkeypatch: pytest.MonkeyPatch) -> Iterator[GitHub]:
    state = GitHub()
    state.body, state.asked = body(), []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            state.asked.append((self.path, self.headers["Authorization"]))
            self.send_response(state.status)
            self.end_headers()
            self.wfile.write(state.body if isinstance(state.body, bytes) else json.dumps(state.body).encode())

        def log_message(self, *args: Any) -> None:
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    monkeypatch.setattr(repo_check, "API_ROOT", f"http://127.0.0.1:{server.server_port}")
    monkeypatch.setenv("STACKLAB_GITHUB_TOKEN", "made-up")
    yield state
    server.shutdown()
    server.server_close()


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "remote", "add", "origin", URL], cwd=tmp_path, check=True)
    identity = tmp_path / "identity.json"
    identity.write_text(json.dumps({"full_name": "owner1/repo1", "id": 111}), encoding="utf-8")
    monkeypatch.setenv("STACKLAB_REPO_CONFIG", str(identity))
    return tmp_path


def _main(repo: Path, *more: str) -> int:
    return repo_check.main(["--repo-root", str(repo), *more])


def test_a_private_repository_lets_the_push_through(
    github: GitHub, repo: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert _main(repo) == 0
    assert github.asked == [("/repos/owner1/repo1", "Bearer made-up")]
    out = capsys.readouterr().out
    assert "verified private" in out and "made-up" not in out


def test_a_public_repository_stops_the_push(github: GitHub, repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    github.body = body(private=False, visibility="public")
    assert _main(repo) == 1
    assert "BLOCKED" in capsys.readouterr().out


def test_the_owner_records_that_the_repository_is_public(
    github: GitHub, repo: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    recorded = {"full_name": "owner1/repo1", "id": 111, "visibility": "public"}
    (repo / "identity.json").write_text(json.dumps(recorded), encoding="utf-8")
    assert _main(repo) == 1  # it is still private on GitHub
    github.body = body(private=False, visibility="public")
    assert _main(repo) == 0
    assert "verified public" in capsys.readouterr().out


@pytest.mark.parametrize("written", ["Public", "", None, True])
def test_an_unknown_visibility_in_the_settings_stops_the_push_without_a_request(
    github: GitHub, repo: Path, written: Any, capsys: pytest.CaptureFixture[str]
) -> None:
    recorded = {"full_name": "owner1/repo1", "id": 111, "visibility": written}
    (repo / "identity.json").write_text(json.dumps(recorded), encoding="utf-8")
    assert _main(repo) == 1
    assert "must be 'private' or 'public'" in capsys.readouterr().out
    assert github.asked == []


@pytest.mark.parametrize(("status", "answer"), [(404, {}), (500, {}), (200, b"<html>"), (200, [])])
def test_any_other_answer_stops_the_push(github: GitHub, repo: Path, status: int, answer: Any) -> None:
    github.status, github.body = status, answer
    assert _main(repo) == 1


def test_no_connection_stops_the_push(github: GitHub, repo: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(repo_check, "API_ROOT", "http://127.0.0.1:1")
    assert _main(repo) == 1


def test_no_credential_stops_the_push_without_a_request(
    github: GitHub, repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("STACKLAB_GITHUB_TOKEN")
    monkeypatch.setattr(repo_check, "get_token", lambda: None)
    assert _main(repo) == 1
    assert github.asked == []


def test_a_push_address_changed_to_another_repository_stops_the_push(github: GitHub, repo: Path) -> None:
    subprocess.run(["git", "remote", "set-url", "--push", "origin", "https://example.org/x.git"], cwd=repo, check=True)
    assert _main(repo) == 1


def test_the_id_is_recorded_once_and_only_for_a_repository_that_is_right(github: GitHub, repo: Path) -> None:
    identity = repo / "identity.json"
    identity.write_text(json.dumps({"full_name": "owner1/repo1"}), encoding="utf-8")
    assert _main(repo) == 1  # without the switch nothing is recorded
    github.body = body(private=False, visibility="public")
    assert _main(repo, "--record-id") == 1
    assert "id" not in json.loads(identity.read_text(encoding="utf-8"))
    github.body = body()
    assert _main(repo, "--record-id") == 0
    assert json.loads(identity.read_text(encoding="utf-8"))["id"] == 111


@pytest.mark.parametrize(
    ("code", "out", "token"),
    [
        (0, "username=x\npassword=made-up\n", "made-up"),
        (0, "username=x\n", None),
        (0, "password=\n", None),
        (1, "", None),
    ],
)
def test_the_credential_is_read_from_git(
    monkeypatch: pytest.MonkeyPatch, code: int, out: str, token: str | None
) -> None:
    answer = subprocess.CompletedProcess([], code, out, "")
    monkeypatch.setattr(repo_check.subprocess, "run", lambda *a, **kw: answer)
    assert repo_check.get_token() == token


def test_a_credential_helper_that_hangs_is_no_credential(monkeypatch: pytest.MonkeyPatch) -> None:
    def hangs(*a: Any, **kw: Any) -> None:
        raise subprocess.TimeoutExpired("git", 120)

    monkeypatch.setattr(repo_check.subprocess, "run", hangs)
    assert repo_check.get_token() is None
