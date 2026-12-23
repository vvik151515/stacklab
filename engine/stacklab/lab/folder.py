"""Exercises in the learner's own folder (ADR 0029).

From chapter 12 on the learner works in an editor and a terminal, outside the
app. The app then looks at the result: it copies the folder the learner names,
and runs the chapter's checks on the copy, so the original never changes.

A check file defines ``check_*(folder)`` functions. Its samples are scripts
that fill a folder: ``<check>_ref.py`` the reference solution, ``_wrong_`` and
``_ok_`` the others. ``start/<name>.py`` builds the folder an exercise starts
from. The object they all get is ``Folder`` in ``_folder.py``.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import tempfile
from pathlib import Path
from typing import Any

from stacklab.lab import sandbox

HARNESS = (Path(__file__).parent / "_folder.py").read_text(encoding="utf-8")
SKIP = frozenset({".venv", "venv", "node_modules", "__pycache__", ".mypy_cache", ".pytest_cache", ".ruff_cache"})
MAX_FILES = 3000
MAX_BYTES = 50_000_000
GIT_CONFIG = """[user]
\tname = Minta Anna
\temail = anna@example.com
[init]
\tdefaultBranch = main
[core]
\tautocrlf = false
\tquotepath = false
\tpager = cat
[advice]
\tdetachedHead = false
"""


class FolderError(ValueError):
    """The folder the learner named cannot be used; the message is for the learner."""


def environment(home: Path) -> dict[str, str]:
    """Git with a made-up name and none of the owner's settings."""
    config = home / "gitconfig"
    if not config.is_file():
        config.write_text(GIT_CONFIG, encoding="utf-8")
    return {
        "GIT_CONFIG_GLOBAL": str(config),
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_CEILING_DIRECTORIES": str(home),
        "LC_ALL": "C.UTF-8",
        "HOME": str(home),
        "USERPROFILE": str(home),
        "PYTHONDONTWRITEBYTECODE": "1",
    }


def learner_path(text: str) -> Path:
    """The folder the learner typed or pasted, with or without quotation marks."""
    raw = text.strip().strip('"').strip()
    if not raw:
        raise FolderError("írd be a mappa teljes elérési útját")
    path = Path(raw)
    if not path.is_absolute():
        raise FolderError(f"teljes elérési út kell, meghajtóval együtt; ez relatív: {raw}")
    if path.parent == path:
        raise FolderError("egy teljes meghajtó nem projektmappa; add meg a mappát is")
    return path


def snapshot(source: Path, target: Path) -> None:
    """Copy a project folder. Too large a folder is refused: it is surely not the exercise."""
    if not source.exists():
        raise FolderError(f"nincs ilyen mappa: {source}")
    if not source.is_dir():
        raise FolderError(f"ez egy fájl, nem mappa: {source}")
    count = size = 0
    for root, dirs, names in os.walk(source):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in names:
            count += 1
            size += os.lstat(os.path.join(root, name)).st_size
            if count > MAX_FILES or size > MAX_BYTES:
                raise FolderError("ez a mappa túl nagy egy gyakorló projekthez; biztosan ezt akartad megadni?")
    shutil.copytree(source, target, symlinks=True, ignore=lambda _, names: SKIP.intersection(names))


def mark(project: Path, copy: Path) -> str:
    """The same for the same content in the same place, so a work handed in twice is recognised. Of Git's own files
    only the list of commits counts: the others change when somebody just looks."""
    h = hashlib.sha256(os.path.normcase(os.path.abspath(project)).encode())
    for file in sorted(f for f in copy.rglob("*") if f.is_file()):
        name = file.relative_to(copy)
        if ".git" not in name.parts or name.parts[-3:] == (".git", "logs", "HEAD"):
            data = file.read_bytes()
            h.update(f"\0{name.as_posix()}\0{len(data)}\0".encode() + data)
    return h.hexdigest()


def _run(mode: str, script: str, folder: Path, timeout: float) -> sandbox.RunResult:
    with tempfile.TemporaryDirectory(prefix="stacklab-home-") as home:
        return sandbox.run_files(
            {"harness.py": HARNESS, "script.py": script},
            "harness.py",
            timeout,
            args=(mode, str(folder)),
            env=environment(Path(home)),
        )


def build(script: str, folder: Path, timeout: float = 30.0) -> None:
    """Run a build script on ``folder``. A script that fails is a mistake in the chapter."""
    folder.mkdir(parents=True, exist_ok=True)
    done = _run("build", script, folder, timeout)
    if done.exit_code != 0:
        last = done.stderr.strip().splitlines()[-1:] or [f"exit code {done.exit_code}"]
        raise RuntimeError(f"the build script failed: {last[0]}")


def create_start(script: str, text: str) -> Path:
    """Make the starting folder where the learner asked for it. Nothing that exists is written over."""
    path = learner_path(text)
    if path.exists() and (not path.is_dir() or any(path.iterdir())):
        raise FolderError(f"ez a mappa már létezik, és nem üres: {path}. Adj meg egy új nevet")
    if not path.parent.is_dir():
        raise FolderError(f"a szülőmappa nem létezik: {path.parent}")
    with tempfile.TemporaryDirectory(prefix="stacklab-start-") as tmp:
        ready = Path(tmp) / "start"
        build(script, ready)
        shutil.copytree(ready, path, dirs_exist_ok=True)
    return path


def run_checks(check_source: str, folder: Path, timeout: float = 60.0) -> dict[str, Any]:
    """The checks of ``check_source`` on a copy of ``folder``; the result has the form of ``checks.run_checks``."""

    def refuse(kind: str, message: str) -> dict[str, Any]:
        error = {"type": kind, "message": message, "line": None}
        return {"loaded": False, "load_error": error, "checks": [], "stdout": "", "passed": False}

    with tempfile.TemporaryDirectory(prefix="stacklab-folder-", ignore_cleanup_errors=True) as tmp:
        copy = Path(tmp) / "projekt"
        try:
            snapshot(folder, copy)
        except FolderError as exc:
            return refuse("a mappa nem ellenőrizhető", str(exc))
        except OSError as exc:
            return refuse("a mappa nem olvasható", str(exc))
        work = mark(folder, copy)
        done = _run("check", check_source, copy, timeout)
    if done.timed_out:
        return refuse("Timeout", f"az ellenőrzés {timeout:g} másodperc után leállt")
    try:
        result: dict[str, Any] = json.loads(done.stdout.strip().splitlines()[-1])
    except (json.JSONDecodeError, IndexError):
        return refuse("HarnessError", (done.stderr.strip().splitlines() or ["no result"])[-1])
    result["passed"] = bool(result["checks"]) and all(c["passed"] for c in result["checks"])
    result["work"] = work
    return result
