"""Learner profiles (ADR 0016): one folder per learner, with their own database and backups.

::

    <userdata>/profiles/<id>/profile.json     name, when it was made and last used
    <userdata>/profiles/<id>/learner.sqlite   progress, answers, code, position, feedback
    <userdata>/profiles/<id>/backups/         backups of that database
    <userdata>/profiles-deleted/<id>/         deleted profiles, until they are removed for good

The id is random and has nothing to do with the name, so a name can hold any
character and can be changed. Profiles separate learners; they do not protect
one from another. Anyone who can use the computer account can read the files.

**Moving to another computer.** ``export`` writes one ``.stacklab`` file: a
ZIP with a manifest and the database. ``import_file`` never opens the received
database as it is. It copies the rows of the known tables into a new, empty
one, so nothing else in the file (a trigger, a view, an extra table) gets into
the program, and a file from an older version ends up with today's tables.
"""

from __future__ import annotations

import hashlib
import io
import json
import re
import secrets
import shutil
import sqlite3
import tempfile
import zipfile
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from stacklab import __version__
from stacklab.storage import backup
from stacklab.storage.store import DB_NAME, LEGACY_DB_NAME, TABLES, Store

ID = re.compile(r"^[0-9a-f]{12}$")
NAME_MAX = 40
FORMAT = 1
SUFFIX = ".stacklab"
MAX_IMPORT = 200 * 1024 * 1024  # bytes, packed and unpacked alike
FIRST_NAME = "Első tanuló"


class ProfileError(ValueError):
    pass


def _now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def clean_name(name: str) -> str:
    name = " ".join(name.split())
    if not name:
        raise ProfileError("a profilnak kell egy név")
    if len(name) > NAME_MAX:
        raise ProfileError(f"a név legfeljebb {NAME_MAX} karakter lehet")
    if not name.isprintable():
        raise ProfileError("a név csak látható karaktereket tartalmazhat")
    return name


