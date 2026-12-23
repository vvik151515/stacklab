"""Stable channel and practice copies: clones outside the repository, push disabled, never touching the original."""

from __future__ import annotations

import os
import socket
import subprocess
import sys
from pathlib import Path

import pytest

from stacklab.config import Config
from stacklab.storage import copies


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def origin(tmp_path: Path) -> Path:
    """A small repository standing in for the development checkout."""
    repo = tmp_path / "dev" / "repo"
    repo.mkdir(parents=True)
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "stacklab-test")
    _git(repo, "config", "user.name", "test")
    for version in ("0.2.0", "0.3.0", "0.3.1"):
        (repo / "VERSION").write_text(version, encoding="utf-8")
        _git(repo, "add", "VERSION")
        _git(repo, "commit", "-qm", f"release {version}")
        _git(repo, "tag", "-a", f"v{version}", "-m", version)
    (repo / "VERSION").write_text("0.4.0.dev0", encoding="utf-8")
    _git(repo, "commit", "-qam", "work in progress")
    return repo


@pytest.fixture
def cfg(origin: Path, tmp_path: Path) -> Config:
    private = tmp_path / "private" / "U"
    private.mkdir(parents=True)
    return Config(
        repo_root=origin,
        config_file=None,
        pack_roots={"P": origin / "content" / "packs" / "P", "U": private},
        userdata=tmp_path / "dev" / "userdata",
    )


def test_stable_copy_runs_the_newest_release_not_the_work_in_progress(origin: Path, cfg: Config) -> None:
    r = copies.update_stable(cfg, origin, build=False)
    repo = Path(r["path"])
    assert r["tag"] == "v0.3.1"
    assert (repo / "VERSION").read_text(encoding="utf-8") == "0.3.1"
    assert _git(repo, "remote", "get-url", "--push", "origin") == "DISABLED"
    conf = (repo.parent / "config.local.toml").read_text(encoding="utf-8")
    assert "U = " in conf and "P = " not in conf  # public packs come from the clone itself
    assert (cfg.userdata or Path()).resolve().as_posix() in conf  # the same learner data
    assert copies.stable_status(cfg, origin) == {"path": str(repo), "installed": "v0.3.1", "newest": "v0.3.1"}


def test_stable_copy_follows_a_new_release_and_never_goes_back(origin: Path, cfg: Config) -> None:
    copies.update_stable(cfg, origin, build=False)
    _git(origin, "tag", "-a", "v0.4.0", "-m", "0.4.0")
    r = copies.update_stable(cfg, origin, build=False)
    assert (r["before"], r["tag"]) == ("v0.3.1", "v0.4.0")
    _git(origin, "tag", "-d", "v0.4.0")  # the newest release disappears from the source
    with pytest.raises(copies.CopyError, match="régebbire nem lép vissza"):
        copies.update_stable(cfg, origin, build=False)


def test_stable_copy_follows_release_tags_that_moved(origin: Path, cfg: Config) -> None:
    """The history of the source was rewritten: the same releases, other commit ids."""
    copies.update_stable(cfg, origin, build=False)
    for tag in ("v0.3.0", "v0.3.1", "v0.4.0"):
        _git(origin, "commit", "-q", "--allow-empty", "-m", f"release {tag}")
        _git(origin, "tag", "-fa", tag, "-m", tag)
    r = copies.update_stable(cfg, origin, build=False)
    assert (r["before"], r["tag"]) == ("v0.3.1", "v0.4.0")
    assert copies.stable_status(cfg, origin)["installed"] == "v0.4.0"


def test_no_stable_copy_before_the_first_release_that_has_it(tmp_path: Path, origin: Path, cfg: Config) -> None:
    for t in ("v0.3.0", "v0.3.1"):
        _git(origin, "tag", "-d", t)
    with pytest.raises(copies.CopyError, match=r"legalább v0\.3\.0 kell"):
        copies.update_stable(cfg, origin, build=False)


def test_learn_uses_the_checkout_until_the_stable_copy_is_built(origin: Path, cfg: Config) -> None:
    assert copies.learn_command(cfg, origin)[1] == origin
    repo = Path(copies.update_stable(cfg, origin, build=False)["path"])
    assert copies.learn_command(cfg, origin)[1] == origin  # not built yet
    (repo / "web" / "dist").mkdir(parents=True)
    (repo / "web" / "dist" / "index.html").write_text("<!doctype html>", encoding="utf-8")
    cmd, cwd, what = copies.learn_command(cfg, origin)
    assert (
        cwd == repo
        and "v0.3.1" in what
        and cmd[: len(copies.OFFLINE_RUN)] == list(copies.OFFLINE_RUN)
        and cmd[-5:-3] == ["python", "-m"]
        and cmd[-2:] == ["serve", "--open"]
    )


def test_a_release_from_before_the_rename_is_started_with_its_own_command(origin: Path, cfg: Config) -> None:
    """v0.3.0 is still the `tanoda` package; an installed stable copy must keep starting (ADR 0015)."""
    repo = Path(copies.update_stable(cfg, origin, build=False)["path"])
    (repo / "web" / "dist").mkdir(parents=True)
    (repo / "web" / "dist" / "index.html").write_text("<!doctype html>", encoding="utf-8")
    assert copies.learn_command(cfg, origin)[0][-3] == "tanoda.cli"
    (repo / "engine" / "stacklab").mkdir(parents=True)
    assert copies.learn_command(cfg, origin)[0][-3] == "stacklab.cli"


