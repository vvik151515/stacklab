"""Learners: their profiles, their backups, and starting again."""

from __future__ import annotations

import re
from datetime import date
from typing import Any
from urllib.parse import quote

from fastapi import APIRouter, HTTPException, Request, Response
from pydantic import BaseModel, Field

from stacklab.server.context import Ctx, Me, ProfileId, refused
from stacklab.storage import backup
from stacklab.storage.profiles import MAX_IMPORT, SUFFIX, ProfileError

router = APIRouter()


class NameIn(BaseModel):
    name: str = Field(max_length=200)


class ResetIn(BaseModel):
    scope: str = Field(max_length=20)
    chapter: str | None = Field(default=None, max_length=20)
    items: list[str] = Field(default_factory=list, max_length=5)


@router.get("/api/profiles")
def profile_list(ctx: Ctx) -> dict[str, Any]:
    reg, sources = ctx.library.reg, ctx.library.sources()
    names = {c.id: c.hu for c in reg.chapters}
    rows = ctx.profiles.all()
    for p in rows:
        # the bookmark; without one, the chapter practised last
        practised = max(p["chapters"], key=lambda c: p["chapters"][c]["last"], default=None)
        cid = (p["last_position"] or {}).get("chapter") or practised
        p["last_chapter"] = {"id": cid, "number": reg.number(cid), "hu": names[cid]} if cid in sources else None
    first = next((c for c in reg.path if c in sources), None)
    return {"profiles": rows, "deleted": ctx.profiles.deleted(), "first_chapter": first}


@router.post("/api/profiles")
def profile_create(ctx: Ctx, body: NameIn) -> dict[str, Any]:
    return refused(lambda: ctx.profiles.create(body.name), ProfileError)


@router.post("/api/profiles/import")
async def profile_import(ctx: Ctx, request: Request) -> dict[str, Any]:
    blob = bytearray()
    async for chunk in request.stream():
        blob += chunk
        if len(blob) > MAX_IMPORT:
            raise HTTPException(413, "a fájl túl nagy")
    return refused(lambda: ctx.profiles.import_file(bytes(blob)), ProfileError)


@router.post("/api/profiles/{pid}/open")
def profile_open(ctx: Ctx, pid: str) -> dict[str, Any]:
    return refused(lambda: ctx.profiles.open(pid), ProfileError)


@router.put("/api/profiles/{pid}")
def profile_rename(ctx: Ctx, pid: str, body: NameIn) -> dict[str, Any]:
    return refused(lambda: ctx.profiles.rename(pid, body.name), ProfileError)


@router.delete("/api/profiles/{pid}")
def profile_delete(ctx: Ctx, pid: str) -> dict[str, Any]:
    return refused(lambda: ctx.profiles.delete(pid), ProfileError)


@router.post("/api/profiles-deleted/{pid}/restore")
def profile_undelete(ctx: Ctx, pid: str) -> dict[str, Any]:
    return refused(lambda: ctx.profiles.undelete(pid), ProfileError)


@router.delete("/api/profiles-deleted/{pid}")
def profile_purge(ctx: Ctx, pid: str) -> dict[str, Any]:
    refused(lambda: ctx.profiles.purge(pid), ProfileError)
    return {"status": "ok"}


@router.get("/api/profile-export/{pid}")
def profile_export(ctx: Ctx, pid: str) -> Response:
    name = refused(lambda: ctx.profiles.get(pid), ProfileError)["name"]
    blob = refused(lambda: ctx.profiles.export(pid), ProfileError)
    stem = re.sub(r'[\\/:*?"<>|\x00-\x1f]', "_", name)
    return Response(
        blob,
        media_type="application/octet-stream",
        headers={"Content-Disposition": f"attachment; filename*=UTF-8''{quote(f'{stem} {date.today()}{SUFFIX}')}"},
    )


@router.post("/api/reset")
def reset(ctx: Ctx, pid: ProfileId, me: Me, body: ResetIn) -> dict[str, Any]:
    """Forget an exercise, a chapter, the knowledge profile or everything, after a backup."""
    try:
        before = backup.create(ctx.profiles.db(pid), "before-reset")
        removed = me.reset(body.scope, body.chapter, body.items)
    except (ValueError, OSError) as exc:
        raise HTTPException(422, str(exc)) from exc
    return {"removed": removed, "before": before["name"]}


@router.get("/api/backups")
def backups(ctx: Ctx, pid: ProfileId) -> dict[str, Any]:
    db_path = ctx.profiles.db(pid)
    return {"backups": backup.list_backups(db_path), "folder": str(backup.folder(db_path))}


@router.post("/api/backups")
def make_backup(ctx: Ctx, pid: ProfileId) -> dict[str, Any]:
    return refused(lambda: backup.create(ctx.profiles.db(pid), "manual"), backup.BackupError, 409)


@router.post("/api/backups/{name}/restore")
def restore_backup(ctx: Ctx, pid: ProfileId, name: str) -> dict[str, Any]:
    return refused(lambda: backup.restore(ctx.profiles.db(pid), name), backup.BackupError)
