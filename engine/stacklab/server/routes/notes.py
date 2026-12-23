"""The learner's own words: notes on the text, and how each section went."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from stacklab import registry
from stacklab.server.content import Library
from stacklab.server.context import Ctx, Me, refused, there
from stacklab.storage.store import CLARITY, DIFFICULTY, NOTE_MAX, PROBLEMS, QUOTE_MAX

router = APIRouter()


class NoteIn(BaseModel):
    chapter: str = Field(max_length=20)
    section: str = Field(min_length=1, max_length=200)
    title: str = Field(max_length=300)
    quote: str = Field(default="", max_length=QUOTE_MAX)
    nth: int = Field(default=0, ge=0, le=10_000)
    text: str = Field(default="", max_length=NOTE_MAX)


class NoteTextIn(BaseModel):
    text: str = Field(max_length=NOTE_MAX)


class FeedbackIn(BaseModel):
    chapter: str = Field(max_length=40)
    section: str = Field(max_length=200)
    title: str = Field(max_length=300)
    clarity: str | None = None
    difficulty: str | None = None
    problems: list[str] = Field(default_factory=list, max_length=20)
    note: str = Field(default="", max_length=NOTE_MAX)


@router.get("/api/notes")
def notes(ctx: Ctx, me: Me, chapter: str | None = None) -> dict[str, Any]:
    """The notes along the learning path. Without a chapter: all, and the same as Markdown to take along."""
    rows = me.notes(chapter)
    if chapter is not None:
        return {"notes": rows}
    reg = ctx.library.reg
    place = {cid: i for i, cid in enumerate(reg.path)}
    rows.sort(key=lambda n: (place.get(n["chapter"], len(place)), n["chapter"]))
    names = {c.id: c.hu for c in reg.chapters}
    for n in rows:
        n["number"] = reg.number(n["chapter"])
        n["chapter_hu"] = names.get(n["chapter"], n["chapter"])
    return {"notes": rows, "text": notes_text(rows)}


@router.post("/api/notes")
def add_note(ctx: Ctx, me: Me, body: NoteIn) -> dict[str, Any]:
    there(ctx.library.sources().get(body.chapter), f"no chapter {body.chapter}")
    return refused(
        lambda: me.add_note(body.chapter, body.section, body.title, body.quote, body.nth, body.text), ValueError
    )


@router.put("/api/notes/{note}")
def edit_note(me: Me, note: int, body: NoteTextIn) -> dict[str, Any]:
    return there(refused(lambda: me.edit_note(note, body.text), ValueError), "nincs ilyen jegyzet")


@router.delete("/api/notes/{note}")
def delete_note(me: Me, note: int) -> dict[str, str]:
    if not me.delete_note(note):
        raise HTTPException(404, "nincs ilyen jegyzet")
    return {"status": "ok"}


@router.get("/api/feedback")
def feedback_all(ctx: Ctx, me: Me) -> dict[str, Any]:
    """Every section the learner assessed, and the same as plain text to copy and share."""
    rows = me.feedback()
    sources = ctx.library.sources()
    current = {
        cid: registry.content_hash(sources[cid].dir) if cid in sources else None for cid in {r["chapter"] for r in rows}
    }
    for r in rows:
        r["outdated"] = current[r["chapter"]] not in (None, r["content_hash"])
    return {"sections": rows, "text": feedback_text(rows, ctx.library)}


@router.get("/api/feedback/{cid}")
def feedback_of(ctx: Ctx, me: Me, cid: str) -> dict[str, Any]:
    current = registry.content_hash(there(ctx.library.sources().get(cid), f"no chapter {cid}").dir)
    rows = me.feedback(cid)
    for r in rows:
        r["outdated"] = r["content_hash"] != current
    return {"sections": {r["section"]: r for r in rows}}


@router.put("/api/feedback")
def save_feedback(ctx: Ctx, me: Me, body: FeedbackIn) -> dict[str, Any]:
    src = there(ctx.library.sources().get(body.chapter), f"no chapter {body.chapter}")
    row = refused(
        lambda: me.save_feedback(
            body.chapter,
            body.section,
            body.title,
            registry.content_hash(src.dir),
            body.clarity,
            body.difficulty,
            body.problems,
            body.note,
        ),
        ValueError,
    )
    return {**row, "outdated": False}


def notes_text(rows: list[dict[str, Any]]) -> str:
    """The notes as Markdown: chapter, section, the marked text as a quotation, then the learner's words."""
    lines: list[str] = []
    chapter = section = None
    for n in rows:
        if n["chapter"] != chapter:
            chapter, section = n["chapter"], None
            lines += [f"# {n['number']}. {n['chapter_hu']}" if n["number"] else f"# {n['chapter_hu']}", ""]
        if n["section"] != section:
            section = n["section"]
            lines += [f"## {n['title']}", ""]
        for part in ([f"> {line}" for line in n["quote"].splitlines()], n["text"].splitlines()):
            if part:
                lines += [*part, ""]
    return "\n".join(lines)


def feedback_text(rows: list[dict[str, Any]], library: Library) -> str:
    """The learner's assessments as plain text, chapter by chapter, to paste into a message."""
    if not rows:
        return ""
    lines = ["StackLab: a saját értékeléseim", ""]
    chapter = None
    for r in rows:
        if r["chapter"] != chapter:
            chapter = r["chapter"]
            src = library.sources().get(chapter)
            num = library.reg.number(chapter)
            name = src.chapter.hu if src else chapter
            lines += ["", f"{num}. {name} ({chapter})" if num else f"{name} ({chapter})"]
        parts = [p for p in (CLARITY.get(r["clarity"] or ""), DIFFICULTY.get(r["difficulty"] or "")) if p]
        if r["problems"]:
            parts.append("gond: " + ", ".join(PROBLEMS[p] for p in r["problems"]))
        head = f"- {r['title']}: " + ("; ".join(parts) if parts else "megjegyzés")
        if r.get("outdated"):
            head += " (a fejezet azóta változott)"
        lines.append(head)
        if r["note"]:
            lines += [f"  {line}" for line in r["note"].splitlines()]
    return "\n".join(lines).replace("\n\n\n", "\n\n").strip() + "\n"
