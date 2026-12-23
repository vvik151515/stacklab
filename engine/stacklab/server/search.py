"""Full-text search in the chapters and in the learner's notes (ADR 0023).

SQLite's own full-text index (FTS5) does the work, in memory: nothing is
installed, stored or sent anywhere. Accents do not matter, and the beginning
of a word is enough, because Hungarian puts its endings at the end.

What the reader hides until it is asked for (hints, solutions, the check
questions, the output behind a prediction, the verdicts of a comparison) is not
searchable either, so a search never spoils an exercise.
"""

from __future__ import annotations

import re
import sqlite3
import threading
from collections.abc import Iterable
from dataclasses import astuple, dataclass
from typing import Any

from stacklab.core.validate import load_glossary
from stacklab.learning import assess
from stacklab.server.content import Library

LIMIT = 30
MARK = ("\x02", "\x03")  # around the words found, in Hit["snippet"]
HIDDEN = frozenset({"hint", "solution", "check", "prediction", "compare"})
TASKS = frozenset({"exercise", "exam", "project"})
STEM = 4  # letters: a shorter word is not cut
BLOCKS = frozenset({"paragraph", "heading", "list_item", "table_row", "table_cell"})

SCHEMA = """
CREATE VIRTUAL TABLE passages USING fts5(
    title, body, chapter UNINDEXED, anchor UNINDEXED, section UNINDEXED, kind UNINDEXED,
    tokenize = "unicode61 remove_diacritics 2"
)
"""


@dataclass(frozen=True)
class Passage:
    title: str
    body: str
    chapter: str
    anchor: str
    section: str  # the numbered section it is in
    kind: str


def _params(n: dict[str, Any]) -> dict[str, str]:
    return dict(n.get("attrs", {}).get("params", {}))


def _plain(n: dict[str, Any]) -> str:
    """The text of a node as the reader shows it, without what it hides."""
    kind = n["type"]
    if kind in ("text", "inline_code", "term"):
        return str(n.get("text") or "")
    if kind == "softbreak":
        return " "
    if kind == "code":
        p = _params(n)
        return "" if p.get("starter") or p.get("solves") or n["attrs"].get("lang") == "output" else str(n.get("text"))
    if kind == "directive" and n["attrs"]["name"] in HIDDEN:
        return ""
    text = "".join(_plain(c) for c in n.get("children", []))
    return text + "\n" if kind in BLOCKS else text


def passages(cid: str, body: dict[str, Any]) -> list[Passage]:
    """The chapter cut at every place the reader can jump to."""
    out: list[Passage] = []
    here = {"title": "", "anchor": "", "section": ""}
    flow: list[str] = []

    def add(title: str, text: str, anchor: str, kind: str) -> None:
        text = re.sub(r"[ \t]*\n\s*", "\n", text).strip() if kind != "example" else text.strip("\n")
        if text or title:
            out.append(Passage(title, text, cid, anchor, here["section"], kind))

    def close() -> None:
        if here["anchor"]:
            add(here["title"], "".join(flow), here["anchor"], "text")
        flow.clear()

    def walk(n: dict[str, Any]) -> None:
        kind, p = n["type"], _params(n)
        name = n["attrs"]["name"] if kind == "directive" else ""
        if kind == "heading" and n["attrs"]["level"] in (2, 3):
            close()
            text = _plain(n).strip()
            here.update(title=text, anchor=assess.slug(text))
            if n["attrs"]["level"] == 2:
                here["section"] = text
        elif kind == "code" and n["attrs"].get("lang") == "python" and p.get("id"):
            if not p.get("starter") and not p.get("solves"):
                add("", str(n.get("text")), f"kod-{p['id']}", "example")
        elif name in TASKS:
            add("", "".join(_plain(c) for c in n.get("children", [])), f"feladat-{p.get('id')}", "exercise")
        elif name in HIDDEN:
            return
        elif kind == "directive" or kind == "document":
            for c in n.get("children", []):
                walk(c)
        else:
            flow.append(_plain(n))

    walk(body)
    close()
    return out


