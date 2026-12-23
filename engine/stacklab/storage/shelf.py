"""The offline shelf: the official Python documentation on this computer (ADR 0027).

The learner asks for it once, on the profile page or with ``stacklab docs
download``; nothing is fetched otherwise. The archive comes from
docs.python.org and is kept, without the pictures made for social media, as a
single file in the user-data folder:

    <userdata>/shelf/python-3.12.zip

The pages are read straight from that file, so no path of the archive ever
reaches the disk. The licence (PSF) allows the copy; its text is part of it.
"""

from __future__ import annotations

import re
import threading
import urllib.error
import urllib.request
import zipfile
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

DOCS = "3.12"  # the version the chapters quote
HOST = "docs.python.org"
SOURCE = f"https://{HOST}/{DOCS}/"
ARCHIVE = f"{SOURCE}archives/python-{DOCS}-docs-html.zip"
PAGES = f"/dokumentacio/python-{DOCS}/"  # where the app shows them
MAX_DOWNLOAD = 200 * 1024 * 1024
MAX_UNPACKED = 500 * 1024 * 1024
SKIPPED = ("_images/social_previews/", "_sources/")
CHUNK = 256 * 1024
FIRST_SCRIPT = "_static/documentation_options.js"  # every page loads it before the others
# The pages are isolated from the app, so they get no localStorage, and their search stops without one.
# This one lives only as long as the page.
MEMORY_STORAGE = b"""try { localStorage; } catch {
  const kept = new Map();
  Object.defineProperty(window, "localStorage", { value: {
    getItem: (k) => kept.get(k) ?? null, setItem: (k, v) => { kept.set(k, String(v)); },
    removeItem: (k) => { kept.delete(k); },
  } });
}
"""
REQUIRED = ("index.html", "license.html", "library/stdtypes.html", FIRST_SCRIPT)
# named here, because Windows may know .js under another type, and then the browser refuses it
TYPES = {
    ".html": "text/html; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
    ".png": "image/png",
    ".svg": "image/svg+xml",
}


class ShelfError(RuntimeError):
    """What the learner can read about a failed download."""


class Shelf:
    def __init__(self, userdata: Path) -> None:
        self.file = userdata / "shelf" / f"python-{DOCS}.zip"
        self._lock = threading.Lock()
        self._busy = False
        self._done = self._total = 0
        self._error = ""

    @property
    def installed(self) -> bool:
        return self.file.is_file()

    def status(self) -> dict[str, Any]:
        return {
            "installed": self.installed,
            "version": self._version() if self.installed else None,
            "size": self.file.stat().st_size if self.installed else 0,
            "pages": PAGES,
            "busy": self._busy,
            "done": self._done,
            "total": self._total,
            "error": self._error,
        }

    def _version(self) -> str:
        page = self.page(FIRST_SCRIPT)
        found = re.search(r"VERSION:\s*['\"]([\d.]+)", page[0].decode("utf-8", errors="replace")) if page else None
        return found[1] if found else DOCS

    def page(self, name: str) -> tuple[bytes, str] | None:
        """A page of the copy and its type, or ``None``."""
        kind = TYPES.get(Path(name).suffix.lower())
        if kind is None or not self.installed:
            return None
        with zipfile.ZipFile(self.file) as archive:
            try:
                body = archive.read(name)
            except KeyError:
                return None
        return (MEMORY_STORAGE + body if name == FIRST_SCRIPT else body), kind

    def remove(self) -> None:
        with self._lock:
            if self._busy:
                raise ShelfError("Most éppen letöltés fut, várd meg a végét.")
            self.file.unlink(missing_ok=True)

    # --- the download ---------------------------------------------------------------

    def start(self) -> bool:
        """Download in the background; ``False`` if a download is already running."""
        if not self._begin():
            return False
        threading.Thread(target=self._finish, name="shelf", daemon=True).start()
        return True

    def download(self) -> None:
        """Download and wait for the end (the command line)."""
        if self._begin():
            self._finish()
        if self._error:
            raise ShelfError(self._error)

    def _begin(self) -> bool:
        with self._lock:
            if self._busy:
                return False
            self._busy, self._error, self._done, self._total = True, "", 0, 0
            return True

    def _finish(self) -> None:
        raw, slim = self.file.with_suffix(".download"), self.file.with_suffix(".new")
        try:
            self.file.parent.mkdir(parents=True, exist_ok=True)
            self._fetch(raw)
            repack(raw, slim)
            slim.replace(self.file)
        except ShelfError as exc:
            self._error = str(exc)
        except (urllib.error.URLError, TimeoutError):
            self._error = f"A {HOST} nem érhető el. Ellenőrizd az internetkapcsolatot, és próbáld újra."
        except OSError as exc:
            self._error = f"A letöltés megszakadt: {exc}"
        finally:
            for leftover in (raw, slim):
                leftover.unlink(missing_ok=True)
            self._busy = False

    def _fetch(self, target: Path) -> None:
        request = urllib.request.Request(ARCHIVE, headers={"User-Agent": "StackLab"})  # noqa: S310 - fixed https address
        with urllib.request.urlopen(request, timeout=30) as answer, target.open("wb") as out:  # noqa: S310
            end = urlsplit(answer.geturl())
            if (end.scheme, end.hostname) != ("https", HOST):
                raise ShelfError(f"A letöltés másik címre vezetett ({end.hostname}), ezért leállt.")
            self._total = int(answer.headers.get("Content-Length") or 0)
            while block := answer.read(CHUNK):
                self._done += len(block)
                if self._done > MAX_DOWNLOAD:
                    raise ShelfError("A letöltött fájl a vártnál sokkal nagyobb, ezért a letöltés leállt.")
                out.write(block)
        if self._total and self._done != self._total:
            raise ShelfError("A letöltés félbeszakadt. Próbáld újra.")


def repack(raw: Path, target: Path) -> None:
    """The archive without its outer folder, the pictures for social media and the page sources."""
    try:
        with zipfile.ZipFile(raw) as old, zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as new:
            files = [i for i in old.infolist() if not i.is_dir()]
            if sum(i.file_size for i in files) > MAX_UNPACKED:
                raise ShelfError("A letöltött fájl tartalma a vártnál sokkal nagyobb.")
            for i in files:
                name = i.filename.partition("/")[2]
                if Path(name).suffix.lower() in TYPES and not name.startswith(SKIPPED):
                    new.writestr(name, old.read(i))
            missing = set(REQUIRED) - set(new.namelist())
    except zipfile.BadZipFile as exc:
        raise ShelfError("A letöltött fájl hibás. Próbáld újra.") from exc
    if missing:
        raise ShelfError(f"A letöltött fájl nem a várt dokumentáció: ez a fájl hiányzik belőle: {min(missing)}.")