class Profiles:
    def __init__(self, userdata: Path) -> None:
        self.userdata = userdata
        self.root = userdata / "profiles"
        self.trash = userdata / "profiles-deleted"
        self._stores: dict[str, Store] = {}

    # --- reading ---------------------------------------------------------------

    def _dir(self, pid: str) -> Path:
        if not ID.match(pid):
            raise ProfileError("nincs ilyen profil")
        return self.root / pid

    def exists(self, pid: str) -> bool:
        return bool(ID.match(pid)) and (self.root / pid / "profile.json").is_file()

    def db(self, pid: str) -> Path:
        return self._dir(pid) / DB_NAME

    def store(self, pid: str) -> Store:
        if not self.exists(pid):
            raise ProfileError("nincs ilyen profil")
        if pid not in self._stores:
            self._stores[pid] = Store(self.db(pid))
        return self._stores[pid]

    def get(self, pid: str) -> dict[str, Any]:
        if not self.exists(pid):
            raise ProfileError("nincs ilyen profil")
        info: dict[str, Any] = json.loads((self._dir(pid) / "profile.json").read_text(encoding="utf-8"))
        return info

    def all(self) -> list[dict[str, Any]]:
        """Last used first, each with a short summary of where its learner is."""
        out = []
        for d in self.root.iterdir() if self.root.is_dir() else []:
            if self.exists(d.name):
                out.append({**self.get(d.name), **self.store(d.name).summary()})
        return sorted(out, key=lambda p: (p["last_used"] or "", p["created"]), reverse=True)

    def _names(self) -> set[str]:
        return {self.get(d.name)["name"].casefold() for d in self.root.iterdir() if self.exists(d.name)}

    # --- changing --------------------------------------------------------------

    def _write(self, info: dict[str, Any]) -> None:
        path = self._dir(info["id"]) / "profile.json"
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        tmp.replace(path)

    def _new(self, name: str) -> dict[str, Any]:
        self.root.mkdir(parents=True, exist_ok=True)
        pid = secrets.token_hex(6)
        (self.root / pid).mkdir()
        return {"id": pid, "name": name, "created": _now(), "last_used": None}

    def create(self, name: str) -> dict[str, Any]:
        name = clean_name(name)
        if self.root.is_dir() and name.casefold() in self._names():
            raise ProfileError(f"már van „{name}” nevű profil")
        info = self._new(name)
        Store(self.root / info["id"] / DB_NAME)
        self._write(info)  # last: a profile exists once its description does
        return info

    def rename(self, pid: str, name: str) -> dict[str, Any]:
        info, name = self.get(pid), clean_name(name)
        if name.casefold() != info["name"].casefold() and name.casefold() in self._names():
            raise ProfileError(f"már van „{name}” nevű profil")
        info["name"] = name
        self._write(info)
        return info

    def open(self, pid: str) -> dict[str, Any]:
        """The learner chose this profile: remember it, and take the day's backup."""
        info = self.get(pid)
        info["last_used"] = _now()
        self._write(info)
        try:
            backup.auto(self.db(pid))
        except (backup.BackupError, OSError) as exc:
            print(f"StackLab: automatic backup skipped: {exc}")
        return info

    def delete(self, pid: str) -> dict[str, Any]:
        """Set the profile aside; ``undelete`` brings it back, ``purge`` removes it for good."""
        info = self.get(pid)
        self._stores.pop(pid, None)
        self.trash.mkdir(parents=True, exist_ok=True)
        shutil.move(str(self._dir(pid)), str(self.trash / pid))
        return info

    def deleted(self) -> list[dict[str, Any]]:
        out = []
        for d in self.trash.iterdir() if self.trash.is_dir() else []:
            if ID.match(d.name) and (d / "profile.json").is_file():
                out.append(json.loads((d / "profile.json").read_text(encoding="utf-8")))
        return sorted(out, key=lambda p: str(p["name"]).casefold())

    def _trashed(self, pid: str) -> Path:
        d = self.trash / pid
        if not ID.match(pid) or not (d / "profile.json").is_file():
            raise ProfileError("nincs ilyen törölt profil")
        return d

    def undelete(self, pid: str) -> dict[str, Any]:
        src = self._trashed(pid)
        self.root.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(self.root / pid))
        info = self.get(pid)
        others = {p["name"].casefold() for p in self.all() if p["id"] != pid}
        info["name"] = _free_name(info["name"], others)
        self._write(info)
        return info

    def purge(self, pid: str) -> None:
        shutil.rmtree(self._trashed(pid))

    # --- moving to another computer ----------------------------------------------

    def export(self, pid: str) -> bytes:
        info = self.get(pid)
        with tempfile.TemporaryDirectory(prefix="stacklab-export-") as tmp:
            copy = Path(tmp) / DB_NAME
            backup.copy_database(self.db(pid), copy)
            data = copy.read_bytes()
        manifest = {
            "format": FORMAT,
            "app": "StackLab",
            "version": __version__,
            "exported": _now(),
            "name": info["name"],
            "created": info["created"],
            "sha256": hashlib.sha256(data).hexdigest(),
        }
        out = io.BytesIO()
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2))
            z.writestr(DB_NAME, data)
        return out.getvalue()

    def import_file(self, blob: bytes, name: str | None = None) -> dict[str, Any]:
        """A new profile from an exported file, or from a plain database backup. Never replaces a profile."""
        manifest, data = _unpack(blob)
        found = _free_name(
            clean_name(name or manifest.get("name") or FIRST_NAME), self._names() if self.root.is_dir() else set()
        )
        info = self._new(found)
        target = self.root / info["id"]
        try:
            with tempfile.TemporaryDirectory(prefix="stacklab-import-") as tmp:
                src = Path(tmp) / "received.sqlite"
                src.write_bytes(data)
                counts = copy_rows(src, target / DB_NAME)
        except Exception:
            shutil.rmtree(target, ignore_errors=True)
            raise
        info["imported"] = {"at": _now(), "exported": manifest.get("exported")}
        self._write(info)
        return {**info, "counts": counts}

    # --- data from before profiles ------------------------------------------------

    def adopt_legacy(self) -> dict[str, Any] | None:
        """The single learner's data of v0.3.0 and earlier becomes the first profile. The old file stays."""
        old = self.userdata / LEGACY_DB_NAME
        if self.root.exists() or not old.is_file():
            return None
        info = self._new(FIRST_NAME)
        target = self.root / info["id"]
        try:
            copy_rows(old, target / DB_NAME)
            olds = backup.folder(old)
            if olds.is_dir():
                shutil.copytree(olds, target / backup.BACKUP_DIR)
        except Exception:
            shutil.rmtree(self.root)  # only this half-made profile is in it; the next start tries again
            raise
        info["adopted"] = _now()
        self._write(info)
        return info


