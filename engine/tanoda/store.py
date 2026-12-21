"""Learner data: a local SQLite database in the user-data folder, never in the repository.

Plain SQL, no ORM, so the queries can be read as course material. The
event log is the basis of comprehension measurement (ADR 0011).
"""

from __future__ import annotations

import json
import sqlite3
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
    id       INTEGER PRIMARY KEY,
    ts       TEXT NOT NULL,
    chapter  TEXT NOT NULL,
    item     TEXT NOT NULL,      -- id of the section, example, exercise or check
    kind     TEXT NOT NULL,      -- answer, check, run, flag, hint, reveal, visit
    payload  TEXT NOT NULL       -- JSON
);
CREATE INDEX IF NOT EXISTS events_by_item ON events (chapter, item, kind);
CREATE TABLE IF NOT EXISTS code (
    chapter  TEXT NOT NULL,
    item     TEXT NOT NULL,
    ts       TEXT NOT NULL,
    source   TEXT NOT NULL,
    PRIMARY KEY (chapter, item)
);
CREATE TABLE IF NOT EXISTS position (
    chapter  TEXT PRIMARY KEY,
    ts       TEXT NOT NULL,
    anchor   TEXT NOT NULL
);
"""

KINDS = frozenset({"answer", "check", "run", "flag", "unflag", "hint", "reveal", "visit"})


def _now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


class Store:
    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        with closing(self._connect()) as db, db:
            db.executescript(SCHEMA)

    def _connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(self.path)
        db.row_factory = sqlite3.Row
        return db

    def add_event(self, chapter: str, item: str, kind: str, payload: dict[str, Any]) -> None:
        if kind not in KINDS:
            raise ValueError(f"unknown event kind {kind!r}")
        with closing(self._connect()) as db, db:
            db.execute(
                "INSERT INTO events (ts, chapter, item, kind, payload) VALUES (?, ?, ?, ?, ?)",
                (_now(), chapter, item, kind, json.dumps(payload, ensure_ascii=False)),
            )

    def progress(self, chapter: str) -> dict[str, Any]:
        """Latest state per item: answers and check results, open flags, saved code."""
        with closing(self._connect()) as db:
            rows = db.execute(
                "SELECT item, kind, payload, ts FROM events WHERE chapter = ? ORDER BY id", (chapter,)
            ).fetchall()
            code = db.execute("SELECT item, source FROM code WHERE chapter = ?", (chapter,)).fetchall()
            pos = db.execute("SELECT anchor FROM position WHERE chapter = ?", (chapter,)).fetchone()
        items: dict[str, dict[str, Any]] = {}
        flags: set[str] = set()
        for r in rows:
            entry = items.setdefault(r["item"], {"attempts": 0})
            data = json.loads(r["payload"])
            if r["kind"] in ("answer", "check"):
                entry["attempts"] += 1
                entry["last"] = {"kind": r["kind"], "ts": r["ts"], **data}
                if data.get("correct") or data.get("passed"):
                    entry["solved"] = True
            elif r["kind"] == "hint":
                entry["hints"] = max(entry.get("hints", 0), int(data.get("level", 1)))
            elif r["kind"] == "reveal":
                entry["revealed"] = True
            elif r["kind"] == "flag":
                flags.add(r["item"])
            elif r["kind"] == "unflag":
                flags.discard(r["item"])
        return {
            "items": items,
            "flags": sorted(flags),
            "code": {r["item"]: r["source"] for r in code},
            "position": pos["anchor"] if pos else None,
        }

    def save_code(self, chapter: str, item: str, source: str) -> None:
        with closing(self._connect()) as db, db:
            db.execute(
                "INSERT INTO code (chapter, item, ts, source) VALUES (?, ?, ?, ?) "
                "ON CONFLICT (chapter, item) DO UPDATE SET ts = excluded.ts, source = excluded.source",
                (chapter, item, _now(), source),
            )

    def save_position(self, chapter: str, anchor: str) -> None:
        with closing(self._connect()) as db, db:
            db.execute(
                "INSERT INTO position (chapter, ts, anchor) VALUES (?, ?, ?) "
                "ON CONFLICT (chapter) DO UPDATE SET ts = excluded.ts, anchor = excluded.anchor",
                (chapter, _now(), anchor),
            )

    def summary(self) -> dict[str, Any]:
        with closing(self._connect()) as db:
            rows = db.execute(
                "SELECT chapter, COUNT(DISTINCT item) AS items, MAX(ts) AS last FROM events GROUP BY chapter"
            ).fetchall()
            pos = db.execute("SELECT chapter, anchor, ts FROM position ORDER BY ts DESC LIMIT 1").fetchone()
        return {
            "chapters": {r["chapter"]: {"items": r["items"], "last": r["last"]} for r in rows},
            "last_position": dict(pos) if pos else None,
        }
