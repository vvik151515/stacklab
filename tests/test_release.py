"""The download of a release: complete, startable, and one version everywhere."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tomllib
import zipfile
from pathlib import Path

import pytest

from stacklab import __version__, release

ROOT = Path(__file__).resolve().parents[1]


def _git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    for path in ("StackLab.cmd", "web/src/main.tsx", "content/registry.yaml", "engine/stacklab/__init__.py"):
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(path, encoding="utf-8")
        os.utime(root / path, (1000, 1000))
    (root / ".gitignore").write_text("web/dist/\nsecret.txt\n", encoding="utf-8")
    (root / "secret.txt").write_text("not for others", encoding="utf-8")
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "stacklab-test")
    _git(root, "config", "user.name", "test")
    _git(root, "add", ".")
    _git(root, "commit", "-qm", "all")
    return root


def _build(repo: Path) -> None:
    (repo / "web" / "dist" / "assets").mkdir(parents=True)
    (repo / "web" / "dist" / "index.html").write_text("page", encoding="utf-8")
    (repo / "web" / "dist" / "assets" / "a.js").write_text("part", encoding="utf-8")
    (repo / "web" / "dist" / "licenses.md").write_text("licences", encoding="utf-8")


def test_the_download_holds_the_committed_files_and_the_page(repo: Path, tmp_path: Path) -> None:
    _build(repo)
    made = release.package(repo, tmp_path / "out")
    assert made.name == f"StackLab-{__version__}.zip"
    with zipfile.ZipFile(made) as z:
        names = {n.removeprefix(f"StackLab-{__version__}/") for n in z.namelist()}
        times = {i.date_time for i in z.infolist()}
    assert names == {
        ".gitignore",
        "StackLab.cmd",
        "content/registry.yaml",
        "engine/stacklab/__init__.py",
        "web/src/main.tsx",
        "web/dist/index.html",
        "web/dist/assets/a.js",
        "web/dist/licenses.md",
    }
    assert len(times) == 1  # otherwise the first start would build the page again


def test_no_download_without_a_page_or_with_uncommitted_changes(repo: Path, tmp_path: Path) -> None:
    with pytest.raises(release.NotReady, match="page is missing"):
        release.package(repo, tmp_path)
    _build(repo)
    (repo / "StackLab.cmd").write_text("changed", encoding="utf-8")
    with pytest.raises(release.NotReady, match="not committed"):
        release.package(repo, tmp_path)


def test_no_download_without_the_licences_of_the_fonts_and_packages(repo: Path, tmp_path: Path) -> None:
    _build(repo)
    (repo / "web" / "dist" / "licenses.md").unlink()
    with pytest.raises(release.NotReady, match=r"licenses\.md"):
        release.package(repo, tmp_path)


def test_the_program_starts_from_a_folder_without_git(tmp_path: Path) -> None:
    """Only the parts the start needs are copied; Git cannot tell where the project is."""
    env = {**os.environ, "GIT_CEILING_DIRECTORIES": str(tmp_path), "PYTHONPATH": str(ROOT / "engine")}
    out = subprocess.run(
        [sys.executable, "-m", "stacklab", "registry", "check"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert out.returncode == 0, out.stdout + out.stderr


def test_every_part_carries_the_same_version() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
    web = json.loads((ROOT / "web" / "package.json").read_text(encoding="utf-8"))["version"]
    lock = json.loads((ROOT / "web" / "package-lock.json").read_text(encoding="utf-8"))["version"]
    python_lock = re.search(r'name = "stacklab"\nversion = "([^"]+)"', (ROOT / "uv.lock").read_text(encoding="utf-8"))
    assert python_lock
    assert {project, web, lock, python_lock[1]} == {__version__}