def _without_ending(word: str) -> str:
    """An FTS5 expression for the word with its ending dropped or changed.

    A few letters less, as the beginning of a word (kulcsokhoz: kulcsok…), or
    any shorter whole word it starts with (kulcs). A whole word, because the
    beginning „kulc…” of anything would find too much.
    """
    if len(word) <= STEM:
        return f'"{word}"*'
    whole = [f'"{word[:n]}"' for n in range(STEM, len(word))]
    return "(" + " OR ".join([f'"{word[: max(STEM, len(word) - 3)]}"*', *whole]) + ")"


def _snippet(text: str, needle: str) -> str:
    """A piece of ``text`` around the first ``needle``, marked like FTS5 marks its own."""
    at = text.casefold().find(needle.casefold())
    start, end = max(0, at - 60), at + len(needle)
    head, tail = "…" if start else "", "…" if end + 60 < len(text) else ""
    return head + text[start:at] + MARK[0] + text[at:end] + MARK[1] + text[end : end + 60] + tail


class Index:
    """Passages in an in-memory FTS5 table. One connection, one query at a time."""

    def __init__(self, rows: Iterable[Passage]) -> None:
        self._lock = threading.Lock()
        self._db = sqlite3.connect(":memory:", check_same_thread=False)
        self._db.execute(SCHEMA)
        self._db.executemany("INSERT INTO passages VALUES (?, ?, ?, ?, ?, ?)", (astuple(r) for r in rows))

    def close(self) -> None:
        self._db.close()

    def find(self, query: str) -> tuple[list[dict[str, Any]], bool]:
        """The best passages, and whether only the beginnings of the words were found.

        1. Every word of the query must occur, each at least as the beginning of a word.
        2. Nothing found: a word may lose its ending, so „kulcsokhoz” finds „kulcsokat” and „kulcs” too.
        3. A query without a letter or digit (``//``, ``%``) is looked up as it was typed.
        """
        words = re.findall(r"\w+", query)
        if not words:
            return self._literal(query.strip()), False
        found = self._match(" ".join(f'"{w}"*' for w in words))
        if found or all(len(w) <= STEM for w in words):
            return found, False
        return self._match(" AND ".join(_without_ending(w) for w in words)), True

    def terms(self) -> list[dict[str, Any]]:
        """Every term of the glossary, in the order of the learning path."""
        sql = "SELECT title, body, chapter, anchor, section, kind, '' FROM passages WHERE kind = 'term' ORDER BY rowid"
        with self._lock:
            rows = self._db.execute(sql).fetchall()
        return [_hit(r) for r in rows]

    def _match(self, match: str) -> list[dict[str, Any]]:
        sql = f"""
            SELECT title, body, chapter, anchor, section, kind,
                   snippet(passages, -1, char(2), char(3), '…', 16) AS snippet
              FROM passages
             WHERE passages MATCH ?
             ORDER BY bm25(passages, 6.0, 1.0), rowid
             LIMIT {LIMIT}
        """  # noqa: S608 - a constant
        with self._lock:
            rows = self._db.execute(sql, (match,)).fetchall()
        return [_hit(r) for r in rows]

    def _literal(self, needle: str) -> list[dict[str, Any]]:
        if not needle:
            return []
        sql = f"""
            SELECT title, body, chapter, anchor, section, kind, ''
              FROM passages WHERE instr(body, ?) > 0 ORDER BY rowid LIMIT {LIMIT}
        """  # noqa: S608 - a constant
        with self._lock:
            rows = self._db.execute(sql, (needle,)).fetchall()
        return [_hit((*r[:6], _snippet(r[1], needle))) for r in rows]


def _hit(row: tuple[Any, ...]) -> dict[str, Any]:
    title, body, chapter, anchor, section, kind, snippet = row
    out = {"title": title, "chapter": chapter, "anchor": anchor, "section": section, "kind": kind, "snippet": snippet}
    if kind == "term":
        out["snippet"] = body  # a definition is short, and only the whole of it is an answer
    return out


