"""What was taught comes back: tasks that need earlier knowledge, and what no later task has used yet (ADR 0038).

``recalls="P7.o5"`` on a task names an objective of an earlier chapter that the task needs. The text of the task
does not say so, because finding it is part of the work; one of the hints does, so there is a way back.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from functools import lru_cache
from pathlib import Path
from typing import Any

from stacklab import registry
from stacklab.core import constructs
from stacklab.core.parse import Node, parse_chapter
from stacklab.core.syllabus import Syllabus

TASKS = ("exercise", "exam")
CHAPTER_LINK = "chapter:"
MIN_TASKS = 2  # in a chapter that builds on chapter 20, fewer is worth a look


def recalling(nodes: Iterable[Node]) -> list[Node]:
    """The tasks that name earlier objectives."""
    return [n for n in nodes if n.type == "directive" and n.attrs["name"] in TASKS and n.attrs["params"].get("recalls")]


def objectives(chapter_file: Path) -> dict[str, str]:
    """Objective id -> its text; empty if the chapter is not written yet."""
    return _objectives(chapter_file, chapter_file.stat().st_mtime_ns) if chapter_file.is_file() else {}


@lru_cache(maxsize=256)
def _objectives(file: Path, mtime: int) -> dict[str, str]:
    found = parse_chapter(file.read_text(encoding="utf-8")).meta.get("objectives") or []
    return {str(o.get("id")): str(o.get("text", "")) for o in found}


def _links(n: Node) -> set[str]:
    hrefs = [str(x.attrs.get("href", "")) for x in n.walk() if x.type == "link"]
    return {h.removeprefix(CHAPTER_LINK) for h in hrefs if h.startswith(CHAPTER_LINK)}


def problems(nodes: list[Node], cid: str, reg: registry.Registry, packs: Mapping[str, Path]) -> list[tuple[int, str]]:
    """(line, message) for each task whose earlier objective does not exist, is given away, or has no way back."""
    out: list[tuple[int, str]] = []
    path = reg.path
    for n in recalling(nodes):
        p, line = n.attrs["params"], n.line or 1
        told = _links(n)
        back = {
            c
            for h in nodes
            if h.type == "directive" and h.attrs["name"] == "hint" and h.attrs["params"].get("for") == p.get("id")
            for c in _links(h)
        }
        for full in p["recalls"].split():
            earlier, _, oid = full.partition(".")
            if earlier not in path or (cid in path and path.index(earlier) >= path.index(cid)):
                out.append((line, f"task {p.get('id')}: recalls={full} is not an objective of an earlier chapter"))
                continue
            file = packs.get(reg.chapter(earlier).pack, Path()) / earlier / "chapter.md"
            if oid not in objectives(file):
                out.append((line, f"task {p.get('id')}: recalls={full}: chapter {earlier} has no such objective"))
            if earlier in told:
                out.append((line, f"task {p.get('id')}: the text links to {earlier}, so nothing is left to recall"))
            if earlier not in back:
                out.append((line, f"task {p.get('id')}: no hint links to {earlier}, where the knowledge comes from"))
    return out


def shown(nodes: list[Node], reg: registry.Registry, packs: Mapping[str, Path]) -> dict[str, list[dict[str, Any]]]:
    """Task id -> the earlier objectives with their chapters, for the page."""
    out: dict[str, list[dict[str, Any]]] = {}
    for n in recalling(nodes):
        for full in n.attrs["params"]["recalls"].split():
            cid, _, oid = full.partition(".")
            chapter = reg.chapter(cid)
            text = objectives(packs.get(chapter.pack, Path()) / cid / "chapter.md").get(oid, "")
            out.setdefault(n.attrs["params"].get("id", ""), []).append(
                {"chapter": cid, "number": reg.number(cid), "hu": chapter.hu, "objective": text}
            )
    return out


def used_in_tasks(chapter_dir: Path) -> set[str]:
    """The constructs in the sample solutions of a chapter: what its tasks make the learner write."""
    programs = [
        n.text or ""
        for n in parse_chapter((chapter_dir / "chapter.md").read_text(encoding="utf-8")).body.walk()
        if n.type == "code" and n.attrs["lang"] == "python" and n.attrs["params"].get("solves")
    ]
    files = [*(chapter_dir / "checks").glob("*_ref.py"), *(chapter_dir / "projects").glob("*.py")]
    out: set[str] = set()
    for program in [*programs, *(f.read_text(encoding="utf-8") for f in files)]:
        try:
            out |= constructs.used(program)
        except SyntaxError:
            continue  # a solution in words, or an error on purpose
    return out


def returns(syl: Syllabus, folders: Mapping[str, Path]) -> list[tuple[str, str, list[str]]]:
    """(construct, the chapter that teaches it, the later chapters whose tasks use it), the forgotten ones first.

    ``folders``: the finished chapters in learning order. The last one has nothing after it, so it is left out.
    """
    order = list(folders)
    used = {cid: used_in_tasks(d) for cid, d in folders.items()}
    rows = [
        (c, cid, [later for later in order[order.index(cid) + 1 :] if c in used[later]])
        for cid in order[:-1]
        for c in syl.introduces.get(cid, ())
    ]
    return sorted(rows, key=lambda r: (len(r[2]), order.index(r[1]), r[0]))
