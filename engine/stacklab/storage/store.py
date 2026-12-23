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

DB_NAME = "learner.sqlite"  # one in each profile folder (stacklab.storage.profiles)
LEGACY_DB_NAME = "tanoda.sqlite"  # the single learner's database until v0.3.0
TABLES = ("events", "code", "position", "feedback", "notes")

SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
    id       INTEGER PRIMARY KEY,
    ts       TEXT NOT NULL,
    chapter  TEXT NOT NULL,
    item     TEXT NOT NULL,      -- id of the section, example, exercise or check
    kind     TEXT NOT NULL,      -- answer, check, run, flag, hint, reveal, visit, start (of a situation)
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
-- The learner's own assessment of a section (ADR 0014): clarity, difficulty,
-- what got in the way, a note. Every save is a new row, so the history stays;
-- the latest row of a section is its current assessment. content_hash is the
-- chapter version the learner read, so a later edit shows the feedback as older.
CREATE TABLE IF NOT EXISTS feedback (
    id           INTEGER PRIMARY KEY,
    ts           TEXT NOT NULL,
    chapter      TEXT NOT NULL,
    section      TEXT NOT NULL,   -- anchor of the section, or "fejezet" for the whole chapter
    title        TEXT NOT NULL,
    content_hash TEXT NOT NULL,
    clarity      TEXT,            -- clear, partly, unclear
    difficulty   TEXT,            -- easy, right, hard
    problems     TEXT NOT NULL,   -- JSON list, see PROBLEMS
    note         TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS feedback_by_section ON feedback (chapter, section, id);
-- The learner's notes and highlights (ADR 0023). quote is the marked text as the
-- reader showed it, nth tells which of its occurrences in the section it is.
-- A quote without text is a highlight; a text without quote belongs to the section.
CREATE TABLE IF NOT EXISTS notes (
    id       INTEGER PRIMARY KEY,
    created  TEXT NOT NULL,
    updated  TEXT NOT NULL,
    chapter  TEXT NOT NULL,
    section  TEXT NOT NULL,       -- anchor of the section
    title    TEXT NOT NULL,       -- its heading when the note was made
    quote    TEXT NOT NULL,
    nth      INTEGER NOT NULL,
    text     TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS notes_by_chapter ON notes (chapter, id);
"""

KINDS = frozenset(
    {
        "answer",
        "check",
        "run",
        "flag",
        "unflag",
        "hint",
        "reveal",
        "visit",
        "pretest",
        "posttest",
        "skip",
        "start",
        "review",
        "lesson",
        "trial",
        "rebuild",
    }
)
RESETS = ("item", "chapter", "knowledge", "everything")

CLARITY = {"clear": "érthető", "partly": "részben érthető", "unclear": "nem érthető"}
DIFFICULTY = {"easy": "könnyű", "right": "megfelelő", "hard": "nehéz"}
PROBLEMS = {
    "prerequisite": "hiányzó előismeret",
    "too-fast": "túl gyors vagy túl tömör",
    "examples": "kevés vagy nem elég világos példa",
    "task": "nem volt egyértelmű, mit kell csinálni",
    "app": "az alkalmazás használata",
    "suspect-error": "hibát gyanítok a szövegben",
}
NOTE_MAX = 4000
QUOTE_MAX = 1000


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
            if r["kind"] in ("pretest", "posttest", "skip", "review", "lesson", "trial", "rebuild"):
                continue  # test and review answers stay out of the reader, so the post-test is not answered in advance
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

    def events(self, chapter: str) -> list[sqlite3.Row]:
        """The chapter's events in the order they happened."""
        with closing(self._connect()) as db:
            return db.execute(
                "SELECT item, kind, payload, ts FROM events WHERE chapter = ? ORDER BY id", (chapter,)
            ).fetchall()

    def events_like(self, prefix: str) -> list[sqlite3.Row]:
        """The events of every item whose id starts with ``prefix``, across chapters, in the order they happened."""
        with closing(self._connect()) as db:
            return db.execute(
                "SELECT chapter, item, kind, payload, ts FROM events WHERE substr(item, 1, ?) = ? ORDER BY id",
                (len(prefix), prefix),
            ).fetchall()

    def save_code(self, chapter: str, item: str, source: str) -> None:
        with closing(self._connect()) as db, db:
            db.execute(
                "INSERT INTO code (chapter, item, ts, source) VALUES (?, ?, ?, ?) "
                "ON CONFLICT (chapter, item) DO UPDATE SET ts = excluded.ts, source = excluded.source",
                (chapter, item, _now(), source),
            )

    def saved(self, chapter: str, item: str) -> tuple[str, str] | None:
        """The saved code of an item and when it was saved."""
        with closing(self._connect()) as db:
            row = db.execute("SELECT source, ts FROM code WHERE chapter = ? AND item = ?", (chapter, item)).fetchone()
        return (row["source"], row["ts"]) if row else None

    def save_position(self, chapter: str, anchor: str) -> None:
        with closing(self._connect()) as db, db:
            db.execute(
                "INSERT INTO position (chapter, ts, anchor) VALUES (?, ?, ?) "
                "ON CONFLICT (chapter) DO UPDATE SET ts = excluded.ts, anchor = excluded.anchor",
                (chapter, _now(), anchor),
            )

    def save_feedback(
        self,
        chapter: str,
        section: str,
        title: str,
        content_hash: str,
        clarity: str | None,
        difficulty: str | None,
        problems: list[str],
        note: str,
    ) -> dict[str, Any]:
        if clarity is not None and clarity not in CLARITY:
            raise ValueError(f"unknown clarity {clarity!r}")
        if difficulty is not None and difficulty not in DIFFICULTY:
            raise ValueError(f"unknown difficulty {difficulty!r}")
        unknown = [p for p in problems if p not in PROBLEMS]
        if unknown:
            raise ValueError(f"unknown problem {unknown[0]!r}")
        note = note.strip()
        if len(note) > NOTE_MAX:
            raise ValueError(f"the note is longer than {NOTE_MAX} characters")
        if clarity is None and difficulty is None and not problems and not note:
            raise ValueError("empty feedback")
        row = {
            "ts": _now(),
            "chapter": chapter,
            "section": section,
            "title": title,
            "content_hash": content_hash,
            "clarity": clarity,
            "difficulty": difficulty,
            "problems": sorted(set(problems), key=list(PROBLEMS).index),
            "note": note,
        }
        with closing(self._connect()) as db, db:
            db.execute(
                "INSERT INTO feedback (ts, chapter, section, title, content_hash, clarity, difficulty, problems, note) "
                "VALUES (:ts, :chapter, :section, :title, :content_hash, :clarity, :difficulty, :problems, :note)",
                {**row, "problems": json.dumps(row["problems"])},
            )
        return row

    def feedback(self, chapter: str | None = None) -> list[dict[str, Any]]:
        """The latest assessment of each section (of one chapter, or of all), oldest first."""
        with closing(self._connect()) as db:
            rows = db.execute(
                """
                SELECT f.*,
                       (SELECT COUNT(*) FROM feedback g
                         WHERE g.chapter = f.chapter AND g.section = f.section) AS saves
                  FROM feedback f
                 WHERE f.id = (SELECT MAX(id) FROM feedback g
                                WHERE g.chapter = f.chapter AND g.section = f.section)
                   AND (:chapter IS NULL OR f.chapter = :chapter)
                 ORDER BY f.id
                """,
                {"chapter": chapter},
            ).fetchall()
        out = []
        for r in rows:
            d = dict(r)
            d.pop("id")
            d["problems"] = json.loads(d["problems"])
            out.append(d)
        return out

    def add_note(self, chapter: str, section: str, title: str, quote: str, nth: int, text: str) -> dict[str, Any]:
        quote, text = quote.strip(), text.strip()
        if not quote and not text:
            raise ValueError("empty note")
        if len(quote) > QUOTE_MAX or len(text) > NOTE_MAX:
            raise ValueError("the note is too long")
        with closing(self._connect()) as db, db:
            row = db.execute(
                "INSERT INTO notes (created, updated, chapter, section, title, quote, nth, text) "
                "VALUES (:now, :now, :chapter, :section, :title, :quote, :nth, :text) RETURNING *",
                {
                    "now": _now(),
                    "chapter": chapter,
                    "section": section,
                    "title": title,
                    "quote": quote,
                    "nth": nth,
                    "text": text,
                },
            ).fetchone()
        return dict(row)

    def edit_note(self, note: int, text: str) -> dict[str, Any] | None:
        """New text for a note. A note that has neither text nor quote left must be deleted instead."""
        text = text.strip()
        if len(text) > NOTE_MAX:
            raise ValueError("the note is too long")
        with closing(self._connect()) as db, db:
            old = db.execute("SELECT quote FROM notes WHERE id = ?", (note,)).fetchone()
            if old is None:
                return None
            if not text and not old["quote"]:
                raise ValueError("empty note")
            row = db.execute(
                "UPDATE notes SET text = ?, updated = ? WHERE id = ? RETURNING *", (text, _now(), note)
            ).fetchone()
        return dict(row)

    def delete_note(self, note: int) -> bool:
        with closing(self._connect()) as db, db:
            return db.execute("DELETE FROM notes WHERE id = ?", (note,)).rowcount == 1

    def notes(self, chapter: str | None = None) -> list[dict[str, Any]]:
        """The notes of one chapter, or all of them, in the order they were made."""
        with closing(self._connect()) as db:
            rows = db.execute(
                "SELECT * FROM notes WHERE :chapter IS NULL OR chapter = :chapter ORDER BY id", {"chapter": chapter}
            ).fetchall()
        return [dict(r) for r in rows]

    def reset(self, scope: str, chapter: str | None = None, items: list[str] | None = None) -> dict[str, int]:
        """Forget what the scope covers. The caller makes the backup first.

        - ``item``: the events and the code of the given exercise in a chapter;
        - ``chapter``: the events, the code and the position in a chapter;
        - ``knowledge``: every event, so nothing is known about what the learner knows; code and position stay;
        - ``everything``: all of it.

        The learner's own assessments say something about the material, not
        about their knowledge, and the notes are their own writing, so only
        ``everything`` removes them.
        """
        if scope not in RESETS:
            raise ValueError(f"unknown reset {scope!r}")
        if scope in ("item", "chapter") and not chapter:
            raise ValueError("name the chapter")
        if scope == "item" and not items:
            raise ValueError("name the exercise")
        tables = {"item": ("events", "code"), "chapter": ("events", "code", "position"), "knowledge": ("events",)}
        where, rows = "", [()]  # type: tuple[str, list[tuple[str, ...]]]
        if scope == "item":
            where, rows = " WHERE chapter = ? AND item = ?", [(str(chapter), i) for i in items or []]
        elif scope == "chapter":
            where, rows = " WHERE chapter = ?", [(str(chapter),)]
        removed = {}
        with closing(self._connect()) as db, db:
            for table in tables.get(scope, TABLES):
                sql = f"DELETE FROM {table}{where}"  # noqa: S608 - fixed names
                removed[table] = sum(db.execute(sql, args).rowcount for args in rows)
        return removed

    def summary(self) -> dict[str, Any]:
        with closing(self._connect()) as db:
            rows = db.execute(
                "SELECT chapter, COUNT(DISTINCT item) AS items, MAX(ts) AS last FROM events "
                "WHERE kind NOT IN ('visit', 'skip', 'start') GROUP BY chapter"
            ).fetchall()
            pos = db.execute("SELECT chapter, anchor, ts FROM position ORDER BY ts DESC LIMIT 1").fetchone()
            projects = db.execute("SELECT chapter, item, ts FROM code WHERE item LIKE 'project-%'").fetchall()
        return {
            "chapters": {r["chapter"]: {"items": r["items"], "last": r["last"]} for r in rows},
            "last_position": dict(pos) if pos else None,
            "projects": [dict(r) for r in projects],
        }