class Search:
    """Searches the chapters that can be opened. The index is rebuilt when a chapter changes."""

    def __init__(self, library: Library) -> None:
        self._library = library
        self._lock = threading.Lock()
        self._built: tuple[Any, Index] | None = None

    def _index(self) -> Index:
        sources = self._library.sources()
        files = [f for s in sources.values() for f in (s.file, s.dir.parent / "glossary.yaml") if f.is_file()]
        state = sorted({(str(f), f.stat().st_mtime_ns, f.stat().st_size) for f in files})
        with self._lock:
            if self._built is None or self._built[0] != state:
                self._built = (state, Index(self._collect(sources)))
            return self._built[1]

    def _collect(self, sources: dict[str, Any]) -> list[Passage]:
        path = self._library.reg.path
        order = sorted(sources, key=lambda c: (path.index(c) if c in path else len(path), c))
        out: list[Passage] = []
        seen: set[tuple[str, str]] = set()  # a term belongs to the first chapter that uses it
        for cid in order:
            data = self._library.text(cid)
            if data is None:
                continue
            out += passages(cid, data["body"])
            pack = str(sources[cid].dir.parent)
            glossary = load_glossary(sources[cid].dir.parent) or {}
            used = _terms(data["body"]) | set(data["meta"].get("terms") or [])
            for term in sorted(used & set(glossary)):
                if (pack, term) in seen:
                    continue
                seen.add((pack, term))
                g = glossary[term]
                name = f"{g.get('hu', term)} ({g['en']})" if g.get("en") else str(g.get("hu", term))
                out.append(Passage(name, str(g.get("definition", "")), cid, "fogalomtar", "Fogalomtár", "term"))
        return out

    def find(self, query: str, notes: list[dict[str, Any]]) -> dict[str, Any]:
        """The learner's own notes first, then the terms the query names, then the rest by relevance."""
        own = Index(
            Passage(
                "",
                "\n".join(x for x in (n["quote"], n["text"]) if x),
                n["chapter"],
                f"jegyzet-{n['id']}",
                n["title"],
                "note",
            )
            for n in notes
        )
        try:
            mine, _ = own.find(query)
        finally:
            own.close()
        index = self._index()
        found, loose = index.find(query)
        asked = assess.slug(query)
        # a task that says „függvényről” word for word must not keep the term „függvény” out of the list
        known = {(h["title"], h["chapter"]) for h in found if h["kind"] == "term"}
        found += [h for h in index.terms() if _with_ending(asked, h) and (h["title"], h["chapter"]) not in known]
        found.sort(key=lambda h: _is_not_about(h, asked))  # stable: the rest stays in the order of relevance
        chapters = {c.id: c.hu for c in self._library.reg.chapters}
        hits = mine + found
        for h in hits:
            cid = h["chapter"]
            h["number"] = self._library.reg.number(cid)
            h["chapter_hu"] = chapters.get(cid, cid)
        return {"hits": hits, "loose": loose and bool(found)}


def _name(hit: dict[str, Any]) -> str:
    return assess.slug(hit["title"].partition(" (")[0]) if hit["kind"] == "term" else ""


def _with_ending(asked: str, term: dict[str, Any]) -> bool:
    """Is the query this term with an ending? A short name needs the hyphen: „CSV-ről”, but not „magyar” for „mag”."""
    name = _name(term)
    return asked.startswith(name if len(name) >= STEM else f"{name}-")


def _is_not_about(hit: dict[str, Any], asked: str) -> tuple[bool, int]:
    """Sorts a term first when the query names it, in any form; the closest name has the nearest length."""
    name = _name(hit)
    named = bool(name and asked) and (name.startswith(asked) or asked.startswith(name))
    return (not named, abs(len(name) - len(asked)) if named else 0)


def _terms(n: dict[str, Any]) -> set[str]:
    out = {n["attrs"]["term"]} if n["type"] == "term" else set()
    return out.union(*(_terms(c) for c in n.get("children", [])))