def test_the_package_of_a_copy_is_told_by_its_folder() -> None:
    """The mark was once a file inside the package; it moved, and the next release would not have started (C092)."""
    assert copies.command_name(Path(__file__).resolve().parents[1]) == "stacklab"


def test_a_lab_is_a_separate_clone_with_its_own_data(origin: Path, cfg: Config) -> None:
    r = copies.create_lab(cfg, origin, "replay", at="v0.2.0")
    repo = Path(r["path"])
    assert (repo / "VERSION").read_text(encoding="utf-8") == "0.2.0"
    assert _git(repo, "remote", "get-url", "--push", "origin") == "DISABLED"
    assert f"userdata = {copies._toml_path(repo.parent / 'userdata')}" in (repo.parent / "config.local.toml").read_text(
        encoding="utf-8"
    )
    # what the learner does in the lab stays there
    (repo / "VERSION").write_text("broken", encoding="utf-8")
    (repo / "new.txt").write_text("x", encoding="utf-8")
    _git(repo, "branch", "-D", "main")
    assert "broken" in copies.diff_lab(cfg, origin, "replay") and "new.txt" in copies.diff_lab(cfg, origin, "replay")
    assert _git(origin, "rev-parse", "--verify", "main")
    assert (origin / "VERSION").read_text(encoding="utf-8") == "0.4.0.dev0"
    assert copies.list_labs(cfg, origin)[0]["changed_files"] == 2
    copies.reset_lab(cfg, origin, "replay")
    assert (repo / "VERSION").read_text(encoding="utf-8") == "0.2.0" and not (repo / "new.txt").exists()
    copies.remove_lab(cfg, origin, "replay")
    assert copies.list_labs(cfg, origin) == []


@pytest.mark.parametrize("name", ["../x", "Big", "", "a" * 41, "a/b"])
def test_lab_names_cannot_leave_the_labs_folder(origin: Path, cfg: Config, name: str) -> None:
    with pytest.raises(copies.CopyError):
        copies.create_lab(cfg, origin, name)


def test_lab_create_refuses_an_existing_name_and_a_bad_start(origin: Path, cfg: Config) -> None:
    copies.create_lab(cfg, origin, "a")
    with pytest.raises(copies.CopyError, match="már van"):
        copies.create_lab(cfg, origin, "a")
    with pytest.raises(copies.CopyError):
        copies.create_lab(cfg, origin, "b", at="nincs-ilyen")
    assert not (copies.labs_dir(cfg, origin) / "b").exists()


def test_a_new_release_is_pending_only_for_an_older_stable_copy(origin: Path, cfg: Config) -> None:
    assert copies.pending_release(cfg, origin) is None  # nothing installed yet
    copies.update_stable(cfg, origin, build=False)
    assert copies.pending_release(cfg, origin) is None
    _git(origin, "tag", "-a", "v0.4.0", "-m", "0.4.0")
    assert copies.pending_release(cfg, origin) == "v0.4.0"


def test_a_failed_update_leaves_the_previous_release(
    origin: Path, cfg: Config, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = Path(copies.update_stable(cfg, origin, build=False)["path"])
    _git(origin, "tag", "-a", "v0.4.0", "-m", "0.4.0")
    built: list[str] = []

    def install(where: Path) -> None:
        built.append((where / "VERSION").read_text(encoding="utf-8"))
        if len(built) == 1:
            raise copies.CopyError("no network")

    monkeypatch.setattr(copies, "_install", install)
    with pytest.raises(copies.CopyError, match="no network"):
        copies.update_stable(cfg, origin)
    assert built == ["0.4.0.dev0", "0.3.1"]  # tried, then the old one was put back
    assert (repo / "VERSION").read_text(encoding="utf-8") == "0.3.1"
    assert copies.pending_release(cfg, origin) == "v0.4.0"  # the next start tries again


def test_a_downloaded_release_has_no_releases_of_its_own(tmp_path: Path) -> None:
    here = Config(repo_root=tmp_path, config_file=None, userdata=tmp_path / "userdata")
    assert copies.releases(tmp_path) == []
    assert copies.pending_release(here, tmp_path) is None


def test_the_page_is_built_again_when_its_source_is_newer(tmp_path: Path) -> None:
    source, page = tmp_path / "web" / "src" / "main.tsx", tmp_path / "web" / "dist" / "index.html"
    for p in (source, page):
        p.parent.mkdir(parents=True)
    source.write_text("", encoding="utf-8")
    assert not copies.web_is_built(tmp_path)
    page.write_text("", encoding="utf-8")
    os.utime(source, (1000, 1000))
    os.utime(page, (1000, 1000))
    assert copies.web_is_built(tmp_path)
    os.utime(source, (1001, 1001))
    assert not copies.web_is_built(tmp_path)


def test_a_missing_program_is_named(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(copies.shutil, "which", lambda name: None)
    with pytest.raises(copies.CopyError, match="nincs telepítve: npm"):
        copies.build_web(tmp_path)


def test_a_step_that_fails_offline_is_tried_with_the_internet(tmp_path: Path) -> None:
    good, bad = [sys.executable, "-c", "open('ok', 'w')"], [sys.executable, "-c", "raise SystemExit('no such package')"]
    copies._run_steps([(bad, good)], tmp_path)
    assert (tmp_path / "ok").is_file()
    with pytest.raises(copies.CopyError, match="no such package"):
        copies._run_steps([(bad, None)], tmp_path)


def test_is_running_sees_a_listening_port() -> None:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
        assert not copies.is_running(port)
        s.listen()
        assert copies.is_running(port)
