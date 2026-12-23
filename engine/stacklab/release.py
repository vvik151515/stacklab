"""The download of a release: the repository's files with the finished web page, in one zip.

Whoever only wants to learn needs neither Git nor Node.js for it: unpack it, and start ``StackLab.cmd``.
"""

from __future__ import annotations

import io
import subprocess
import tarfile
import time
import zipfile
from collections.abc import Iterator
from pathlib import Path

from stacklab import __version__
from stacklab.storage import copies


class NotReady(RuntimeError):
    pass


def _git(root: Path, *args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=root, capture_output=True, check=True).stdout


def package(root: Path, folder: Path) -> Path:
    """Write ``StackLab-<version>.zip`` from the last commit and the built page."""
    if _git(root, "status", "--porcelain", "--untracked-files=no").strip():
        raise NotReady("there are changes that are not committed; the download is made from a commit")
    if not copies.web_is_built(root):
        raise NotReady("the page is missing or older than its source; run: npm --prefix web run build")
    if not (root / "web" / "dist" / "licenses.md").is_file():
        raise NotReady("the page has no licenses.md, and its fonts and packages may only be passed on with it")
    # One time for every file: the page must not look older than its source after unpacking.
    y, mo, d, h, mi, sec = time.gmtime(int(_git(root, "show", "-s", "--format=%ct", "HEAD")))[:6]
    name = f"StackLab-{__version__}"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"{name}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as out:
        for path, data in _files(root):
            info = zipfile.ZipInfo(f"{name}/{path}", (y, mo, d, h, mi, sec))
            info.compress_type = zipfile.ZIP_DEFLATED
            out.writestr(info, data)
    return target


def _files(root: Path) -> Iterator[tuple[str, bytes]]:
    with tarfile.open(fileobj=io.BytesIO(_git(root, "archive", "--format=tar", "HEAD"))) as tracked:
        for member in tracked:
            if source := tracked.extractfile(member):  # None for a folder
                yield member.name, source.read()
    for p in sorted((root / "web" / "dist").rglob("*")):
        if p.is_file():
            yield p.relative_to(root).as_posix(), p.read_bytes()
