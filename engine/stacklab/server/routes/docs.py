"""The offline copy of the Python documentation (ADR 0027)."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Response

from stacklab.server.context import Ctx, refused, there
from stacklab.storage.shelf import DOCS, PAGES, ShelfError

router = APIRouter()


@router.get("/api/docs")
def docs_status(ctx: Ctx) -> dict[str, Any]:
    """The offline copy of the Python documentation: is it here, or on its way (ADR 0027)?"""
    return ctx.shelf.status()


@router.post("/api/docs")
def docs_download(ctx: Ctx) -> dict[str, Any]:
    ctx.shelf.start()
    return ctx.shelf.status()


@router.delete("/api/docs")
def docs_remove(ctx: Ctx) -> dict[str, Any]:
    refused(ctx.shelf.remove, ShelfError, 409)
    return ctx.shelf.status()


@router.get(PAGES + "{name:path}")
def docs_page(ctx: Ctx, name: str) -> Response:
    page, media_type = there(
        ctx.shelf.page(name or "index.html"),
        f"Ez az oldal nincs meg a letöltött Python {DOCS} dokumentációban.",
    )
    # the search of the pages reads other pages for its summaries; they are public, and only they carry this header
    return Response(page, media_type=media_type, headers={"Access-Control-Allow-Origin": "*"})
