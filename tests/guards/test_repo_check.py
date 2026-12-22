"""The visibility guard must only allow a push on positive proof of privacy."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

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