def _free_name(name: str, taken: set[str]) -> str:
    n, candidate = 1, name
    while candidate.casefold() in taken:
        n += 1
        end = f" ({n})"
        candidate = name[: NAME_MAX - len(end)] + end
    return candidate


def _unpack(blob: bytes) -> tuple[dict[str, Any], bytes]:
    if len(blob) > MAX_IMPORT:
        raise ProfileError("a fájl túl nagy")
    if blob.startswith(b"SQLite format 3\x00"):
        return {}, blob  # a backup file, picked directly
    try:
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            sizes = {i.filename: i.file_size for i in z.infolist()}
            if set(sizes) != {"manifest.json", DB_NAME}:
                raise ProfileError("ez nem StackLab-profil")
            if sum(sizes.values()) > MAX_IMPORT:
                raise ProfileError("a fájl túl nagy")
            manifest = json.loads(z.read("manifest.json"))
            data = z.read(DB_NAME)
    except (zipfile.BadZipFile, json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ProfileError("ez nem StackLab-profil, vagy a fájl sérült") from exc
    if not isinstance(manifest, dict) or manifest.get("app") != "StackLab":
        raise ProfileError("ez nem StackLab-profil")
    if not isinstance(manifest.get("format"), int) or manifest["format"] > FORMAT:
        raise ProfileError("a profilt a StackLab újabb változata készítette; előbb frissítsd a programot")
    if hashlib.sha256(data).hexdigest() != manifest.get("sha256"):
        raise ProfileError("a fájl sérült: az ellenőrző összeg nem egyezik")
    return manifest, data


def copy_rows(src: Path, dest: Path) -> dict[str, int]:
    """Copy the rows of the known tables into a new database with the current schema."""
    Store(dest)
    counts: dict[str, int] = {}
    try:
        with (
            closing(sqlite3.connect(f"file:{src.as_posix()}?mode=ro", uri=True)) as a,
            closing(sqlite3.connect(dest)) as b,
            b,
        ):
            a.execute("PRAGMA trusted_schema = OFF")
            if a.execute("PRAGMA quick_check").fetchone()[0] != "ok":
                raise ProfileError("a fájl sérült")
            present = {r[0] for r in a.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
            if not set(backup.REQUIRED_TABLES) <= present:
                raise ProfileError("a fájlban nincsenek tanulói adatok")
            for table in TABLES:
                if table not in present:
                    continue  # made by an older version, before this table existed
                have = {r[1] for r in a.execute(f"PRAGMA table_info({table})")}
                cols = [r[1] for r in b.execute(f"PRAGMA table_info({table})") if r[1] in have]
                rows = a.execute(f"SELECT {', '.join(cols)} FROM {table}").fetchall()  # noqa: S608 - names from our schema
                marks = ", ".join("?" * len(cols))
                b.executemany(f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({marks})", rows)  # noqa: S608
                counts[table] = len(rows)
    except sqlite3.DatabaseError as exc:
        raise ProfileError(f"a fájl nem olvasható tanulói adatként ({exc})") from exc
    return counts
