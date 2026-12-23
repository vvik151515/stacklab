"""Backups of the learner database: progress, saved code and the learner's own assessments.

A backup is a consistent copy made with SQLite's online backup API, so it can
be taken while the app runs. Backups live next to the database, in the
user-data folder, never in the repository. Restoring and
resetting first back up the current state, so both can be undone.
"""

from __future__ import annotations

import hashlib
import re
import sqlite3
from contextlib import closing
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

BACKUP_DIR = "backups"
KEEP = 20
REQUIRED_TABLES = ("events", "code", "position")
COUNTED = ("events", "code", "feedback")
# "tanoda-" backups were made before the rename (ADR 0015) and stay restorable.
NAME = re.compile(
    r"^(?:stacklab|tanoda)-(\d{4}-\d{2}-\d{2}T\d{2}-\d{2}-\d{2}Z)-(manual|auto|before-restore|before-reset)(?:-(\d+))?\.sqlite$"
)


class BackupError(ValueError):
    pass


def folder(db: Path) -> Path:
    return db.parent / BACKUP_DIR


def copy_database(src: Path, dest: Path) -> None:
    """A consistent copy, also while the source is in use (SQLite's online backup API)."""
    with closing(sqlite3.connect(src)) as a, closing(sqlite3.connect(dest)) as b:
        a.backup(b)


def _counts(path: Path) -> dict[str, int]:
    with closing(sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)) as db:
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
        return {t: db.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in COUNTED if t in tables}  # noqa: S608 - fixed names


def _describe(path: Path) -> dict[str, Any]:
    m = NAME.match(path.name)
    stamp, reason = (m.group(1), m.group(2)) if m else ("", "?")
    return {
        "name": path.name,
        "created": f"{stamp[:10]}T{stamp[11:19].replace('-', ':')}Z",
        "reason": reason,
        "size": path.stat().st_size,
        "counts": _counts(path),
    }


def create(db: Path, reason: str = "manual") -> dict[str, Any]:
    if reason not in ("manual", "auto", "before-restore", "before-reset"):
        raise BackupError(f"unknown reason {reason!r}")
    if not db.is_file():
        raise BackupError("még nincsenek tanulói adatok")
    out = folder(db)
    out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(UTC).strftime("%Y-%m-%dT%H-%M-%SZ")
    dest = out / f"stacklab-{stamp}-{reason}.sqlite"
    n = 1
    while dest.exists():  # two backups within the same second
        n += 1
        dest = out / f"stacklab-{stamp}-{reason}-{n}.sqlite"
    copy_database(db, dest)
    prune(db)
    info = _describe(dest)
    info["sha256"] = hashlib.sha256(dest.read_bytes()).hexdigest()
    return info


def _age(path: Path) -> tuple[str, int]:
    """Sort key: the time in the name, whichever prefix it has."""
    m = NAME.match(path.name)
    return (m.group(1), int(m.group(3) or 1)) if m else ("", 0)


def list_backups(db: Path) -> list[dict[str, Any]]:
    """Newest first."""
    d = folder(db)
    if not d.is_dir():
        return []
    return [_describe(p) for p in sorted((p for p in d.iterdir() if NAME.match(p.name)), key=_age, reverse=True)]


def prune(db: Path, keep: int = KEEP) -> list[str]:
    """Delete the oldest backups beyond ``keep``; a backup made before a restore is never deleted."""
    d = folder(db)
    found = [p for p in d.iterdir() if NAME.match(p.name)] if d.is_dir() else []
    old = sorted((p for p in found if "-before-restore" not in p.name), key=_age)
    gone = old[: max(0, len(old) - keep)]
    for p in gone:
        p.unlink()
    return [p.name for p in gone]


def _check(path: Path) -> None:
    try:
        with closing(sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)) as db:
            if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                raise BackupError(f"{path.name} sérült")
            tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    except sqlite3.DatabaseError as exc:
        raise BackupError(f"{path.name} nem tanulói adatbázis: {exc}") from exc
    missing = [t for t in REQUIRED_TABLES if t not in tables]
    if missing:
        raise BackupError(f"{path.name} nem tanulói adatbázis (hiányzik belőle: {', '.join(missing)})")


def restore(db: Path, name: str) -> dict[str, Any]:
    """Replace the learner database with a backup, after backing up the current state."""
    if not NAME.match(name):
        raise BackupError(f"ez nem egy mentés neve: {name!r}")
    src = folder(db) / name
    if not src.is_file():
        raise BackupError(f"nincs ilyen nevű mentés: {name}")
    _check(src)
    before = create(db, "before-restore") if db.is_file() else None
    copy_database(src, db)
    return {"restored": name, "counts": _counts(db), "before": before["name"] if before else None}


def auto(db: Path, every: timedelta = timedelta(hours=20)) -> dict[str, Any] | None:
    """A backup at start-up, when the database has data and the last backup is older than ``every``."""
    if not db.is_file() or not any(_counts(db).values()):
        return None
    latest = list_backups(db)
    if latest:
        last = datetime.strptime(latest[0]["created"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
        if datetime.now(UTC) - last < every:
            return None
    return create(db, "auto")
