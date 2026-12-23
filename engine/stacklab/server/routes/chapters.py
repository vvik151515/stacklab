"""The course itself: the list of chapters, a chapter with its pictures, search, and the Word file."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Query, Response
from fastapi.responses import FileResponse

from stacklab.server.content import Library
from stacklab.server.context import Ctx, Me, there
from stacklab.storage.shelf import PAGES, SOURCE
from stacklab.storage.store import Store

router = APIRouter()
WORD = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"


@router.get("/api/library")
def library_overview(ctx: Ctx, me: Me) -> dict[str, Any]:
    ctx.library.reg = Library.load(ctx.root, ctx.config).reg  # pick up registry edits without a restart
    return {**ctx.library.overview(), "summary": me.summary()}


@router.get("/api/chapters/{cid}")
def chapter(ctx: Ctx, me: Me, cid: str) -> dict[str, Any]:
    data = there(ctx.library.chapter(cid), f"no chapter {cid}")
    data["progress"] = me.progress(cid)
    data["shelf"] = {"source": SOURCE, "pages": PAGES} if ctx.shelf.installed else None
    thread = data["path"]["thread"]
    if thread and thread["previous"]:
        thread.update(_own_program(me, thread, cid))
    return data


def _own_program(me: Store, thread: dict[str, Any], cid: str) -> dict[str, Any]:
    """The learner continues their own program: the latest one they wrote before this chapter."""
    numbered = [c for c in thread["chapters"] if c["number"] is not None]
    ids = [c["id"] for c in numbered]
    earlier = numbered[: ids.index(cid)] if cid in ids else []
    skipped: list[int] = []
    for c in reversed(earlier):
        own = me.progress(c["id"])["code"].get(thread["item"])
        if own:
            return {"own_start": own, "own_number": c["number"], "skipped": sorted(skipped)}
        skipped.append(c["number"])
    return {"own_start": None}


@router.get("/api/assets/{cid}/{rel:path}")
def asset(ctx: Ctx, cid: str, rel: str) -> FileResponse:
    return FileResponse(there(ctx.library.asset(cid, rel), "no such asset"))


@router.get("/api/search")
def search(ctx: Ctx, me: Me, q: str = Query(max_length=200)) -> dict[str, Any]:
    """The chapters, the glossary and the learner's own notes; never a hint or a solution (ADR 0023)."""
    return ctx.search.find(q, me.notes())


@router.get("/api/export/{cid}.docx")
def export_docx(ctx: Ctx, cid: str) -> Response:
    from stacklab.export.docx import export_chapter  # slow to import, and rarely needed

    data = there(ctx.library.chapter(cid), f"no chapter {cid}")
    blob = export_chapter(data, ctx.library.sources()[cid].dir)
    return Response(blob, media_type=WORD, headers={"Content-Disposition": f'attachment; filename="{cid}.docx"'})
